# Discussion — structured

_Radiology_ expects a structured Discussion, not a re-listing of Results.

## Pattern
1. **Paragraph 1 — key findings (concise summary).** Restate, in words, what the study
   showed: a comparative conclusion (who is higher/lower, or whether there was a
   statistically significant difference) plus the interpretation that belongs in this
   paragraph. Do not recopy headline numbers, means ± SD, versus pairs, AUCs, or other
   values already given in a table or in Results. Direction and significance may stay.
   No new data. This paragraph is expected first.
2. **Context / relation to prior work.** How findings agree/disagree with the literature and
   why; what is genuinely added (bounded — avoid "first" unless verifiable).
3. **Mechanism / interpretation.** What the result means clinically/biologically; for
   radiogenomics, bound association vs mechanism.
4. **Limitations.** Honest and specific, in its own paragraph, with at most five items in a
   fixed order. Item 1 covers study design and generalizability: single-center, retrospective,
   and lack of validation in other centers or other populations are combined into this one
   item; write only those that are true for this study. Items 2 and 3 cover data selection
   bias, at most two items, including case-mix bias from inclusion and exclusion, a single
   label source, and prevalence or spectrum differences from the target population. Items 4
   and 5 cover methodological bias, at most two items, including manual segmentation
   differences, feature-selection or model-selection bias, label noise, and overlap between a
   predictor and the endpoint (label circularity). If a category has no writable fact, leave
   it unwritten; do not invent an item, and do not move a later category into an earlier one.
   If one category has more than two candidates, keep the two with the largest impact. Do not
   repeat the sample-size or power calculation here. Pair each limitation with its impact (and
   any mitigation). Prefer no literature citations here. Number the items `First` / `Second` /
   `Third` … in sentence order (house form: `05_manuscript/advanced/Aitor-format.md`
   § Discussion, item 4).
5. **Conclusion / implication.** One or two sentences: what this enables and the next
   validation step. Bounded; no hype; no clinical-deployment claim beyond the evidence.

## Verb calibration
`demonstrate / show` (strong, direct evidence) → `suggest / indicate` (associative) →
`may / could reflect` (speculative). Match the verb to the evidence.

## Rules
- Don't repeat Results figure-by-figure, and don't recopy values already given in a
  table or in Results. Write comparative conclusions and interpretation, not a pile of
  result numbers. Direction and significance may stay. If a *P* value is written,
  values below 0.001 are given as `P < 0.001` (or `P < .001` if the confirmed venue
  omits the leading zero), not the exact smaller figure. This does not license
  restating this study's result numbers.
- Don't introduce new results or methods.
- First paragraph: do not state negative or non-significant findings.
- Limitations are not a disclaimer dump — they are an honest scope statement; reviewers
  respect specificity.

## Common failures
Over-broad conclusion; "first/novel" unverified; limitations buried or generic; clinical
adoption implied from a single retrospective cohort; mechanism asserted from correlation.
