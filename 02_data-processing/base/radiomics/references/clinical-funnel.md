# Clinical feature-selection funnel → Clinical score

Shared pipeline phase, housed under `radiomics` for one linear agent-run path.
**Owner stays `stats-analysis`** (registry code pointer covers `{code_modules}\stats`
which holds `clinical.py` / `selectors.py`). Threshold SSOT: `02_data-processing/advanced/analysis/pipeline.md`.

## 0. Input contract

- `clin` sheet, ID in `CLIN_ID_COL`, aligned to rad.
- Column *role* is decided before *selection*: identity / name / `StudyDate` / `Group` /
  `OUTCOME_COLS` and outcome-defining columns are never predictors.

## 1. Column typing (before selection)

```
C-TYPE  判定计量 vs 计数：非空水平数 ≤ ORDINAL_MAX_LEVELS[lab default 5] → 计数，否则计量。
        CLIN_FORCE_CONTINUOUS / CLIN_FORCE_CATEGORICAL 覆盖默认。
        全数字列默认连续；英文标签 / 罗马 / 有序 token 保持计数。
C-ROLE  系统隐式跳过（不写进 SKIP_CLIN_FEATURES 也生效）：CLIN_ID_COL, LABEL_COL, 身份列,
        Group/group, OUTCOME_COLS, 姓名列(PatientName/Name/name), StudyDate。
C-SKIP  SKIP_CLIN_FEATURES（不进 Table1、不进模型）> FORCE_REMOVE_FEATURES（进 Table1、不进模型）。
        重叠留在 skip。读者列除非 owner 点名，不进 Table1 / 模型。
```

## 2. Decision tree (action codes)

```
C-FORCE FORCE_MODEL_FEATURES 非空？ → 手动名单 = 唯一选源（Selected/Clinical/Combined 临床列/单临床 ROC）
C-POOL  FORCE_MODEL_FEATURES 空 → 候选池：
        1. 单因素 Logistic p < TABLE1_P_THRESHOLD[lab default 0.1]
        2. 去完全分离
        3. 单因素 VIF ≥ VIF_THRESHOLD_WARN[lab default 5] 剔除
        4. 多因素 p < ROC_MV_P_THRESHOLD[lab default 0.05] 入选
C-STEP  AIC 后向步进 = 信息性，不入模（不因它删特征）
C-FIT   入选变量原始尺度 OLS → Clinical 分数（CLIN_SCORE_LINEAR=true 站立口径）
C-TBL   单因素 / 多因素表：多因素表列全进入特征（不只显著行）；列序 Variable, OR, 95% CI, P, VIF, Significance
```

## 3. Hard bans

- 不因模型失败 / P 大 / 样本薄就改锁定的结局、人群、协变量、缺失策略或主模型（design-lock）。
- `FORCE_INTER_FEATURES` 是兼容保留键，**不再参与筛选**。
- 不把 Table 1 组间 p 当候选池入口判据。
- 不在 test/external 重筛临床特征；不把未用的 lab 列随手写进 `SKIP_CLIN_FEATURES`（除非 owner 点名）。

## 4. Handoff

临床分数 → Combined / nomogram（`combined-funnel.md`）。缺值处理 → `clean-data/impute/`。
