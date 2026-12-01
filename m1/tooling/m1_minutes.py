"""Rule §4: the minutes as searchable text, their speaker turns, and what is removed from them.

The PDF stays authoritative: the converted text is for searching, and every location is mapped
back to its PDF page (`page_of`). Conversion is `pdftotext -enc UTF-8` (poppler, default reading
order), one page per form feed, normalised to NFC once; the tool's version is recorded.

Every character of the text belongs to exactly one turn body or one ledger entry
(`check_coverage`). The ledger records each removal with its basis:
- `front_matter`: everything before the first speaker heading;
- `heading`: the speaker heading itself;
- `stenographer`: a parenthetical opening with one of `NOTE_OPENERS` (the stenographers' notes:
  applause, noise, interruptions), whether on its own line or inside a line;
- `furniture`: a page's first or last non-blank line when it is only a page number.
Anything the code does not recognise is an issue for adjudication, never a silent removal: a
parenthetical on its own line that opens with no known word, an unbalanced parenthesis, or a
lone upper-case line just before a heading (possibly a name wrapped onto two lines).

Word files (rule v3 §4; read by m1_docx): the locations are paragraphs and there is no page
furniture. A heading is the upper-case name (with any upper-case nickname in brackets), optional
role in brackets and colon at a paragraph's start, and it must be bold; either half without the
other is an issue, not a heading.

The heading and note patterns were checked on two older (non-M1) sittings, published as Word files:
12/12/2025 (ΜΖ΄, SHA-256 181c415fec712624c9766114f90a4522bd255b8e6e20bc4bc25fbc0b811901fc; matches a
hand reference of its paragraphs 1-200) and 13/12/2025 (ΜΗ΄, SHA-256
1fb1e958e1a34d3ac1762e0df3457c61fabfd6adaa578c002e7ee472a5d6af96). That check added the nickname form
and the «Όρθιοι» note opener. The PDF page-furniture patterns are still unchecked on a real PDF.
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import unicodedata
from bisect import bisect_right
from dataclasses import asdict, dataclass, field
from pathlib import Path

from .m1_record import CannotProceed
from .m1_segment import Issue

UPPER = "Α-ΩΆΈΉΊΌΎΏΪΫ"
_WORD = rf"[{UPPER}][{UPPER}\-\.]+"
_NICKNAME = rf"\({_WORD}(?:[ \t]+{_WORD})*\)"       # «ΟΝΟΜΑ (ΥΠΟΚΟΡΙΣΤΙΚΟ) ΕΠΩΝΥΜΟ:»
_HEADING = rf"(?P<name>{_WORD}(?:[ \t]+(?:{_WORD}|{_NICKNAME}))*)(?:[ \t]*\((?P<role>[^()]*)\))?[ \t]*:"
HEADING = re.compile("^" + _HEADING, re.M)
HEADING_IN_PARAGRAPH = re.compile(r"[ \t]*" + _HEADING)     # Word files: at a paragraph's start
LONE_UPPER_LINE = re.compile(rf"^{_WORD}(?:[ \t]+{_WORD})*[ \t]*$")
CHAIR_TITLES = ("ΠΡΟΕΔΡΟΣ", "ΠΡΟΕΔΡΕΥΩΝ", "ΠΡΟΕΔΡΕΥΟΥΣΑ")
NOTE_OPENERS = ("Χειροκροτήματα", "Ζωηρά χειροκροτήματα", "Θόρυβος", "Διαμαρτυρίες", "Γέλωτες",
                "Αποδοκιμασίες", "Ομιλία εκτός μικροφώνου", "Διακοπή", "Στο σημείο αυτό", "Όρθιοι")
PAGE_NUMBER = re.compile(r"[ \t]*(\d{1,5})[ \t]*")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


@dataclass(frozen=True)
class Minutes:
    """The text of one sitting's minutes and its locations.

    For a PDF (`unit` "pdf_page") a location is a page; for a Word file (`unit` "docx_paragraph",
    rule v3 §4) it is a paragraph, and `pages`, `page_of` and `Turn.page` then mean paragraphs.
    """
    text: str
    pages: list[tuple[int, int]]        # [start, end) of each location in `text`; location n is pages[n-1]
    page_labels: list[str | None]       # the printed page number, where one is found (PDF only)
    tool: str
    input_sha256: str
    text_sha256: str
    unit: str = "pdf_page"
    bold: list = field(default_factory=list)    # [start, end) spans of bold text (Word files)
    flags: list = field(default_factory=list)   # [offset, kind, detail] found while reading (Word files)


@dataclass(frozen=True)
class Turn:
    index: int          # 1-based, in order, within one sitting
    page: int           # PDF page of the heading
    start: int          # heading start
    end: int            # next heading's start, or the end of the text
    heading: str
    kind: str           # speaker | chair
    heading_end: int


@dataclass(frozen=True)
class Exclusion:
    start: int
    end: int
    kind: str           # front_matter | heading | stenographer | furniture
    basis: str


@dataclass(frozen=True)
class Index:
    turns: list[Turn]
    ledger: list[Exclusion]
    issues: list[Issue]


def _furniture(page_text: str, offset: int) -> tuple[list[Exclusion], str | None]:
    lines, pos = [], 0
    for line in page_text.splitlines(keepends=True):
        lines.append((pos, line))
        pos += len(line)
    content = [(p, line) for p, line in lines if line.strip()]
    found, label = [], None
    for p, line in (content[:1] + content[-1:]) if content else []:
        match = PAGE_NUMBER.fullmatch(line.rstrip("\n"))
        if match and not any(e.start == offset + p for e in found):
            found.append(Exclusion(offset + p, offset + p + len(line), "furniture", "page number line"))
            label = label or match.group(1)
    return found, label


def from_pages(page_texts: list[str], *, tool: str, input_sha256: str) -> Minutes:
    pages, labels, text, cursor = [], [], [], 0
    for raw in page_texts:
        page = unicodedata.normalize("NFC", raw)
        _, label = _furniture(page, cursor)
        pages.append((cursor, cursor + len(page)))
        labels.append(label)
        text.append(page)
        cursor += len(page)
    joined = "".join(text)
    return Minutes(joined, pages, labels, tool, input_sha256, sha256(joined.encode("utf-8")))


def convert(pdf_path) -> Minutes:
    data = Path(pdf_path).read_bytes()
    version = subprocess.run(["pdftotext", "-v"], capture_output=True, text=True)
    tool = (version.stderr or version.stdout).strip().splitlines()[0]
    out = subprocess.run(["pdftotext", "-enc", "UTF-8", str(pdf_path), "-"], capture_output=True)
    if out.returncode != 0:
        raise CannotProceed(f"pdftotext failed on {pdf_path}: {out.stderr.decode('utf-8', 'replace').strip()}")
    pages = out.stdout.decode("utf-8").split("\f")
    if pages and pages[-1] == "":
        pages.pop()
    return from_pages(pages, tool=tool, input_sha256=sha256(data))


def page_of(minutes: Minutes, offset: int) -> tuple[int, str | None]:
    for n, (a, b) in enumerate(minutes.pages, start=1):
        if a <= offset < b:
            return n, minutes.page_labels[n - 1]
    raise ValueError(f"offset {offset} is outside the text")


def _subtract(start: int, end: int, holes: list[Exclusion]) -> list[tuple[int, int]]:
    spans, cursor = [], start
    for e in sorted(holes, key=lambda e: e.start):
        if e.end <= start or e.start >= end:
            continue
        if e.start > cursor:
            spans.append((cursor, e.start))
        cursor = max(cursor, e.end)
    if cursor < end:
        spans.append((cursor, end))
    return spans


def _whole_line(text: str, a: int, b: int) -> bool:
    line_start = text.rfind("\n", 0, a) + 1
    line_end = text.find("\n", b)
    line_end = len(text) if line_end == -1 else line_end
    return not text[line_start:a].strip() and not text[b:line_end].strip()


def _notes(text: str, start: int, end: int, furniture: list[Exclusion]) -> tuple[list[Exclusion], list[Issue]]:
    notes, issues, pos = [], [], start
    while True:
        a = text.find("(", pos, end)
        if a == -1:
            return notes, issues
        b = text.find(")", a + 1, end)
        nested = text.find("(", a + 1, b) if b != -1 else -1
        if b == -1 or nested != -1:
            issues.append(Issue(a, "unbalanced_parenthesis", "a parenthesis with no matching close in this turn"))
            return notes, issues
        inner = text[a + 1:b]
        opener = next((o for o in NOTE_OPENERS if inner.startswith(o)), None)
        whole = _whole_line(text, a, b + 1)
        if opener:
            stop = b + 1
            if whole:
                newline = text.find("\n", stop, end)
                stop = newline + 1 if newline != -1 and not text[stop:newline].strip() else stop
                start_line = text.rfind("\n", 0, a) + 1
                a = start_line if start_line >= start else a
            # A note may run across a page break: the page-number lines stay furniture.
            notes += [Exclusion(x, y, "stenographer", f"opens with «{opener}»")
                      for x, y in _subtract(a, stop, furniture)]
            pos = stop
            continue
        if whole:
            issues.append(Issue(a, "unattributed_parenthetical",
                                f"a parenthetical on its own line with no known opening: {inner[:40]!r}"))
        pos = b + 1


def is_bold(minutes: Minutes, start: int, end: int) -> bool:
    """Whether every non-space character in [start, end) is inside a bold span."""
    starts = [a for a, _ in minutes.bold]
    for pos in range(start, end):
        if minutes.text[pos].isspace():
            continue
        k = bisect_right(starts, pos) - 1
        if k < 0 or not minutes.bold[k][0] <= pos < minutes.bold[k][1]:
            return False
    return True


def _bold_prefix_end(minutes: Minutes, start: int, end: int) -> int | None:
    """End of the bold text at a paragraph's start (spaces may be either), or None."""
    pos, seen = start, False
    while pos < end and minutes.text[pos] != "\n" and (minutes.text[pos].isspace() or is_bold(minutes, pos, pos + 1)):
        seen = seen or not minutes.text[pos].isspace()
        pos += 1
    return pos if seen else None


