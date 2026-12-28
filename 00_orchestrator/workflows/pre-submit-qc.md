# SOP: pre-submit-qc

**Owner:** `00_orchestrator` (workflow); run by Bai at the submission portal. Separate entry — not a fine id, not the lean branch of `qc-only.md`, and not a replacement for full QC.

Triggers: 投稿前快速 QC / 快速 QC / pre-submit quick QC / 投稿前检查 (Bai portal).

## Position

- `qc-only.md` lean QC checks only the parts CC hand-edited. This entry checks the manuscript about to be submitted and the submission files. Keep the two entries separate.
- Check only, report only. Do not edit the manuscript body, do not accept or reject tracked changes, and do not add or delete comments.
- No new fine id. No replacement for full QC.
- CC clicks the final submission confirmation (Submit / Approve); agents and bots must never click it themselves, even with CC's go-ahead in the conversation. Run this check, report the result, and stop at the ready-to-submit state.
- Portal interaction mechanics, sensitive-field handoff, and portal-specific quirks: [`../references/submission-portal.md`](../references/submission-portal.md).

## Inputs

- Target journal, the current target-journal format copy (or the master when the journal needs no separate format copy), and the submission package folder (`ref\submission-<short>/`).
- The journal's latest checklist and author instructions. If the checklist is missing or unclear, ask CC; do not assume journal requirements.
- The portal review state: if the portal offers **View Submission** (it downloads the assembled PDF into the Downloads folder or the configured download path; open and inspect that downloaded PDF) and/or other checking options (for example **View Reference Checking Results**), inspect them. Some portals (for example Frontiers) provide no assembled preview PDF, only a Preview / confirmation page: inspect that page field by field against the manuscript and upload files, and state in the report that no preview PDF was available.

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
5. **Disclaimers / not-done sentences.** Follow AL-5 (`05_manuscript/qc/anti-leak-placeholders.md`, `06_review/qc/disclaimer-comment-only.md`): process-negation and not-done statements, interpretation hedges such as “cannot be interpreted as”, and CYA wording. On every run, list each hit verbatim with its location (file, section or paragraph, table or figure) and classify it as a required statement (for example funding, COI, ethics, data availability), a Methods/Limitations process negation, an interpretation hedge, or an empirical negative finding. Do not compress this into a single PASS.
6. **Submission files.** Check the title page and the journal-required checklist. Author names, order, affiliations, emails, and ORCID must match the manuscript. Each figure and table must match its in-text citation, number, legend or caption, and uploaded file. Cover letter, required statements, and supplementary material must follow the journal checklist. If the checklist is missing, ask CC; do not assume.
7. **Portal fields.** Compare the submission system's author and manuscript fields with the manuscript title page and metadata: journal/section, article type, title, running title, keywords, author names and order, name spelling and case, corresponding author, affiliation and department, emails/ORCID, CRediT contributions, scope statement, abstract, methods, figures, and statements. CRediT must follow the manuscript's Author contributions text; do not infer or assign per-author roles, and if the manuscript uses a generic author-contribution statement, ask CC rather than inventing a mapping. When the portal pre-selects handling editors or requires at least one, leave the system default; do not add reviewer suggestions or other optional fields by default. Do not fill missing institutional emails or other unknown data yourself. Compare system-generated Ethics, Data availability, Funding, COI, and AI disclosure statements with the manuscript and list differences for CC to confirm.
8. **Portal preview.** Review the downloaded View Submission PDF and any other checking results against the uploaded files and metadata. If the portal has no View Submission PDF (for example Frontiers), review the Preview / confirmation page field by field and record that no preview PDF was available; never claim a PDF was inspected.
9. **Uploaded version match.** Verify that every uploaded file matches the current target-journal format copy (hash or size), and that the format copy mirrors the current master. If the master or the format copy changed after upload, stop, report it, and have the upload refreshed and the quick QC rerun before submission.
10. **Submission file names.** Check the file name of every upload file in the submission folder and every name shown in the portal upload list or preview. Fail on: leading or trailing spaces; internal or repeated spaces; space before the extension (for example `Figure 1 .tif`); non-ASCII or full-width characters; temporary or duplicate suffixes (`(1)`, `copy`, `final`, `副本`, `~$`); an extension inconsistent with the file format. The name must match in-text numbering (for example `Figure1.tif`, `Additional file 1.docx`) and the clean manuscript docx and PDF must share one stem. The portal's displayed name and size must match the local file; when they differ, rename locally (content unchanged), delete the old portal entry, re-upload that file, and confirm the displayed name. Upload files stay flat in the submission folder root; figures do not sit in a subfolder. `check_submission_hygiene.py` reports file-name issues separately; record the file-name table in the report.
11. **Author phone and address fields.** In the portal, every author Phone field uses the institutional public phone of the corresponding author's affiliation (the hospital or department switchboard published on the institution's official page), not a personal mobile number; authors in the same institution share the same number. Keep the value traceable to an official public source, store it in the project's submission metadata file as `Phone (institutional)`, and compare the portal field with it. When the person's `人员.xlsx` `工作单` row has a `投稿电话` value, record or take the number from that column and flag any disagreement with the portal field. Country/region fields default to China unless CC says otherwise. Do not invent a phone number; if none can be verified, ask CC.

## Reporting

- Write the report as `presubmit_qc_<proj>_<date>.md` with an **Upload-file four checks** table: `文件 | 用语 | 批注 | 修订 | AI | 结论 + 证据`. Give one row per upload file, with the matched wording or chat text and location, comment or annotation counts, revision and metadata counts or values, AI-use status, and a PASS/FAIL conclusion. Add a package-level note for the four-place AI consistency and list excluded tracked or internal files separately.
- Every run must include two mandatory outputs, even when clean: (a) the AI-trace scan result for the four places and upload text, explicitly stating no hits when clean; and (b) the complete low-level disclaimer / not-done sentence list (verbatim text, location, class) from the manuscript and portal text. A one-line PASS for either item is not sufficient. If no preview PDF is available, state that explicitly.
- Report pass or problem per check to the owner; do not pad with pass chatter CC did not ask for.
- Report any problem to the owner (CC) and hand it to `00` (Aitor) for a quick QC check; anything that cannot be confirmed goes to CC. Do not submit while unresolved.
- Only check and report: no body edit, no revision acceptance, no comment change, no final Submit / Approve click.
