---
name: "calc-sample-size"
domain: "02_data-processing"
trigger: ["样本量", "功效", "power"]
outputs: ["n_or_power"]
owner: "02_data-processing/base/calc-sample-size/MODULE.md"
---

# Sample size / power

Contract only for calc-sample-size: scope, bans, phase names, and pointers. The house working method and the revision authority live in `02_data-processing/advanced/analysis/calc-sample-size-digest.md`; pack data (`references/`, `scripts/`) stays beside it as data.

Generic effect-size and power notes. Fixed-N approaches, prediction-model (EPV/Riley), and MRMC
sizing: [references/sample-size-methods.md](references/sample-size-methods.md). Lab pipeline /
stats policy stays in `02_data-processing/advanced/analysis/`.

**Runnable half** (light, numpy/scipy/statsmodels only): `{code_data_processing}\stats-analysis\calc_sample_size.py`.

| Study shape | Modes |
|---|---|
| Prospective (forward calculation) | `survival`, `two-prop`, `two-mean` |
| Retrospective (fixed N) | `auc-single` (precision), `auc-compare` (correlated AUCs) |
| High-dimensional / big data | `epv`, `riley` (criterion 1 only) |

`--list-modes` prints the required flags. The CLI does **not** implement Riley criteria 2-4 or a true
DeLong variance decomposition, and its docstring says so; never write a Methods number as if it came
from an engine that did not produce it.