def _docx_headings(minutes: Minutes) -> tuple[list[tuple[int, int, str]], list[Issue]]:
    """A heading is the bold upper-case name (optional role) and colon at a paragraph's start.
    Either half without the other is an issue, and not a heading."""
    found, issues = [], []
    for a, b in minutes.pages:
        m = HEADING_IN_PARAGRAPH.match(minutes.text, a, b)
        if m and is_bold(minutes, a, m.end()):
            found.append((a, m.end(), m.group("name")))
        elif m:
            issues.append(Issue(a, "heading_not_bold", f"upper-case name and colon, not bold: {m.group(0).strip()!r}"))
        else:
            stop = _bold_prefix_end(minutes, a, b)
            if stop and minutes.text[a:stop].rstrip().endswith(":"):
                issues.append(Issue(a, "bold_heading_not_recognised",
                                    f"bold text ending in a colon that is not a heading: {minutes.text[a:stop].strip()!r}"))
        # a line break inside a paragraph never starts a turn; bold heading-like text after one is an issue
        line = minutes.text.find("\n", a, b - 1)
        while line != -1:
            start = line + 1
            m = HEADING_IN_PARAGRAPH.match(minutes.text, start, b)
            stop = _bold_prefix_end(minutes, start, b)
            bold_heading = m and any(is_bold(minutes, k, k + 1) for k in range(start, m.end())
                                     if not minutes.text[k].isspace())
            if bold_heading or (stop and minutes.text[start:stop].rstrip().endswith(":")):
                issues.append(Issue(start, "heading_after_line_break",
                                    f"heading-like bold text after a line break: {minutes.text[start:(m.end() if m else stop)].strip()!r}"))
            line = minutes.text.find("\n", start, b - 1)
    return found, issues


