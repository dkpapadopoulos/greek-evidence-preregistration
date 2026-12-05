# M1 annotation pass, stage B: eligibility of each sentence

You are one of two independent annotators applying a pre-registered rule to the official minutes of the Hellenic Parliament. The other annotator's work is not available to you and must not be sought. Use only the input below and the rule below; do not use outside knowledge. Do not run commands or read files: everything you need is in this message.

## Your task
The input is one group's counted speech, already split into sentences by the rule's §4 convention. Each sentence has an `id`, its text, and its location (`loc`: a PDF page, or a paragraph number in a Word file). Do not re-split sentences and do not question the split; a split you think is wrong goes in a `note`.

For **every** sentence, exactly once and with its `id` copied exactly, list every proposition in it that states a numerical value, in digits or in words (§4).

**Which numbers to list.** The two annotators must list the same numbers. Listing does not depend on eligibility: list these wherever they appear, including in questions, quotations, hypotheticals and forecasts:
- every number written in digits, including years, dates and abbreviated years (`το ’26` is listed as `26`, without the apostrophe). A year or date that only names the period of another number is still listed, with `eligible: false`;
- every cardinal number written in words (`δύο`, `τριακόσια`, `ογδόντα τρεις`), and every fraction written in words (`μισό`);
- any inflected form of `ένας`, `μία`/`μια` or `ένα` used as the number one. The unit may come later in the sentence or in the immediately preceding one, so do not require it to follow. Leave out only uses that are clearly the indefinite article; list an uncertain case and explain it in `note`.

Do not list:
- an ordinal on its own, in words or digits (`πρώτος`, `δεύτερη`, `Πρώτον`, `2ος`): it orders and states no quantity. Still use it when reading a reference period (`το πρώτο εξάμηνο`);
- a word that contains a number but names something else: a length of time (`διετία`, `τριετίας`, `οκτάμηνο`, `πενθήμερο`, `δεκαετία`), a kind of family or group (`τρίτεκνες`), a vague amount (`δεκάδες`, `εκατοντάδες`, `χιλιάδες` without a number before it) or zero as an idea (`μηδενισμό`, `μηδενικά`). Still use it when reading a reference period;
- a multiple, or a word for doubling, tripling and so on (`τριπλάσια`, `διπλασιάσει`, `διπλής`, `τριπλός`, `υπερδιπλασιασμό`);
- a scale word with no number (`εκατομμύρια συνταξιούχοι`, `δισεκατομμύρια ευρώ`).

List each complete numerical expression once, not its parts separately:
- a number in words is one entry, however many words it has (`ογδόντα τρεις`; `ένα εκατομμύριο πεντακόσιες εξήντα τρεις χιλιάδες`, with the words inside it);
- a ratio or share is one entry, in words or digits (`εννέα στις δέκα`, `μία στις δύο`, `1 στους 4`), not its numbers separately;
- a range is one entry, in words or digits (`90-95`, `έξι με επτά`), not its two ends separately.

`number_text` is always one unbroken piece of the sentence, copied exactly (apart from the hyphen rule below). Leave out the unit, and a scale word (`εκατομμύρια`, `δισεκατομμύρια`, `εκατ.`, `δισ.`) that comes after the whole number (`τριακόσια εκατομμύρια` is listed as `τριακόσια`; `1,7 δισ.` as `1,7`). Both still count when you read the value. Never drop words from inside an expression.

For each listed number:
- `number_text`: the number exactly as written in the sentence, without its unit. Examples: `9,5`, `1.200`, `δέκα`. A word broken across a line with a hyphen is written as one word, without the hyphen.
- `occurrence`: 1 if this is the first time that number appears in the sentence, 2 for the second time, and so on. Count only whole numbers: digits inside a longer number (the `5` in `15` or in `1.500`) do not count.
- Each written number is listed once. If one number carries two propositions, list it once and explain in `note`.
- `eligible`: `true` only if the proposition meets **every** condition of §3, read with the conventions of §4. Otherwise `false`.
- `clause`: the clause that decides it. It starts with `§`, for example `§3 Excluded: forecasts` or `§3 needs an explicit reference period`.
- `query_id`: for an eligible proposition, the ID of the one query in the rule's appendix that it matches, or `statutory_minimum_wage` for the §3 statutory exception. For an ineligible proposition, `none`.
- `period`: for an eligible proposition, its reference period in that query's frequency: `2025` (year), `2026-10` (month), `2026-Q2` (quarter) or `2026-S1` (half-year). For a change, the later of its two periods. For a current level (§3 "Current levels", which matches only a monthly or quarterly query, or the statutory exception), the latest period that the coverage table gives for that query. For an ineligible proposition, an empty string.
- `period_from`: for an eligible change, its earlier period, in the same form; otherwise an empty string.
- `note`: a short reason, in English, quoting the words that decide it.

A sentence with no numerical value gets an empty `propositions` list; it must still be listed.

The input also gives the sitting's date, for «φέτος», «πέρσι» and a month named without a year (§3), and a `coverage` table: for every query, its `frequency`, its `start` period and the `latest` period in the snapshot archived before 00:00 Europe/Athens on the sitting's day (§7). A proposition with a period outside `start`…`latest` of its query (both periods, for a change), or whose query has no `latest`, is ineligible (`§3 outside the query's coverage`).

Under §3, only the same sentence, or the immediately preceding sentence by the same speaker, may resolve the definition, and details a statement does not state are read exactly as §3 "Unstated details" says; nothing else is inferred. Do not choose a candidate: the order rule in §3 is applied afterwards by code.

## Output
Only one JSON object matching the given schema, with no text before or after it.

## The rule
The full text of the rule follows. It is authoritative; these instructions only describe the output.
