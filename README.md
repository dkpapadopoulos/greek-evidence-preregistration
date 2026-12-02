# greek-evidence: public pre-registration record

This repository is the public, append-only record for pre-registered methodology of
greek-evidence, an independent project that turns documented Greek political
statements into auditable evidence dossiers. It does not rate politicians or make
voting recommendations. The project's code repository is currently private.

## M1: claim selection for the first evidence dossier
- [`m1/SELECTION_RULE.md`](m1/SELECTION_RULE.md): how one numeric statement is
  selected, without party preference, from the 2027 State Budget plenary debate
  (December 2026). This is **version 4**, a disclosed amendment that widens the
  frozen dataset queries from five to eighteen and says how a statement matches one.
  Version 3 (Word minutes) is kept at [`m1/SELECTION_RULE_v3.md`](m1/SELECTION_RULE_v3.md)
  and version 2 at [`m1/SELECTION_RULE_v2.md`](m1/SELECTION_RULE_v2.md), each with its
  OpenTimestamps proof; the differences are
  [`m1/SELECTION_RULE_v3_to_v4.diff`](m1/SELECTION_RULE_v3_to_v4.diff) and
  [`m1/SELECTION_RULE_v2_to_v3.diff`](m1/SELECTION_RULE_v2_to_v3.diff).
- [`m1/tooling/`](m1/tooling/): the source of the code that reads Word minutes (rule §4).
- Notices (rule published, freeze, drand round, draw) are comments by the
  repository owner on the issue "M1 public record". The rule defines which notices count.
- The freeze file, retrieval log and draw record will be added here as the rule describes.

## Verifying
- `shasum -a 256 m1/SELECTION_RULE.md` must match the hash in the latest `M1 RULE PUBLISHED` notice (v4);
  `m1/SELECTION_RULE_v3.md` and `m1/SELECTION_RULE_v2.md` must match the earlier ones (v3, v2).
- The draw can be recomputed from the drand round and the frozen group IDs (§6 of the rule).

History in this repository is never rewritten; corrections are new, dated notices.
