# M1 claim selection rule (decision E) — version 3

**Status:** version 3, adopted on 2026-12-01 by the project owner (GitHub account `dkpapadopoulos`). It takes effect when it is published at the public record (§0) with a rule notice, which must happen before any minutes of the debate are read. Until then, version 2 stays in effect.
- Before then, it can be changed only as a new version that records its reasons, published there.
- Once any minutes of the debate have been read, it cannot be changed for M1.

**Replaces version 2.** v2 (file SHA-256 `39f8475e647b967c1af1b90c39da08f36c8726b70663e1b1dd3264bf84cdd618`) was published at the record, with its rule notice posted at 2026-11-30T09:16:22Z. v2 replaced v1 and gives its own reasons. v3 changes the following, with reasons:
1. **Word files (§1, §4):** on 2026-12-01 we found that the parliament portal now publishes plenary minutes only as Word files (`.docx`). Its list of plenary sittings, sampled in a browser across sittings from 2020 to 30 November 2026, showed a PDF and a Word file for every sitting checked up to 24 July 2025, and only a Word file for every sitting checked from 25 July 2025 on. v2 does not expressly exclude a Word file, but it supplies no way to read one: its §4 defines the text as "the frozen PDF" and every location as a PDF page, and a Word file has no fixed pages. v3 says how a Word file's text and locations are read.
2. **Retrieval (§1):** the formats the portal offers are recorded with each retrieval; a failed PDF download does not allow the Word file to be used instead; and a complete provisional file is used, not replaced by a later final one.
3. **Record (§0):** it also holds the source of the code that reads Word files.

Unchanged from v2: §2, §3, §5, §6, §7 and the appendix, and everything in §0, §1 and §4 not named above.

**An amendment to an effective rule.** v2 forbids any change once minutes of the debate have been read, and none have: the debate has not started. But v2 does not clearly allow a published version to be replaced before then either. The owner adopts v3 as a disclosed amendment, and M1 results will be described as following v3, an amended preregistration. v2, its notice and the difference between v2 and v3 stay at the record.

**What was seen before this amendment.** To prepare the tooling, the Word minutes of two sittings of an earlier debate were downloaded on 2026-12-01: 12 and 13 December 2025, on the 2026 State Budget. They are not minutes of this debate, but they contain earlier budget speeches by many of the same groups. The assistant inspected their file structure, formatting, speaker headings and stenographers' notes, and read short passages to do so. As a rehearsal of the tooling, both models' annotation passes were also run on the sitting of 12 December 2025. Those passes label the eligibility of sentences in that sitting's rapporteur speeches; the assistant read the passes' choice of speeches. Further rehearsal runs on that sitting will be disclosed at the record. Nothing from those sittings is used for M1.

**Design:** v2 was drafted by the project's AI engineering assistant (Claude, Anthropic) and challenged in five rounds by a second model (Codex, OpenAI) as a sparring partner. v3 was drafted by the same assistant and challenged by Codex in one round; the code that reads Word files was reviewed by a separate instance of the assistant. The project owner decided v3.

**Purpose:** pick, without party preference, the one numeric statement from which the M1 draft dossier is built. One dossier says nothing about any party, speaker or debate as a whole. It is an unpublished feasibility slice: this rule is public, the dossier is not.

## 0. Public record
- **Location:** the public repository `github.com/dkpapadopoulos/greek-evidence-preregistration` ("the record"). The project's code repository is private.
- **What the record holds:**
  - this rule;
  - the retrieval log;
  - the freeze file;
  - the draw record;
  - the source of the code that reads Word files (§4);
  - a public issue, "M1 public record", that carries the notices below.

  History is never rewritten: no force-push, and no deleted or edited notices. A correction is a new, dated notice.
- **Who can post:** only comments by the record's owner account, `dkpapadopoulos`, count as notices.
- **Rule notice:** a comment on that issue beginning `M1 RULE PUBLISHED`, giving this file's SHA-256 and commit. It must appear before any minutes of the debate are read.
- **Corroboration** (where available):
  - OpenTimestamps proofs of each hash, stored in the record once they are anchored in Bitcoin;
  - Internet Archive captures of the issue page.

  Neither of these defines any time used by this rule.

## 1. Source
- **Debate:** the Hellenic Parliament plenary debate on the 2027 State Budget. News reports give the dates as 11–15 December 2026, with the vote on 15 December. The sittings are identified by their official number and date once held.
- **Text:** only the official plenary minutes (πρακτικά) count: not party releases, news, video or ASR.
- **Retrieval at fixed times:** let `D` be the date of the debate's final sitting.
  1. **First session:** on `D` + 7 calendar days, between 12:00 and 18:00 Europe/Athens, a person retrieves the official minutes of every sitting of the debate.
  2. **Second session:** only for sittings whose complete minutes were not available in the first session, a person retries on `D` + 14 days, in the same time window.
  3. **Missing:** a sitting still missing then blocks M1 on source availability. No other record is substituted.
