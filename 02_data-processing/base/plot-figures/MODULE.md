---
name: "plot-figures"
domain: "02_data-processing"
trigger: ["作图", "ROC图", "校准", "DCA图", "Kaplan-Meier", "STROBE", "流程图", "patient flow", "入组图"]
inputs: ["results_tables", "png_from_pipeline"]
outputs: ["publication_figure", "legend", "flow_figure"]
tools: ["matplotlib", "palette"]
quality_control: "CI and n match supplied results; colorblind-safe"
owner: "02_data-processing/base/plot-figures/MODULE.md"
---

trigger is documentation only; not independently discoverable.

# Statistical, imaging-panel and flowchart figures

Contract only for plot-figures: scope, bans, phase names, and pointers. The house working method and the revision authority live in `02_data-processing/advanced/analysis/plot-figures-digest.md`; pack data (`references/`) stays beside it as data.

Build plots that pass a technical bar: vector-first export, legible type, color-blind-safe
palettes, honest axes, and the chart types imaging-AI reviewers expect (ROC, calibration,
decision-curve, forest/SROC, Kaplan-Meier, Bland-Altman), plus **de-identified** annotated
imaging panels.

This pack also draws **flowcharts**: the study-workflow / patient-selection Figure 1 (default type A), expanded STROBE (type B) and methods-pipeline cartoons (type C). See "Flowcharts" below.

## Core stance

- **Vector first.** Primary `.svg` (or `.pdf`); secondary ≥ 300 dpi raster. Keep text as text.
- **One figure, one message.** Panels labelled A, B, C or a, b, c — venue-dependent, never mixed.
- **Honest graphics.** Don't truncate axes to exaggerate; show uncertainty; state n.
- **De-identify every image.** No PHI; report windowing; scale bar where size matters.
- **Never fabricate data.** Plot only supplied/loaded values; mark example data.

## When to use

- Statistical figures: ROC, calibration, DCA, forest, SROC, KM, Bland-Altman, box/violin, heatmaps.
- Imaging panels: montages, arrows/insets, windowing labels.
- Flowcharts: study-workflow / patient-flow Figure 1 (default type A), expanded STROBE (type B), methods-pipeline cartoons (type C).

## When to open extra files

| File | Open when |
|---|---|
| [references/radiology-figure-guidelines.md](references/radiology-figure-guidelines.md) | Format, resolution, size, fonts, colour, de-identification |
| [references/chart-types.md](references/chart-types.md) | Choosing ROC / calibration / DCA / forest / KM / Bland-Altman |
| [references/imaging-panels.md](references/imaging-panels.md) | Montages, windowing, arrows, scale bars |
| [references/api.md](references/api.md) | matplotlib preamble, palette helpers |
| [references/design-theory.md](references/design-theory.md) | Typography, grid, colour-blind palettes |
| [references/color-systems.md](references/color-systems.md) | One palette (Okabe-Ito / NPG / Morandi) mapped to meaning |
| [references/lab-palettes.md](references/lab-palettes.md) | Lab console sets: 20 `FIG_PALETTE` palettes, hex SSOT in `style.py` |
| [references/survival-figures.md](references/survival-figures.md) | KM integrity, numbers-at-risk, time-dependent ROC |
| [references/figure-set-consistency.md](references/figure-set-consistency.md) | Unify palette/fonts across the set |
| [references/nature-figure-spec.md](references/nature-figure-spec.md) | Nature-portfolio column widths, lowercase panels |
| [references/figure-intent-and-render-qa.md](references/figure-intent-and-render-qa.md) | Full-set planning and render QA |
| [references/journal-family-visual-style.md](references/journal-family-visual-style.md) | Family visual taste |
| [references/plot_types.md](references/plot_types.md) | Generic plot catalogue |
| [references/common_issues.md](references/common_issues.md) | Frequent render bugs |
| [references/figure-asset-package.md](references/figure-asset-package.md) | Shipping a figure set: final vs raw library, inventory sheet, gaps and suspect files |

| [references/patient-flow.md](references/patient-flow.md) | Type A study-workflow Figure 1 (default), enrolment n-audit, analysis row under the split |
| [references/expanded-strobe.md](references/expanded-strobe.md) | Type B expanded STROBE (Methods-named pre-split + downsample), n-audit |
| [references/style.md](references/style.md) | Flowchart box geometry (white, black squares, Arial, arrows IN/OUT, straight edges) |
| [references/methods-pipeline.md](references/methods-pipeline.md) | Type C methods pipeline cartoon |
| `{CODES}\tools\draw-flowchart\draw_strobe_flow_expanded.py` | Draw type B (`--json` `--out`; `--no-audit` only for documented historical n mismatches) |

