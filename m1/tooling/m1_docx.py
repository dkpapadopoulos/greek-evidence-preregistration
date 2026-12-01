"""Rule v3 §4: the text and locations of minutes published as a Word file (.docx).

This file is the reference implementation of the Word reading profile in rule v3 §4. It uses the
Python standard library only (zipfile, xml.parsers.expat, xml.etree) and never reads the file's
metadata (docProps, people.xml).

**Locations.** The paragraphs (`w:p`) that are direct children of `w:body` in
`word/document.xml`, numbered from 1 in XML order, empty ones included. Other content directly in
the body (a table, a block-level content control) is not numbered and is flagged if it carries text.

**Text of a paragraph, in order, ending with U+000A.** Read as text, with nothing inserted:
- a run's (`w:r`) `w:t`; `w:tab` as U+0009; `w:br` (of any type) and `w:cr` as U+000A;
- runs inside these containers, read as if they were not there: `w:hyperlink`, `w:smartTag`,
  `w:customXml`, `w:dir`, `w:bdo`;
- read **and flagged**: content controls (`w:sdt`), simple fields (`w:fldSimple`, their shown
  result), inserted and moved-in text (`w:ins`, `w:moveTo`), `w:noBreakHyphen` as U+2011 and
  `w:softHyphen` as U+00AD.
Ignored, carrying no text: properties (`*Pr`), bookmarks, `w:proofErr`, permissions,
`w:lastRenderedPageBreak` (Word's cached pagination, not pages), comment range ends, and any element
with no text in it (an image, for example).

**Flagged and not read as text:** tables, text boxes and other nested paragraphs, deleted and
moved-out text (`w:del`, `w:moveFrom`), field codes (`w:instrText`, `w:fldChar`), alternate content,
symbols (`w:sym`), `w:ptab`, comment marks, footnote and endnote references, and **any other element
that carries text** (equations, ruby text, foreign markup): `other_content`. Headers, footers,
footnotes, endnotes and comments are found through `word/_rels/document.xml.rels` and by part name,
and flagged if they carry text. A paragraph whose text is not in Unicode NFC is flagged; no
character is normalised or otherwise changed.

Every flag becomes an issue under §5 (m1_minutes.index). Bold is recorded per character from a
run's direct `w:b`, because speaker headings are bold.

**Refused (cannot proceed):** a file that is not a zip with `word/document.xml`, a damaged or
encrypted zip, duplicate entry names, more than MAX_ENTRIES entries or MAX_TOTAL_BYTES
uncompressed, a part larger than MAX_PART_BYTES, any DOCTYPE or entity declaration (in any
encoding), and nesting deeper than MAX_DEPTH.
"""
from __future__ import annotations

import hashlib
import io
import posixpath
import re
import unicodedata
import xml.etree.ElementTree as ET
import xml.parsers.expat
import zipfile
import zlib
from pathlib import Path

from . import m1_minutes as mm
from .m1_record import CannotProceed

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
REL = "{http://schemas.openxmlformats.org/package/2006/relationships}"
TOOL = "greek_evidence.m1_docx 2 (Python zipfile, expat and xml.etree; rule v3 §4)"
MAX_PART_BYTES = 64 * 1024 * 1024
MAX_TOTAL_BYTES = 256 * 1024 * 1024
MAX_ENTRIES = 2000
MAX_DEPTH = 200

PASS_THROUGH = {W + t for t in ("hyperlink", "smartTag", "customXml", "dir", "bdo")}
IGNORED = {W + t for t in ("bookmarkStart", "bookmarkEnd", "proofErr", "permStart", "permEnd",
                           "lastRenderedPageBreak", "commentRangeEnd")}
