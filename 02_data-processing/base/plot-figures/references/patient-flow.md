# Type A — study-workflow Figure 1 (default)

Default Figure 1 for retrospective cohort / prediction papers: STROBE enrolment
mixed with analysis steps when the study figure has them.

This is the former type B (study workflow). The enrolment-only layout that stopped
at Training Cohort / Test Cohort with no analysis row is **retired** as a named
Figure 1 type.

Figure 1 shows **exclusion criteria only**. Do not draw inclusion criteria in the figure; state them in Methods.

## Layout (top → bottom)

White ground, black square boxes, Arial. Vertical spine. Shared geometry:
[style.md](style.md).

1. **Top screened n** — disease + time window + `(n=N)`.
2. **Right exclusion**, horizontal arrow **OUT** from the spine (arrowhead on the box). Each reason carries `(n=k)`.
3. **Middle enrolled n** plus class counts (e.g. `186 OEC vs 69 MCT`).
4. **Bottom split:** Training Cohort / Test Cohort (the manuscript's own wording wins when it differs). Never name the internal split a Validation set; "Validation" may label an **arrow** from the test arm into a model-assessment box. An external cohort may still use the word Validation.
5. **When the study figure has analysis steps, continue below the split** — do **not** stop at Training / Test:
   - Under the Training Cohort: analysis boxes in order (example from a published prediction Figure 1: `Univariate and multivariate analysis` → `Nomogram` with child boxes `Discrimination` / `Calibration` / `Usefulness`).
   - From the Test Cohort: an arrow labeled `Validation` into the nomogram / assessment box. It may be a straight line (often leftward) or the old published right angle, down and then left.
6. Do not paste specimen photos, CT slices, heatmaps, or LASSO path plots into this figure (type C or `plot-figures` imaging panels).

Caption: `Figure 1. Flowchart of patient selection and study design.`

One endpoint per figure. Do not reuse one flow for several outcomes.

## Spec (enrolment fields)

```text
screened: "Patients with [condition] between [dates] (n=N)"
exclusion: ["reason (n=k)", ...]   OR   [{reason, n}, ...]
analyzed: "N patients enrolled ([A] vs [B])"
splits: [{label: "Training Cohort", n, optional class counts}, {label: "Test Cohort", n, ...}]
analysis_under_training: ["Univariate and multivariate analysis", "Nomogram", ...]  # when present
validation_arrow: from Test Cohort into the nomogram / assessment box, label "Validation"
```

Parse n from text when the field is a sentence. Do not invent n. Spell **Usefulness**, not Usfullness.

## Draw with

Default type A is drawn by `python -m modules.flowfigure.cli --json spec.json --out Figure1_flow.png` from `{CODES}`. Hand-written matplotlib (or
PowerPoint) from these rules is allowed only when that entry cannot express the figure. Straight segments and right-angle elbows are allowed; arcs and curves are not — see [style.md](style.md).

draw_strobe_flow.py is retired and removed. Draw
type A with `python -m modules.flowfigure.cli`.

**Do not call** `draw_strobe_flow_expanded.py` unless the paper is type B
([expanded-strobe.md](expanded-strobe.md)).

## n-audit (fail-closed) for enrolment counts

Exits / refuses the figure unless:

- `screened n − Σ exclusion n = analyzed n`
- `Σ splits n = analyzed n`

Every exclusion reason and every split must have a parseable n. Missing n is a fail, not a guess.
When class counts are written inside a split box, they must sum to that split's n.

## Clinical variant — treatment / follow-up

Treatment / follow-up papers (not radiomics prediction) may use this variant. Still
type A (patient flow with optional analysis), **not** a reason to call type C.

- **Exclusion** in the first right-hand box (arrow OUT); do not draw inclusion criteria.
- Multi-stage spine: treatment → follow-up → MRI quality, with attrition boxes arrowing OUT at each stage.
- Bottom groups are **outcome arms** (High / Low responder), not Training / Test.

Do not fold this variant into every prediction paper. Encode it only when the manuscript is that clinical design.

## Anti-patterns

| Banned | Required |
|---|---|
| Stop at Training / Test when the study figure has analysis steps | Continue under Training; Validation arrow from Test into the assessment box |
| Call the retired `draw_strobe_flow.py` | `python -m modules.flowfigure.cli` |
| Glue a methods bar (MRI → LASSO) under the spine to fake type C | Type C is a separate figure ([methods-pipeline.md](methods-pipeline.md)) |
| Curved / arced connectors | Straight segments, or a right-angle elbow |
| Internal split named a Validation set | Training Cohort / Test Cohort; "Validation" only as arrow text or an external cohort |
| Invented n | Parseable n; enrolment audit must close |
| Draw inclusion criteria in Figure 1 | Exclusion criteria only; inclusion criteria belong in Methods text |
