# M1 claim selection rule (decision E) — version 4

**Status:** version 4, adopted on 2026-12-02 by the project owner (GitHub account `dkpapadopoulos`). It takes effect when it is published at the public record (§0) with a rule notice, which must happen before any minutes of the debate are read and before the debate's first sitting. Until then, version 3 stays in effect.
- Before then, it can be changed only as a new version that records its reasons, published there.
- Once any minutes of the debate have been read, it cannot be changed for M1.

**Replaces version 3.** v3 (file SHA-256 `75940b9fcab99a82af9c79061755c04d7c5a2cf258b3190a20fae56d58a51418`) was published at the record, with its rule notice posted at 2026-12-01T16:18:04Z. v3 replaced v2 and gives its own reasons. v4 changes the following, with reasons:
1. **More queries (§3, appendix):** the appendix grows from five queries to eighteen.
   - **Reason:** a rehearsal of v3 on the sitting of 12 December 2025 (below) found **no eligible proposition** in any group, in either model's pass. The closest statements read in the label check failed on the narrowness of the v3 queries rather than on the speakers' wording:
     - inflation was quoted as a rate, while v3's only price query is an index level;
     - debt was quoted for a quarter, while v3's debt query is annual;
     - unemployment was quoted with no stated period;
     - the minimum wage was quoted as a 2019 statutory amount.

     Under v3 an empty roster, and so a blocked M1 (§7), was the likely outcome of the 2026 debate too.
   - **How the additions were chosen:** official Eurostat figures for Greece as a whole, on topics that recur in Greek budget debates and are cited by more than one side: prices, unemployment, public finances (debt, deficit, tax receipts), output and living standards, pay and jobs, and poverty. The topics beyond the four near-misses came from the web research below and the owner's judgement, not from the rehearsal's statements.
     - Each query fixes every dimension, and was checked on 2026-12-02 to return one Greek series.
     - House prices were left out, because the Eurostat query tried returned no Greek values.
     - Real wages were left out, because they would need a deflation the rule does not make.
2. **How a statement matches a query (§3):** v3 required a definition to match "exactly, including adjustment", which speakers almost never state. v4 says how a match is read:
   - the measure must be named as the appendix gives it;
   - the form of the stated period selects the frequency;
   - a listed detail that the statement does not state is not a mismatch, but a stated detail must match;
   - a statement that matches more than one query is ineligible.

   A rate-of-change query's value states one period, not a change.
3. **Coverage and relative periods (§3):** the passes receive each query's coverage with every speech. «φέτος», «πέρσι» and a month named without a year are read against the sitting's date.
4. **Current levels (§3):** a level stated as current with «σήμερα», «τώρα» or «αυτή τη στιγμή», in the same sentence, is assessed against the latest period of a monthly or quarterly query, or the sitting's month under the statutory exception. Any other present-tense level with no stated period stays ineligible.
5. **Greece relative to the EU average (§3):** GDP per head in purchasing power relative to the EU average is eligible against one query. Rankings, distances from the average, and figures for the EU or other countries stay excluded.
6. **Vintage (§7):** the snapshot is the latest archived before 00:00 Europe/Athens on the sitting's day, so the passes can be given its coverage in advance. Each query's archive start is stated in the appendix. A value that matches another official definition (for example the national CPI) is reported as unresolved, not as wrong.

Unchanged from v3: §0, §1, §2, §4, §5, §6, and everything in §3 and §7 not named above.

**Effects on which statements can be candidates.** These rules admit some kinds of statement and not others, for reasons of measurability, and that may make some groups' statements likelier candidates than others':
- **Current levels:** only monthly and quarterly series (unemployment, inflation, quarterly debt) can be assessed as current levels. Present-tense pay or poverty figures cannot.
- **Relative to the EU:** a comparison with the EU average is eligible only for GDP per head in purchasing power, where Greece is near the bottom. Comparisons of growth or unemployment with the EU stay excluded.

The owner accepted these effects. The same rules apply to every group's statements.

**An amendment, and the "not loosened" clause.** §7 says that if no group has an eligible candidate, "the rule is not loosened to get a result". That clause concerns M1's own outcome, once the debate's minutes have been read. v4 is made before any minutes of the debate exist, on evidence from an earlier debate, and is disclosed with its reasons. It is nevertheless a loosening, made because the earlier rule would very likely have produced no result, and M1 results will be described as following v4, an amended preregistration. v3, its notice and the difference between v3 and v4 stay at the record.

