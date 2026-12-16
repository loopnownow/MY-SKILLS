---
name: "clean-data"
domain: "02_data-processing"
description: >
  Clinical Excel/CSV: headers, missingness, ID integrity, cohort columns
  (train/test; validation = external only). Nested impute/.
  Column dictionary v1 (22-column source dictionary, aliases, value enums) and
  the Standard column dictionary v1 in references/.
owner: "02_data-processing/base/clean-data/MODULE.md"
---

# clean-data

Capability body: [MODULE.md](MODULE.md). Do not duplicate it here.

Project-root main workbook and `settings.ini` I/O layout: [references/main-workbook-format.md](references/main-workbook-format.md). Keep source exports read-only; record exclusions, derived variables, and missingness handling (`../stats-analysis/references/analysis-workflow.md` §2).

Nested: [impute/](impute/) (fill/outlier contract; code in `{code_model_validation}`).
