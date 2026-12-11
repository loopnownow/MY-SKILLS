# 02_data-processing/base

Thin contracts for 02 (data processing + analysis). No domain-level SKILL.md. The advanced revision authority and house habits live in `02_data-processing/advanced/` (per-pack digest or the analysis pipeline files); each pack keeps its prose data (`references/`, `scripts/`) beside it. Generic protocol belongs in base references or MY-CODES docs.

**Prose SSOT.** Heavy / reusable analysis for this seat lives in `stats-analysis` (`{CODES}`): `modules/` is the library, `model-validation/` is the CLI half. In-pack `scripts/` may hold **thin helpers** that are meaningful only beside the skill (flowchart drawer, assumption check). Do not vendor patient-table or modeling engines here.

| Pack | Path | Role | Runs from |
|---|---|---|---|
| `clean-data` | `clean-data/` | Clinical Excel/CSV cleaning / cohort tables | `impute` CLI → `{code_model_validation}\impute_excel.py` |
| `preprocess-imaging` | `preprocess-imaging/` | Imaging I/O + ROI / reader QC (absorbed `imaging-io`) | `{code_data_processing}` |
| `stats-analysis` | `stats-analysis/` | Test selection / assumptions / Bayesian notes (absorbed `meta-analysis`) | `{code_modules}` + in-pack `scripts/` |
| `calc-sample-size` | `calc-sample-size/` | Sample size / power | prose + `{code_modules}` |
| `model-evaluation` | `model-evaluation/` | Calibration / DCA / external validation + leakage gates | `{code_model_validation}` |
| `draw-flowchart` | `draw-flowchart/` | STROBE / patient-flow | in-pack `scripts/` |
| `plot-figures` | `plot-figures/` | Statistical plots / imaging panels | `{code_modules}` |
| `radiomics` | `radiomics/` | Radiomics/clinical/Combined modeling funnels → RadScore | `{code_modules}` |

In-pack `scripts/` is reserved for code that is meaningful only as skill prose (a flowchart
drawer, a citation validator). Anything that touches patient tables belongs in `stats-analysis`.

Lab pipeline policy stays in `advanced/analysis/` and is the authority; a base pack that grows a long procedure points there instead of restating it.

Retired directory names — never recreate: `pictures`, `fmri`, `radiomics-habitat`, `imaging-io`, `meta-analysis`. Do not treat those names as runtime ids (see `tests/retired_ids.py`).
