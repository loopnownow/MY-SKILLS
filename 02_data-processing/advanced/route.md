# 02_data-processing advanced route -- top layer

## Top-layer flow (2026-10-30 rebind)

1. **base thin first pass** data-processing fine-IDs (`clean-data`, `preprocess-imaging`, `stats-analysis`, ...): contracts only, pack data beside them
2. **00 QC** (score, cite the `advanced/` anchor)
3. **02 advanced revise loop** -- workspace/extract/coding protocols, per-pack digests, analysis pipeline; may re-trigger a base fine id when 00 says needed -> re-gate at 00

**Stats / figures half of 02** (merged 2026-10-25): `analysis/route.md`.

## Advanced load order

1. Workspace / folders / `exc` / false-classification -> `{RULES}/workspace-layout.md`
2. Clinical / HIS / pathology **extraction** -> `extract.md`
3. Soft-coding / dry-run / refactor / complexity ladder -> `coding.md`
4. Deep code QC (Critical/Required/Optional) -> `../qc/coding-qc.md`
5. Raw numeric table digit / smoothness signals -> `table-signals.md` (not structural hygiene; that stays `clean-data` + 00 S2)
6. Cooperation / raw->analysis-ready boundary -> `handoff.md`
7. Summary table -> subject-level **synthetic** rows (pooled-analysis input; two precisions) -> `restore-from-summary.md`
8. Lab analyte range review, only when lab columns exist -> `lab-ref-review.md`

00 S2, not this load order, runs `../qc/pre-stats-table-hygiene.md`. Do not self-invoke `qc/`.

**Seat:** Loopnow owns 02 execution. Modeling / feature selection / NHST stay in 02 -- `analysis/route.md` + `analysis/pipeline.md`.
