# Submission portal mechanics (00 reference)

Scope: how to fill and check journal submission portals without violating lab gates. Use with [`../workflows/pre-submit-qc.md`](../workflows/pre-submit-qc.md). Hard rules remain in `{RULES}\My rule.md` and `{RULES}\core\execution.md`.

## Global gates

- CC clicks the final Submit / Approve. Agents and bots must never click it themselves, even with CC's go-ahead in the conversation; stop at the ready-to-submit state.
- Never type passwords or bypass login or captcha. If the session expires or a captcha or payment page appears, hand the browser to CC (for example with `browser_handoff`). Never copy phone, address, ID, or other PII from internal personnel tables into the portal or chat; P1 applies.
- Payment and billing fields (invoice recipient, billing phone, fee acknowledgement checkboxes) belong to CC. Never tick the article-processing-fee acknowledgement or pay on CC's behalf, even when the portal marks that acknowledgement as a required field; if it blocks progress, stop and hand off to CC.
- Keep all portal upload files — tracked manuscript, clean manuscript, cover letters, supplementary files, and figure files — flat directly in `ref\submission-<short>\submission\`, or in the matching `revision-<n>\` for a revision. Do not place upload files in the `submission-<short>` root, and do not use a `figs/` or `figures/` subfolder as the upload source. Upload directly from that round's `submission\` or `revision-<n>\`: never create temporary upload copies and never stage files in another project, Downloads, desktop, or a temporary folder. If the OS file dialog opens at a stale path, navigate to the current submission folder and verify the path, selected filename, and pointer/focus before uploading.

## Portal field checks

- Compare portal fields with the manuscript title page and metadata: author order, name spelling and case, corresponding author, affiliations and department, emails/ORCID, CRediT, title, running title, keywords, scope statement, abstract, methods, figures, and statements.
- CRediT: use the manuscript's Author contributions text. Do not infer or assign roles from nothing. If the manuscript only says "All authors contributed ..." with no per-author detail, ask CC to confirm the CRediT mapping instead of deciding it yourself.
- Before editing, confirm that the signed-in account is the intended author or corresponding account and identify the live draft ID. A draft may be account-bound: switching accounts can create a new draft and leave the old ID inaccessible. If older and newer draft IDs both exist, record both and continue on the current account's draft. If an author slot is locked to the signed-in account and that account is not the intended author, do not force a change; confirm the intended account with CC.
- Portals may pre-fill the author list from the manuscript. Verify the extracted list, add only missing authors, set the manuscript order and the corresponding author, and confirm the result on the Preview page.
- Author fields are conditional: a Phone or ORCID field may appear only for some authors or not at all. Fill only fields that exist; if a required value has no input, report the gap to CC instead of inventing, substituting, or placing it in another field.
- Institutional affiliation pickers may show the hospital or university but omit a department that appears in the manuscript. If the portal offers an editing path for the selected affiliation, use it to add the missing department; otherwise report the difference to CC. Do not silently accept or invent a department; confirm the final affiliation on the Preview page.
- System-generated statements (Ethics, Data availability, Funding, COI, Generative AI) may differ in wording from the manuscript. Some portals generate them from fixed questions or options and offer no free-text path to the manuscript wording. Record the exact portal text and ask CC to accept or adjust; do not paste the manuscript sentence into an unrelated field.
- When the portal shows a display label separately from the actual filename, the file-name check targets the actual filename and size; a label difference alone is not a name mismatch and does not justify re-uploading.
- Optional suggestions (for example "Add institutional emails") are optional. Report them; never invent an email or another missing value.
- Portal defaults per CC: Country/Region = China; reviewer recommendation fields stay blank (no suggested or excluded reviewers unless CC names them); the handling-editor field stays at the portal default. If the portal pre-selects handling editors and requires at least one, keep the preset instead of clearing it.
- "Generative AI disclosure" is a portal field. For a no-AI submission it displays "No Generative AI was used in the preparation of this manuscript." It is not a manuscript sentence; all four AI-use places must agree.
- Treat the Preview / confirmation page as a form, not a PDF: inspect it field by field.

## Saving and persistence

- After saving a section, wait for the page and section data to finish loading, then refresh or reopen the portal URL and confirm its status is Completed. Do not trust a transient blank or Completed view.
- If a saved field has a related field elsewhere (for example an author contact phone and a billing phone), re-read both after saving; one may update from the other.
- If a value does not persist after save, reopen the section and inspect the stored value; a validation error may remain from an earlier attempt. Some formats fail validation without an obvious cause (for example, a hyphen in a phone field that accepts only 6–14 digits).
- If a click is intercepted by a lingering modal overlay or the page state looks stale, reload the portal page and re-check the saved state before retrying.

## ScholarOne / Sage-style portals

- Account setup may be split across sections. The institution picker, credential creation, and email verification belong to CC; hand off at those points and resume after CC confirms.
- A new submission usually moves through a step wizard (article type and abstract, files, attributes, authors, details and comments, review). Save each step and confirm it is recorded before moving on; the review step collects every step's answers and files before the final Submit.
- The submitting author's ORCID may be required and must be authorized by that author through ORCID; co-author ORCID is usually optional. A co-author who has no portal account may require an account-creation interaction that automation cannot complete; ask CC to perform it and then continue filling the new author record.
- The file-type list on the upload step may have no cover-letter category, while a later details/comments step offers a cover-letter text field and/or file upload. Check the whole wizard before concluding the cover letter cannot be supplied; upload the prepared cover letter from the submission folder root when that field exists.
- Portal-only factual questions (whether this journal was submitted before, whether the work is under consideration or published elsewhere, funding, conflicts of interest, statistics and power calculations, native-English check, null or negative results, third-party submission, special collection, editorial-board membership) may have no sentence in the manuscript to copy. Answer only from the manuscript or confirmed facts; if the answer is unknown or is a personal warranty, record the question and ask CC before saving, never invent an answer.
- Figures, tables, references, and word counts come from the final clean manuscript. Do not carry over counts from an older draft or a rough estimate.
- Files tagged as Research Data may be published openly (for example on Figshare under a CC BY licence) if the paper is accepted. Before using that category for a checklist, ethics approval, or similar document, confirm with CC that the file may be published under that licence.
- After the review step, some portals require opening a generated proof before Submit becomes available. Open it, check the assembled content against the uploaded files, and record that it was viewed. If the PDF viewer cannot be read, an HTML proof can be used for content checking; state which form was inspected. Verify any suspected wording difference against the clean manuscript before calling it an error, because an HTML proof can drop characters at line breaks.

## Frontiers-specific notes

- Frontiers provides no View Submission assembled PDF; use the Preview / confirmation page next to Submit.
- Phone fields accept digits only (6–14 digits). A hyphen can trigger "Please enter a valid phone number with 6 to 14 digits" even when the number is correct.
- Authors: a Phone field may appear only for the account owner or corresponding author; leave it empty for any author without such a field and record the limitation. The billing phone belongs to CC.
- Author Phone fields: use the institutional public phone of the corresponding author's affiliation (the hospital or department switchboard published on the institution's official page), not a personal mobile; authors in one institution share the same value. Keep the source traceable, store it in the project's submission metadata file as `Phone (institutional)`, and never invent a number.
- ORCID may be represented by an external-profile link rather than an editable field. If no input exists, record which authors are linked and which are not; do not invent or substitute an ORCID.
- The Preview page may not display every saved field (for example phone or ORCID). Verify those from the saved form fields and related sections, not from Preview.
- The Payment stage may be required before Preview. Keep the global payment boundary: billing, payment method, and any fee acknowledgement remain CC's; if that step blocks progress, hand off instead of completing it yourself.
- The page may show a submission-quality percentage and suggested actions; report them, but they are not blocking unless they indicate a required field is incomplete.
- Optional institutional email or affiliation suggestions must not lead to invented data.
