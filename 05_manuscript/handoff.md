# 05 handoff — working with other seats

Use `00_orchestrator/templates/handoff.yaml` for formal handoffs.

| Need | Seat / skill |
|---|---|
| Literature / Evidence Pack / 选刊 | `03_research` |
| Numbers / figures | `02_data-processing` |
| Tables / imaging prep | `02_data-processing` |
| Pre-review / re-review | `06_review` |
| Response letter | `07_response` |
| Cross-skill exit QC / scoring Gates | `00_orchestrator` |
| Science pre-submit QC (`manuscript-local-qc.md`); style scorecards (`qc/style-qc/`) | `05_manuscript/qc/manuscript-local-qc.md`; `05_manuscript/qc/style-qc/scorecards.md` |
| Controllable-language tools | Lab-STE disk via `05_manuscript/base/vocab/L3/lab-ste.md` |
| Glossary evidence (instances only) | `GLOSSARY_ROOT` four layers + `index.csv`; criteria = `base/vocab/` (+ named advanced); `rule_ptr` only |

## Intake Brief
- Before drafting, use `base/write-paper/references/intake-brief.md` (writing-entry summary of known constraints). This is not a QC gate or a new form.

## Study-type route
- Before drafting, use `base/write-paper/references/study-type.md` (coarse writing constraints on the existing 05 route, not a second router).

## Claim Map
- Before drafting, use `base/write-paper/references/claim-map.md` (writing-prep plan, not a QC gate).

## Figure and table plan
- After the Claim Map, use `base/write-paper/references/figure-table-plan.md` (why a display is needed; 02 generates it). This is not a QC gate.

## Method-experiment alignment
- When drafting Methods, Results, or Discussion, use `base/write-paper/references/method-experiment-align.md` (two-way aim-methods-results-interpretation trace). This is not a QC gate.

## Evidence
- Use `base/write-paper/references/evidence.md`: raise gaps → 03 searches → 05 Accept / Weaken / Delete (I/D consumption → `advanced/process/evidence.md`).

## Track Changes
- Aitee owns TC on manuscript body; Lee marks decidable fixes; 05 applies after user pick on undecidable issues (`00_orchestrator/references/ownership-contract.md`).
- After those revisions are finished, mark addressed **reviewer/annotation** comments with Word's Resolve / 解决 mark; do not delete them. **QC comments from the just-finished QC pass stay unresolved by default** (`{RULES}\core\execution.md` §4); only CC's explicit cleanup authorization may resolve them, recorded in the comment-ledger `word_state` field. Pending / 待裁断 comments stay unresolved. This is about comments, not Accept/Reject of Track Changes (`06_review/base/word-edit.md`).

## Filename stems (standing)

Manuscript / Comments / Response / Supplementary share `<Stem>_<project-slug>_` + `V…` or `R…` (proofs optional `P`); e.g. `Manuscript_lxf_PP_V1.1.docx` (pre-submit), `Manuscript_lxf_PP_R1.1.docx` (revision after comments). Version aligns across the set. Rules SSOT → `{RULES}\projects\project-ref-layout.md`; detail → `Aitor-format.md` Filename.