# element -> (flag kind, read its text)
FLAGGED = {
    W + "sdt": ("content_control", True), W + "fldSimple": ("field", True),
    W + "ins": ("tracked_change", True), W + "moveTo": ("tracked_change", True),
    W + "del": ("tracked_change", False), W + "moveFrom": ("tracked_change", False),
    W + "fldChar": ("field", False), W + "instrText": ("field", False),
    W + "tbl": ("table", False), W + "txbxContent": ("text_box", False), W + "p": ("text_box", False),
    MC + "AlternateContent": ("alternate_content", False),
    W + "commentRangeStart": ("comment", False), W + "commentReference": ("comment", False),
    W + "footnoteReference": ("footnote", False), W + "endnoteReference": ("endnote", False),
    W + "sym": ("special_character", False), W + "ptab": ("special_character", False),
}
CHARACTERS = {W + "tab": "\t", W + "br": "\n", W + "cr": "\n"}
FLAGGED_CHARACTERS = {W + "noBreakHyphen": "‑", W + "softHyphen": "­"}
SIDE_TYPES = {"header": "header_footer", "footer": "header_footer", "footnotes": "footnote",
              "endnotes": "endnote", "comments": "comment"}
SIDE_NAMES = ((re.compile(r"word/(header|footer)[^/]*\.xml"), "header_footer"),
              (re.compile(r"word/footnotes\.xml"), "footnote"), (re.compile(r"word/endnotes\.xml"), "endnote"),
              (re.compile(r"word/comments\.xml"), "comment"))
_OFF = {"0", "false", "off"}


def _refuse_dtd(raw: bytes, name: str) -> None:
    """Refuse any DOCTYPE or entity declaration, whatever the encoding, before entities expand."""
    def refuse(*_):
        raise CannotProceed(f"{name} declares a DOCTYPE or entities; refused")
    parser = xml.parsers.expat.ParserCreate()
    parser.StartDoctypeDeclHandler = refuse
    parser.EntityDeclHandler = refuse
    try:
        parser.Parse(raw, True)
    except xml.parsers.expat.ExpatError as exc:
        raise CannotProceed(f"{name} is not well-formed XML: {exc}") from None


def _xml(z: zipfile.ZipFile, name: str) -> ET.Element:
    if z.getinfo(name).file_size > MAX_PART_BYTES:
        raise CannotProceed(f"{name} is larger than {MAX_PART_BYTES} bytes uncompressed")
    raw = z.read(name)
    _refuse_dtd(raw, name)
    return ET.fromstring(raw)


def _carries_text(element: ET.Element) -> bool:
    return any(t.strip() for t in element.itertext())


def _bold(run: ET.Element) -> bool:
    props = run.find(W + "rPr")
    b = props.find(W + "b") if props is not None else None
    return b is not None and b.get(W + "val", "true").lower() not in _OFF


class _Reader:
    def __init__(self):
        self.parts: list[str] = []
        self.length = 0
        self.bold: list[list[int]] = []
        self.flags: list[list] = []

    def emit(self, text: str, bold: bool) -> None:
        if not text:
            return
        if bold:
            if self.bold and self.bold[-1][1] == self.length:
                self.bold[-1][1] += len(text)
            else:
                self.bold.append([self.length, self.length + len(text)])
        self.parts.append(text)
        self.length += len(text)

    def flag(self, kind: str, detail: str) -> None:
        if not any(f[0] == self.length and f[1] == kind for f in self.flags):
            self.flags.append([self.length, kind, detail])

    def walk(self, element: ET.Element, bold: bool, depth: int = 0) -> None:
        if depth > MAX_DEPTH:
            raise CannotProceed(f"elements nested deeper than {MAX_DEPTH}; refused")
        for child in element:
            tag = child.tag
            name = tag.split("}")[-1]
            if name.endswith("Pr") or tag in IGNORED:
                continue
            if tag in FLAGGED:
                kind, read = FLAGGED[tag]
                self.flag(kind, f"<{name}> in the paragraph")
                if read:
                    self.walk(child, bold, depth + 1)
            elif tag in FLAGGED_CHARACTERS:
                self.flag("special_character", f"<{name}> in the paragraph")
                self.emit(FLAGGED_CHARACTERS[tag], bold)
            elif tag == W + "r":
                self.walk(child, _bold(child), depth + 1)
            elif tag == W + "t":
                self.emit(child.text or "", bold)
            elif tag in CHARACTERS:
                self.emit(CHARACTERS[tag], bold)
            elif tag in PASS_THROUGH:
                self.walk(child, bold, depth + 1)
            elif _carries_text(child):
                kind = "text_box" if child.find(".//" + W + "txbxContent") is not None else "other_content"
                self.flag(kind, f"<{name}> carries text that is not read")


