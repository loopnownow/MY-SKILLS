# SOP: qc-only

**Owner:** `00_orchestrator`. Independent QC entry — detect only; never review-score, polish, or rewrite the body.

Triggers: 质控 / QC / 只做质控 / 跑QC. On these words, lock this SOP immediately. Do **not** ask whether to pre-review, polish, or revise. Do **not** load `write-paper`, `peer-review`, or `simulate-reviewers`, and do **not** use `06_review` self-review for opinions or scores.

Not a fine id and not a session-pick capability. Still the `qc/` layer under 00 gates. `check-reporting` stays a non-routable qc body.

## Hard stop

- Detect only. No peer/self review narrative, no polish, no body edits, no revision bump, no Accept All, no deleting existing comments.
- After findings, **stop**. Do not hand off to 05 rewrite or 06 review.
- New comments stay unresolved on the live manuscript. Author = executing seat display name (Lee default for comments-only landing).
- Where a rewrite can be suggested, the comment **must** include **建议修改后内容** (required for disclaimer / AL-5 hits).
- Optional one Chinese summary comment at the top (counts by prefix). It does not replace per-hit comments.
- Numbers go through QCS checklists, not the 06 review engine. `03_research/advanced/verify-refs.md` may load as a verify engine — comments only; do not edit the reference list.

## Comment prefixes

Use these tags so owners can filter: `QC-AI`, `QC-DATA`, `QC-LIT`, `QC-DISC`, `QC-RULE`, `QC-LEAK`, `QC-FIG`, `QC-CAUSE`, `QC-DOCX`, `QC-REP`, `QC-JRN`, `QC-ETHICS`, `QC-SIS`, `QC-AUTH`, `QC-PHI`, `QC-FLOW`.

## Default check pack (pointers only)

Run the full pack below. Bodies stay in the linked standards — do not restack them here.

1. **QC-DATA — data plausibility.** Against that question's live `settings.ini`, project data, and MY-CODES results HTML / tables / figures. Flag text–table mismatch and implausible values. Include existing checks such as `iqr_scale_sanity`, `cutoff_vs_included_distribution`, `stat_vs_threshold`, `correlation_implied_n` (`05_manuscript/qc/manuscript-local-qc.md`, `02_data-processing/qc/report-checks.md`). Do not hand-compute new results into the body.
2. **QC-LIT — literature.** `03_research/advanced/verify-refs.md` for authenticity and sentence support; list closure (cited-not-listed / listed-not-cited); do not copy unverified entries from another manuscript. Comments only — do not edit the reference table.
3. **QC-AI — de-AI (priority).** Lab offline rules only (`style_lint`, `05_manuscript/base/vocab/L1/ban-terms.yaml`, patterns). Manuscript stays on-machine; no external AI detectors; no whole-paper AI-probability percent. Machine hard hits → comment + plain rewrite suggestion. Pattern / template-like hits → candidates only. AI-style scans focus on Abstract, Introduction, Discussion, Conclusion; hard bans such as `only` and underscore characters are full-body. See `05_manuscript/qc/style-qc/style-qc.md` QC-only mode.
4. **QC-DISC — disclaimer / CYA.** AL-5 in `05_manuscript/qc/anti-leak-placeholders.md` (+ `06_review/qc/disclaimer-comment-only.md`). Hits must include 建议修改后内容.
5. **QC-RULE — house hard constraints.** Body bans `only`; no underscore characters in body; Results do not repeat in-table numbers; Discussion does not restate result values; write `P < 0.001` as the lower bound only; pipeline keys (`settings.ini`, `SEED`, `TRAIN_RATIO`, …) stay out of body. **Out of this entry:** Introduction five-paragraph map, Discussion inverted funnel, QCV scorecards.
6. **QC-LEAK — placeholders / leakage.** TODO, TBD, prompt residue, and peers in `05_manuscript/qc/anti-leak-placeholders.md`.
7. **QC-FIG — figure/table closure.** In-text Figure/Table numbers match real objects and do not skip; captions do not fight content; revised figures have a final asset under `ref\figures` when expected (`05_manuscript/qc/figure-qa-minima.md` and peers).
8. **QC-CAUSE — causal overclaim.** Observational designs: CN-5 in `05_manuscript/qc/claim-number-align.md`.
9. **QC-DOCX — mechanical Word state.** Unaccepted Track Changes: report only; do not Accept All; do not delete existing comments (`06_review/advanced/word-edit.md`).
10. **QC-REP — reporting guidelines.** `05_manuscript/qc/check-reporting/` + `05_manuscript/qc/reporting-guideline-route.md` (TRIPOD, CLAIM, …). Wrong study type → `NOT_APPLICABLE`; comments only.
11. **QC-JRN — venue format.** If this run names no target journal and the project has none locked, mark `UNVERIFIABLE`, comment that no target journal is locked, invent no journal name, and do not reformat. When a target is locked, check length / abstract shape etc. — still comments only (`05_manuscript/qc/venue-compliance-minima.md`).
12. **QC-ETHICS — ethics window vs manuscript dates.** Compare approval / permit window vs manuscript collection dates; report which side differs. Do not rewrite manuscript dates. Comments, chat, and CHANGELOG examples must not print permit numbers or filenames that embed them (`05_manuscript/base/write-paper/SKILL.md` § 伦理采集窗口核对).
13. **QC-SIS — sister / cross manuscript.** Numbers or overlapping claims: `06_review/qc/cross-manuscript-qc.md` — comments only.
14. **QC-AUTH — title-page vs roster.** `{lib_root}\authors\authors.xlsx`. On conflict keep the manuscript value, report it; invent no affiliation or email absent from the roster.
15. **QC-PHI — identifiers.** Comment location and type; avoid pasting identifiable strings back into the comment or report (`G-PHI` / lab PHI rules).
16. **QC-FLOW — flowchart n vs text.** Inclusion counts on the flowchart vs manuscript text: report diffs only; do not redraw the flowchart.

## Done

Write findings as unresolved Word comments with the prefixes above. Summarize counts to the owner. Leave the manuscript body untouched.