- **What is retrieved:**
  - Each retrieval is the version published at that moment.
  - Where the portal offers several formats, the PDF is used. Where it offers the minutes only as a Word file (`.docx`), that file is used.
  - The formats the portal offers for the sitting are recorded with each retrieval.
  - A failed download of the PDF is a failed attempt. It does not allow the Word file to be used instead.
  - "Complete" means the minutes cover the whole sitting through to its adjournment. It means coverage, not editorial finality: a complete provisional file is used, and a later final version does not replace it.
- **What is frozen:**
  - The retrieved bytes are frozen, with their SHA-256, URL and retrieval time, and any provisional status is recorded.
  - Every attempt, including failed ones, goes in the retrieval log.
  - Later corrections are tracked but not substituted.
  - Personal metadata in a file, such as the names of its authors or editors, is left out of everything published. The frozen bytes are not changed.
- **Access:** the parliament portal refuses automated requests (HTTP 403 on 2026-11-30). The minutes are fetched by a person in a browser, or through the portal's open-data section if it serves them. The portal is never scraped around its block.
- **Rights:** read on 2026-11-30 at `https://www.hellenicparliament.gr/termsOfUse`.
  - The portal's content is freely available to read.
  - Parts may be republished if they are unaltered and explicitly attributed to the Hellenic Parliament portal, with the publication date and a link where feasible. Copyright is retained.
  - Handling: `rights_status = text_link_only`, meaning short unaltered quotations with that attribution and a link. This is our reading of the terms, not legal clearance; a legal review is still needed before any publication of the dossier.

## 2. Speakers and speeches
- The speakers are each parliamentary group's formally designated rapporteur for the budget (εισηγητής or ειδικός αγορητής), as identified in the official minutes.
- **The counted speech:** for each group, it is the first floor allocation in the debate that the minutes explicitly identify as that group's rapporteur contribution, in sitting order.
  - It runs from when that speaker is given the floor until they yield it.
  - It includes their resumptions after interruptions.
  - It excludes other speakers' turns.

  One speech per group, no second attempts.
- **Excluded:**
  - ministers;
  - parliamentary spokespersons (κοινοβουλευτικοί εκπρόσωποι);
  - party leaders;
  - replies and points of order.

  The exception is a person whom the minutes explicitly identify as delivering the designated rapporteur's speech.
- No other speaker replaces a group. A group without such a speech in the minutes is recorded as absent.

