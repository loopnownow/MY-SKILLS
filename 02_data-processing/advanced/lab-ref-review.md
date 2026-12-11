# Lab reference-interval review (02 advanced; domain-gated)

**When:** only when the analysis-ready table has laboratory analyte columns. Otherwise do not run this pack.
**SSOT:** `{lib_root}\lab-ref-ranges\` (`README`, `schema.yaml`, xlsx, `qc\gate-hooks.md`). After the 2026-11-29 path cutover, `{lib_root}` is `D:\MyProjects\_Library`.
**Compose:** existing Hook C / UU-4 (`02_data-processing/qc/uncertainty-units-minima.md`). Do not duplicate or replace `02_data-processing/advanced/table-signals.md` (Benford and related signals) or manuscript-time uncertainty/units checks.
**Hard bans:** carry `{lib_root}\lab-ref-ranges\method-digest.md` (moved out of `03_research/advanced/references/` 2026-12-11) verbatim in spirit — do not invent or copy concrete RI values into this skill or the git repo.

## What to do

1. Match analyte alias + unit + population (prefer Asia/Shanghai) + assay method if recorded, against the live KB.
2. Flag out-of-range values, unit mismatch, or values that are impossible relative to the matched RI.
3. Unmatched unit, method, or population → `UNVERIFIABLE`, never a silent pass. Do not invent an RI to close the gap.
4. Never auto-rewrite tables or manuscripts. Detect, name the locus, leave the edit to a human.
5. Disease-cohort values outside a reference interval are flags only — do not delete or impute them.

This is not the pre-stats structural hygiene gate (`02_data-processing/base/clean-data` + `02_data-processing/qc/pre-stats-table-hygiene.md`), and it is not clinical decision support.
