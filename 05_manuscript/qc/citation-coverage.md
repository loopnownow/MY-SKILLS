# Citation coverage (05 qc · G-05 sub-check; G-LIT is separate)

**Owner:** `00_orchestrator` at G-05 / Integrity · pre-06.
**Run by:** 05 first pass; 00 verifies at G-05 and 00 final QC.
**Compose:** `refs-verified.md`, `citation-audit-gate.md`, `03_research/advanced/verify-refs.md`. Those cover authenticity, metadata and the support of cited claims. This file covers house **citation coverage / quota** only; `G-LIT` PASS does not satisfy it.

## Standard

Run on the accepted/current manuscript (`w:ins` included, `w:del` excluded), before G-05 is done, and again at 00 final QC:

    python -B {CODES}\tools\manuscript-qc\check_citation_coverage.py <manuscript.docx> --json <project>\ref\citation\citation-coverage.json

Default thresholds (from `05_manuscript/advanced/Aitor-format.md`): Introduction 20-25 references; Discussion 20-25 **new** references (unique reference numbers cited in Discussion but not cited in Introduction). Override only when the venue or CC sets another quota:

    --intro-min 20 --intro-max 25 --discussion-new-min 20 --discussion-new-max 25

The report includes Introduction citation count / unique references, Discussion citation count / unique references, Discussion new references, Discussion paragraphs after the first with no citation (review aid), and findings `intro_refs_below_min`, `intro_refs_above_max`, `discussion_new_refs_below_min`, `discussion_new_refs_above_max`, `discussion_new_refs_zero`.

**PASS** when the Introduction and Discussion-new ranges are met.
**FAIL** when either range is missed or Discussion new references = 0. Under-quota is at least Major / explicit owner-waiver: an unlocked target journal is not an automatic waiver. Do not delete genuine references; do not add unverified references only to fill the quota. When CC explicitly accepts a shortfall, record `accepted` and the reason; do not call it clean.

The check reads only the manuscript's own in-text numbers; it does not decide whether a reference supports a claim. Uncited literature claims remain rows in the `03_research/advanced/verify-refs.md` claim→ref table.
