# Figure intent and render QA

Use this reference when building a full figure set, revising crowded figures, preparing a graphical abstract, or fixing problems such as overlapping labels, clipped ticks, DCA layout issues, sparse whitespace, or number punch-through ("数字穿模").

## Figure intent table

Before drawing, define the role of each panel:

| Figure/Panel | Question answered | Claim supported | Data source | Variables | Expected pattern | Exception/risk | Manuscript location |
|---|---|---|---|---|---|---|---|
| Fig 2A | Does the model discriminate? | External AUC is clinically useful | test predictions | sensitivity/specificity | curve above comparator | CI overlap | Results primary performance |
| Fig 3B | Is the model calibrated? | Predicted risk matches observed risk | validation cohort | risk deciles | near diagonal | sparse high-risk bins | Results calibration |
| Fig 4C | Is there clinical utility? | net benefit in practical threshold range | predictions/outcome | threshold/net benefit | model above treat-all/none | axis crowding | Discussion clinical value |

If a panel has no claim, remove it or move it to supplement.

## Figure contract before code

Before plotting, write a one-line contract:

```text
This figure should convince the reader that [claim] because [visual evidence] in [cohort/data], with the caveat that [boundary].
```

If the contract cannot be written, the figure is not ready to draw. Route back to `write-paper` or `stats-analysis` to clarify the claim.

## Reference choice and recorded drawing decisions

Before choosing reference figures, record four separate dimensions: chart type, data modality, analysis task, and layout. A multi-panel arrangement is a layout, not a statistical chart type. After those dimensions are set, choose only a small number of reference figures, and record why each one was chosen.

When the owner accepts or rejects a drawing, record the practice and the reason. Record the practice, not a one-time personal preference. Examples of recorded practices include clean colour, clear hierarchy, direct labels, and a local enlargement when accepted, and harsh colour, overlapping labels, heavy grids, and adjacent panels repeating the same chart when rejected. These notes do not change lab palettes, journal column widths, or live skill text. A live skill is updated only after the owner says 「进skills」.

A multi-panel figure may use an asymmetric layout. Adjacent panels should not repeat the same chart. Target-journal size and panel-letter case still decide the final layout. For the Radiology series, still align panels on a grid with equal gutters.

## WALTER narration for each panel

Use this lightweight narration to convert a chart into manuscript text:

| Step | Question |
|---|---|
| Hypothesis | What should the reader expect if the claim is true? |
| Axes | What do x, y, color, size, and facets encode? |
| Look here | Which region, threshold, subgroup, or timepoint matters most? |
| Trend | What pattern supports the claim? |
| Exception | What visible caveat, overlap, or subgroup weakens the claim? |
| Result | What exact sentence should appear in Results or the legend? |

The `Result` sentence must match the manuscript and source-data crosswalk. Do not let the figure imply a stronger claim than the text.

## Source-data crosswalk

Every published panel should be traceable:

| Figure/Panel | Source file/table | Columns used | Transform | n/events | Check status |
|---|---|---|---|---|---|
| Fig 2A | predictions_external.csv | y_true, p_model, p_clinic | ROC + bootstrap CI | n=... | pass / needs input |

For Nature-family manuscripts, prepare Source Data or equivalent tables when required.

## Caption takeaways

Each legend should contain:

1. What the panel shows.
2. What data/cohort it uses.
3. The key metric or visual takeaway.
4. Any uncertainty/CI or threshold context needed to interpret it.

Avoid legends that merely restate axis labels.

## Render QA at final size

Always inspect the exported figure at the journal's final physical size, not only in a notebook.

Checklist:

- White background for academic publication figures unless the target venue explicitly requests otherwise.
- No text overlaps, clipping, or collision between tick labels, legends, panel labels, numbers-at-risk, annotations, or inset labels.
- No text is trapped inside a shape that is too small.
- Axis labels and units remain legible at final column width.
- Legends do not cover data; if needed, use external legend columns or direct labels.
- DCA curves do not collide with threshold ticks; net-benefit labels and treat-all/treat-none labels are readable.
- Kaplan-Meier numbers-at-risk align with x-axis ticks and do not overlap row labels.
- Heatmap row/column labels are either legible, grouped, or moved to a supplemental table.
- Panel letters are placed consistently and do not touch plot borders.
- Exported SVG/PDF preserves text as text where possible; raster is at least 300 dpi.
- After export, inspect edge clipping, whitespace that is too sparse or too crowded, and saturation. Export four enlarged crops of the figure and use them to check whether labels collide. Add these checks to this existing final-size inspection. Do not import an external gallery program, and do not require opening a browser gallery before drawing.
- Before delivery, check that text in the exported SVG or PDF is still text and that the fonts are embedded. Outlined text, or a font that is not embedded, fails this check. This check does not change lab palettes.
- Judge the minimum font size on the actual page after the figure is placed and scaled. A high dpi does not substitute for font size. The existing floor remains about 7 pt at final print size.

If any item fails, revise layout, not just font size. Use a denser grid, better legend placement, shorter labels, panel splitting, or supplemental relocation.

## Academic aesthetic rules

- Prefer a white or near-white canvas and clean axes.
- Use contrast, hierarchy, and spacing instead of decorative gradients or dark backgrounds.
- Avoid excessive empty space; let panels occupy the figure area with consistent margins.
- Use one palette across the figure set, with color mapped to the same meaning everywhere.
- Let annotation serve interpretation: highlight the clinically important threshold/risk group/result, not every value.

## Final figure audit

Return these notes with the figure set:

| Item | Status | Notes |
|---|---|---|
| Figure intent table complete | pass / fail | ... |
| Source-data crosswalk complete | pass / fail | ... |
| Final-size render inspected | pass / fail | ... |
| No overlap/clipping | pass / fail | ... |
| Journal size/label case correct | pass / fail | ... |
| Data are real or simulation clearly marked | pass / fail | ... |
