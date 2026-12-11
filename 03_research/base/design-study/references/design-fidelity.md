# Design consistency and reporting-standard alignment

Check three things in this file before the design is final: the same design is described consistently everywhere; the design is bound to the reporting standard and the ethics approval; the sampling window and the selection bias are already written into the design layer. A design flaw cannot be rescued by statistics, so fix this section while drafting the protocol, not during revision.

## One design name, consistent in four places

The same design name must appear in all four places, with the same time direction:

1. The design description in the ethics statement.
2. The study design sentence in Methods.
3. The patient flow diagram.
4. The design restatement in the first sentence of Discussion.

The time direction (prospective / retrospective) must be the same word in all four. Observed pitfall: the ethics statement kept the old template and said prospective collection while the body actually said retrospectively enrolled, and the reviewer questioned the data source in round one.

## The three parts of a landed case-control design

A case-control design does not stand on the design name alone; it must state all three:

| Item | What to state |
|---|---|
| case definition | inclusion criteria, gold standard, time range |
| control definition and source | which database or cohort the controls come from (which control database), not vague wording such as "contemporaneous healthy checkup" |
| matching variables | which variables are matched (commonly sex, age); if unmatched, state the reason |

Missing any one of the three means the design description does not stand; matching, weighting and regression cannot rescue it.

## Design and reporting-standard alignment

| Design | Reporting standard | Review destination |
|---|---|---|
| case-control | STROBE | the reviewer will name the checklist; reserve the slots item by item at protocol stage |
| prediction model (diagnostic or prognostic) | TRIPOD | same; the data fields for those items must be reserved in `ref/design-lock.md` |

Write the issuing body and year for the standard name (see SKILL.md Hard constraints); do not write empty phrases such as "per international standards".

## The sampling window is a design element

Write the sampling window (preoperative or postoperative, days from surgery) into the design, not into the data notes. An acceptable phrasing example is `collected within one week prior to surgery`. An open window cannot be reproduced by others, and it leaves the timing between label and image unjudgeable.

## Write selection bias into the design layer

Including only people who underwent a given test (CT, for example) lets the scanned stand in for the target population: severe cases are scanned first, so the bias direction is predictable. State this sampling mode explicitly in Limitations; do not cover it with one sentence in Methods.

## Bind the ethics approval to the design

The approval date and protocol version must match this design: an old approval earlier than the current cut-off cannot be attached to a new design; prospective collection must fall inside the approval validity window, and retrospective retrieval must finish at least before that window ends. If the approval start and end dates cannot be read, ask the author; do not infer them from the year in the file name (date cut-off judgement is in the fill-protocol application-packet rules).

## Procedure

1. Fix the design name and the time direction, then align all four places one by one.
2. Before the flow diagram, check that the three counts agree: included, excluded, analysis set.
3. Write inclusion and exclusion as executable conditions (field + threshold + source); do not write "patients with complete data".
4. State the sampling window and the data source, and check them against the approval validity window.
5. Check whether the ethics approval date and protocol version cover this design.
6. Take the bias paragraph through each design class down to this design; selection bias is mandatory (including the consequence of including only those who had a given test).
7. Check validation naming for consistency only; do not start a new argument from validation.

## Cautions

- Writing a retrospective study as prospective is a hard flaw; missing any one of the four places will be caught.
- case-control is not cohort; a cohort does not write random group allocation.
- Including only people who had a given test must be stated explicitly in Limitations.
- A design flaw cannot be rescued by statistics; matching and weighting only mitigate bias already written out.
- This file extracts no case data and no imaging values; it fixes design wording only. Verify every number against the project data.
