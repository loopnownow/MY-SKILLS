# Combined model & nomogram funnel

Shared pipeline phase, housed under `radiomics` for one linear agent-run path.
**Owner stays `model-evaluation`** for calibration / DCA / external validation; Combined
assembly rules are in `02_data-processing/advanced/analysis/pipeline.md` (number SSOT).

## 0. Components

`RadScore` (radiomics funnel) + `Clinical` (clinical funnel) + per-modal-block scores
(`MODALITY_BLOCKS`, each block one sheet, `method=lasso|logistic`). Primary model = **Combined**.

## 1. Decision tree (action codes)

```
CB-SCORES 收集分数列: Clinical / RadScore / 各块分数(RadScore_<块名>)
CB-PICK   进入 Combined 的分数: COMBINED_BLOCKS 白名单 / COMBINED_EXCLUDE 剔除
          （COMBINED_MODE: per_block[默认]=临床+每块分别；joint=临床+全部块分数一次 GLM）
CB-CLIN   Combined 的临床列 = FORCE_MODEL_FEATURES；有 rad sheet 时追加字面量 "RadScore"(组学分数，非临床列)
CB-FIT    联合模型拟合（训练集）
CB-NOMO   列线图自变量来源 NOMOGRAM_SOURCE: post[默认]=拟合后分数 | pre=拟合前入选特征 | both=探索
CB-FIG    列线图禁画右侧 "max…pts" / "OR=" / "β=" 侧注；轴显示原始标签（含合并多水平），FIGO 保留罗马，不写 0/1/2/3 码
CB-VAL    验证（下面）
```

## 2. Validation (`VAL_MODE`)

Features stay locked; no re-selection. Three modes (SSOT `pipeline.md` §Test-set scoring):

| Mode | Locked | Threshold | Meaning |
|---|---|---|---|
| `lock_threshold` (**default**) | features + coefs + **training** Youden | training cut + training calibration | independent test / external (prospective-style) |
| `apply_formula` | features + coefs | eval-layer logistic recalib + Youden | recalibration / threshold adaptation — not independent external |
| `refit` (explicit opt-in) | features only | refit coefs on eval outcomes + Youden | model update — not independent validation |

- `SUBGROUP_COL` ≠ outcome column → **evaluate only, do not retrain** (apply locked formula per stratum).
- External validation needs `EXTERNAL_FILE` + clinical sheet + radiomics sheet; no file = no external block.
- Calibration: `lock_threshold`/`refit` layers use the layer's predicted probabilities directly
  (`recalibrate=False`); `apply_formula` may recalibrate for display. HL uses the same quantile bins as the curve.
- Formal ROC = **RadScore** (+ Combined / named clinical comparators); not per-feature curves.

## 3. Hard bans

- Never tune the cut on the test set to maximise accuracy / AUC (Youden per split, training Youden under `lock_threshold`).
- External validation evaluates the whole cohort (no further subgroup split); a single external row does not concatenate a second test.
- Do not report `apply_formula` / `refit` as independent external AUC.
- Primary model stays Combined; do not promote RadScore alone or a block model as the headline.

## 4. Handoff

Calibration / DCA / net-benefit numbers + curves → `model-evaluation` (`{code_model_validation}`).
Nomogram prose / figure captions → `05_manuscript`. Number source is always the landed
`Results{subproject}.html` + `settings.ini`, never a recomputed set.