**What was seen before this amendment.** v3 discloses the downloads of the sittings of 12 and 13 December 2025 and the first rehearsal passes. Since then:
- **Rehearsal under v3:** both models' complete passes were run on the sitting of 12 December 2025 (2026-12-01).
  - Both chose the same rapporteur speech for each of the eight groups.
  - Codex listed 854 numbers, Claude 596. The 574 listed by both were all labelled ineligible, and the passes agreed on every one.
  - The assistant and Codex then read the 167 agreed labels in sentences on the five v3 topics, and found no wrong label.
  - To pick that sample, the assistant counted, per group, how many labelled numbers sat in such sentences. No count was made, per group or otherwise, of which statements v4 would make eligible.
- **Prompt change:** the two passes listed different numbers (years, ordinals, the indefinite article), so the stage-B prompt now says exactly which numbers to list. That is a protocol change, not a rule change. A second rehearsal under the new prompt stopped after half of one pass, on a usage limit.
- **Web research (2026-12-02):** the assistant searched news and analysis on which economic figures recur, and are disputed, in Greek political debate. It found mostly government and opposition rebuttals (wages, poverty, taxes, debt), and no systematic Greek fact-check of economic claims.

Nothing from those sittings is used for M1.

**Design:** v4 was drafted by the project's AI engineering assistant (Claude, Anthropic).
- **Codex (OpenAI):** on 2026-12-02 it reviewed the prompt change and independently read the rehearsal labels and the rule's feasibility. It could not review this text before publication because of a usage limit, and the owner chose not to wait.
- **Review:** a separate instance of the assistant, with no access to the drafting conversation, reviewed the draft. Its findings were adopted: rate-of-change values, coverage, current levels in changes, the wage basis, naming, sign and scope, the matched query in each label, and the effects stated above.
- **Decision:** the project owner chose the additions and decided v4.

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
- It states an explicit numerical value, unit and reference period. A change must state both periods. A value of a query that is itself a rate of change (`prc_hicp_minr.RCH_A`, `prc_hicp_ainr`, `nama_10_gdp`) is not a change in this sense: it states one period.
- It matches exactly one of the frozen queries in the appendix, or the statutory exception below, read as follows:
  - **Measure:** the statement names the query's measure in the words the appendix gives under "Named as", with its unit. A level is not a rate of change, and a rate of change is not a level. A figure without its unit, such as «χρέος 146%» without «του ΑΕΠ», is ineligible.
  - **Frequency:** a stated month matches a monthly query, a quarter a quarterly query, a half-year a half-yearly query and a calendar year an annual query. For the two poverty queries, a stated year is the EU-SILC survey year.
  - **Unstated details:** a detail of the query's definition that the statement does not state is not a mismatch. These are: seasonal adjustment; the age range; the price index (the HICP or ELSTAT's national CPI); the model household of `earn_nt_net`; the full-time adjustment of `nama_10_fte`; and the sector of the debt queries. A detail the statement does state must match. The wage basis is never an unstated detail: a minimum wage matches `earn_mw_cur` only if the statement names the 12-month equivalent.
  - **Ambiguity:** a statement that matches more than one query is ineligible.
- **Coverage:** its reference period falls within the query's coverage. That runs from the query's start period to the latest period in the snapshot that §7 selects for the sitting. The annotation passes receive each query's latest period with every speech.
- **Relative periods:** «φέτος» is the sitting's calendar year and «πέρσι» the year before. A month named without a year is the latest such month not after the sitting's month. Any other relative expression («πρόσφατα», «τον τελευταίο χρόνο») states no period.
- **Current levels:** this covers a level stated as current with the words «σήμερα», «τώρα» or «αυτή τη στιγμή», in the same sentence as the number and with no stated period.
  - It matches only a monthly or quarterly query, and its reference period is that query's latest covered period.
  - Under the statutory exception, it refers to the sitting's month.
  - A change with a current level at either end is ineligible as a change. Each level it states is judged on its own.
  - Any other present-tense level with no stated period is ineligible.
