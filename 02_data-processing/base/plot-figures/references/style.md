# Type A / B — shared visual spec

How the boxes look. Default Figure 1 rules: [patient-flow.md](patient-flow.md).
Type B (Methods-named pre-split + downsample): [expanded-strobe.md](expanded-strobe.md).

Figure 1 shows **exclusion criteria only**. Do not draw inclusion criteria in the figure; state them in Methods.

## Layout (top → bottom) — enrolment spine

1. Screened / identified cohort `(n=N)`.
2. Right-hand **Exclusion criteria**; horizontal arrow **OUT**; each reason `(n=k)`.
3. Enrolled / analyzed n plus class counts.
4. Training Cohort | Test Cohort (written sizes). Never "Development set"; never name the internal split a Validation set. "Validation" may label an arrow from the test arm into a model-assessment box; an external cohort may still use the word Validation.
5. **Default type A:** when the study figure has analysis steps, **continue below the split** (analysis under Training; Validation arrow from Test). Do not say the default ends at Training / Test with no analysis row.
6. Type B adds pre-split arms and optional downsample boxes per [expanded-strobe.md](expanded-strobe.md); it does not replace the type A analysis row rule for ordinary prediction papers.

## Geometry

- Vertical spine left-of-center so the right column has room.
- All boxes: 1 pt black rule, square corners, white fill, regular (not bold) type. Width and height follow the text.
- The exclusion criteria box sits to the right of the stem between screened and enrolled.
- With a criteria column and no enrolled / arms node, the cohort row sits below the exclusion box: the spine advances past the criteria column.
- Split boxes on one line when possible; equal height.
- Analysis boxes under Training stack vertically; nomogram child boxes (Discrimination / Calibration / Usefulness) may sit on one line under the nomogram parent.
- Arial (or Calibri / Helvetica / DejaVu Sans). No grey, no rounded corners.

## Connectors (edges)

- **Straight segments, and right-angle elbows are allowed.** An edge may run as one
  straight segment, or as a right-angle elbow made of straight segments. **No arcs
  and no curves.**
- **Edges do not curve.** A right-angle elbow is allowed. A curve is not.
- Arrowheads point along the straight segment into the target box (IN on the spine,
  OUT onto the exclusion box). A straight edge may still be drawn with
  `FancyArrowPatch`, which emits a quadratic bezier whose control point sits on the
  chord — that is a straight line and is allowed. What is banned is **any non-zero
  curvature** (`connectionstyle="arc3,rad=…"` or equivalent).
- Long spine edges stay vertical; exclusion edges stay horizontal. The
  Test → nomogram Validation arrow may be a straight segment (often leftward) or
  the old published right angle: down from the Test Cohort, then left into the
  assessment box. If an edge would cross a box, fix the layout instead of curving
  around it.

## Text

- English for English SCI papers.
- Exclusion criteria copied from Methods; trim length, not meaning. Do not add inclusion criteria; they belong in Methods only.
- Split labels include `n =`. Default labels: Training Cohort / Test Cohort (the manuscript's own wording wins when it differs).
- Spell **Usefulness**, not Usfullness.
- No *P*, AUC, or ethics identifiers inside boxes.

## Export

- No overlapping boxes or edges. The renderer is fail-closed: `{CODES}\modules\flowfigure\layout.py` raises `OverlapError` when two boxes overlap by more than 1e-3 in, so an overlapping layout never reaches export (applies when a `{CODES}` drawer is used).

- **PDF preferred** (primary deliverable). PNG 300 dpi / SVG only as secondary if the caller asks.
- Font in boxes: **Arial** 12 pt (figure dual-track; body remains Times New Roman).
- Width on the page: 16 cm.
- Legend: `Figure 1. Flowchart of patient selection and study design.`
- Do not center the Word legend.
