# Materials and Methods — order and content (imaging/AI/radiomics)

Write M&M so a reader can reproduce and a reviewer can tick the checklist. Order:

## 1. Study design & ethics
- Retrospective/prospective; single/multi-centre; dates of data collection.
- IRB/ethics approval + consent (or waiver rationale); HIPAA/GDPR; trial/registry ID if
  applicable. Collection dates in Methods or the flowchart must pass the window check in
  `05_manuscript/base/write-paper/SKILL.md` § Ethics collection-window check. If a validity range (the ethics validity period) is
  reported, it is the approval's own start–end, not a study-date back-fill
  (`03_research/advanced/ethics.md`). Reporting
  guideline named ("reported following CLAIM/TRIPOD+AI/STARD").

## 2. Participants
- Eligibility (inclusion/exclusion) at patient level; consecutive vs selected; source
  population; **flow** (→ a flow diagram with counts). Prevalence/spectrum described.

## 3. Imaging technique
- Modality; **scanner vendor/model**, field strength; key acquisition parameters (kVp/mAs,
  TR/TE, slice thickness, contrast agent/dose/timing); reconstruction. Multi-scanner/protocol
  variation reported (supplement table if many).

## 4. Image analysis / reference standard / readers
- Reference standard and rationale (histology, follow-up, expert consensus) + its accuracy.
- Segmentation/measurement method + software; number, experience, and **blinding** of
  readers/annotators; adjudication; **inter-/intra-observer reproducibility (ICC/kappa)**.

## 5. Model / feature pipeline (AI, radiomics, radiogenomics)
- **Data partition** and its **unit (patient-level)**; train/validation/test definition; that
  the test set was untouched.
- Preprocessing (registration, resampling, normalisation) — **fit on training only**.
- Radiomics: IBSI-compliant extraction (resampling, **discretisation**, filters, software +
  version), feature reproducibility filtering, harmonisation (ComBat, train-only). (→
  `05_manuscript/qc/check-reporting/`)
- Model: architecture/algorithm, hyperparameter tuning (on validation), training details,
  seed, hardware; code/model availability. When a random split or other stochastic method
  was used, report the numeric seed in words (e.g. a fixed random seed of 66666). Do not put
  pipeline tokens such as SEED or settings.ini in the manuscript body. If TRAIN_RATIO=1 and a
  stochastic method such as LASSO still used the seed, report it; if no stochastic step ran,
  do not invent a seed sentence.
- Radiogenomics: omics source/processing, batch correction, integration/association method.

## 6. Statistical analysis
- Primary endpoint and analysis; metrics (with the **CI method**); comparison tests (e.g.
  **DeLong**); **calibration** and **decision-curve** for prediction models; **multiplicity**
  control; software + version; significance threshold. (→ `stats-analysis` / `model-evaluation`)

## Tense & style
Past tense; specific not vague ("3-T MRI" not "high-field"); name versions; one method, one
place (don't scatter the same detail). Methods carries **no citations**: every claim here is a
protocol fact, so a citation belongs in the Introduction or Discussion instead. Every fact is a
slot to fill from supplied material — never invent a value to complete the sentence. Hand wording to advanced De-AI (`polisher-sections.md`).

Before freezing Methods, run the two-way alignment in `05_manuscript/base/write-paper/references/method-experiment-align.md` (not a QC gate). Do not invent a missing step to close a gap.

## Self-check
`design+ethics? · eligibility+flow? · scanner+protocol? · reference standard+reader blinding+
ICC? · patient-level split+leakage controls? · IBSI/harmonisation train-only? · stats with CI
method+multiplicity? · availability?`
