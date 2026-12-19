---
name: "db-library"
domain: "02_data-processing"
trigger: ["散表", "合并", "去重", "_PHI", "SQLite", "入库", "台账", "REVOKED", "压缩档", "__zip", "解档", "家族库", "叶说明", "单库", "6t", "修库", "verify_db"]
inputs: ["loose_tables", "family_tree", "share_archives"]
outputs: ["merged_workbook", "family_db", "move_ledger", "archive_map"]
quality_control: "three-layer dedupe; sha256 ledger; row conservation; live leaf four-file set; __zip hierarchy ≤2; structure_check all gates PASS; verify_db P0=0"
owner: "02_data-processing/base/db-library/MODULE.md"
---

trigger is documentation only; not independently discoverable.

# Loose tables → merged workbook / family SQLite library

Contract only for db-library: scope, phases, bans, verification, and pointers. Recipes live in
[references/merge-tables.md](references/merge-tables.md) (loose-table merge), [references/build-db.md](references/build-db.md) (building a library),
[references/single-lab-db.md](references/single-lab-db.md) (single-lab merge and core-6t), [references/db-fix.md](references/db-fix.md) (in-library repair), [references/load-pipeline.md](references/load-pipeline.md) (contract-driven build), [references/precheck.md](references/precheck.md) (pre-build self-check), [references/leaf-and-align.md](references/leaf-and-align.md) (leaf four-file set and lab alignment).
Path / ledger / gate rules live in `{RULES}\database\db-library-layout.md` (「家族桶落点」「家族库 `_PHI`」「散表归并与表格入库」「台账落点」); the build contract lives in `{RULES}\database\db-build-contract.md`. Do not restate them here.

## Scope

