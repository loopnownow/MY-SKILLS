# Clinical data lookup: stable keys first

Companion to [`../MODULE.md`](../MODULE.md) step 4 (ID pass) and to [`main-workbook-format.md`](main-workbook-format.md) section 1 (source layer).

One job: the cohort is already in `cln`, a variable is still missing. Which file holds it, and how is the link proven before a single cell is written.

## 1 Key ladder (strongest first)

| Rank | Key | Lives in | Level |
|---|---|---|---|
| 1 | `StudyUid` (DICOM StudyInstanceUID) | source export `StudyUid`, DICOM header, family identity map `study_uid` | study |
| 2 | accession / check number | URP export `AccessionNumber`, family identity map `imaging_no` | study |
| 3 | inpatient / outpatient / pathology number | clinical registration table, family identity map | patient |
| 4 | project pseudonym (`Patient_ID`, `sample_id`) | the analysis workbook, family identity map `sample_no` | patient |
| 5 | name, pinyin, sex, age, dates | any table | **never a key** |

- A study key (rank 1-2) decides row membership; a patient key (rank 3-4) decides patient membership.
- A patient-level value (pathology, IHC, molecular) may be carried from one study of that patient to another, but only after the patient link is proven with a rank 1-4 key.
- Rank 5 is a veto only: it can reject a match, it never makes one.

## 2 Before reporting a source as not found

1. Read the target header and list the keys it actually carries. Do not assume from the file name.
2. List the keys each candidate source carries.
3. Intersect the key sets. That intersection is the cohort proof. Identical headers, identical value style, and a promising file name prove nothing.
4. Pull values only from the intersected rows, then re-check sex, age, and dates as a veto.
5. No shared key: report which key is missing and ask the owner for an export that carries one. Never substitute names, dates, or a folder.
6. Repair key integrity first: a key truncated at a fixed length, zero-stripped, or suffixed (`_1`) cannot be intersected, and broken keys prove nothing.

## 3 Anti-patterns (each cost a search round)

- Joining on name / pinyin / age / sex / date: collides on common names, silently yields not-found for the rest, and mis-fills when it does hit.
- Trusting the file name or the folder: a file whose name says raw data, parked inside a cohort's `ref\data`, can belong to another centre.
- Reading ID shape as a cohort marker: two numbering conventions (8-digit, 10-digit) can be one centre's old and new series.
- Declaring a variable absent after name-based attempts: that is a key problem, not a data problem.
- Matching against a truncated key, then concluding the cohorts differ.

## 4 Identity lookup is two steps

Pseudonym to identity: first `sample_id` to check number in the family identity map (`phi_map`), then the check number to the `id` table. Identity fields stay in that protected layer; replies, ledgers, and downstream files carry `Patient_ID` / `sample_id` / `patient_hash` only.

## 5 Every fill leaves a receipt

Backup with sha256 before writing; a per-cell ledger (row, id, column, old, new, source key, rule); a written reason for every cell left empty. No source is a recorded finding, not a silent blank.

