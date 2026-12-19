# Family library SOP (build-db)

Applies to: loading the table data of one / several short codes into a family SQLite library. **Location `<family>\_PHI\<family>db`, one library per family, originals into `{DEL}`** are RULES contracts (`{RULES}\database\db-library-layout.md`「家族库 `_PHI`」); this file covers only schema / algorithm / QA.

## 1 Hard constraints

- Ingest tables only (xlsx / xls / csv); an archive itself is **not loaded** (the original archive goes to `<family>\__zip\<leaf>\`, not into `_PHI`, not kept in the leaf), while **in-archive tables must be unpacked and loaded** (`doc.rel_path` carries the archive name + member); in-archive non-table items are not loaded; the unpack tree is checked per file by sha256 and then moved to `{DEL}` (no in-place unpacking).
- After loading, the leaf's live four-file set (`<slug>db`, `<slug>.xlsx`, `map.csv`, `目录说明.md`; a not-loaded exception states its reason). Do not leave `<slug>-库预览.html` in the leaf; no loose tables / archives may stay.
- Value fidelity is enough: no formulas / styles / column widths / merged cells are stored; the original look is recovered from the `{DEL}` originals.
- The library sits in the same directory as `目录说明.md`; `_PHI` is a `_`-prefixed bucket and takes no part in S23, but `structure_check.py` all gates PASS still runs after a change.
- Several short codes in one family share one library; do not split the library or a subdirectory by short code.

## 2 Schema (identical to the in-service `build_code_db.py`, verbatim)

```sql
CREATE TABLE meta(k TEXT PRIMARY KEY, v TEXT);
CREATE TABLE project(id INTEGER PRIMARY KEY, family TEXT, slug TEXT, leaf TEXT, short_code TEXT);
CREATE TABLE doc(id INTEGER PRIMARY KEY, project_id INTEGER, rel_path TEXT, size INTEGER,
                 sha256 TEXT, mtime TEXT, n_sheets INTEGER, status TEXT, dup_of INTEGER);
CREATE TABLE sheet(id INTEGER PRIMARY KEY, doc_id INTEGER, name TEXT, nrow INTEGER, ncol INTEGER,
                   header TEXT, blob BLOB, is_wide INTEGER, status TEXT, dup_of INTEGER);
CREATE TABLE fact(id INTEGER PRIMARY KEY, sheet_id INTEGER, entity_id INTEGER, row_ix INTEGER,
                  item TEXT, value_num REAL, value_text TEXT);
CREATE TABLE entity(id INTEGER PRIMARY KEY, project_id INTEGER, key_kind TEXT, key_norm TEXT,
                    key_raw TEXT);
CREATE TABLE sheet_dup(id INTEGER PRIMARY KEY, sheet_id INTEGER, dup_sheet_id INTEGER,
                       reason TEXT, kept_bytes INTEGER);
CREATE INDEX ix_fact_sheet ON fact(sheet_id);
CREATE INDEX ix_fact_item ON fact(item, value_num);
CREATE INDEX ix_entity ON entity(project_id, key_norm);
```

- `sheet.blob` = the whole table as `zlib`-compressed TSV (header included); wide tables are stored too, guaranteeing 「有多少数据可查」.
- `sheet.status`: `ingested` / `dup` / `subset`; `sheet_dup.reason` records duplicate or subset, `kept_bytes` records the bytes saved.
- `doc.rel_path` keeps the leaf slug prefix (for example the relative `_DataBase` path in the form `MHE/ly_RI/IR-14-9-29.xlsx`), which makes the source text recoverable.
- For an in-archive table, `doc.rel_path` = **the archive's relative path under `_DataBase` + `/<成员>`**: for example `PHT/__zip/lmd_PHT.7z/PHT-data.xlsx`; a thesis archive's target landing is `__zip/thesis/<slug>/...` (the live layout may still show `_thesis` before re-attachment, the entities not yet moved). This column recovers 「哪张表来自哪个档的哪个成员」.
- The target core-6t structure (7 real tables + 5 read-only compatibility views, `val` primary key `WITHOUT ROWID`) is in [single-lab-db.md](single-lab-db.md); the 21 in-service libraries still use the old schema above, and the two structures must not be mixed before the switch.

## 3 Three-layer dedupe

1. **L1 file level**: identical `sha256(file)` → `doc.status=dup`, not parsed further (0 groups inside ly this round).
2. **L2 whole-table level**: signature = `(normalized header string, row-hash set)`. Identical sets → duplicate table (`sheet_dup.reason=dup`); a proper subset → `subset`. Duplicate / subset tables **store no blob**, only an edge.
3. **L3 row / entity level**: expand fact only when the header is recognized and `ncol ≤ 40`; the entity key uses a whitelist:

```python
IDCOL = re.compile(r"^(医技号|样本编号|样本号|编号|case\s*no\.?|mid|谱图编号|patient(?:_?id)?|id)$", re.I)
```

- A table that misses the whitelist stores the blob only (still queryable as a whole table, just without row-level search).
- Cross-project / cross-leaf entity mappings are **built by hand only**, never auto-joined; the short code is the owner, not the patient master index.

## 4 Table-reading details (pitfalls hit)

- `.xlsx` → `openpyxl` read_only; `.xls` → `xlrd`; `.csv` → `utf-8-sig`, then fall back to `gbk`.
- A TSV disguised as `.xls` (a few dozen bytes, `xlrd` raises `XLRDError`) → fall back to text / tab parsing and record it as a table.
- A GBK-encoded `.XLS` (for example 2011汇总.XLS) → explicit encoding fallback.
- A filename containing U+00A0 → normalize with `norm()` before matching (otherwise the whole file is missed).
- Wide-table test: numeric share of header cells > 0.6 (spectra / integral matrices) → `is_wide=1`, store the blob only, do not expand fact.
- A fully empty table / a single-row note table: store the blob as usual, `status=ingested`.
- Use only the first row of `sheet.blob` as the header: measured, `sheet.header` disagrees with the blob's first row in 228/344; `len(data) > nrow` in 190 tables, 683 extra rows in total (all-empty rows / merge residue), so do not slice by `nrow` directly.
- Do not reconcile instrument tables with `nrow + 1`: 30–88 rows of metadata precede the blob, the row counts do not reconcile, so compare by sha256 only.

## 5 Build commands (draft interface, effective once distilled into CODES)

```bash
python tools/db-library/build_code_db.py --family MHE_AN --code ly            # dry: build out/ only, do not touch the disk
python tools/db-library/build_code_db.py --family MHE_AN --code ly --apply    # + move originals to {DEL}, move archives to __zip, write the ledger
python tools/db-library/build_code_db.py --family MHE_AN --code ly --share-archives  # unpack in-archive tables and load them (G13 pending)
python tools/db-library/build_code_db.py --family MHE_AN --code ly --strict-leaf     # leaf live four-file set gate (G13 pending)
python tools/db-library/build_code_db.py --family MHE_AN --code ly --from-originals  # rebuild from {DEL}/originals
python tools/db-library/verify_db.py --db "D:/MyProjects/_DataBase/MHE_AN/_PHI/MHE_ANdb"
```

`--share-archives` / `--strict-leaf` belong to the pending G13 interface: `tools/db-library/` has neither switch yet, so until they land, follow the manual flow in MODULE.md, "Unpack → load → move the archive to `__zip` → move the unpack tree to `{DEL}` → record the archive → table mapping".

In-service example: the 2026-11-09 one-shot closeout script for 16 families, `build_family_db.py` (a batch script, not a long-term pointer; `SPEC` / `CODE` are hard-coded constants, `--dry` by default / `--apply` writes to disk; archive dst = `<fam>\__zip\<leaf>\<档名>`, original dst = `originals\<code>\<family>\<leaf>\`, ledger `<fam>-MOVED-20261109.tsv`, `kind` = `table` | `archive`). On moving it into MY-CODES: turn the constants into `argparse`, lift the `TAB` / `ARC` extensions and `IDCOL` to module-level constants, and add `--share-archives` / `--strict-leaf`.

## 6 QA (report completion only when all pass)

- [ ] file / table counts: `doc`, `sheet` (ingested / dup / subset), `sheet_dup` match the report
- [ ] `PRAGMA integrity_check` = ok; `PRAGMA journal_mode` recorded in meta
- [ ] fact / entity / blob byte counts match the report; the entity key distribution is explainable (医技号 41,979 / 样本编号 1,060 / …)
- [ ] row conservation: for tables loaded into the library, sum of `sheet.nrow` - dedupe edges = sum of source table rows
- [ ] sampled queries reproduce known values (for example `001643` → 17 部位 records; SCH 部位 Top3 = 头颅 19,320 / 腰椎 5,149 / 上腹部 MRI 4,264)
- [ ] original sha256 ledger at 100%; the originals directory is `{DEL}\_by-function\<batch>\originals\<code>\<family>\<leaf>\`
- [ ] archives are not in the leaf: compressed archives live only in `<family>\__zip\<leaf>\`; `__zip` hierarchy ≤2 (level 1 holds only `<leaf>/`, with no `ethics` / `thesis` / `raw` subfolder)
- [ ] in-archive tables are traceable: `doc.rel_path` = archive relative path + `/<成员>`, aligned row by row with `kind=table` ledger rows; skipped items have a skip listing
- [ ] `_PHI` root `目录说明.md`: convention / table structure / query examples / rebuild / limitations; the `## QC` section is complete (date / standard / conclusion / not-passed items / `- PHI：` / impact / next check / detail report path)
- [ ] no `sqlite_stat1` and no ethics table in the library (D19); the exit / P0 / P1 / P2 of `verify_db --quiet` are recorded in the QC section
- [ ] when a library was repaired, all 6 self-checks pass: `integrity_check`, `Σdoc.n_sheets == COUNT(sheet)`, dup + subset row count = `COUNT(sheet_dup)`, five orphan groups = 0, `dup_groups = 0`, `fact.entity_id` keys 100%
- [ ] the relevant leaf / family `目录说明.md` gains a 「表格数据入库」 section, the leaf closes out to the four-file set with the reason for each not-loaded exception; the `__zip` root `目录说明.md` item counts / MiB match the actual disk; the `_index.csv` note is appended
- [ ] `structure_check.py` all gates PASS

## 7 The three `{DEL}` roots and the ledger

- **Three roots**: `db_core.DEL = {DEL}`; `DEL_ROOT = {DEL}\harvested` (ledger / history); `WORK_ROOT = {DEL}\_by-function` (new batches write here; do not write to the final-discard tree).
- Get a batch directory with `core.batch_dir(name)`; replay a historical batch with `core.find_batch(name)` (in order `WORK_ROOT` → `DEL_ROOT` → `<name>__bulk-*`).
- By default `verify_db` **scans both** roots; `--del-root` can still point at one only.
- The ledger glob is **one level deep** (`*/*MOVED*.tsv`, that is `<batch>\*.tsv`) → a batch may 「留台账、搬 bulk」; after the move, a missing ledger `dst` only reports warn, not FAIL.

## 8 Query examples

```sql
-- all 部位 for one examination number
SELECT s.name, f.value_text FROM fact f JOIN sheet s ON s.id=f.sheet_id
WHERE f.item='部位' AND f.entity_id IN
      (SELECT id FROM entity WHERE key_kind='医技号' AND key_raw='001643');

-- sample count within a project
SELECT p.slug, COUNT(*) FROM entity e JOIN project p ON p.id=e.project_id GROUP BY p.slug;

-- table-level overview
SELECT status, COUNT(*) FROM sheet GROUP BY status;
```

## 9 Limitations (written into `目录说明.md`)

- No formulas / styles / column widths are kept; a wide table can only be taken as a whole blob.
- entity covers only tables whose header is in the whitelist and `ncol ≤ 40`; row-level search is unavailable for tables that miss it.
- PHI stays in the local library and is not sent out; the library is not encrypted (per the rules for this machine).
- A same-name table may come from different files (there is a `sheet_dup` edge); check `doc.rel_path` for provenance.
- In-archive table provenance spans one extra layer: `doc.rel_path` reaches only 「档名 + 成员」, while the archive itself is in `__zip`; the unpack tree is not kept in `_DataBase`, so unpack it again into `{DEL}` staging when a re-check is needed.
- In a core-6t library `doc` / `sheet` / `sheet_dup` / `entity` / `fact` are read-only compatibility views; all writes go to the real tables (`src/item/val/person/person_key`).
