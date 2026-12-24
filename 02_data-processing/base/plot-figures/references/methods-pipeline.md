# Type C — methods pipeline (must not use draw_strobe_flow)

Radiomics-step cartoons, mechanism panels, animal/cell pipelines, and "how the model was built" figures.

**Do not call** `{CODES}\tools\draw-flowchart\draw_strobe_flow_expanded.py`, and do
not use `python -m modules.flowfigure.cli` for type C. `draw_strobe_flow.py` is
retired and removed. The expanded script draws type B only. A `pipeline` list is
out of scope for those drawers.

Type C is a different figure: boxes for MRI / segmentation / feature extraction / LASSO / nomogram, or cell → mouse → MRS. It has no screened-n audit and no inclusion/exclusion arrows.

If the manuscript also needs patient selection, draw that as a separate type A Figure 1
([patient-flow.md](patient-flow.md)). Do not glue a methods bar under the enrolment
spine (the auto-generated lab-figure anti-pattern).

Imaging montages (annotated slices) stay in `plot-figures` `imaging-panels.md`; they are not patient-flow and not a STROBE substitute.
