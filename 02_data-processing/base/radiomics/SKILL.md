---
name: "radiomics"
domain: "02_data-processing"
description: >
  Radiomics statistical modeling funnel (影像组学): ICC/feature-source (特征源) filtering → feature selection (组学特征筛选; LASSO within training folds, or Logistic univariate → multivariate)
  → RadScore (raw-scale OLS) → Table2 → validation (VAL_MODE). The same pack hosts the clinical feature-selection funnel and the nomogram (列线图)/Combined
  combined funnel (one and the same lab modeling pipeline: Clinical/RadScore/Combined).
owner: "02_data-processing/base/radiomics/MODULE.md"
---

# radiomics

Capability body: [MODULE.md](MODULE.md). Do not duplicate it here.

- Radiomics feature-selection funnel / RadScore: [references/radiomics-funnel.md](references/radiomics-funnel.md)
- Clinical feature-selection funnel: [references/clinical-funnel.md](references/clinical-funnel.md)
- nomogram / Combined funnel: [references/combined-funnel.md](references/combined-funnel.md)

Lab hard rules (`VAL_MODE`, live modules, the nested-CV ban, ICC definitions) live in `02_data-processing/advanced/analysis/pipeline.md`; house deltas in `02_data-processing/advanced/analysis/radiomics-digest.md`. Generic high-dimensional statistics: `../stats-analysis/references/high-dimensional.md`. Imaging I/O / registration / ROI QC is `preprocess-imaging`; calibration / DCA / external validation is `model-evaluation`.

Retired ids `radiomics-ml` and `02-radiomics-habitat` are not runtime ids; do not rebuild those trees.