def _side_parts(z: zipfile.ZipFile, names: list[str]) -> dict[str, str]:
    """Header, footer, footnote, endnote and comment parts: by relationship and by name."""
    found = {}
    if "word/_rels/document.xml.rels" in names:
        for rel in _xml(z, "word/_rels/document.xml.rels").iter(REL + "Relationship"):
            kind = SIDE_TYPES.get(rel.get("Type", "").rsplit("/", 1)[-1])
            target = rel.get("Target", "")
            if kind and rel.get("TargetMode") != "External":
                found[posixpath.normpath(posixpath.join("word", target.lstrip("/")) if not target.startswith("/")
                                         else target.lstrip("/"))] = kind
    for name in names:
        kind = next((k for pattern, k in SIDE_NAMES if pattern.fullmatch(name)), None)
        if kind:
            found.setdefault(name, kind)
    return found


def read_bytes(data: bytes) -> mm.Minutes:
    try:
        z = zipfile.ZipFile(io.BytesIO(data))
        infos = z.infolist()
        names = [i.filename for i in infos]
        if len(names) != len(set(names)):
            raise CannotProceed("not a usable Word (.docx) file: duplicate entry names")
        if len(infos) > MAX_ENTRIES or sum(i.file_size for i in infos) > MAX_TOTAL_BYTES:
            raise CannotProceed("not a usable Word (.docx) file: too many entries or too large uncompressed")
        if "word/document.xml" not in names:
            raise CannotProceed("not a Word (.docx) file: it has no word/document.xml")
        root = _xml(z, "word/document.xml")
        side = []
        for name, kind in sorted(_side_parts(z, names).items()):
            if name in names and _carries_text(_xml(z, name)):
                side.append([0, kind, f"{name} carries text"])
        body = root.find(W + "body")
        if body is None:
            raise CannotProceed("not a Word (.docx) file: word/document.xml has no body")
        reader, pages = _Reader(), []
        for child in body:
            if child.tag == W + "p":
                start, first_part = reader.length, len(reader.parts)
                reader.walk(child, False)
                reader.emit("\n", False)
                if not unicodedata.is_normalized("NFC", "".join(reader.parts[first_part:])):
                    reader.flags.append([start, "not_nfc", "the paragraph's text is not in Unicode NFC"])
                pages.append((start, reader.length))
            elif child.tag != W + "sectPr" and _carries_text(child):
                kind = FLAGGED.get(child.tag, ("other_content", False))[0]
                reader.flag(kind, f"<{child.tag.split('}')[-1]}> in the body, not a paragraph")
    except CannotProceed:
        raise
    except (zipfile.BadZipFile, zlib.error, ET.ParseError, KeyError, EOFError, ValueError, RuntimeError,
            NotImplementedError, RecursionError, OSError) as exc:
        raise CannotProceed(f"not a usable Word (.docx) file: {type(exc).__name__}: {exc}") from None
    text = "".join(reader.parts)
    flags = sorted(side + reader.flags, key=lambda f: f[0])
    return mm.Minutes(text, pages, [None] * len(pages), TOOL, hashlib.sha256(data).hexdigest(),
                      hashlib.sha256(text.encode("utf-8")).hexdigest(), unit="docx_paragraph",
                      bold=reader.bold, flags=flags)


def read(path) -> mm.Minutes:
    return read_bytes(Path(path).read_bytes())


def problem(data: bytes) -> str | None:
    """Why these bytes are not a readable Word file, or None. Never raises."""
    if not data.startswith(b"PK\x03\x04"):
        return f"not a Word (.docx) file (starts with {data[:16]!r})"
    try:
        read_bytes(data)
    except CannotProceed as exc:
        return str(exc)
    except Exception as exc:          # noqa: BLE001 - a retrieval attempt must be logged, never crash
        return f"not a usable Word (.docx) file: {type(exc).__name__}: {exc}"
    return None


is_bold = mm.is_bold


def convert_any(path) -> mm.Minutes:
    """The minutes in a frozen file, PDF or Word, told apart by their content."""
    head = Path(path).read_bytes()[:8]
    if head.startswith(b"%PDF-"):
        return mm.convert(path)
    if head.startswith(b"PK\x03\x04"):
        return read(path)
    raise CannotProceed(f"{path}: neither a PDF nor a Word (.docx) file")
