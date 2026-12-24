---
name: "draw-flowchart"
domain: "02_data-processing"
trigger: ["STROBE", "流程图", "patient flow", "入组图"]
outputs: ["flow_figure"]
owner: "02_data-processing/base/draw-flowchart/MODULE.md"
---

trigger is documentation only; not independently discoverable.

# Study / patient flow figures

Contract only for draw-flowchart: scope, bans, phase names, and pointers. The house working method and the revision authority live in `02_data-processing/advanced/analysis/draw-flowchart-digest.md`; pack data (`references/`) stays beside it as data. Runtime scripts live in `{code_figures}` (= `{CODES}\tools\draw-flowchart`).

Enrolment-plus-analysis study flowcharts (default), expanded pre-split STROBE, and methods-pipeline cartoons.
Statistical plots live in `plot-figures`.

`{CODES}\tools\draw-flowchart\draw_strobe_flow_expanded.py` draws **type B only** (pre-split arms + downsample; Methods must name that design). Neither invents n.

`{CODES}\tools\draw-flowchart\draw_strobe_flow.py` still draws the **retired enrolment-only** layout that stops at Training Cohort / Test Cohort. It is **not** the default type A drawer. Do not call it for new Figure 1 work. Extending or replacing it so default A can continue below the split is a future `{CODES}` change — out of scope for this skill revision.

## Figure 1 types (do not mix)

| Type | When | Draw with |
|---|---|---|
| **A — study workflow** (default) | Retrospective cohort / prediction Figure 1: STROBE enrolment spine, then analysis steps under the train/test split when the study figure has them | Rules only: [references/patient-flow.md](references/patient-flow.md) and [references/style.md](references/style.md). Hand-written matplotlib (straight edges) is allowed until a dedicated drawer exists. **Do not** call `draw_strobe_flow.py` (stops at Training/Test). **Do not** call `draw_strobe_flow_expanded.py` unless the paper is type B. |
| **B — expanded STROBE** | Only when Methods name a split **before** resampling / a class-imbalance downsample inside one arm | `{CODES}\tools\draw-flowchart\draw_strobe_flow_expanded.py`. Screened → pre-split arms → (downsample) → final cohorts → analyzed. See [references/expanded-strobe.md](references/expanded-strobe.md). |
| **C — methods pipeline** | Radiomics-step / specimen-to-model cartoon | **Must not** call `draw_strobe_flow` or the expanded drawer. See [references/methods-pipeline.md](references/methods-pipeline.md). |

Do **not** merge A / B / C into one type. CONSORT randomisation arms are **not** the default. Draw CONSORT only for an actual RCT.

The former default "published STROBE that ends at Training Cohort / Test Cohort with no analysis row" is **retired** as a named Figure 1 type. When the published figure has analysis steps under the split (univariate/multivariate → nomogram; test-arm Validation arrow into the nomogram), draw them as default type A — do not stop at the split.

Edges are **straight segments** — no arcs, curves, or elbow routing. Applies to every
type in this pack. Hand-written matplotlib must not pass a non-zero `connectionstyle`
(`arc3,rad=…`); the shipped generators draw straight edges already. Gate: the
`StraightConnectors` class in `tests/test_draw_flowchart_scripts.py` measures each
control point's perpendicular distance from its chord. Details: [references/style.md](references/style.md).

Enrolment n-audit (type A and type B): `screened − Σ exclusion n = analyzed` and `Σ split n = analyzed` (type B adds arm/downsample equations — see expanded-strobe). Historical printed figures that fail arithmetic may use `--no-audit` on the expanded drawer only when that mismatch is documented.

Caption: `Figure 1. Flowchart of patient selection and study design.`

## When to open extra files

| File | Open when |
|---|---|
| [references/patient-flow.md](references/patient-flow.md) | Type A study-workflow Figure 1 (default), enrolment n-audit, analysis row under the split |
| [references/expanded-strobe.md](references/expanded-strobe.md) | Type B expanded STROBE (Methods-named pre-split + downsample), n-audit |
| [references/style.md](references/style.md) | Shared box geometry (white, black squares, Arial, arrows IN/OUT, straight edges) |
| [references/methods-pipeline.md](references/methods-pipeline.md) | Type C methods pipeline cartoon |
| `{CODES}\tools\draw-flowchart\draw_strobe_flow_expanded.py` | Draw type B (`--json` `--out`; `--no-audit` only for documented historical n mismatches) |

Plots (ROC, calibration, imaging panels) → `../plot-figures/`.
