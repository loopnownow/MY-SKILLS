# SOP: qc-only

**Owner:** `00_orchestrator`. Independent QC entry — detect only; never review-score, polish, or rewrite the body.

Triggers: 质控 / QC / 只做质控 / 跑QC. On these words, lock this SOP immediately. Do **not** ask whether to pre-review, polish, or revise. Do **not** load `write-paper`, `peer-review`, or `simulate-reviewers`, and do **not** use `06_review` self-review for opinions or scores.

Not a fine id and not a session-pick capability. Still the `qc/` layer under 00 gates. `check-reporting` stays a non-routable qc body.

## Hard stop

- Detect only. No peer/self review narrative, no polish, no body edits, no revision bump, no Accept All, no deleting existing comments.
- After findings, **stop**. Do not hand off to 05 rewrite or 06 review.
- New comments stay unresolved on the live manuscript. Author = executing seat display name (Lee default for comments-only landing).
- Where a rewrite can be suggested, the comment **must** include **suggested replacement text** (required for disclaimer / AL-5 hits; also for QC-RULE interpretive lead-ins when a rewrite can be named).
- Optional one Chinese summary comment at the top (counts by prefix). It does not replace per-hit comments.
- Comment language: comment text in Chinese, suggested replacement text in English (`06_review/base/peer-review/references/comment-delivery.md` §0.1).
- Each QC finding must be traceable to the source text. Record the section, a searchable original sentence, the rule, why it is a problem, and the suggested change. Where a rewrite can be named, the comment still includes the suggested replacement text required above.
- Do not paste PHI identifiers back into the comment. For an identifier hit, locate it by section and type, as QC-PHI already requires.
- Numbers go through QCS checklists, not the 06 review engine. `03_research/advanced/verify-refs.md` may load as a verify engine — comments only; do not edit the reference list.

## Comment ledger preflight

If `{project}\ref\review\comment-ledger.xlsx` exists, **read it first** and follow `{RULES}\projects\project-ref-layout.md` 「审稿意见台账（comment-ledger）」: idempotent rows, no duplicate same-meaning comments, contradictions stay for the owner (do not pick a side into the body or close the other side), already-`不改` items stay untouched unless re-named or data changed, already-`已改` items are checked only for regression. Do not restate the whole contract here.

## Modification records before QC

Before the full pack or the lean branch starts, read this project's modification records. Use them only to check whether an error that was already corrected, or a fact that was already confirmed, has appeared again. The check scope of each mode stays as it is.

Modification records are the records this project already keeps. Do not build a new master table:

