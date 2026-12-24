# draw-flowchart — thin standing digest

Bank proposal source: Downloads `Grok会话-技能草案-20261024.md` → archived under `{doc_root}\harvest\`. **Not** a new registry fine-id. Cap stays in-repo `base/draw-flowchart`.

## elements
- Figure 1 **default (type A)** = study workflow: screen → include/exclude → enrolled → Training | Test, then **continue** with analysis steps under Training when the study figure has them (e.g. univariate/multivariate → Nomogram / Discrimination / Calibration / Usefulness), plus a Validation arrow from Test into the nomogram box.
- Type **B** (former A′; Methods-named split **before** resampling): `{CODES}\tools\draw-flowchart\draw_strobe_flow_expanded.py` — one more arithmetic level (arm − downsample = final cohort); same style, same caption. Use only when Methods name that design.
- Type **C** = methods-pipeline cartoon (not enrolment).
- The enrolment-only layout that stopped at Training/Test is **retired** as a named type; `draw_strobe_flow.py` still draws it and must not be used for new default Figure 1 work.
- Default type A has no dedicated drawer yet: hand matplotlib with **straight** edges is allowed. Do not hand-drag final art as SSOT after a script exists.
- Look: white fill, black 1 pt rules, square corners; box size follows text.

## process
- Structure first (boxes, levels, edges), then type size / whitespace.
- Exclusion reasons + counts per step; branch sums must equal upstream n.
- Export **PDF preferred**; font **Arial** 12 (figure dual-track).

## cautions
- Do not bold the enrolled-n box; do not restack inclusion criteria as a second figure.
- Connectors are **straight lines**. No arc/curve/elbow routing, and no non-zero
  `connectionstyle="arc3,rad=…"` in a hand-written matplotlib script. A curved edge
  means the boxes are misplaced — move the box, do not bend the line.
- Development/Validation (or Training/Test) must connect with edges to children; when analysis steps exist, Training must connect down into them.
- Re-run script / redraw after data change; do not hand-edit the PDF/PNG as SSOT.
- Published figures used only as layout references: record parameters and cite the source DOI; do not copy or re-render the image.
- Detail SSOT: `02_data-processing/base/draw-flowchart/references/style.md` + `05_manuscript/advanced/Aitor-format.md` Figures.
