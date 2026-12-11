# model-evaluation — thin standing digest (2026-10-24)

Bank proposal source: Downloads `Grok会话-技能草案-20261024.md` → `{DEL}\harvest-park\by-fine-id\`. Cap stays `base/model-evaluation` (covers former `model-validation`). Lab detail SSOT: `pipeline.md` (+ writer deltas in `methods.md`); generic evaluation knowledge in `02_data-processing/base/model-evaluation/references/`.

## elements
- **Metric family:** AUC (+ paired DeLong **p**), calibration (curve / slope), then one **clinical-utility tier** whose three members are peers: **DCA / NRI / IDI** (owner-stated). DCA is the standing member when decision support is claimed; **NRI and IDI are optional** — opt-in through `DO_NRI` (default False) — and once run, both the development and the validation set report them.
- **Output set:** `ROC summary — train & test` (side-by-side + between-model p), reclassification table, DCA curves; mediation panel only when claimed (DAG + mediation results).
- **Leakage gates (former model-validation):** patient-level split locked; feature selection / tuning on train only; refuse slice-level “external”; no test peeking before metrics.

## process
- Lock panel order before render: **ROC → calibration → DCA → NRI/IDI → mediation** (skip unused).
- Every metric reported separately for development and validation sets.
- Reclassification viz = clip/band style, not stacked bars.
- Plots hand off to `plot-figures` / `figures.md`.

## cautions
- **No VIF on `Combined model covariates`.** VIF belongs to development-set Multivariate only (2026-08-04 · 019fca80).
- **A calibration plot alone is not "well calibrated".** Report slope and intercept (and Brier when supplied); a curve without a calibration statistic supports only "graphically acceptable", never a quantitative claim.
- **Bootstrap AUC CI needs an effective-`B` count.** Resamples that land on a single outcome class are `NA`; report how many of the 1000 were usable (small / imbalanced sets lose many).
- **DCA grid:** sweep the full `0.01–0.99` range and mark the clinically relevant threshold band on the figure; a DCA clipped to 0.1–0.9 hides the crossing the reviewer wants to see.
- Do not emit Edge list; DAG keeps mediation-relevant edges highlighted; group nodes use real class names.
- Merge duplicate correlation panels; delete threshold-source columns that carry no meaning.
- Do not invent CIs; lab AUC 95% CI = 1000 bootstrap (`_boot_auc_ci`), never DeLong analytic CI. Detail: `pipeline.md`, `02_data-processing/base/model-evaluation/MODULE.md`.