- `ref\manuscript-revision.md`
- round changelogs under `ref\review\`
- an existing `ref\review\comment-ledger.xlsx`
- the changelog inside a data workbook, and `fill_qc` entries that record a manual confirmation

Shared by the full pack and the lean branch:

- If a record says an error was already corrected, and the current manuscript, table, figure, or response letter has gone back to that error, report it.
- If a record says 城城 confirmed the item by hand, the confirmation governs. When the current content matches the confirmation, do not treat it as an error only because it differs from an older draft, a protocol, or a result file.
- If the ledger already decided `不改`, do not raise it again unless 城城 names it again or the data changed.
- If there is no record, or the record does not say what the earlier error was, say that there is no record to compare against, and run the checks that this mode already has. Do not invent history, and do not add to the records during QC.
- Still check only. Full QC and lean QC only write comments. Do not edit the body, do not change data, and do not roll back. Do not open a new fine id.

**Full pack.** After reading the records above, for every item that was corrected or confirmed, check the whole manuscript, tables, figures, and the response letter for the earlier error appearing again. The existing 17 items still run.

The existing comment-ledger contract stays in force. This section adds the regression check against the modification records; it does not replace that contract.

## Checked file and layout

QC includes a layout check. QC still does not change layout.

- **Full QC and lean QC check only the master.** The master is the current generic manuscript at the project root, with no journal short code in the file name. Check its layout against 城城's standard format.
- **Standard format.** The standard is `{RULES}\projects\manuscript-docx.md` 「新写稿正文默认」 and `05_manuscript/advanced/Aitor-format.md`. The defaults are A4, 2.54 cm margins on all four sides, Normal style, Times New Roman 12 pt, 1.5 line spacing, space before and after the paragraph 0, justified alignment, and a page number centered in the footer. Do not use Heading 1/2/3, and do not add background fills, borders, or custom styles.
- **Bold and italic.** The title, section headings, figure titles, and table notes follow the bold and italic marks in `Aitor-format.md`. Do not judge them by the bold and italic table in `05_manuscript/base/journal-format-compliance/references/house-style-defaults.md`. That table marks the title bold and italic, and the authors and affiliation italic, which differs from `Aitor-format.md`.
- **Named file.** If 城城 names a specific file in the current turn, check that named file.
- **Desktop copy.** A copy on the desktop is classified by whether it is the master or the submission version. Being on the desktop does not change which QC applies.
- **Journal format is not the master standard.** A target-journal format copy may differ from the master. Full QC and lean QC do not judge the master by journal format. If the master was reformatted in place into journal format, report it and do not revert it.
- **Full QC** checks the layout of the whole master.
- **Existing structure checks stay.** Abstract labels, document order, and Methods subtitle order are still checked. This layout check adds typography and page layout. It does not replace those checks.
- Full QC and lean QC still only write comments. Do not change layout. Do not open a new fine id.

## Critical defects and missing inputs

- A confirmed critical defect is marked separately. Writing quality or figure quality cannot offset it.
- Do not automatically mark a small sample, a single center, or missing external validation as a critical defect. Judge that by the study aim and the scope of the conclusion.
- If statistical results, supplementary material, or source tables needed for a check are missing, state that the check scope is limited. Do not treat an unchecked item as passed.
- A manuscript that has no supplementary material is not, by itself, a missing input.
- Full QC and lean QC still only write comments. These marks do not add a score, and they do not change the body.

## Comment policy (fail-only)

- Write unresolved Word comments **only** for unreasonable / non-compliant hits.
- **Do not** write pass records, "for the record" notes, or comments that only say a pack was clean (e.g. no disclaimer found; causal wording restrained; Track Changes on but ins/del = 0; all DOIs resolve and the list closes with no other lit issues; figure/table numbers close with no asset issues).
- If a locus has both a pass note and a problem, keep **only** the problem; drop the pass wording.
- Existing comments stay: do not delete them, do not Accept them, do not bump revision, do not edit the body (same hard stop).
- A pack with no hit leaves **no** comment for that pack.

## Owner delivery (00 report)

- Default owner-facing summary: report **only** the unreasonable items that landed as comments, plus the live manuscript folder as a bare Windows path.
- Do **not** deliver a full pass-item recap unless the owner asks that round.
- Executors still report **full** verification facts back to 00 (including packs scanned with zero hits) so 00 can audit; never misreport a zero-hit pack as "not run".

## Comment prefixes

Use these tags so owners can filter: `QC-AI`, `QC-DATA`, `QC-LIT`, `QC-DISC`, `QC-RULE`, `QC-DUP`, `QC-LEAK`, `QC-FIG`, `QC-CAUSE`, `QC-DOCX`, `QC-REP`, `QC-JRN`, `QC-ETHICS`, `QC-SIS`, `QC-AUTH`, `QC-PHI`, `QC-FLOW`.

## Lean QC after an owner hand edit

This is a branch of this entry. It is not a fine id.
It is not the pre-submission quick QC (`pre-submit-qc.md`): lean QC checks only the parts CC hand-edited, while pre-submit quick QC checks the manuscript about to be submitted and the submission files.

**Entry**

- When 城城 says 「我手动修改了……QC」, run lean QC. Check only the parts that were changed.
- A bare 「QC」, or a named 「全量 QC」, still runs the 17-item full pack below.
- Do not open a new fine id.

**How to mark the changed parts**

- Revisions still present on the manuscript, including insertions and deletions by author A, count as changes.
- If those revisions were accepted or removed, compare read-only with the version the assistant last landed, or with the previous version in `ref\tmp`. Use the comparison only to find the changes. Do not write the comparison base back, and do not apply revision marks again (`{RULES}\projects\manuscript-docx.md` §M2).
- If no comparison base can be found, say that the changed range cannot be marked, and ask 城城 whether to run full QC instead. Do not widen the scope on your own.

**Priority: data and results**

- Check counts, groups, percentages, AUC, confidence intervals, P values, and cutoffs written in a changed place against that project's main data, `settings.ini`, and the official results. Official results are the result files landed by MY-CODES.
- Check whether a conclusion in a changed place is supported by those results, and whether its direction, scope, or strength is overstated. Causal wording in an observational study is included.
- When a number or a result statement changed, also check every place that repeats that number in the abstract, body, tables, figures, flowchart, supplementary material, statistical output, and response letter, even if that place was not itself edited.
- Comment when subgroup counts do not add up, or when a percentage or a before-and-after difference does not match.

**Secondary wording checks**

Other wording checks come after data and results, and only for problems that the changed place itself brings in: typos, banned terms, semicolons and slashes, and leftover placeholders in the change. If the response letter was also hand-edited, check the changed reply text, and check that the reviewer comments are still 100% verbatim. Do not rank these wording checks above data and results.

**Layout**

- Lean QC checks only the master, and checks layout only in the parts the hand edit touched. The standard format is the one named in "Checked file and layout".
- If the hand edit changed only wording, do not expand untouched paragraphs into a whole-document layout check.
- If the hand edit changed font, style, pagination, or figure or table placement, check those changes and what they pull in.
- Lean QC still only writes comments. Do not change layout.
- Lean QC applies the source trace, the critical-defect mark, the missing-input limit, the conclusion check, and the final-page-size figure check only to the changed parts and the places those changes pull in. Do not widen lean QC into a full check.

**Out of scope**

Do not check whole-manuscript items that were not changed and were not pulled in by this change, including the eight Introduction beats, the Discussion inverted funnel, word limits, reference quotas, reporting guidelines, sister manuscripts, the author roster, and the ethics time window, unless this change touches that structure or that count. The same-family exclusion comparison is the exception in the next paragraph.

**Same-family exclusion comparison**

- Run the same-family exclusion comparison (QC-SIS, `06_review/qc/cross-manuscript-qc.md`) only when the hand edit touched inclusion or exclusion, sample size, an exclusion list, or the analysis data.
- When the hand edit did not touch those, do not run this horizontal comparison.
- Still comments only. Do not copy exclusions from one project to another, and do not change data.

**Modification records**

- Before lean QC starts, read the modification records named in "Modification records before QC".
- Lean QC still checks only the parts 城城 hand-edited, and the repeated numbers that this change pulls in.
- Read the records to see whether this hand edit put back an error that was already corrected, or changed content that was already confirmed.
- Do not use the records to widen an old problem that this hand edit did not touch into a full QC.

**Boundaries**

- Lean QC still only writes comments. Do not edit the body, do not accept revisions, and do not restore old comments that 城城 deleted.
- When data do not match, only comment, and state that the item awaits one manual review by 城城. The comment may say what is unreasonable and may suggest a handling. Do not change a value, and do not invent a replacement number.
- Text that 城城 has just hand-edited does not automatically enter revision after lean QC. Give the comments to 城城 first. This limit applies only to lean QC after an owner hand edit. It does not cancel the standing rule that a full QC is followed by a revision (`{RULES}\core\execution.md`, 「QC 以后都要修改」).

## Default check pack (pointers only)

Run the full pack below. Bodies stay in the linked standards — do not restack them here.

1. **QC-DATA — data plausibility.** Against that question's live `settings.ini`, project data, and MY-CODES results HTML / tables / figures. Flag text–table mismatch and implausible values. Cross-check numbers across the abstract, body, tables, figures, supplementary material, and statistical output. Include existing checks such as `iqr_scale_sanity`, `cutoff_vs_included_distribution`, `stat_vs_threshold`, `correlation_implied_n` (`05_manuscript/qc/manuscript-local-qc.md`, `02_data-processing/qc/report-checks.md`). Do not hand-compute new results into the body. Do not change a data value. A data problem stays a comment: say it awaits one manual review by the owner, and the comment may suggest a handling, state what is unreasonable, and note what needs attention. Do not require a default second manual review.
2. **QC-LIT — literature.** `03_research/advanced/verify-refs.md` for authenticity and sentence support; list closure (cited-not-listed / listed-not-cited); reference quota: new writing uses 20-25 refs in the Introduction and 20-25 new refs in the Discussion (`05_manuscript/advanced/Aitor-format.md` § Citation); when checking an already-written manuscript, comment if the Introduction has fewer than 20 refs or the Discussion has fewer than 20 new refs, and also comment over-quota; do not delete genuine refs and do not add refs only to fill the quota; citation order and reference-list sorting: numbered citations in the text, tables, and figure legends must follow the order of first appearance, and the reference list must be sorted in that same order (`05_manuscript/base/write-paper/radiology-citation/export-formats.md`); a smaller citation number that first appears after a larger one, or a reference list not in first-appearance order, is a QC-LIT hit; do not copy unverified entries from another manuscript. Comments only — do not edit the reference table.
3. **QC-AI — de-AI (priority).** Lab offline rules only (`style_lint`, `05_manuscript/base/vocab/L1/ban-terms.yaml`, patterns). Manuscript stays on-machine; no external AI detectors; no whole-paper AI-probability percent. Machine hard hits → comment + plain rewrite suggestion (**suggested replacement text** when a rewrite can be named). Pattern / template-like hits → candidates only.
   - **Full-table ban scan (required).** SSOT is `05_manuscript/base/vocab/L1/ban-terms.yaml`. Scan the **entire** `always` list (hard bans, including `only` and every other always entry) and apply `limited` under that file's `limited_policy` (per_term / total). Do **not** scan only `only`.
   - **Hard bans are full-body.** `always` hits must be scanned across the whole manuscript, including Methods, Results, figure legends, and table notes. Do not inherit `style_lint`'s default skip of Methods/Results/legends for hard bans. When calling `style_lint` or an equivalent check from this entry, cover full-body hard bans explicitly (extra pass or config); AI-style / pattern scans may still focus on Abstract, Introduction, Discussion, Conclusion.
   - Keep imaging exceptions already written in `ban-terms.yaml` (do not edit the term list here): robustness allowed; attenuation as noun allowed; hyphenated sequence names such as fluid-attenuated inversion recovery are not caught as the verb attenuate; elevate / enhance stay off always; noun label stays off always (only `labell?ed`).
   - The `underscores` always entry bans the AI **verb** underscore / underscores / underscored / underscoring. It is **not** the house rule against the `_` character in body text; that character rule stays under QC-RULE / house hard constraints.
   - See `05_manuscript/qc/style-qc/style-qc.md` QC-only mode.
4. **QC-DISC — disclaimer / CYA.** AL-5 in `05_manuscript/qc/anti-leak-placeholders.md` (+ `06_review/qc/disclaimer-comment-only.md`). Hits must include suggested replacement text.
5. **QC-RULE — house hard constraints.** Body bans the full `always` set from `ban-terms.yaml` (not `only` alone); no underscore **characters** `_` in body (spaces instead); Results do not repeat in-table numbers; Discussion does not restate result values; write `P < 0.001` as the lower bound only; pipeline keys (`settings.ini`, `SEED`, `TRAIN_RATIO`, …) stay out of body.
   - **No interpretive lead-in in Results or Methods.** Results report findings only; Methods report what was done. Do not open or interleave Results/Methods with interpretive, limitation, or discussion hedging (e.g. *Because…*, *Given that…*, *These estimates should be regarded as…*, *should be interpreted as…*, exploratory caveats framed as judgment). Move interpretation, limitations, and “regard as exploratory” judgments to Discussion. Typical anti-example: *Because the internal test set contained only 19 events and the combined model included six parameters, these estimates are wide and should be regarded as exploratory.* Flag under QC-RULE even after `only` is removed — this is a sentence-role rule, not the ban-term rule. Comment with **suggested replacement text** when a rewrite can be named (e.g. keep the factual clause in Results; move the limitation sentence to Discussion). Do not leave an interpretive rewrite sitting in Results/Methods.
   - **Base frameworks (required on this entry).** Check whether the base draft followed the frameworks it must follow. Do not require a prior advanced revision. Scorecards in `05_manuscript/qc/style-qc/scorecards.md` are used only to locate misses. Each miss gets an unresolved comment with location, problem, and basis, and an English suggestion. Do not write a total score or a pass record, do not edit the body, and do not return the manuscript to 05.
     - Introduction: check the eight beats and their order (`Aitor-format.md` § Introduction). Do not fail on paragraph count alone. Four or five body paragraphs can pass. Fewer than four, or a missing or moved beat, is a hit.
     - Discussion inverted funnel: first paragraph states the key findings, with no citations and no restated result values; then literature contrast; hedged mechanism if any; one clinical-use sentence; Limitations as its own paragraph; Conclusion answers the aim. The conclusion must not merely rearrange the abstract. It should answer the aim and state the meaning and scope.
     - Word bands: Introduction ≤800 words, Discussion ≤800 words, Abstract ≤300 words.
     - Sentence length: check each Introduction and Discussion sentence against 10-30 words. Do not use the old scorecard allowance that waited until more than 10% of sentences were outside the band. A fixed technical expression under 10 words is not a hit.
     - Abstract structure (labeled `Objective:` `Methods:` `Results:` `Conclusion:` blocks), document order, Methods subtitle order, and whether Results follows the Methods order (`Aitor-format.md`).
6. **QC-DUP — repeated words / sentences / paragraphs.** Exact and near-exact duplicates anywhere in the manuscript (Abstract, body, figure legends, table notes): `05_manuscript/qc/repeated-text.md` (RT-1…RT-5). Comments at each locus with prefix `QC-DUP` and suggested replacement or deletion text when a rewrite can be named; do not edit the body. Required technical repeats (endpoint names, group labels, abbreviations, fixed headings, cross-references) and short fixed collocations are not hits.
7. **QC-LEAK — placeholders / leakage.** TODO, TBD, prompt residue, and peers in `05_manuscript/qc/anti-leak-placeholders.md`.
8. **QC-FIG — figure/table closure.** In-text Figure/Table numbers match real objects and do not skip; captions do not fight content; also comment when the manuscript contains no image (`05_manuscript/advanced/Aitor-format.md`: the paper must contain images); for a clinical study, also comment when there is no study flowchart, when the study flowchart is not Figure 1, or when the manuscript has fewer than three figures (`05_manuscript/advanced/Aitor-format.md` § Figures); do not invent a figure and do not redraw a table as a figure to meet the count; do not add a second same-meaning comment when an existing unresolved comment already records the missing flowchart or the missing figures; do not treat a preference that a display could have been a figure rather than a table as a hard rule; revised figures have a final asset under `ref\figures` when expected (`05_manuscript/qc/figure-qa-minima.md` and peers). Check figures at the final page size for font size, overlap, and consistency between the caption and the data (`05_manuscript/qc/figure-qa-minima.md`). Do not redraw the figure. Do **not** comment a figure or table solely because it omits an abbreviation expansion or the same explanatory note already listed once in this manuscript; a unique, not-yet-listed abbreviation or note still belongs on that display (lab house rule — not a claim that displays need not be independently readable, and not a rewrite of a named journal's caption rule).
9. **QC-CAUSE — causal overclaim.** Observational designs: CN-5 in `05_manuscript/qc/claim-number-align.md`.
10. **QC-DOCX — mechanical Word state.** Unaccepted Track Changes: report only; do not Accept All; do not delete existing comments (`06_review/base/word-edit.md`).
11. **QC-REP — reporting guidelines.** `05_manuscript/qc/check-reporting/` + `05_manuscript/qc/reporting-guideline-route.md` (TRIPOD, CLAIM, …). Wrong study type → `NOT_APPLICABLE`; comments only.
12. **QC-JRN — venue format.** If this run names no target journal and the project has none locked, mark `UNVERIFIABLE`, comment that no target journal is locked, invent no journal name, and do not reformat. When a target is locked, check length / abstract shape etc. — still comments only (`05_manuscript/qc/venue-compliance-minima.md`).
13. **QC-ETHICS — ethics window vs manuscript dates.** Compare approval / permit window vs manuscript collection dates; report which side differs. Do not rewrite manuscript dates. Comments, chat, and CHANGELOG examples must not print permit numbers or filenames that embed them (`05_manuscript/base/write-paper/SKILL.md` § Ethics collection-window check).
14. **QC-SIS — sister / cross manuscript.** Numbers or overlapping claims: `06_review/qc/cross-manuscript-qc.md` — comments only. Also compare exclusions across projects of the same family that used the same batch of data: same-family exclusion comparison in `06_review/qc/cross-manuscript-qc.md`. Family code is the `family` value in `_diseases.csv`, not the author short code in front of the project name. Comments only; do not copy exclusions between projects and do not change data. Not a new fine id.
15. **QC-AUTH — title-page vs roster.** `{mem_root}\人员.xlsx` sheet `工作单`. Compare the title page with that sheet. On conflict keep the manuscript value, report it; do not rewrite the manuscript to match the roster, and do not rewrite the personnel table. Invent no affiliation or email absent from the roster. When the table has a `投稿电话` value for an author and the portal author Phone field was compared, report any difference between the portal Phone and `投稿电话` (the institutional public phone of that author's 单位地址). QC remains comments only. Reading `{mem_root}\人员.xlsx` still requires 城城 to name it in the current turn. Do not read sheet `工作单` columns F–K.
16. **QC-PHI — identifiers.** Comment location and type; avoid pasting identifiable strings back into the comment or report (`G-PHI` / lab PHI rules).
17. **QC-FLOW — flowchart n vs text.** Inclusion counts on the flowchart vs manuscript text: report diffs only; do not redraw the flowchart.

## Done

Write findings as unresolved Word comments with the prefixes above — **fail-only** (see Comment policy). Summarize fail counts to the owner; default owner delivery skips pass-item recap. Leave the manuscript body untouched.
