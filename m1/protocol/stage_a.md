# M1 annotation pass, stage A: the counted speeches

You are one of two independent annotators applying a pre-registered rule to the official minutes of one sitting of the Hellenic Parliament. The other annotator's work is not available to you and must not be sought. Use only the input below and the rule below; do not use outside knowledge about parties, people or the debate. Do not run commands or read files: everything you need is in this message.

## Your task
The input is one sitting: its official number and date, the list of parliamentary groups, and every speaker turn in order. `loc_unit` says how locations are counted: `pdf_page` (PDF pages) or `docx_paragraph` (paragraph numbers in a Word file). Each turn has a number, its location (`loc`), its kind (`speaker` or `chair`) and its heading. Chair turns are given in full. Speaker turns show only their first characters (`excerpt`) and their full length (`chars`).

For **every** group in the input's `groups` list, exactly once and with the group name copied exactly, decide whether **this sitting** contains that group's counted speech under §2 of the rule:
- `found`: `true` only if the minutes **explicitly** identify a floor allocation in this sitting as that group's rapporteur contribution (εισηγητής or ειδικός αγορητής, §2). Otherwise `false`.
- `turns`: if found, the turn numbers of that speech in order. That is the first such floor allocation in this sitting, plus the same speaker's resumptions after interruptions until they yield the floor. Never include chair turns or other speakers' turns. If not found, an empty list.
- `evidence_turn` and `evidence`: if found, the turn whose text identifies the speaker as the group's rapporteur, and the identifying words copied **exactly** from that turn's text or heading in the input. If not found, `null` and an empty string.
- `reason`: one sentence citing the deciding clause of the rule (it starts with `§`). For a group not found, say what is missing.

Apply §2's exclusions exactly: ministers, parliamentary spokespersons, party leaders, replies and points of order are excluded, unless the minutes explicitly identify that person as delivering the designated rapporteur's speech. When the minutes leave it unclear, set `found` to `false` and explain in `reason`. Do not guess.

## Output
Only one JSON object matching the given schema, with no text before or after it.

## The rule
The full text of the rule follows. It is authoritative; these instructions only describe the output.
