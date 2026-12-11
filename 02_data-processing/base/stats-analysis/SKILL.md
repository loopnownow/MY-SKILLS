---
name: "stats-analysis"
domain: "02_data-processing"
description: Test selection, assumptions, and Bayesian notes.
owner: "02_data-processing/base/stats-analysis/MODULE.md"
---

# stats-analysis

Capability body: [MODULE.md](MODULE.md). Do not duplicate it here.

Confirm the project-root workbook matches that project's `settings.ini` before formal tests: [`../clean-data/references/main-workbook-format.md`](../clean-data/references/main-workbook-format.md). Analysis mode, result contract, and feasibility statuses: [`references/analysis-workflow.md`](references/analysis-workflow.md).

Retired ids `meta-analysis`, `scout-meta-analysis`, `radiomics-ml`, and `02-radiomics-habitat` are not runtime ids; do not recreate those trees.

Radiomics **modeling** (feature selection → RadScore → Combined) is the sibling fine id `radiomics`; this pack keeps test selection / assumptions / high-dimensional statistics only.