| In | Out |
|---|---|
| family-root / leaf-root loose-table inventory (file count, rows, columns, sha256, version cluster) | clinical base-table cleaning standards (header conventions, missing-value policy) → `clean-data` |
| three-type decision: isomorphic vertical union / one workbook, many sheets / one file, rename only | statistics, modeling, figures → `stats-analysis` / `model-evaluation` / `plot-figures` |
| three-layer dedupe (file sha → whole-table duplicate or subset → row / entity) | imaging DICOM / NIfTI handling → `preprocess-imaging` |
| merge into `<项目名>_merged_YYYYMMDD.xlsx` (load middleware by default / named delivery, not landing in the leaf root) | loading an original archive (`_PHI` holds the library + readme + rebuildable preview; archives always go to `__zip`) |
| create `<family>\_PHI\<family>db` + `目录说明.md`; the leaf's live four-file set (`<slug>db` / live workbook / `map.csv` / `目录说明.md`) | loading in-archive **non-table** items (they stay with the archive in `__zip`) |
| single-lab merge (multiple family libraries → 1 library, core-6t structure) and in-library repair (entity / result tables / PHI remediation); the single-lab switch gate changed in the same batch | switching the library first and adding the gate later (bypassing the gate); semantic judgement inside a library replacing manual QC |
| archive into `<family>\__zip\<leaf>\`; in-archive tables unpacked and loaded; the unpack tree checked then moved to `{DEL}` | changing the **semantics** of `_diseases.csv` / `_index.csv` (register facts only, in the existing format) |
| in-leaf non-table raw packed per unit and collected into `__zip\<leaf>\` | deleting originals (deletion is banned; move to `{DEL}` only) |
| originals → `{DEL}\_by-function\<batch>\originals\<code>\<family>\<leaf>\` + `*-MOVED-*.tsv` |  |

## Phases

1. **P0 inventory**: read-only scan of the target leaf / family root: table listing (xlsx/xls/csv), bytes, rows and columns per sheet, sha256, name version cluster, mtime bucket.
2. **P1 decision**: set the handling type per project; pre-judge the three-layer dedupe; list the 「需开表核对」 items (version clusters, suspected duplicates).
3. **P2 build (dry-run)**: write `out/` only, do not touch `_DataBase`; show the user the listing / sample first.
4. **P3 verify**: row conservation, unique keys, missingness inventory, sha256 at 100%, `PRAGMA integrity_check`, sampled queries; for in-archive tables additionally check that the 「档名 + 成员」 mapping is traceable.
5. **P4 write**: the library lands in `<family>\_PHI\<family>db`; archives move to `__zip\<leaf>\` (the original archive does not enter `_PHI` and does not stay in the leaf); the unpack tree is checked and then moved to `{DEL}`; originals move to `{DEL}\...\originals\<code>\<family>\<leaf>\` + ledger; the leaf closes out to the four-file set and `目录说明.md` records the archive→table mapping; `_index.csv` note.
6. **P5 closeout**: `cd {doc_root} && python -B test/structure_check.py` all gates PASS; batch report `<batch>-REPORT.md`.

## Contract-driven build (parallel to P0–P5)

This runs parallel to the "P0–P5 batch merge" above and is not merged with it: that flow loads a batch of tables into one library, this one builds a standard library from zero. Hard constraints live only in `{RULES}\database\db-build-contract.md`; criteria are in `{RULES}\database\db-gates.md` D93–D99 (not yet mechanized / report-only).

| Stage | Artifact | Checkpoint |
|---|---|---|
| 0 contract | `map.csv` (13 columns), `qc_codes.tsv`, `schema.sql` | all three present before any table may be built |
| 1 empty library | `newdb.py` generates from `schema.sql`, does not copy an existing library | an empty library's `gates` may show only 「无数据」-type notices |
| 2 source registration | one `src` row per source + sha256 | Σ`src.rows` matches the source file row count |
| 3 identity | `id` / `id_number`, 姓名 enters only `id.name` | 9-segment placeholders are not judged as conflicts |
| 4 cleaning | column-name normalization, header concatenation, units externalized, enums in English | everything goes into `map.csv`, semantics unchanged |
| 5 backfill | column-group order in eight groups, every cell writes `src_id` + `src_row` | dry-run counts → review → apply |
| 6 closeout | `fix_sha` + `gates` all green | D96 count conservation (not yet mechanized) |

Detailed steps in `references/load-pipeline.md`. The directory contract is contract 10 of `{RULES}\database\db-build-contract.md`.

## Gates (verify_db / single-lab merge / 目录说明 QC)

**verify_db severity grading**: output `[P<级>][FAIL|WARN|INFO][D<号>] msg`, summary line `== 结果 == P0=.. P1=.. P2=..`, `exit 1` only when `P0 > 0`. Severity mapping: D1/D2/D3/D5 → P0, D4/D6/D7 → P1, D8/D9 → P2; ethics entering the DB (D19) → P0; D20 header consistency, D21 plaintext PHI at the fact layer, and D22 role are newly added gates. D10–D18 are semantic items (whether an entity key is usable, whether a result table was split, whether PHI is really de-identified); machine gates cannot judge them, so a person must pass them and leave evidence.

**目录说明 QC section**: every library's `_PHI` root `目录说明.md` always contains `## QC`: date / standard / conclusion / not-passed items / `- PHI：` / impact / next check date / detail report path; `- PHI：` sits on its own line, which makes machine scanning easy.

**Single-lab switch gate**: before merging multiple family libraries into 1 library (core-6t), four places must change in the same batch: (1) the RULES 「1+N：一库一工程」 clause (one library per family) in `{RULES}\database\db-library-layout.md`; (2) `structure_check.py` S25–S27; (3) this skill's build-db contract; (4) `verify_db.py` D1–D22 + core-6t layout recognition. Switching the library without changing all four in the same batch = bypassing the gate. The plan and 7 steps are in [references/single-lab-db.md](references/single-lab-db.md).

**Build gate**: run the key-usability pre-check before writing `entity`. A key duplication rate >5%, or key values that are only grade labels / feature names / group numbers rather than individual ids → refuse to build entity and raise P0, avoiding 「先建错再修」.

## Unpack → load → move the archive to `__zip` → move the unpack tree to `{DEL}` → record the archive → table mapping

A compressed archive is a **data source**, not an object inside the library: the original archive stays only in `__zip`, only in-archive tables are loaded, and the unpack tree is not kept in `_DataBase`.

