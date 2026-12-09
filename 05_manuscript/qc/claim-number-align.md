# Claim ↔ number / table / figure align (05 qc · standards only)

**Owner:** `00_orchestrator` (composes **G-FACT**). Capability bodies stay in advanced/base.
Inspired by ARS topology/checklists (short original text; no ARS copy).

## Standard

Abstract claims, Results text, tables, figures, and Conclusions must use the **same fact chain** as the upstream artifact (usually `*-results.html` / 02 handoff). Source = FILE / UPSTREAM / USER — never LLM guess. Pre-draft wording and placement are planned in `05_manuscript/base/write-paper/references/claim-map.md`; this file still owns number / table / figure alignment.

## Must-check

| id | Check | Fail → |
|---|---|---|
| CN-1 | n / split / AUC·CI·P in prose match HTML (or named upstream) | 02 (stats) or 05 (prose drift) |
| CN-2 | Table numbers match the same endpoint HTML | 05 / 02 |
| CN-3 | Figure values / captions do not contradict tables or Results | 05 / 02 |
| CN-4 | Conclusions do not over-claim beyond Results | 05 Aitee |
| CN-5 | Observational designs: no causal verbs (*causes*, *leads to*, *proves*) for associations; Conclusions stay within Results scope | 05 Aitee |

Points to **G-FACT** composition in `00_orchestrator/gates.md`. Integrity · pre-06 reuses this when numbers are cited.


## Soft-check Hook B — CN-R (lab RI / cutoff provenance)

| Id | When | Fail → comment |
|---|---|---|
| **Hook B** / **CN-R** | After CN-1-4; background/methods claim of the form “normal is X-Y” / “cutoff was X” | `CN-R-UNPROVENANCED`: ask author to add cite or mark as study-specific dichotomization (`study_cutoff`), not institutional RI. |

Lab-ref soft-check contract (detect only; **never** auto-edit manuscript numbers): `{lib_root}\lab-ref-ranges\qc\gate-hooks.md`. Detect only; do not demand RI for Table-1 cohort stats or `path_category` labels.

**PASS:** CN-1-5…4 clean or commented with edit plan.
**FAIL:** silent mismatch → HARD block (G-FACT) before next node / before 06.


## Logic absorb (2026-10-30 t1404u)

CN-5 pairs with `result-to-claim.md` RC-7 and `05_manuscript/qc/style-qc/scorecards.md` D-MECH-1 / LOG-5. Do not duplicate reporting-guideline names in Introduction.
