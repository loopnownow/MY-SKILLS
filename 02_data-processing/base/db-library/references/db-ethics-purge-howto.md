# DB ethics purge: reusable procedure

**Absorbed:** t2922u keep harvest (extract 1). Scripts park: `{DEL}\_keep-do-not-purge\_by-function\db-ethics-purge-20261113\` (read bodies only).

**Source scripts:** purge_ethics.py + check_after.py (this round read the script bodies only; backup/OTHERSdb content was not opened into the report).
**Policy convention (2026-11-13):** ethics is no longer ingested into a DB: ethics applications, approval letters, informed consents, and review forms must not enter a family library.

## elements
- Target DB: {RAW}\Family\OTHERS\_PHI\OTHERSdb (the instance path for the current round is authoritative)
- Identifying key: project.slug='ethics'
- Cascading tables: doc / sheet / fact (cascaded by project_id / doc_ids)
- Batch landing: {DEL}/_by-function/<batch>/ holds backup/ (whole-DB backup), dump/ (export of deleted rows), and the scripts themselves
- Idempotent: if project.slug='ethics' no longer exists → report and exit 0

## process
1. Create the batch folder backup/ + dump/.
2. Back up the whole DB to backup/ first (record sha256), then export the rows to be deleted into dump/ (for example REMOVED-db-ethics.tsv).
3. Delete project.slug='ethics' and its doc/sheet/fact rows; fix meta; VACUUM.
4. Run check_after.py over a read-only URI: scan the keyword family (伦理/ethics/知情同意/批件/审查申请) across doc.rel_path / project.slug|leaf / sheet.name.
5. Ledger: batch name, sha, row count, date; do not move ethics originals into GitHub or the skill repo.

## cautions
- This procedure touches the index of wrongly ingested ethics material inside a family library. It is not a {DEL} purge, and it is not authorization to delete approval-letter entities.
- Backup files are unique or historical evidence; after landing as keep they stay H2 keep, and must not be dropped into harvested as harvest leftovers.
- Do not expand approval-letter PDFs or informed-consent body text in chat or in reports.
- A live path must not write ethics material back into a family db; the approval-letter SSOT is {lib_root}\ethics\.
