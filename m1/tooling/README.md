# Code that reads minutes published as Word files (rule §4)

Rule v3 §4 says the text of a Word file is read "by code whose source and SHA-256 are published at the
record before the debate's first sitting". This folder holds that source.

| File | SHA-256 | Role |
|---|---|---|
| `m1_docx.py` | `1784b08a8ce0d7d67979d45f5aa2e561288d5ac1873fbd610827a307ebaf52be` | Reads the frozen `.docx` bytes: paragraphs, text, bold, and the flags that become §5 issues. Its docstring lists exactly what it reads as text, what it reads and flags, and what it flags without reading. |
| `m1_minutes.py` | `cbcd704d5d30493506e50e78412ae58f5678593f1d489d0ee65e639064fad9ac` | Finds speaker turns and records each §4 removal (headings, stenographers' notes, front matter) with its basis; anything it does not recognise is an issue, never a silent removal. |

Both files are byte-identical to `greek_evidence/m1_docx.py` and `greek_evidence/m1_minutes.py` at commit
`d7893adb90524070595376ef53f61995406a4a31` of the project's code repository (private at the time of posting).

They import two small pieces from other files of that repository, not published here:
- `CannotProceed` (an exception) from `greek_evidence/m1_record.py`, SHA-256 `2d70d2d9975b57fa622d0c3a5eb11c8499e8efbcedf0edaf905b40c6e2fdf7c0` at that commit;
- `Issue` (a record of offset, kind and detail) from `greek_evidence/m1_segment.py`, SHA-256 `c92dc8c63ac009c784315fe6dbb8befb70d36c461c2500429ce573c3363d3528`, unchanged since the `M1 TOOLING` notice.

Python standard library only (zipfile, xml.parsers.expat, xml.etree, unicodedata); `m1_minutes.py`
calls poppler's `pdftotext` only for a PDF. Verify with `shasum -a 256 m1/tooling/*.py`.

Any later change to these files before the debate's first sitting will be posted as a new, dated notice.