- **Greece relative to the EU average:** a figure for Greece stated relative to the EU average, as a percentage of it or with the EU at 100, matches `tec00114` if it is named as GDP per head in purchasing power. A distance from the average («33% κάτω από τον μέσο όρο») is ineligible, because the rule converts nothing.
- **The one exception:** a statutory monthly minimum wage (the legal per-payment amount, not Eurostat's 12-month equivalent) for a period from 1 April 2026. It is assessed against the archived legal act named in the appendix, not against a query.
- **Excluded:**
  - forecasts, targets and hypotheticals;
  - questions and quotations of others, unless the speaker explicitly adopts the figure as their own;
  - EU or foreign figures, rankings and ranges (a figure for Greece relative to the EU average is not an EU figure);
  - qualified figures ("about", "nearly", "over");
  - a share stated as a fraction in words («ένας στους τέσσερις»): the rule converts nothing.

  Plain rounded numbers are eligible and are assessed at their stated precision.
- **Context:** only the same sentence, or the immediately preceding sentence by the same speaker, may resolve the definition. A detail the statement does not state is read only as "Unstated details" says. No other period, adjustment, unit or wage basis is inferred.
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
- **Dataset vintage:** for every other candidate, the calculation uses the latest archived snapshot of the matching query that was retrieved before 00:00 Europe/Athens on the day of the sitting in which the statement was made.
  - In the project's schema this is the `as_known_at_statement` vintage. It means "latest archived before the sitting's day", not "as Eurostat published it at the moment of speaking".
  - Each query's archive starts on the date given in the appendix, and is backed up to a private repository after each daily capture.
  - Any gap in daily captures, and any release that may have come in between, is disclosed.
- **Another official definition:** if the stated value differs from the query's value but matches the same measure under another official definition that the statement did not exclude (for example ELSTAT's national CPI instead of the HICP, or another age range), the dossier reports the statement as unresolved against the query, not as wrong.
- **Insufficient evidence:** if no such snapshot exists, or it cannot assess the selected claim (for example, the stated period is missing from it), M1 is reported as failed. No other candidate is substituted.

## Limits stated in advance
- The timestamps prove ordering, not diligence. They cannot show that every speech was read completely, or that nobody looked at the minutes early. The process relies on the records above and on the reviewer.
- GitHub is the timekeeper for `T` and controls the record. OpenTimestamps and Internet Archive captures corroborate it but do not replace it.
- The team is one person and two AI models; there is no external reviewer.

## Appendix: frozen dataset queries
These are Eurostat dissemination API (JSON-stat 2.0) queries, all for `geo=EL`, with every other dimension fixed as shown. Each query's coverage is from its start period to the latest period in the snapshot used. "Archived from" is the first day of the daily archive of exactly that query. "Named as" gives the words, or their plain equivalents, by which a statement names the query's measure (§3).