def index(minutes: Minutes) -> Index:
    text = minutes.text
    docx = minutes.unit == "docx_paragraph"
    furniture: list[Exclusion] = []
    if docx:
        matches, issues = _docx_headings(minutes)
        issues += [Issue(offset, kind, detail) for offset, kind, detail in minutes.flags]
    else:
        for a, b in minutes.pages:
            found, _ = _furniture(text[a:b], a)
            furniture += found
        # a page-number line cannot match a heading
        matches, issues = [(m.start(), m.end(), m.group("name")) for m in HEADING.finditer(text)], []
    ledger, turns = list(furniture), []
    first = matches[0][0] if matches else len(text)
    ledger += [Exclusion(a, b, "front_matter", "before the first speaker heading")
               for a, b in _subtract(0, first, furniture)]
    if not matches:
        issues.append(Issue(0, "no_speaker_heading", "no speaker heading found in this sitting"))
    for n, (h_start, h_end, name) in enumerate(matches, start=1):
        end = matches[n][0] if n < len(matches) else len(text)
        kind = "chair" if name in CHAIR_TITLES else "speaker"
        heading = text[h_start:h_end]
        turns.append(Turn(n, page_of(minutes, h_start)[0], h_start, end, heading, kind, h_end))
        ledger.append(Exclusion(h_start, h_end, "heading", "speaker heading"))
        previous_line_end = h_start - 1
        previous_line_start = text.rfind("\n", 0, max(previous_line_end, 0)) + 1
        previous_line = text[previous_line_start:max(previous_line_end, 0)]
        if not docx and kind == "speaker" and previous_line_end > 0 and LONE_UPPER_LINE.fullmatch(previous_line):
            issues.append(Issue(previous_line_start, "possible_wrapped_heading",
                                f"upper-case line {previous_line!r} just before heading {heading!r}"))
        notes, note_issues = _notes(text, h_end, end, furniture)
        ledger += notes
        issues += note_issues
    ledger.sort(key=lambda e: e.start)
    issues.sort(key=lambda i: i.offset)
    result = Index(turns, ledger, issues)
    check_coverage(minutes, result)
    return result


