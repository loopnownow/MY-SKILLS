# In-library repair (db-fix)

Applies to: remediating defects in a family library already loaded into the DB: unusable entity keys, a split result table, plaintext PHI, a whole table that needs de-ingesting. The hard rules and repair methods come from one 21-library remediation batch; for the single-lab merge see [single-lab-db.md](single-lab-db.md).

## 1 Hard rules

- Touch only the libraries assigned to you; do not touch `verify_db` / `structure_check` / DB-QC standards / other libraries.
- Before writing to a library, `copy` a backup (`backup\<FAM>db.before-fix2-<YYYYMMDD>`) and record sha256 + byte count.
- A repair script is **dry-run** by default: it prints every step and the before/after counts; only `--apply` writes.
- Write with `BEGIN IMMEDIATE … COMMIT` and roll back on error; do not run a bare `executescript` in one pass.
- After a repair, always pass the §3 self-check plus `verify_db --quiet`, and record the result in the QC section of `目录说明.md`.

## 2 Four repair classes

### A Whole-table de-ingest (the table does not belong in the library)

1. Decompress `sheet.blob` from zlib to TSV → compress with `zstd -19` into `__zip\<叶>\<源件名>__<sheet名>.tsv.zst` (`zstd` CLI or python `zstandard`).
2. Read the compressed file back and compare byte by byte + sha256 against the original.
3. Delete `fact` rows, `sheet_dup` edges, and `sheet` rows, and decrement `doc.n_sheets`.
4. Record one row in `meta.external` (columns in [merge-tables.md](merge-tables.md) §6, ledger in three forms).

### B Result table: delete fact rows only, keep the blob

Finished-table criterion: the table name contains `pic/tab/figure/exam/结果`, or it is a mean summary table containing `±` (measured: 25,642 fact rows across 34 finished tables + 4,885 fact rows across 16 ± summary tables). Disposition: `DELETE FROM fact`, keep the blob, `meta.note.sheet_role.<sid>='derived'`.

### C Rebuild or drop entity

- With a reliable individual key → parse by row + remap with `emap`; set dirty rows to NULL.
- With no reliable key (only a grade label / feature name / group number, and no second column to combine) → `DELETE FROM entity`; `UPDATE fact SET entity_id=NULL`; `meta.entity.dropped = 理由`. **Better to build nothing than to keep something wrong.**

### D PHI pseudonymisation

- Cover only 手机 / 电话 / 身份证 / 邮箱 / 地址 / 姓名; leave other columns untouched.
- Value = `"P" + sha256(salt + 原值)[:12]`; the salt comes from one shared file, kept separately, never in a library and never in a report.
- Empty values / `无` / `-` stay as they are, not rewritten.
- The blob keeps the original (on this machine only); de-identify the blob again before any outward transfer.

## 3 Post-repair self-check

1. `PRAGMA integrity_check` = ok.
2. `Σdoc.n_sheets == COUNT(sheet)`.
3. dup + subset row count == `COUNT(sheet_dup)`.
4. Five orphan groups = 0.
5. `dup_groups = 0`.
6. `fact.entity_id` keys exist 100%.

Then compare once more against the backup: same table set, matching per-table row-content digest, and `meta` gained only the expected keys. Finally `verify_db --quiet`, recording exit / P0 / P1 / P2.

## 4 Machine gates cannot stop semantic faults

All 21 libraries ran `verify_db` at `P0=0 / exit 0`, yet manual QC still found 26 P0s (unusable entity keys, a split result table, plaintext PHI). The machine gate covers only integrity / orphans / counts / ethics (D1–D9, D19); D10–D18 rest entirely on a person. A repair report must state 「人工核过哪些语义项」.

## 5 Pseudonymised ≠ de-identified

In 3 libraries `meta.rule` claims pseudonymisation, and measurement contradicts the claim, which is more dangerous than doing nothing. Trust measurement, not what `meta.rule` says about itself; the PHI column keywords are now machine gate D21 (plaintext PHI at the fact layer).

## 6 Build gate (before writing entity)

Key-usability pre-check: a duplication rate >5%, or key values that are not individual ids → refuse to build entity and raise P0, preventing 「先建错再修」.
