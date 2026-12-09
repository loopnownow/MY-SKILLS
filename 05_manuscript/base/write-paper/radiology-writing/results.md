# Results — narrative

Past tense, quantitative, claim-first. Build an evidence ladder, not a lab diary.

## Order
1. **Patient flow & characteristics** — final n and how it was reached (mirror the flow
   diagram); Table 1 (demographics, prevalence, key clinical variables, by split/group).
2. **Primary result** — the main performance/effect **with 95% CI** (and p where a test
   applies); state the operating threshold and where it came from.
3. **Comparisons** — model vs readers / vs standard of care / vs prior method, **paired**
   where the same cases were used; report the difference + CI + test (DeLong/McNemar).
4. **Calibration & clinical utility** (prediction models) — slope/intercept, Brier;
   decision-curve net benefit.
5. **Validation** — internal (resampling) and, crucially, **external/independent**
   performance.
6. **Subgroups / robustness / failure analysis** — pre-specified; don't fish.

## Rules
- **Mirror Methods one-to-one:** same subsection titles, same order. Trace Results back to Methods with `05_manuscript/base/write-paper/references/method-experiment-align.md`; do not introduce an analysis that Methods did not describe. A subsection whose
  analysis is not finished keeps its heading plus one line (`Results pending`); never delete
  the section to hide the gap. Keep an Ethics result subsection only when the journal reports
  ethics in Results.
- **Figure legends read the Methods boxes:** collection period and screened n, inclusion
  beside exclusion, included patients with both group counts, training and test sets on one
  row, and a validation set only when Methods states an external cohort.
- Do not restate results already shown in a table (for example do not repeat
  `(43.35±14.05 versus 44.93±11.72)` in the prose). For a tabled comparison, write who is
  higher or lower than whom, with the *P* value only, e.g. `X was higher than Y (P = 0.542)`,
  or write that there was no statistically significant difference. Parentheses should keep
  only the *P* value, e.g. `(P = 0.542)`.
- If a result is not in a table, necessary numbers may still appear in the text (estimate +
  CI + n as needed). Do not ban all numbers in Results — only avoid duplicating values the
  table already reports.
- Don't say "significantly higher" (or lower) without a test; when the comparison is already
  in a table, the direction plus `(P = …)` is enough.
- Don't interpret here (save meaning for Discussion); don't introduce methods here.
- Match every Results number to a table/figure or the text — no orphan numbers; no number in
  text that contradicts a table.
- When *P* is 0.001 or greater, report the exact *P* value (e.g. `P = 0.542` or
  `P = .03`), following the confirmed venue and house decimals, including
  leading-zero style. When *P* is less than 0.001, write only `P < 0.001` (house
  form; use `P < .001` if the confirmed venue omits the leading zero). Do not
  report the exact smaller value (do not write `P = 0.00003`, `P = 2.1e-5`, or
  `P = .000`).

## Reporting sentence patterns
- *"Of 412 eligible patients, 98 were excluded ([reasons]), leaving 314 ([demographics])."*
- *"The model achieved an AUC of 0.88 (95% CI: 0.84, 0.92) on the internal test set and 0.85
  (95% CI: 0.79, 0.90) on the external cohort."*
- *"Sensitivity was higher than that of the radiologists (P = .01)."* (values already in a
  table). If those values are not in a table, the estimate, difference, and test may still
  appear in the text.

## Common failures
Interpretation creep; missing CIs; unpaired test on paired data; per-lesion stats treated as
independent; subgroup fishing; numbers that don't match tables.
