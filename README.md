# greek-evidence: public pre-registration record

This repository is the public, append-only record for pre-registered methodology of
greek-evidence, an independent project that turns documented Greek political
statements into auditable evidence dossiers. It does not rate politicians or make
voting recommendations. The project's code repository is currently private.

## M1: claim selection for the first evidence dossier
- [`m1/SELECTION_RULE.md`](m1/SELECTION_RULE.md): how one numeric statement is
  selected, without party preference, from the 2027 State Budget plenary debate
  (December 2026).
- Notices (rule published, freeze, drand round, draw) are comments by the
  repository owner on the issue "M1 public record". The rule defines which notices count.
- The freeze file, retrieval log and draw record will be added here as the rule describes.

## Verifying
- `shasum -a 256 m1/SELECTION_RULE.md` must match the hash in the `M1 RULE PUBLISHED` notice.
- The draw can be recomputed from the drand round and the frozen group IDs (§6 of the rule).

History in this repository is never rewritten; corrections are new, dated notices.