1. **Unpack**: extract the archive into `{DEL}\_by-function\<batch>\staging\_unpack\<leaf>\` (no in-place unpacking, no unpacking into `_DataBase`).
2. **Load**: in-archive tables load under the same three-layer dedupe as loose tables; `doc.rel_path` = the archive's relative path under `_DataBase` + `/<成员>` (for example `PHT/__zip/lmd_PHT.7z/PHT-data.xlsx`; a thesis archive's target landing is `__zip/thesis/<slug>/...` (the live layout may still show `_thesis` before re-attachment, the entities not yet moved)); in-archive **non-table** items are not loaded.
3. **Move the archive to `__zip`**: the original archive → `<family>\__zip\<leaf>\` (ordinary leaves are ≤2 levels from `__zip`); the target landing for a thesis / postdoc / report-deck original is `<family>\__zip\thesis\<slug>\<文件>` (the thesis branch is the hierarchy exception; do not create `_thesis`; physical re-attachment awaits a separate explicit naming); ethics material does not enter `_DataBase` (see Bans).
4. **Move the unpack tree to `{DEL}`**: after every file in the unpack tree is checked by sha256 against the in-archive member listing at 100%, move the whole tree to `{DEL}\_by-function\<batch>\unpack\`; no unpacked copy may stay at any level of `_DataBase`.
5. **Record the archive**: the ledger records rows separately by kind: `kind=archive` (archive → `__zip`), `kind=table` (in-archive table → `originals\<code>\<family>\__zip\<档相对路径>\`); skipped items (same sha inside the library / two archives duplicating each other) go into a separate skip listing; the readme records the 「档 → 表」 mapping and the skip reasons.
6. **Table mapping**: use `doc.rel_path` to look back up the archive name + member; the `__zip` root `目录说明.md` records the archive listing (sublevel / item count / MiB), and the leaf readme records not-loaded exceptions.

Non-table raw files inside a leaf (images / documents / original records) are packed per **unit** and collected: `<PREFIX>__<leaf>__<unit>-raw-<YYYY-MM-DD>.tar.zst` → `__zip\<leaf>\` (no whole-leaf mega archive); after a per-file sha256 check the originals move to `{DEL}`, and the readme records 「raw → 档」.

## skipped, archive retirement, and content dedupe under the 5t convention

The following practices are written for the live db5t (the family library keeps no dict; sub-libraries use `clin` / `_modules_<mod>` / `qc` and so on, with no padding for empty slots). A slim register or a blob-library skeleton must not replace the live skeleton; freeze an old library for core-6t read-only reconciliation, and do not build anew on the old skeleton.

- **`skipped` is only for the size gate or an empty table**: the load status (5t records it in `src` or the load ledger; a frozen old library that still shows `doc.status` behaves the same) is marked `skipped` only when that table enters no blob because of the size gate (for example >2 MiB) or because it is empty, and the note must state the criterion and the traceback convention. It must not be a parking spot for 「暂不处理」 (with `{RULES}\core\skills.md` §6: a skip is not a bypass).
- **Traceable**: once an original enters an archive, its path may no longer open directly; it must resolve to 「哪只档 + 档内哪个成员」. Measure this by the basename match rate between member names in the archive sidecar listing (`.files.txt`) and `src.rel_path` (or `doc.rel_path` for an old-library compatibility view). Archive verification has three states: member bytes equal the recorded sha256 / a large archive is not decoded / a same-name ambiguity left unassigned stays blank. Member names resolve through three levels: 「全名 → 后缀 → 唯一 basename」; several same-name members must be judged ambiguous and left blank, never guessed.
- **Archive retirement order is fixed**: mark dependencies first → then move bytes → then update the ledger in the same batch. The reverse order leaves dangling pointers, and 「sha256 ok」 becomes a false green. Before moving an archive, count by archive group who still points at it; if there are references, change the status first, then move. Retirement is not deletion: the whole archive goes to `{DEL}`, keeping the relative path + sha256 ledger; the content fingerprint still proves 「曾是什么」, only the bytes are no longer in `__zip`.
- **`archive-moved` is a status, not a new path**: do not rewrite the archive field into a `{DEL}` absolute path (this violates 「禁活指针指 `{DEL}`」). Size accounting must go into the readme and the index note, otherwise the next sweep treats 「缺档」 as an incident. Before retiring, confirm no in-library blob depends on that archive; the listing file must move together with the archive. If one batch changes both the index and moves archives, back up the index original into the batch folder first and record its sha256.
- **L2 content dedupe**: file-level sha256 catches only the same bytes, not 「同一张表存了两个文件」. Content level must compare normalized headers + row-hash multisets. Empty strings in a dedupe marker count as null; `status='new'` and not yet loaded is neither a duplicate nor a load. Same-name files with different sha may be different versions (keep them); record an edge only for a fully identical table or a proper subset. Group first by a cheap signature (dimensions, without reading cells), and run full L2 only inside groups where 「签名相同且 sha 不同」. Name signals (`copy/`, `old/`, a copy suffix) are candidates only, not a conclusion. `--apply` writes dedupe edges + notes only, and the ledger is append-only. Whether dedupe is finished is judged from fingerprint grouping and a recomputed table-level signature, not from self-reported fields inside the library.
- **After changing a library, regenerate the readme and preview**, otherwise the page numbers are old accounts. The preview page convention matches `{RULES}\database\db-library-layout.md`「家族库 `_PHI`」. After deleting rows, `VACUUM` is mandatory, otherwise free pages inflate the library. For an empty library, do not build a fake one: record one line, move the empty shell to `{DEL}`, and leave a pointer in the readme.
- If the schema gate is a subset criterion: add the allowed schema set before dropping a table; the reverse order makes the whole batch red. Changing the schema must happen in the same batch as the gate change.

## Bans

- Never concatenate while skipping dedupe; never use mtime as the newness or dedupe criterion (migration refreshes mtime).
- Never re-sort an ingested table: at ingest the rows are sorted once by 「姓名」 (pinyin collation, ties by the patient key) and that order is then frozen; after ingest no sample is moved. A later addition appends at the end, and sorting is a display-only step on a copy. Record `row_order = 「姓名」 order, frozen at ingest` in the readme so a later writer does not sort.
- Never overwrite / delete a source file; originals only move to `{DEL}` with an sha256 ledger.
- Never load an original archive into the DB; an archive does not enter `_PHI` and does not stay in the leaf, it always goes to `<family>\__zip\<leaf>\`.
- Never unpack in place: unpack only into `{DEL}` staging, then move the whole tree to `{DEL}` after the check, leaving no unpacked copy in `_DataBase`.
- No loose table / archive may stay in a leaf: after loading, the leaf's live four-file set is `<slug>db`, `<slug>.xlsx`, `map.csv`, `目录说明.md`. Library preview pages and `DB-QC-OVERVIEW.html` are not resident in `{RAW}` since 2026-12-19; they were moved to `{DEL}\_DataBase\` and must not be regenerated into the live library; a not-loaded exception (PHI roster, template, unparsable item) stays in the leaf with the reason stated in the readme, and no extra copy is kept.
- Ordinary leaf hierarchy under `__zip` is ≤2: `__zip\<leaf>\<文件>`; level 1 holds only `<leaf>/` and `目录说明.md` (a family with no leaf may use `__zip\<family>/`, which must be registered as an exception). The thesis branch is the exception at `__zip\thesis\<slug>\<文件>`; do not create `_thesis`. Ethics material does not land in `_DataBase`.
- Never flow items from `_DataBase` back into the project tree (the user convention: no backflow).
- Without an explicit naming in the current round, never write to `_DataBase` (the master write gate); when unsure, stop and ask first.
- Never switch the library first and add the gate later: the four gates of a single-lab merge / 6t structure switch must change in the same batch (see "Single-lab switch gate").
- Never leave the `sqlite_stat1` generated by `ANALYZE` inside a library (`verify_db` D2 judges it an extra schema table); if statistics are really needed, `DROP` and `VACUUM` right after use.
- Never force `person_id` / `entity` in just so that 「每行都有唯一标识」: with no reliable individual key, build nothing (set NULL + record the reason).
- Originals de-ingested and archived need two copies on separate disks; plaintext PHI kept in an in-library blob must be de-identified again before any outward transfer (pseudonymised ≠ de-identified).
- When a manual check finds 「台账 dst 不存在」: gather evidence first (recycle bin → local frozen snapshot → whole-disk landing), ask the owner before acting; write `REVOKED-*.tsv` only after confirming the purge, and never restore or delete silently.
- No table may be built before the contracts are complete, and no ALTER may run without a dict row: see `{RULES}\database\db-build-contract.md` contract 1, law 4.
- Chinese mappings and conversion factors do not enter `dict` / `qc` (CJK is allowed only in extract-related tables, gate D105): see `{RULES}\database\db-build-contract.md` law 1.

## Failure modes (measured this round)

| Symptom | Cause | Handling |
|---|---|---|
| a source file 「漏读」 | the filename contains invisible characters such as U+00A0 | normalize with `norm()` before matching |
| too many rows after merging / a header treated as data | one table concatenates several segments, repeated header rows | header-driven segmentation; build a mapping on a header row, drop repeated header rows |
| 年龄 / 性别 in the wrong column | segments 2 and 3 have two columns swapped against the header | detect the swap per segment and unify to `COLS` |
| the header sits on row 3, leaving an empty row | a note row shifts the row number | `write_sheet` uses `r0=1` |
| xlrd errors but the file is only a few dozen bytes | a TSV disguised as `.xls` | text fallback (parse by tab) |
| a year table reads as garbage | a GBK-encoded `.XLS` | explicit encoding fallback |
| a wide table blows up fact | numeric share of header cells > 0.6 (spectra / matrices) | store the sheet blob only, not into fact |
| the same sheet repeated across several files | a version cluster saved separately | L2 records a `sheet_dup` edge only, without a second blob |
| D2 reports 「schema 额外表」 | a manual `ANALYZE` generated `sqlite_stat1` | `DROP TABLE sqlite_stat1`, then a second `VACUUM` |
| `cannot modify doc because it is a view` | in a 6t library `doc` / `sheet` are read-only compatibility views | write `src/item/val/person/person_key` directly, following the `db_core._ingest_sheet` semantics |
| `UNIQUE constraint failed` (person_key primary key) | `(id_type, id_value)` is globally unique across projects, but the lookup was per project scope | build the cache as a global `_pk_cache[(kind, kn)]` |
| instrument tables judged for de-ingest, including PHI clinical tables | the instrument signature included `#1..#8` placeholder columns | the signature takes instrument-specific columns only; after dropping the placeholder columns, 123 hits / 0 false positives |
| an instrument table's row count will not reconcile | 30–88 metadata rows precede the blob, so `nrow + 1` is not the TSV row count | reconcile by sha256 only, never infer from row count |
| an empty directory rebuilt as a library | a placeholder note where sqlite never existed | do not build a fake library; move the placeholder note to `{DEL}`, do not carry it into the family `_PHI` |

