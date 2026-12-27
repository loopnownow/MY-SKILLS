# SOP: pre-submit-qc

**Owner:** `00_orchestrator` (workflow); run by Bai at the submission portal. Separate entry — not a fine id, not the lean branch of `qc-only.md`, and not a replacement for full QC.

Triggers: 投稿前快速 QC / 快速 QC / pre-submit quick QC / 投稿前检查 (Bai portal).

## Position

- `qc-only.md` lean QC checks only the parts CC hand-edited. This entry checks the manuscript about to be submitted and the submission files. Keep the two entries separate.
- Check only, report only. Do not edit the manuscript body, do not accept or reject tracked changes, and do not add or delete comments.
- No new fine id. No replacement for full QC.
- Agents and bots must never click the final submission confirmation (Submit / Approve) on their own. Run this check, report, and click the final confirmation only after CC's explicit go-ahead in that turn.

## Inputs

- Target journal, the current target-journal format copy (or the master when the journal needs no separate format copy), and the submission package folder (`ref\submission-<short>/`).
- The journal's latest checklist and author instructions. If the checklist is missing or unclear, ask CC; do not assume journal requirements.
- The portal preview: use **View Submission** (it downloads the assembled PDF into the Downloads folder or the configured download path; open and inspect that downloaded PDF) and every additional checking option the portal offers (for example **View Reference Checking Results**).

## Modification records before the check

Before this check starts, read this project's modification records. Use them only to check whether an error that was already corrected, or a fact that was already confirmed, has appeared again. This entry's check scope stays as it is.

For this check, the modification records are the ones this project already keeps: `ref\manuscript-revision.md`, the round changelogs under `ref\review\`, an existing `ref\review\comment-ledger.xlsx`, and the changelog inside a data workbook together with the `fill_qc` entries that record a manual confirmation. Do not build a new master table.

- If a record says an error was already corrected, and the current manuscript, table, figure, or response letter has gone back to that error, report it.
- If a record says 城城 confirmed the item by hand, the confirmation governs. When the current content matches the confirmation, do not treat it as an error only because it differs from an older draft, a protocol, or a result file.
- If the ledger already decided `不改`, do not raise it again unless 城城 names it again or the data changed.
- If there is no record, or the record does not say what the earlier error was, say that there is no record to compare against, and run the checks that this entry already has. Do not invent history, and do not add to the records during QC.
- Still check only. Quick QC still reports only and adds no comments. Do not edit the body, do not change data, and do not roll back. Do not open a new fine id.
- After reading the records, recheck only the earlier problems that belong to the submission checks, including tracked-change traces, AI traces, disclaimers, the title page, the checklist, personnel information, figures, and tables. Do not reopen full QC here for earlier scientific-content problems.

The existing comment-ledger contract stays in force. This section adds the regression check against the modification records; it does not replace that contract.

## Checks

### Upload files versus non-upload files

- **Upload files:** clean manuscript docx or PDF, cover letter, Additional file or supplementary material, figures, uploaded tables or checklists, and text pasted into the submission system.
- **Non-upload files:** the tracked manuscript, internal `ref\review\` reports, `ref\README.md`, `manuscript-revision.md`, and internal working checklists or metadata unless the journal checklist requires them as an upload. Keep internal notes in these non-upload records, not in upload files. Record excluded non-upload files separately when running the four checks.

### Upload-file four checks

Run the mechanical checker `python -B {CODES}\tools\checks\check_submission_hygiene.py <submission-folder> [--include GLOB] [--exclude GLOB] [--json]` on the upload-file list. Pass `--include` for the actual upload files and `--exclude` for tracked or internal files in the same folder. The checker prints one PASS/FAIL row per upload file with a hit list; report only, never edit, accept revisions, or delete comments.

1. **Upload-file wording sweep.** The non-submission wording list is `待确认`, `待 CC`, `未核实`, `占位`, `TODO`, `TBD`, `XXX`, `placeholder`, `内部备注`, `送审前删`, `待补`, `待核`, `待定`, `internal note`, `do not submit`. Scan the upload docx `word/document.xml`, PDF text, and every sheet of an upload xlsx. Any hit is **FAIL**; report the matched text and its location (file, part or page, paragraph or line, sheet and cell). Resolve every hit before delivery.
2. **Upload-file comments.** The uploaded docx zip must contain no `word/comments.xml`, `word/commentsExtended.xml`, or `word/people.xml`; `word/document.xml` must contain no `commentReference`, `commentRangeStart`, or `commentRangeEnd`. The uploaded PDF must have 0 annotations; an uploaded xlsx must have 0 comments or threaded comments. Any nonzero count is **FAIL**; report the count and location.
3. **Upload-file revisions and internal metadata.** `w:ins`, `w:del`, and `w:delText` counts must be 0. `word/settings.xml` must contain no `w:trackRevisions`. `docProps` must contain no non-empty `creator` or `lastModifiedBy` value and no WPS or Kingsoft internal trace; PDF and xlsx metadata must also contain no WPS or Kingsoft trace, and xlsx revision parts must be 0. Any hit is **FAIL**; report counts and values.
4. **Upload-file AI use and chat residue.** Check four places: the manuscript AI disclosure sentence, the cover letter, the checklist or metadata record, and the submission-system answers. If AI is not used, all four must report no AI use; if AI is used, all applicable places must say so and specify the tool or model and the use. Mixed, missing, or unconfirmed status is **FAIL**. Scan all upload text for chat residue such as `as an AI`, `as a language model`, `I am an AI`, `ChatGPT`, `OpenAI`, `DeepSeek`, `Gemini`, `Claude`, or `Copilot`; any hit is **FAIL** with location. If the submission has no cover letter, mark that place `NOT_APPLICABLE`; it still cannot be used to contradict the other places.
5. **Disclaimers.** Follow existing AL-5 (`05_manuscript/qc/anti-leak-placeholders.md`, `06_review/qc/disclaimer-comment-only.md`): disclaimer and not-done statements, and wording such as “cannot be interpreted as”.
6. **Submission files.** Check the title page and the journal-required checklist. Author names, order, affiliations, emails, and ORCID must match the manuscript. Each figure and table must match its in-text citation, number, legend or caption, and uploaded file. Cover letter, required statements, and supplementary material must follow the journal checklist. If the checklist is missing, ask CC; do not assume.
7. **Portal preview.** Review the downloaded View Submission PDF and any other checking results against the uploaded files and metadata.

## Reporting

- Write the report as `presubmit_qc_<proj>_<date>.md` with an **Upload-file four checks** table: `文件 | 用语 | 批注 | 修订 | AI | 结论 + 证据`. Give one row per upload file, with the matched wording or chat text and location, comment or annotation counts, revision and metadata counts or values, AI-use status, and a PASS/FAIL conclusion. Add a package-level note for the four-place AI consistency and list excluded tracked or internal files separately.
- Report pass or problem per check to the owner; do not pad with pass chatter CC did not ask for.
- Report any problem to the owner (CC) and hand it to `00` (Aitor) for a quick QC check; anything that cannot be confirmed goes to CC. Do not submit while unresolved.
- Only check and report: no body edit, no revision acceptance, no comment change, no final Submit / Approve click.
