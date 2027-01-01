# plot-figures — thin standing digest

Bank proposal source: Downloads `Grok会话-技能草案-20261024.md` (figures lane). Cap stays `base/plot-figures`. No new fine-id.

## elements
- **In-figure text default = Arial** (axes, ticks, panel A-F labels, legends inside the image). Body/manuscript shell stays Times New Roman (dual track; see `Aitor-format.md`).
- Lab palettes + claim planning remain in `figures.md`; chart recipes in `base/plot-figures/references/`.

## process
- Lock claim → figure type before render; bind each figure to upstream `*-results.html`.
- Panel labels: Arial Bold when marking multi-panel plates (see `figures.md` Part A annotations).

## cautions
- Do not silently switch figure fonts to Times New Roman “to match body”.
- Flowchart (Figure 1) is **PDF-first** — drawn by `plot-figures`; see the flowchart section below.
- Do not invent counts or panel claims absent from Methods/Results.
- An estimated DPI from a harvested bitmap is not a journal requirement; do not promote a one-off value (for example a 1118 dpi outlier) into a house default. Color words in a figure legend are not the same as bitmap RGB. Narrow decorative strips are not the figure and must not enter size or DPI statistics. Do not copy published images.

## Flowcharts (Figure 1 types A / B / C)

Bank proposal source: Downloads `Grok会话-技能草案-20261024.md` → archived under `{doc_root}\_harvest\`. **Not** a new registry fine-id. Cap stays in-repo `base/plot-figures`.

### elements
- Figure 1 **default (type A)** = study workflow: screen → exclude → enrolled → Training | Test, then **continue** with analysis steps under Training when the study figure has them (e.g. univariate/multivariate → Nomogram / Discrimination / Calibration / Usefulness), plus a Validation arrow from Test into the nomogram box.
- Figure 1 shows **exclusion criteria only**; never draw inclusion criteria (state them in Methods).
- Type **B** (former A′; Methods-named split **before** resampling): `{CODES}\tools\draw-flowchart\draw_strobe_flow_expanded.py` — one more arithmetic level (arm − downsample = final cohort); same style, same caption. Use only when Methods name that design.
- Type **C** = methods-pipeline cartoon (not enrolment).
- The enrolment-only layout that stopped at Training/Test is **retired** as a named type. `draw_strobe_flow.py` is retired and removed.
- Default type A is drawn by `python -m modules.flowfigure.cli --json spec.json --out Figure1_flow.png`. Connectors may be straight or a right-angle elbow. Do not hand-drag final art as SSOT.
- Look: white fill, black 1 pt rules, square corners; box size follows text.

### process
- Structure first (boxes, levels, edges), then type size / whitespace.
- Exclusion reasons + counts per step; branch sums must equal upstream n.
- Export **PDF preferred**; font **Arial** 12 (figure dual-track).

### cautions
- Do not bold the enrolled-n box. Do not draw inclusion criteria in Figure 1; inclusion criteria belong in Methods.
- Connectors are straight segments, and a right-angle elbow is allowed. No arcs or
  curves, and no non-zero `connectionstyle="arc3,rad=…"` in a hand-written
  matplotlib script. The old published Validation arrow is a right angle: down
  from the Test Cohort, then left into the assessment box.
- Development/Validation (or Training/Test) must connect with edges to children; when analysis steps exist, Training must connect down into them.
- Re-run script / redraw after data change; do not hand-edit the PDF/PNG as SSOT.
- Published figures used only as layout references: record parameters and cite the source DOI; do not copy or re-render the image.
- Detail SSOT: `02_data-processing/base/plot-figures/references/style.md` + `05_manuscript/advanced/Aitor-format.md` Figures.
