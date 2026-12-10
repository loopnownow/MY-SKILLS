# 02_data-processing route -- top layer

Route moved to the skill root 2026-12-09 (same layout as 05/06); top-layer flow rebind 2026-10-30.

## Top-layer flow

1. **base thin first pass** data-processing fine-IDs (`clean-data`, `preprocess-imaging`, `stats-analysis`, ...): contracts only, pack data beside them
2. **00 QC** (score, cite the `advanced/` anchor)
3. **02 advanced revise loop** -- workspace/extract/coding protocols, per-pack digests, analysis pipeline; may re-trigger a base fine id when 00 says needed -> re-gate at 00

**Stats / figures half of 02** (merged 2026-10-25): `advanced/analysis/route.md`.

## Advanced load order

1. Workspace / folders / `exc` / false-classification -> `{RULES}\core\workspace-layout.md`
2. Clinical / HIS / pathology **extraction** -> `advanced/extract.md`
3. Soft-coding / dry-run / refactor / complexity ladder -> `advanced/coding.md`
4. Deep code QC (Critical/Required/Optional) -> `qc/coding-qc.md`
5. Raw numeric table digit / smoothness signals -> `advanced/table-signals.md` (not structural hygiene; that stays `clean-data` + 00 S2)
6. Cooperation / raw->analysis-ready boundary -> `handoff.md`
7. Summary table -> subject-level **synthetic** rows (pooled-analysis input; two precisions) -> `advanced/restore-from-summary.md`
8. Lab analyte range review, only when lab columns exist -> `advanced/lab-ref-review.md`

00 S2, not this load order, runs `qc/pre-stats-table-hygiene.md`. Do not self-invoke `qc/`.

**Seat:** Loopnow owns 02 execution. Modeling / feature selection / NHST stay in 02 -- `advanced/analysis/route.md` + `advanced/analysis/pipeline.md`.