## Verification checklist

- [ ] row conservation: source rows (after dedupe) = merged rows; every difference has a per-row reason
- [ ] keys unique / missingness inventory has numbers (姓名, 性别, 年龄, 部位…)
- [ ] all original sha256 checks pass, ledger row count = number of items moved
- [ ] library: `PRAGMA integrity_check` ok; table count / fact / entity match the report; sampled queries reproduce known values
- [ ] four single-lab migration verifications: `src` and `sheet` 1:1; blob SHA1 identical; every table's `(row_ix, item, num, text)` multiset differs by 0; compatibility-view counts match the old tables
- [ ] 6 self-checks after a repair: `integrity_check` ok, `Σdoc.n_sheets == COUNT(sheet)`, dup + subset row count = `COUNT(sheet_dup)`, five orphan groups = 0, `dup_groups = 0`, `fact.entity_id` keys 100%
- [ ] no `sqlite_stat1` and no ethics table in the library (D19); the exit / P0 / P1 / P2 of `verify_db --quiet` are recorded in the QC section of `目录说明.md`
- [ ] the leaf's live four-file set (library / workbook / `map.csv` / `目录说明.md`); not-loaded exceptions are stated in a fixed readme section (machine-decidable)
- [ ] no archive in the leaf: no compressed archive at depth≥2 in the family bucket, compressed archives only in `__zip`
- [ ] ordinary leaf hierarchy under `__zip` is ≤2 (`__zip\<leaf>\<文件>`); the thesis branch allows `__zip\thesis\<slug>\<文件>`; level 1 has no `ethics` / `raw` subfolder, and `_thesis` is not created again
- [ ] ledger numbers align: `doc.rel_path` ↔ the ledger aligned row by row, an in-archive table carries the archive name + member; the `__zip` root `目录说明.md` item counts / MiB match the actual disk
- [ ] the appended `目录说明.md` section holds the convention, recomputed file count / size, library path, ledger pointer
- [ ] the `_index.csv` note appends date + landing, leaving no dangling `→` path
- [ ] `structure_check.py` all gates PASS
