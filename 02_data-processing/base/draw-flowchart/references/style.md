# Type A STROBE — visual spec

How the boxes look. Rules and spec: `patient-flow.md`. Gold standard: 2023 BJR POLE Fig.1.

## Layout (top → bottom)

1. Screened / identified cohort `(n=N)`.
2. Right-hand **Inclusion criteria**; horizontal arrow **IN** to the spine (arrowhead on the spine).
3. Right-hand **Exclusion criteria**; horizontal arrow **OUT**; each reason `(n=k)`.
4. Enrolled / analyzed n plus class counts.
5. Training Cohort | Test Cohort (written sizes). Never "Development set"; "Validation" is an external cohort.
6. Stop. No pipeline / analysis row.

## Geometry

- Vertical spine left-of-center so the right column has room.
- All boxes: 1 pt black rule, square corners, white fill, regular (not bold) type. Width and height follow the text.
- Inclusion sits above exclusion on the right of the stem between screened and enrolled.
- With a criteria column and no enrolled / arms node, the cohort row sits below the exclusion box: the spine advances past the criteria column.
- Split boxes on one line when possible; equal height.
- Arial (or Calibri / Helvetica / DejaVu Sans). No grey, no rounded corners.

## Connectors (edges)

- **Straight lines only.** Every edge runs as a straight segment from the edge of one
  box to the edge of the next. **No arcs, no curves, no elbow/orthogonal routing.**
- **Edges do not bend.** A connection that looks like it needs routing means the boxes
  are placed wrong — move the box, do not bend the line.
- Arrowheads point along the straight segment into the target box (IN on the spine,
  OUT onto the exclusion box). A straight edge may still be drawn with
  `FancyArrowPatch`, which emits a quadratic bezier whose control point sits on the
  chord — that is a straight line and is allowed. What is banned is **any non-zero
  curvature** (`connectionstyle="arc3,rad=…"` or equivalent).
- Long spine edges stay vertical; inclusion/exclusion edges stay horizontal. If a
  straight edge would cross a box, fix the layout instead of curving around it.

## Text

- English for English SCI papers.
- Inclusion and exclusion copied from Methods; trim length, not meaning.
- Split labels include `n =`. Default labels: Training Cohort / Test Cohort (the manuscript's own wording wins when it differs); "Validation" only for an external cohort.
- No *P*, AUC, or ethics identifiers inside boxes.

## Export

- No overlapping boxes or edges. The renderer is fail-closed: `{CODES}\modules\flowfigure\layout.py` raises `OverlapError` when two boxes overlap by more than 1e-3 in, so an overlapping layout never reaches export.

- **PDF preferred** (primary deliverable). PNG 300 dpi / SVG only as secondary if the caller asks.
- Font in boxes: **Arial** 12 pt (figure dual-track; body remains Times New Roman).
- Width on the page: 16 cm.
- Legend: `Figure 1. Flowchart of patient selection and study design.`
- Do not center the Word legend.