def speaker_name(heading: str) -> str:
    """The name part of a heading, with any upper-case nickname but without the role and colon."""
    m = HEADING_IN_PARAGRAPH.match(heading.strip())
    if m:
        return " ".join(m.group("name").split())
    return " ".join(heading.split("(")[0].replace(":", " ").split())


def body_spans(idx: Index, turn_index: int) -> list[tuple[int, int]]:
    """The kept text of one turn: after its heading, minus ledgered removals."""
    turn = idx.turns[turn_index - 1]
    return _subtract(turn.heading_end, turn.end, [e for e in idx.ledger if e.kind != "heading"])


def check_coverage(minutes: Minutes, idx: Index) -> None:
    owners = [0] * len(minutes.text)
    for turn in idx.turns:
        for a, b in body_spans(idx, turn.index):
            for p in range(a, b):
                owners[p] += 1
    for e in idx.ledger:
        for p in range(e.start, e.end):
            owners[p] += 1
    bad = [p for p, n in enumerate(owners) if n != 1]
    if bad:
        raise CannotProceed(f"{len(bad)} character(s) not accounted for exactly once, first at offset {bad[0]}")


def index_to_json(idx: Index) -> dict:
    return {"turns": [asdict(t) for t in idx.turns], "ledger": [asdict(e) for e in idx.ledger],
            "issues": [asdict(i) for i in idx.issues]}