| ID | Dataset | Fixed parameters | Start | Archived from | Named as | Meaning |
|---|---|---|---|---|---|---|
| `une_rt_m` | `une_rt_m` | `s_adj=SA`, `sex=T`, `age=TOTAL`, `unit=PC_ACT` | 2019-01 | 2026-11-29 | «ανεργία», «ποσοστό ανεργίας», %, for a month | Unemployment rate, % of the labour force, seasonally adjusted, monthly. The age range of `TOTAL` is as Eurostat defines it. |
| `une_rt_a` | `une_rt_a` | `sex=T`, `age=Y15-74`, `unit=PC_ACT` | 2019 | 2026-12-02 | «ανεργία», «ποσοστό ανεργίας», %, for a year | Unemployment rate, % of the labour force aged 15–74, annual. |
| `prc_hicp_minr.I25` | `prc_hicp_minr` | `coicop18=TOTAL`, `unit=I25` | 2019-01 | 2026-11-29 | «δείκτης τιμών καταναλωτή» as an index level, for a month | HICP all-items index, 2025=100 (ECOICOP ver. 2), monthly. |
| `prc_hicp_minr.RCH_A` | `prc_hicp_minr` | `coicop18=TOTAL`, `unit=RCH_A` | 2019-01 | 2026-11-29 | «πληθωρισμός», %, for a month | HICP all-items annual rate of change (a month on the same month a year earlier), %, monthly. |
| `prc_hicp_ainr` | `prc_hicp_ainr` | `coicop18=TOTAL`, `unit=RCH_A_AVG` | 2019 | 2026-12-02 | «πληθωρισμός», %, for a year | HICP all-items annual average rate of change, %, annual. |
| `gov_10dd_edpt1.GD` | `gov_10dd_edpt1` | `sector=S13`, `na_item=GD`, `unit=PC_GDP` | 2019 | 2026-11-29 | «(δημόσιο) χρέος» «% του ΑΕΠ», for a year | General government gross debt (EDP), % of GDP, annual. |
| `gov_10dd_edpt1.B9` | `gov_10dd_edpt1` | `sector=S13`, `na_item=B9`, `unit=PC_GDP` | 2019 | 2026-12-02 | «(δημοσιονομικό) έλλειμμα» or «πλεόνασμα» «% του ΑΕΠ», for a year; not «πρωτογενές», not the state budget («κρατικός προϋπολογισμός») | General government net lending (+) or net borrowing (−), % of GDP, annual. A deficit of X% is −X, a surplus of X% is +X. |
| `gov_10q_ggdebt` | `gov_10q_ggdebt` | `sector=S13`, `na_item=GD`, `unit=PC_GDP` | 2019-Q1 | 2026-12-02 | «(δημόσιο) χρέος» «% του ΑΕΠ», for a quarter | General government gross debt, % of GDP, quarterly. |
| `gov_10a_taxag` | `gov_10a_taxag` | `sector=S13_S212`, `na_item=D2_D5_D91_D61_M_D995`, `unit=PC_GDP` | 2019 | 2026-12-02 | taxes and social contributions together («φόροι και εισφορές», «φορολογικά και ασφαλιστικά έσοδα») «% του ΑΕΠ», for a year; taxes alone do not match | Receipts from taxes and net social contributions of general government and the EU institutions, less amounts assessed but unlikely to be collected, % of GDP, annual. |
| `nama_10_pc` | `nama_10_pc` | `na_item=B1GQ`, `unit=CP_EUR_HAB` | 2019 | 2026-11-29 | «κατά κεφαλήν ΑΕΠ» in euros, for a year | GDP per inhabitant, current euros, annual. |
| `nama_10_gdp` | `nama_10_gdp` | `na_item=B1GQ`, `unit=CLV_PCH_PRE` | 2019 | 2026-12-02 | «ανάπτυξη», «ρυθμός ανάπτυξης», «αύξηση του (πραγματικού) ΑΕΠ», %, for a year; «ονομαστική» does not match | Real GDP growth: chain-linked volume, % change on the previous year, annual. |
| `tec00114` | `tec00114` | `indic_ppp=VI_PPS_EU27_2020_HAB`, `ppp_cat18=GDP` | 2019 | 2026-12-02 | «κατά κεφαλήν ΑΕΠ» in purchasing power, relative to the EU average, for a year | GDP per inhabitant in purchasing power standards, EU27 = 100, annual. |
| `earn_mw_cur` | `earn_mw_cur` | `currency=EUR` | 2019 (half-years) | 2026-11-29 | «κατώτατος μισθός» named as the 12-month equivalent, for a half-year | Monthly minimum wage, Eurostat's 12-month equivalent (Greece: statutory ×14/12). |
| `earn_nt_net` | `earn_nt_net` | `currency=EUR`, `estruct=NET`, `ecase=P1_NCH_AW100` | 2019 | 2026-12-02 | net annual pay of the average employee («καθαρές ετήσιες αποδοχές», «καθαρός ετήσιος μισθός»), euros a year; a monthly figure does not match | Annual net earnings, euros, of a model single person without children earning the average wage (not an average of actual net pay). |
| `nama_10_fte` | `nama_10_fte` | `unit=EUR` | 2019 | 2026-12-02 | gross average annual salary («μέσος ετήσιος μικτός μισθός»), euros a year | Average full-time adjusted gross salary per employee, euros, annual. |
| `lfsi_emp_a` | `lfsi_emp_a` | `indic_em=EMP_LFS`, `sex=T`, `age=Y20-64`, `unit=PC_POP` | 2019 | 2026-12-02 | «ποσοστό απασχόλησης», %, for a year | Employment rate, % of the population aged 20–64, annual. |
| `ilc_li02` | `ilc_li02` | `rskpovth=B_60`, `statinfo=MED_EI`, `sex=T`, `age=TOTAL`, `unit=PC` | 2019 | 2026-12-02 | «κίνδυνος φτώχειας», «σχετική φτώχεια», %, for a survey year; not «απόλυτη φτώχεια» | At-risk-of-poverty rate: % of people below 60% of median equivalised income after social transfers, by EU-SILC survey year (income of the previous year), annual. |
| `ilc_peps01n` | `ilc_peps01n` | `sex=T`, `age=TOTAL`, `unit=PC` | 2019 | 2026-12-02 | «κίνδυνος φτώχειας ή κοινωνικού αποκλεισμού», %, for a survey year | People at risk of poverty or social exclusion, % of the population, by EU-SILC survey year, annual. |

**Legal act for the §3 exception:**
- **Act:** ΦΕΚ Β΄ 1759/27.03.2026, decision 8934/2026.
- **Archived file:** PDF with SHA-256 `c0f55d9a6a552e52c5adbc08cd9c5229240efee137fe3d34e0f087a31d69aa6e`, retrieved 2026-11-29T23:44:34Z from the National Printing Office's file store.
- **Values:** it sets €920.00 a month for employees and €41.09 a day for manual workers, from 1 April 2026.
- **Not covered:** a statutory figure for an earlier period, or for another wage category, is ineligible.
