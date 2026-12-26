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

1. **Unaccepted revisions and comments.** The submission manuscript must carry no unaccepted insertions or deletions and no comments left over. Report only; never Accept All or delete comments.
2. **AI-processing traces.** Model self-references, chat residue, placeholders, Markdown symbols, and the banned patterns already covered by the de-AI checks (`05_manuscript/qc/style-qc`, `ban-terms.yaml`).
3. **Disclaimers.** Follow existing AL-5 (`05_manuscript/qc/anti-leak-placeholders.md`, `06_review/qc/disclaimer-comment-only.md`): disclaimer and not-done statements, and wording such as “cannot be interpreted as”.
4. **Submission files.** Check the title page and the journal-required checklist. Author names, order, affiliations, emails, and ORCID must match the manuscript. Each figure and table must match its in-text citation, number, legend or caption, and uploaded file. Cover letter, required statements, and supplementary material must follow the journal checklist. If the checklist is missing, ask CC; do not assume.
5. **Portal preview.** Review the downloaded View Submission PDF and any other checking results against the uploaded files and metadata.

## Reporting

- Report pass or problem per check to the owner; do not pad with pass chatter CC did not ask for.
- Report any problem to the owner (CC) and hand it to `00` (Aitor) for a quick QC check; anything that cannot be confirmed goes to CC. Do not submit while unresolved.
- Only check and report: no body edit, no revision acceptance, no comment change, no final Submit / Approve click.
