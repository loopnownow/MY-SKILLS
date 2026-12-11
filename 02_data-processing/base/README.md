# 02_data-processing/base

Thin contracts for 02 (data processing + analysis). No domain-level SKILL.md. The advanced revision authority and house habits live in `02_data-processing/advanced/` (per-pack digest or the analysis pipeline files); each pack keeps its prose data (`references/`, `scripts/`) beside it. Generic protocol belongs in base references or MY-CODES docs.

**Two sub-domains, one base layer.** The 9 packs split into a preprocessing half and an analysis half.
The split is a tag on the pack, not a second directory tree: physical relocation into `advanced/` is
rejected because `advanced/` is the personal/house-revision layer
([`00_orchestrator/references/base-vs-advanced-top-loops.md`](../../00_orchestrator/references/base-vs-advanced-top-loops.md)),
not a capability-body container.

| Sub-domain | Packs | What it answers |
|---|---|---|
| `preprocessing` | `clean-data`, `db-library`, `preprocess-imaging` | raw -> analysis-ready, with traceable QC |
| `analysis` | `stats-analysis`, `calc-sample-size`, `model-evaluation`, `radiomics`, `plot-figures`, `draw-flowchart` | analysis-ready -> valid numbers and publication figures |

**Script direction is one-way: `tools/` -> `modules/`.** A capability body never imports from `tools/`;
`tools/` may import `modules/`. Scripts therefore land in exactly two places (plus in-pack thin helpers):

| Layer | Location | Holds |
|---|---|---|
| library | `{code_modules}` | reusable engines (`stats/`, `config/`, `console/`, `imaging/`, `flowfigure/`, `utils/`) + `validation/` (focus-study CLIs, **kept out of the wheel**) |
| script | `{code_data_processing}` | one-off / project-bound CLIs, thin wrappers, extraction and tidy chains |

**Prose SSOT.** Heavy / reusable analysis for this seat lives in MY-CODES: `modules/` is the library,
`modules/validation/` is the validation-CLI half, `tools/` is the script half. In-pack `scripts/` may hold
**thin helpers** that are meaningful only beside the skill (flowchart drawer, assumption check). Do not
vendor patient-table or modeling engines here.

| Sub-domain | Pack | Path | Role | Runs from |
|---|---|---|---|---|
| `preprocessing` | `clean-data` | `clean-data/` | Clinical Excel/CSV cleaning / cohort tables | `{code_clean_data}` (incl. `impute` CLI `impute_excel.py` / `mi_impute.py`) + `{code_modules}\utils` |
| `preprocessing` | `db-library` | `db-library/` | `_DataBase` family SQLite library | `{code_data_processing}\db-library` |
| `preprocessing` | `preprocess-imaging` | `preprocess-imaging/` | Imaging I/O + ROI / reader QC (absorbed `imaging-io`) | `{code_preprocess_imaging}` + `{code_modules_imaging}` |
| `analysis` | `stats-analysis` | `stats-analysis/` | Test selection / assumptions / Bayesian notes (absorbed `meta-analysis`) | `{code_modules}\stats` + in-pack `scripts/` |
| `analysis` | `calc-sample-size` | `calc-sample-size/` | Sample size / power | `{code_data_processing}\stats-analysis\calc_sample_size.py` + `{code_modules}` |
| `analysis` | `model-evaluation` | `model-evaluation/` | Calibration / DCA / external validation + leakage gates | `{code_model_validation}` |
| `analysis` | `radiomics` | `radiomics/` | Radiomics/clinical/Combined modeling funnels -> RadScore | `{code_modules}\stats` |
| `analysis` | `plot-figures` | `plot-figures/` | Statistical plots / imaging panels | `{code_modules}\stats` + `{code_modules}\config` |
| `analysis` | `draw-flowchart` | `draw-flowchart/` | STROBE / patient-flow | `{code_data_processing}\draw-flowchart` + `{code_modules}\flowfigure` |

In-pack `scripts/` is reserved for code that is meaningful only as skill prose (a flowchart
drawer, a citation validator). Anything that touches patient tables belongs in `stats-analysis`.

`calc_sample_size.py` is deliberately light (numpy/scipy/statsmodels only) and covers the three study
shapes: prospective (survival / two-prop / two-mean), retrospective (single-AUC precision, correlated-AUC
power approximation), high-dimensional (EPV, Riley criterion 1). It states in its own docstring what it
does *not* implement - Riley criteria 2-4 and a true DeLong variance decomposition - so a Methods number
is never attributed to an engine that did not produce it.

Lab pipeline policy stays in `advanced/analysis/` and is the authority; a base pack that grows a long procedure points there instead of restating it.

Retired directory names — never recreate: `pictures`, `fmri`, `radiomics-habitat`, `imaging-io`, `meta-analysis`. Do not treat those names as runtime ids (see `tests/retired_ids.py`).
