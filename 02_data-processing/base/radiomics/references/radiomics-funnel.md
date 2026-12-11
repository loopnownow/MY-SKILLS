# Radiomics feature-selection funnel → RadScore

Decide the path before fitting. Structure here is the contract; lab-default thresholds are
marked `[lab default]` and their numbers stay authoritative in
`02_data-processing/advanced/analysis/pipeline.md`. Implementation: `{code_modules}\stats\radiomics.py`
(+ `data_io.py`). This funnel is owned by `radiomics`.

## 0. Input contract

- rad matrix: one row per patient/lesion, ID in `RAD_ID_COL` (default `Patient_ID`), aligned to `clin`.
- `y` ∈ {0,1} (Group / outcome column, `OUTCOME_BINARIZE` applied first).
- Exclusions run **first** (false-classification / `EXCLUDE_*`), before any alignment or statistics.

## 1. Decision tree (action codes)

```
R-EXCL  排除名单最先执行 (data_io.apply_sample_exclusion) — 先于对齐/统计
R-SRC   特征源过滤: fbn_32(MRI 专用) | fbs_16(CT 专用) | both(通用)；列名含 token 保留
R-ICC   ICC 筛选[lab default: ICC(A,1) intra&inter ≥ 0.75]；DO_ICC_FILTER；ICC_REQUIRE_ROW 决定无 ICC 行去留
R-ZV    零方差剔除
R-IMP   中位数插补（拟合 train 中位数）
R-SCALE z-score 中心化/缩放（RAD_NORMALIZE 默认开；关=只用插补原始尺度）
R-NZV   near-zero-variance 剔除（freq_ratio>19 且 unique%<10）
R-CORR  Spearman 高相关过滤[lab default |r|>0.95]，删除每个存活对里方差较低者
R-PREF  AUC 预筛 topk[lab default 25]，按 |AUC-0.5| 排序保留（仅当 n_features > topk）
R-SEL   {LASSO | LOGISTIC} 二选一（下面分叉）
R-FIT   入选特征在原始尺度 OLS 拟合 → RadScore
R-TBL2  Table 2（与临床 Table 1 同格式，原始尺度）
R-VAL   VAL_MODE 三档 + 外部验证（见 combined-funnel / pipeline.md）
```

### R-SEL = LASSO（`DO_LASSO`，默认路径）

1. StratifiedKFold（`LASSO_NFOLDS`[lab default 10]）**TRAIN-only**，C 路径 warm-start
   （L1 liblinear / elasticnet saga，`ALPHA`），按**验证 AUC** 选 C。
2. 折内预处理（R-ZV→R-SCALE→R-NZV→R-CORR→R-PREF）只在 fold-train 拟合、套到 fold-val。
3. 非 0 系数特征入选；再在全训练集同一预处理管道上重拟合。

### R-SEL = LOGISTIC（`DO_RAD_LOGISTIC`，默认关）

1. 单因素 Logistic p < `RAD_LOGIT_UNI_P`[lab default 0.1]。
2. 去完全分离；单因素 VIF ≥ `VIF_THRESHOLD_WARN`[lab default 5] 逐个剔除（最高者先删）。
3. 多因素 p < `RAD_LOGIT_MV_P`[lab default 0.05] 入选。
4. 可选 FDR(BH) / FWER(Holm)，家族 = 本表全部有限单因素 p（与临床 Group-test 家族分开）。
5. 不调用 `select_clinical`，不建 Table 1；`FORCE_MODEL_FEATURES` 仍是临床专属，不选组学特征。

## 2. Hard bans

- 不做 nested CV；不把 TRAIN-only StratifiedKFold C 路径写成 nested CV。
- 预处理（插补/scale/NZV/corr/AUC 预筛）不得在全队列上先做再 CV（泄漏 C-02）。
- 不在 test/external 重筛特征；`refit` 只重估系数，不重做 ICC / 标准化 / 相关过滤。
- 不把 "AUC 0.99 on n=40, 800 features" 当结果；不发明 bootstrap 选择频率。
- `RAD_FEATURE_SOURCE` 语义固定：`fbn_32`=MRI 专用、`fbs_16`=CT 专用、`both`=通用特征。

## 3. RadScore & Table 2

- RadScore 系数在**原始尺度**（LASSO 的 OLS 系数 / Logistic 的 OLS 系数，`RAD_SCORE_LINEAR=true` 站立口径）。
- Logistic 的 log-odds 系数才吃训练集预处理尺度（`score_fit=logit`）；`apply_locked_radscore` 按 method/score_fit 决定是否套 scale。
- Table 2 描述统计用原始（插补后）尺度，变量显示名走 `display_rad_feature`（strip 标记、折叠双下划线）。

## 4. Validation handoff

`VAL_MODE` → `combined-funnel.md` §Validation 与 `pipeline.md` §Test-set scoring。特征在这里锁定后，
RadScore 作为组件交给 Combined。
