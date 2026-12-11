---
name: "radiomics"
domain: "02_data-processing"
description: >
  影像组学统计建模漏斗：ICC/特征源筛选 → 组学特征筛选(LASSO 训练集折内或 Logistic 单因素→多因素)
  → RadScore(原始尺度 OLS) → Table2 → 验证(VAL_MODE)。同库收纳临床特征筛选漏斗与 nomogram/Combined
  组合漏斗（同一条实验室建模管线 Clinical/RadScore/Combined）。
owner: "02_data-processing/base/radiomics/MODULE.md"
---

# radiomics

Capability body: [MODULE.md](MODULE.md). Do not duplicate it here.

- 组学特征筛选漏斗 / RadScore: [references/radiomics-funnel.md](references/radiomics-funnel.md)
- 临床特征筛选漏斗: [references/clinical-funnel.md](references/clinical-funnel.md)
- nomogram / Combined 组合漏斗: [references/combined-funnel.md](references/combined-funnel.md)

Lab 硬规则（`VAL_MODE`、live modules、nested-CV 禁令、ICC 口径）在 `02_data-processing/advanced/analysis/pipeline.md`；house 增量在 `02_data-processing/advanced/analysis/radiomics-digest.md`。通用高维统计在 `../stats-analysis/references/high-dimensional.md`。影像 I/O / 配准 / ROI QC 是 `preprocess-imaging`；校准 / DCA / 外部验证是 `model-evaluation`。

Retired ids `radiomics-ml`、`02-radiomics-habitat` 不是 runtime id，不要重建那些树。
