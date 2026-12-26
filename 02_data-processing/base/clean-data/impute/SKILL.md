---
name: "impute"
routable: false
status: nested-body
domain: "02_data-processing"
description: Group-stratified missing-value imputation nested under clean-data (normal continuous iterative, skewed or outlier-bearing knn or missForest, unordered categorical logistic, longitudinal linear interpolation, align_decimals); during statistical analysis, impute scattered missing values and record the fill, and ask the owner before handling large-area missingness; code runs from stats-analysis.
owner: "02_data-processing/base/clean-data/impute/MODULE.md"
---

# impute

Capability body: [MODULE.md](MODULE.md). Do not duplicate it here.

Runnable half: `{code_clean_data}\impute_excel.py` + `{code_modules}\utils\u_impute.py`
(`stats-analysis`). This pack is prose SSOT (no heavy analysis scripts in-tree).

Parent clinical tables: [../MODULE.md](../MODULE.md).