## 3. Eligible statement
A statement is eligible only if all of these hold:
- It is an affirmative assertion about an **already observed** quantity for **Greece as a whole**.
- It states an explicit numerical value, unit and reference period. A change must state both periods.
- Its definition matches one of the five frozen queries in the appendix exactly, including adjustment, population, frequency and wage basis, and its reference period falls within that query's coverage.
- **The one exception:** a statutory monthly minimum wage (the legal per-payment amount, not Eurostat's 12-month equivalent) for a period from 1 April 2026. It is assessed against the archived legal act named in the appendix, not against a query.
- **Excluded:**
  - forecasts, targets and hypotheticals;
  - questions and quotations of others, unless the speaker explicitly adopts the figure as their own;
  - EU or foreign figures, rankings and ranges;
  - qualified figures ("about", "nearly", "over").

  Plain rounded numbers are eligible and are assessed at their stated precision.
- **Context:** only the same sentence, or the immediately preceding sentence by the same speaker, may resolve the definition. No "obvious" period, adjustment, unit or wage basis is inferred. A present-tense level with no stated period is **ineligible**, even if it is the most common way figures are quoted.
- **Order:** the candidate for a group is the first eligible sentence of its counted speech. Within that sentence, it is the eligible proposition whose number appears first.

## 4. Annotation conventions
These are fixed here, before any speech is read.

**Text and locations**
- The text is the frozen file as published.
- **PDF:** a converted text is used only for searching. A location is a PDF page, and every location is checked against that page.
- **Word file:** the text is read from the frozen bytes by code whose source and SHA-256 are published at the record before the debate's first sitting. That code:
  - numbers the paragraphs that are direct children of the document body (`w:body` in `word/document.xml`) from 1, in XML order, including empty and front-matter paragraphs;
  - joins the text of each paragraph's runs in order, including text inside hyperlinks and smart tags, with nothing inserted between runs;
  - writes a tab as U+0009, a line break as U+000A, a non-breaking hyphen as U+2011 and an optional hyphen as U+00AD, and ends every paragraph with U+000A;
  - changes no other character, and applies no Unicode normalisation;
  - ignores Word's cached page-break markers, which are not pages.

  A location is a paragraph number. Character offsets count Unicode code points from 0 in that text, as half-open ranges.
- Every location is checked by the reviewer against the numbered paragraph and its neighbours, in the text the code extracts from the frozen bytes. Opening the file in a word processor is a secondary check that does not redefine the text or its locations.
- Anything else that carries text is flagged by that code as an issue under §5, never silently dropped or flattened. This covers tables, text boxes, content controls, fields, alternate content, tracked changes, comments, footnotes, endnotes, headers, footers and any other element that carries text. The code's documentation, published with it, lists exactly what it reads as text, what it reads and flags, and what it flags without reading.
- Only material the minutes explicitly attribute to the stenographers or the chair (applause, interruptions, the chair's remarks), and other speakers' turns, are removed. Nothing else is.

**Sentence segmentation**
- A sentence ends at `.`, `;` (the Greek question mark), `!` or `…` when followed by whitespace and a capital letter. Closing quotation marks or brackets may come between the mark and the whitespace.
- The end of a speaker turn always ends a sentence.
- The upper dot `·` does not end a sentence.
- A `.` or `,` between digits is part of the number. Greek uses `.` for thousands and `,` for decimals, and numbers are read in that convention.
- A `.` that ends one of these abbreviations does not end a sentence: κ., κκ., π.χ., δηλ., κ.λπ., κ.ά., εκατ., δισ., τρισ., ν., άρθ., παρ., σελ., αρ., τ., χιλ., περ.
- Quoted material belongs to the sentence that contains it.
- Any other ambiguous case is an issue under §5.

**Numbers and units**
- A number written in words is a numerical value.
- "Τοις εκατό" and `%` are a percentage. A percentage-point change requires the explicit words "ποσοστιαίες μονάδες". A bare "μονάδες" states no unit and is ineligible.
- "Εκατομμύρια", "δισεκατομμύρια" and their abbreviations are scale words attached to the number.

**What each annotation pass records**
- Per group: the counted speech, by sitting, location (page or paragraph) and speaker turn.
- Each sentence considered.
- Each proposition found eligible or ineligible, with the clause of §3 that decides it.
- The candidate, or the reason there is none.
- Location, speaker turn, sentence and character offsets in the converted text.

## 5. Annotation, review and freeze
1. **Passes:** each of two AI models makes one pass on the frozen text, without access to the other's labels.
   - The models are Claude (Anthropic), as the project's engineering assistant, and Codex (OpenAI).
   - For each pass, the model, version, prompt, input and output are retained.
   - A pass is rerun only after a technical failure, such as a truncated input or an aborted run. Every rerun is logged with its reason, and the last completed run is the retained pass.

   These are two model passes, not human annotations. They support no claim of annotation reliability.
2. **Adjudication:** a disagreement between the passes is adjudicated under this rule. Every adjudication is written down and cites the clause that decides it.
3. **Review:** the reviewer is the project owner (GitHub account `dkpapadopoulos`), who reads Greek. The reviewer inspects **every in-scope speech, every exclusion, every adjudication and the candidate list**, not just the proposed candidates.
   - The reviewer is not independent of the project.
   - The reviewer may confirm a decision or mark it unresolved.
   - The reviewer may not add a candidate that §3 does not support.
4. **Unresolved issues:** any issue this rule cannot resolve that affects speech selection, eligibility or candidate order blocks **M1 as a whole**. It does not just remove the group.
5. **Freeze file:** after the review, the freeze file is committed to the record. It contains:
   - this rule's version and SHA-256;
   - the minutes' hashes;
   - the group roster: each group with a counted speech gets an ID `G01, G02, …`, in the order of those speeches in the minutes; absent groups get no ID and are listed separately;
   - each group's candidate, or its reason for having none;
   - the adjudications;
   - the rerun log;
   - the reviewer's sign-off.
6. **Freeze notice:** a comment on the record's issue by `dkpapadopoulos`, beginning `M1 FREEZE NOTICE`, giving the freeze file's SHA-256 and commit.
   - `T` is that comment's creation time as recorded by GitHub, in UTC, truncated to the second.
   - Only the first such notice is operative.
   - If it is malformed (a missing hash or commit, or a hash that doesn't match the committed file), M1 is blocked.
7. **Errors after `T`:** an error found after `T` is disclosed in a later notice. It does not change the freeze or the draw. If it affects the candidate pool, the ordering or the draw, M1 is reported as failed; there is no redraw.

## 6. Draw
- **Beacon:** drand "quicknet".
  - Chain hash `52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971`.
  - Period 3 s, genesis 1692803367.
  - Scheme `bls-unchained-g1-rfc9380`.
  - Public key `83cf0f2896adee7eb8b5f01fcad3912212c437e0073e911fb90022d3e760183c8c4b450b6a0a6c3ac6a5776a2d1064510d1fec758c921cc22b0e17e63aaf4bcb5ed66304de9cf809bd274ca73bab4af5a6e9c76a4bc09e76eae8991ef5ece45a`.
  - These parameters were read on 2026-11-30 from `api.drand.sh`, `api2.drand.sh`, `api3.drand.sh` and `drand.cloudflare.com`, which all agreed.
- **Round:** the round used is the first whose time is at least `T + 24 h`, that is `R = ceil((T + 86400 − 1692803367) / 3) + 1`, with `T` in Unix seconds. `R` is posted on the issue after `T`.
- **Obtaining it:** round `R` is fetched from at least two of those relays. All of these must hold:
  - the relays agree on round, randomness and signature;
  - the signature verifies against the pinned public key, using drand's own client library or another open-source implementation that first verifies a known quicknet round;
  - the randomness equals SHA-256 of the signature.

  If this is not achieved within 7 days of round `R`'s scheduled time, M1 is blocked. No other round is used.
- **Score:** for each group ID `G`, the score is `SHA-256(UTF-8("greek-evidence-m1|" + randomness + "|" + G))`. Here `randomness` is the round's lowercase hex value, and the score is compared as a lowercase hex string. Groups are ranked by ascending score, with ties going to the lower ID.
- **Selection:** the M1 dossier is built from the candidate of the highest-ranked group that has one. There is no redraw.
- **Record:** the round, randomness, signature, relays used, verifier and full ranking are committed to the record so anyone can recompute them.
- **Fairness:** assuming unbiased beacon output and SHA-256, selection is approximately uniform among groups with a frozen candidate. It does not give equal coverage.

## 7. Failure and evidence vintage
- **No candidate:** if no group has an eligible candidate, that is reported as a feasibility result and M1 is blocked. The rule is not loosened to get a result.
- **Statutory minimum wage:** the evidence for the §3 exception is the archived act in the appendix. It was retrieved before the debate. No other act or source is used.
- **Dataset vintage:** for every other candidate, the calculation uses the latest archived snapshot of the matching query that was retrieved before the sitting in which the statement was made started.
  - In the project's schema this is the `as_known_at_statement` vintage. It means "latest archived before the sitting", not "as Eurostat published it at the moment of speaking".
  - The archive starts on 2026-11-29 and is backed up to a private repository after each daily capture.
  - Any gap in daily captures, and any release that may have come in between, is disclosed.
- **Insufficient evidence:** if no such snapshot exists, or it cannot assess the selected claim (for example, the stated period is missing from it), M1 is reported as failed. No other candidate is substituted.

## Limits stated in advance
- The timestamps prove ordering, not diligence. They cannot show that every speech was read completely, or that nobody looked at the minutes early. The process relies on the records above and on the reviewer.
- GitHub is the timekeeper for `T` and controls the record. OpenTimestamps and Internet Archive captures corroborate it but do not replace it.
- The team is one person and two AI models; there is no external reviewer.

## Appendix: frozen dataset queries
These are Eurostat dissemination API (JSON-stat 2.0) queries, all for `geo=EL`. Each query's coverage is from its start period to the latest period in the snapshot used.

| Dataset | Fixed parameters | Start | Meaning |
|---|---|---|---|
| `une_rt_m` | `s_adj=SA`, `sex=T`, `age=TOTAL`, `unit=PC_ACT` | 2019-01 | Unemployment rate, % of the labour force, seasonally adjusted, monthly. The age range of `TOTAL` is as Eurostat defines it. |
| `prc_hicp_minr` | `coicop18=TOTAL`, `unit=I25` | 2019-01 | HICP all-items index, 2025=100 (ECOICOP ver. 2), monthly. |
| `gov_10dd_edpt1` | `sector=S13`, `na_item=GD`, `unit=PC_GDP` | 2019 | General government gross debt (EDP), % of GDP, annual. |
| `nama_10_pc` | `na_item=B1GQ`, `unit=CP_EUR_HAB` | 2019 | GDP per inhabitant, current euros, annual. |
| `earn_mw_cur` | `currency=EUR` | 2019 (half-years) | Monthly minimum wage, Eurostat's 12-month equivalent (Greece: statutory ×14/12). |

**Legal act for the §3 exception:**
- **Act:** ΦΕΚ Β΄ 1759/27.03.2026, decision 8934/2026.
- **Archived file:** PDF with SHA-256 `c0f55d9a6a552e52c5adbc08cd9c5229240efee137fe3d34e0f087a31d69aa6e`, retrieved 2026-11-29T23:44:34Z from the National Printing Office's file store.
- **Values:** it sets €920.00 a month for employees and €41.09 a day for manual workers, from 1 April 2026.
- **Not covered:** a statutory figure for an earlier period, or for another wage category, is ineligible.
