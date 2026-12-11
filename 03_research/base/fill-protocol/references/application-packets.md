# Application packets and intake archiving

Packaging policy shared by ethics applications and grant applications: one file set per funder, packet numbering in review order, received files archived as received, attachment completeness countable.

## One application packet per funder

Template fields differ between funders, so packets cannot be merged into one and split again: the municipal health commission funding-establishment version (docm), the hospital youth startup fund (doc), and the same-title study (ppT) are three field sets, and mixed filling misaligns fields. Create one file set per funder; share common content (protocol, ICF) by pointing at the same file, not by copying it.

When applying for the same project at two levels, write the district or municipal version first (the fullest rationale), then compress it into the hospital-level version; the 400-character abstract, case count and funding figures must agree on both sides, and the start and end dates change with each fund's year. Do not submit the same PDF to two funders.

## Ethics application packet numbering

The number is the review sequence, and the receiving office judges completeness by number:

| No. | File |
|---|---|
| `0-立项申请表.doc` | project initiation |
| `1-初始审查申请表.docx` | initial review |
| `人员信息汇总.xlsx` | staff |
| ICF | informed consent |
| 研究方案 | protocol body |

The number expresses order only, not a version; save revisions in a date-stamped directory instead of overwriting the original number.

## Intake archiving

- Received files land in `ref\refer\incoming-YYYYMMDD\_root\`: archive as received; same-name different versions coexist and are not overwritten.
- Keep revisions and received files in separate directories, so a received file cannot swamp the "latest version".
- CVs and GCP certificates go in separate subfolders numbered per person: `1-姓名/`, `2-姓名/`.

## Approval citable is judged by date cut-off

- An approval letter dated at or after the current cut-off (cut-off included) may be attached to a new application.
- Earlier approval letters move out of the application packet; do not delete them.
- Date unreadable or number unknown → mark `待判`; never guess from the year in the file name (example: reading `SCCIRB2004216` as 2020 from the number is a guess, not evidence).

## Attachment completeness check

Count and check four classes: approval letter, protocol, ICF, other. Fill any missing class; mark a missing item `待补` in the list rather than leaving it blank. State completion as a countable indicator (for example "6 attachments, all four classes present"), not as "completed".

## Procedure

1. List the funders, one file set per funder, and record each one's template fields.
2. Fill the short form first, then the body; the abstract is fixed at 400 characters and follows: objective → population/intervention → primary outcome → expected deliverables.
3. Four slots are always written: 3–4 study objectives, 3 innovation points, numbered study content, and technical difficulties mapped one to one with the study content; write the rationale as current state → gap → why now.
4. Run the attachment completeness check and mark missing items `待补`.
5. Order the ethics packet by `0-` / `1-` numbering, and number staff material per person.
6. Keep received files and revisions in separate directories; state completion as a countable indicator.

## Cautions

- Mixing the field sets of two funders misaligns fields; an extra file is preferable.
- An old approval letter cannot be attached to a new application; an unreadable date is marked `待判` and never guessed from the file-name year.
- When ethics material contains PHI, list file names and paths only, never ICF body text; `raw-*/**/*.txt` may be an OCR sidecar and is not archived as an original.
- Do not invent grant numbers, ethics numbers, or approval dates; when they are absent, leave the field blank and mark it `待补`.
- State completion as a countable indicator, not as an adjective.