## Workflow

0. Confirm the target venue before sizing (column widths and panel-letter case differ).
1. For full sets, open `figure-intent-and-render-qa.md` and build the intent table.
1a. When reference figures are used, record chart type, data modality, analysis task, and layout separately, and keep the choice reasons and any owner accept/reject notes, as specified in `references/figure-intent-and-render-qa.md`.
2. Pick the chart for the message (`chart-types.md`). Patient selection → the flowchart rules below (`references/patient-flow.md`).
3. Start the script with the rcParams preamble (`api.md`).
4. Build panels; add CI, n, units; label via helpers — never hardcode `chr(65+i)` per script.
5. Imaging panels: de-identify, windowing, scale bar.
6. Export `.svg` (text-as-text) **and** a 300-600 dpi raster.
7. QA at final print width. Include the edge-clipping, whitespace, saturation, and four-crop label check in `references/figure-intent-and-render-qa.md`.
8. Package the set (`references/figure-asset-package.md`): final vs raw two layers, inventory sheet,
   explicit gaps and suspect files.

## Output contract

1. Figure plan — what each panel shows.
2. Script — runnable `.py` with real vs example data marked.
3. Files — `figure.svg` + ≥ 300 dpi raster.
4. QA notes — fonts as text, colour-blind check, n shown, de-identification.
5. Asset package — final files in `01_终版/`, one junction per figure into `02_原始库/`, inventory
   sheet (figure | dir | files | size | confidence | text match), gaps `⚠ 缺` and `[可疑]` rows
   visible.

## Panel stitching (train + external validation)

- Assemble panels with the helpers, never ad hoc: `{CODES}\modules\stats\figure_panels.py`
  (`stitch_row` / `stitch_grid` / `stitch_plain` / `stitch_train_ext`). Gap, panel-letter position and
  DPI come from `FIGURE_PANEL_*` settings, not from literals in the calling script.
- **Derivation + external validation is one standard figure**: `stitch_train_ext()` runs at the end of
  `build_outcome_panels()` and writes `panel_<kind>_train_ext.png` (A = derivation, B = external; more
  external cohorts extend the letters). Do not hand-stitch that pair.
- **No in-figure titles by default** (`FIGURE_PANEL_TITLES=False`): ROC, calibration, DCA and the
  nomogram carry no title, so cohort tokens (`train`, `ext_Validation`) never reach the artwork. Cohort
  name, n and events belong in the caption; `true` draws the cohort token in the title.
- Every panel must state **n and events** in the caption, and DeLong P values must be attributed to the
  panel's own cohort (derivation and external P values are not interchangeable).
- Verify before shipping: aspect ratio of the placed image must equal the file's (≤1% drift), and the
  figure lock (`hashes.tsv` equivalent) must be recomputed. A one-command gate lives in the project
  (`ref/code-gates/check_figure_swap.py` for zyj_OV); replicate rather than eyeball.

## Assembling pre-rendered panels

The helpers in the previous section remain the default for analysis-chain stitching (`stitch_row` / `stitch_grid` / `stitch_train_ext`). When assembling already-exported PNG panels into a composite:

