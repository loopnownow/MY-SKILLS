# 02 handoff -- raw -> analysis-ready

Loopnow owns **02 execution** (clean, extract, imaging QC, soft-coding scripts, leakage first-pass). This skill **does not** do statistical modelling / feature selection / manuscript numbers outside the 02 analysis half.

| Need | Seat / skill |
|---|---|
| Methods / which test / pipeline / reported numbers | same skill, analysis half: `advanced/analysis/pipeline.md`, `qc/report-checks.md` |
| Literature / Evidence Pack | `03_research` |
| Manuscript prose / Track Changes | `05_manuscript` |
| Review annotate | `06_review` |
| Response letter | `07_response` |
| Exit QC / Gates | `00_orchestrator` |

## Boundary

- **Receives:** raw clinical / imaging / picture / fMRI exports; user scripts under `{code_data_processing}` / `{code_root}`.
- **Gives:** analysis-ready tables, QC logs, extraction outputs, leakage/split notes -- then **handoff to the 02 analysis half** (`advanced/analysis/handoff.md`).
- **Does not:** feature selection, model fitting, Table 1 / NHST ownership, IMRAD prose.

## Note

Capability bodies for 02 fine ids live in `02_data-processing/base/` (pilot 2026-10-17). 02 advanced
top layer stays route/handoff (now at the skill root) + true advanced files.

After an analysis-ready clinical table, 00 S2 runs `qc/pre-stats-table-hygiene.md` before formal tests
(specialists do not self-invoke `qc/`). When lab analyte columns exist, review them in
`advanced/lab-ref-review.md` against `{lib_root}\lab-ref-ranges\` (detect only; never auto-rewrite).
