# Ethics approval letters and section-level retrieval

Form fill retrieves from `{lib_root}\_ethics\sections\` (field pointer + short quote); when the short quote is not enough, go back to `extract\briefs\`. When the two conflict, briefs wins. Approval-letter PDFs, filled protocol or informed-consent body text, full briefs and historical short quotes do not enter this skill. The cross-skill path and index column contract is in `{RULES}\library\library-taxonomy.md` §3.

## Approval letter paths and index

- Path: `ethics\approvals\<L1>\<L2>\<approval_id>_<year>_<slug>.pdf`. `year`: the approval date year > the year inside the approval number > `NOYEAR`. A photo converted to PDF adds `-photo` to the slug. Certificates beside the source download may share the folder, and **no separate index row is opened**.
- `approval_id` normalization: spaces become `-`; when genuinely missing, `NOID` or `<prefix>-<year>-NOID`.
- The compressed copy is the current approval letter; the uncompressed original sits in `approvals\_originals\<L1>\<L2>\` under the same name. `approvals-index.xlsx` **registers compressed copies only**. A different hash between compressed copy and original is normal.
- Index, 19 columns: `seq, l1, l2, approval_id, id_year, approval_date, valid_until, project_title, institution, file_name, rel_path, pages, size_kb, sha256, archive_name, original_name_zh, id_source, needs_owner, note`.
- `valid_until`: when the approval letter does not state it, write `NOEXP` explicitly (this separates 「没有」 from 「还没做」). An OCR candidate is only used to fill a blank after human confirmation; it never overwrites. For a scan with no text layer, keep `NOEXP` until confirmed.
- `needs_owner` values: `l2_unmapped` / `l2_unmapped_confirmed` / `approval_date_missing` / `year_missing` / `metadata_missing` / `id_obscured`; empty = already adjudicated. `valid_until_missing` is no longer used.
- An initial approval and a periodic continuing review are different files (they may share an approval number with different year/slug); do not treat them as one item and dedupe one away.
- The approval number and the application receipt number may differ by a suffix; the manuscript and the index follow the approval letter, and record the difference in `note` only.

## Extraction layer and section view

The extraction layer is regenerable; do not hand-edit the body: `extract\briefs\` (one document, one segment, the SSOT), `doc-role.tsv` (ledger SSOT), `held-out.tsv` (blank template / no slot / missing sidecar, not used for short quotes), `phrases\` (cross-file deduped short sentences; English informed consent does not enter the Chinese short-quote library). Keep phrases under `ethics\extract\`; they do not enter the public skill repo.

Section view `sections\`: protocol detail pages, informed-consent detail pages, other coarse pages. Four blocks per page: field, fill points (pointer to this skill, do not copy skill body text), historical wording (short quotes, merged across projects), 待补 (inventing is forbidden). `sections\index.csv` uses `needs_owner` to mark whether examples are sufficient (empty = sufficient, `thin` = few examples, `no_example` = 0 examples).

## Procedure

1. Assign document roles before extracting: protocol / initial review form / informed consent / consent waiver / follow-up, amendment, preliminary review (do not train together with the first protocol version) / CV and roster declaration (not extracted by default).
2. The rebuild order is fixed and dry-run by default: briefs first, then sections. Move an old brief to `{DEL}` first; do not delete it. An incremental run changes only the matched rows.
3. An old binary document with no text sidecar is neither parsed nor invented; record it in held-out.
4. Short quotes come only from protocol / informed consent / consent waiver. Application-form checkboxes are too noisy: they enter the other group as a field list only and are not used as short quotes.
5. Script path pointers (the authoritative copies should live in MY-CODES): `ethics\extract\build_ethics_briefs.py`, `build_ethics_sections.py`, `apply_valid_until.py`.

## Cautions

- An approval-letter PDF is evidence only; never send approval-letter OCR output into phrases. Original filled application material does not land in `sections\`.
- De-identify when generating briefs; a section short quote is judged again, and any paragraph matching a phone number, ID number or outpatient/inpatient number pattern is dropped whole (no residual sentence). Do not write identifiers, approval numbers, or project titles into skill body text.
- A blank, unrevised template does not enter extraction. The official blank form is the template seat's call.