- Render bitmaps headless with the matplotlib `Agg` backend. Save with a white background and `bbox_inches="tight"`; composites are commonly 300 dpi (the vector-first export bar in Core stance still applies to newly drawn figures).
- Draw single-panel curves (ROC, nomogram, calibration, DCA) in the analysis chain first, then assemble in a figure script. Do not layout the final multi-panel figure inside the analysis script. A standalone ROC may be saved as the final figure; a composite labelled with panel letters (A, B, and so on) goes through the assembly step.
- Scale each panel to the target width first, then leave a letter band above the panels for the panel letters (A, B, or the venue's case), resampling with LANCZOS. Prefer Arial Bold for those letters, then DejaVu Sans Bold, then the default font.
- If a source panel already has panel letters in a corner, cover them with a white rectangle first, then write the letters on the new canvas letter band, so the composite does not show two sets of labels.
- After saving, print pixel size and aspect ratio to check the print measure.

Do not vendor a one-off assembly script, and do not copy unpublished manuscript text, cohort counts, or result figures into this skill.

## Handoffs

- Statistic behind the plot → `stats-analysis` / `model-evaluation`
- Checklist item (STROBE flow) → `references/patient-flow.md` and `05_manuscript/qc/check-reporting/`
- Captions / display-item plan → `write-paper` (`05_manuscript/advanced/venue/nature-family-shape.md`)
- Harsh read before submission → `self-review`

Principles extracted from cross-package research (not a fine id; rule reference only): [external-principles.md](references/external-principles.md)

## On-demand references

| File | Open when |
|---|---|
| `references/radiology-figures.md` | Radiology-family figure conventions (panel labels, size, legends); pair with `references/nature-figure-spec.md` when the target is a Nature-portfolio venue |

## Flowcharts (Figure 1 types A / B / C)

Flowchart scope, bans and pointers, drawn by plot-figures. The house working method and the revision authority live in `02_data-processing/advanced/analysis/plot-figures-digest.md` (flowchart section); flowchart pack data (`references/patient-flow.md`, `style.md`, `expanded-strobe.md`, `methods-pipeline.md`) stays beside this pack as data. Runtime scripts live in `{code_figures}` (= `{CODES}\tools\draw-flowchart`).

Enrolment-plus-analysis study flowcharts (default), expanded pre-split STROBE, and methods-pipeline cartoons.
Statistical plots and imaging panels are covered by the sections above.

`{CODES}\tools\draw-flowchart\draw_strobe_flow_expanded.py` draws **type B only** (pre-split arms + downsample; Methods must name that design). Neither invents n.

draw_strobe_flow.py is **retired and removed**. Default type A is drawn by `python -m modules.flowfigure.cli --json spec.json --out Figure1_flow.png` (from `{CODES}`). That entry draws the enrolment spine and, when the spec has `analysis_under_training`, the analysis steps under Training Cohort, with a Validation arrow from Test Cohort that may be straight or a right-angle elbow.

### Figure 1 types (do not mix)

| Type | When | Draw with |
|---|---|---|
| **A — study workflow** (default) | Retrospective cohort / prediction Figure 1: STROBE enrolment spine, then analysis steps under the train/test split when the study figure has them | Rules only: [references/patient-flow.md](references/patient-flow.md) and [references/style.md](references/style.md). Draw with `python -m modules.flowfigure.cli --json spec.json --out Figure1_flow.png`. `draw_strobe_flow.py` is retired and removed. **Do not** call `draw_strobe_flow_expanded.py` unless the paper is type B. |
| **B — expanded STROBE** | Only when Methods name a split **before** resampling / a class-imbalance downsample inside one arm | `{CODES}\tools\draw-flowchart\draw_strobe_flow_expanded.py`. Screened → pre-split arms → (downsample) → final cohorts → analyzed. See [references/expanded-strobe.md](references/expanded-strobe.md). |
| **C — methods pipeline** | Radiomics-step / specimen-to-model cartoon | **Must not** call `draw_strobe_flow` or the expanded drawer. See [references/methods-pipeline.md](references/methods-pipeline.md). |

Do **not** merge A / B / C into one type. CONSORT randomisation arms are **not** the default. Draw CONSORT only for an actual RCT.

The former default "published STROBE that ends at Training Cohort / Test Cohort with no analysis row" is **retired** as a named Figure 1 type. When the published figure has analysis steps under the split (univariate/multivariate → nomogram; test-arm Validation arrow into the nomogram), draw them as default type A — do not stop at the split.

Edges are straight segments, and a right-angle elbow is allowed. No arcs or curves.
Applies to every flowchart type. The old published Validation arrow, down from the
Test Cohort and then left into the assessment box, is a right-angle elbow. Hand-written matplotlib must not pass a non-zero `connectionstyle`
(`arc3,rad=…`); the shipped generators draw straight edges already. Gate: the
`StraightConnectors` class in `tests/test_draw_flowchart_scripts.py` measures each
control point's perpendicular distance from its chord. Details: [references/style.md](references/style.md).

Enrolment n-audit (type A and type B): `screened − Σ exclusion n = analyzed` and `Σ split n = analyzed` (type B adds arm/downsample equations — see expanded-strobe). Historical printed figures that fail arithmetic may use `--no-audit` on the expanded drawer only when that mismatch is documented.

Caption: `Figure 1. Flowchart of patient selection and study design.`
