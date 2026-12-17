# Loose-table merge SOP (merge-tables)

Applies to: xlsx / xls / csv scattered at a family root / leaf root → one queryable merged workbook. Path, audit-trail, and gate contracts are in
`{RULES}\database\db-library-layout.md` (「散表归并与表格入库」); this file gives the method only.

## 1 Inventory (read-only)

```bash
# family root + leaf root (depth1-2) table listing
find "/d/MyProjects/_DataBase/<FAMILY>" -maxdepth 2 -type f \
  \( -iname '*.xlsx' -o -iname '*.xls' -o -iname '*.csv' \) -printf '%p\t%s\n'
```

Record per project: file count / bytes / rows and columns per sheet / sha256 / name version cluster / mtime. Output `out/inventory.tsv`.

Archives are inventoried in the same round (`*.7z / *.zip / *.rar / *.tar.zst / *.tgz / *.gz / *.bz2 / *.xz`, in the leaf + `__zip\`): list each archive's member list and member types, marking 「档内表格」 (for unpacking and loading) and 「非表格件」 (stay with the archive in `__zip`).

## 2 Three-layer dedupe (criteria from hard to soft)

1. **File-level sha256**: byte-identical = the same file (this round across the whole library only 1 group: `PCOSdata.xlsx` ≡ `PCOSdata (2).xlsx`).
2. **Whole-table level**: same header set + identical row-hash set = duplicate table; a proper subset = `subset`. A duplicate table keeps one blob only; the rest get a `sheet_dup` edge (`reason=dup|subset`, `kept_bytes`). Row hashes use blake2b row by row.
3. **Row / entity level**: dedupe only when a natural key is identifiable (`_diseases` is irrelevant; decided per table, for example 医技号 / test item+batch+well position / name initials+folder name) and the **whole row is identical**; cross-project mappings are built by hand only.

**mtime is not a criterion**: migration / copying refreshes mtime, and this round 239 of 258 tables crowd into 13 minute-buckets; it can only be an audit-trail field written into 「来源清单」.

**Version arbitration (file level, ignoring mtime)**: for same-name files within or across archives, take the greater one in this order: 「文件内含最晚诊疗日期」 → row count → bytes → sha256; identical `sha256` with only a different container = a pure duplicate, not moved. The loser is not deleted: move it to `superseded\` and record `winner_src / date / lines / bytes / sha256 / losers` per file into `<档名>.files.txt`, which is rollbackable.

**Same-name worksheets, three tiers**: identical row sets → a copy, keep 1 (measured 7 groups / 14 tables that are fully identical); a proper subset → keep the larger; otherwise treat them as different batches, handle by concatenation, and do not delete.

**Bulk file dedupe**: build duplicate groups by content hash, not by filename / mtime (in one scan of 39,755 items, 16,844 items were fully duplicated = 10,580 groups / 45.8 GB). The `duplicates.tsv` ledger records group id / item count / bytes; verification convention: planned count = disk count, 0 missing, 12 items randomly drawn for a sha256 re-check.

## 3 Deciding the three types

| Type | Criterion | Handling |
|---|---|---|
| Isomorphic vertical union | column names identical (or mappable), rows stack | header-driven parse → append vertically in source order (one block per source, never re-sorted); add 「来源文件 / 源表」 columns |
| One workbook, many sheets / heterogeneous | one file, many sheets; or different columns but the same project | merge into the main table where possible; keep the rest as `NN_源_<表名>` unchanged |
| One file, rename only | a standalone small table (thresholds, loci, statistics) | keep as `NN_源_*` unchanged, not in the main table |

When unsure, open the table and look at 3–5 rows + the header; do not guess from the filename.

## 4 Header-driven parsing (general algorithm)

1. Read all rows (values suffice, formulas are not needed) → `norm()` strips `\xa0`, leading and trailing whitespace, and full-width spaces.
2. Decide row by row whether it is a header row: a hit on the column-name dictionary (≥2 known column names) → build a `列名→列序` mapping.
3. In-segment check: if that segment has the two columns 「年龄 / 性别」 swapped against the mapping (domain check: 年龄 ∈ 1–120 integer, 性别 ∈ {男,女}), swap them back.
4. Data rows take columns by the mapping → normalize (`age()` strips 「岁」, `sex()` normalizes to 男/女, `tel()` keeps ≥7 digits).
5. Record each row's `列序布局` (header order / header order with 年龄 and 性别 swapped) + `来源文件` + `源表`.

`COLS` uses a fixed column order (for example 姓名 / 性别 / 年龄 / 组别 / 部位 / 病程 / 电话 / …); a missing column is left empty, and no synonym column is added.

## 5 Merged-workbook convention (load middleware / named delivery)

- Sheet order: `00_说明` (convention / data sources / processing / check numbers / limitations) → `01_合并_<主题>` → `02..NN_源_<文件或表>` (kept unchanged) → `99_来源清单`.
- `01_合并_*`: row 1 is the note (single, states the convention), row 2 is the header, data starts at row 3; the last three columns are `列序布局` / `来源文件` / `源表`.
- **Row order**: the merged main table keeps the source table's own row order (in practice ordered by 「姓名」). Do not rebuild the order with our own collation (Python `sorted()`, an Excel sort, SQL `ORDER BY`): the CJK collation differs from the source's, and a re-sort breaks line-by-line comparison against the source and against every earlier snapshot. A later addition appends at the end. State the convention in `00_说明`: `row_order = source order`, plus the source table name when it is not 「姓名」 order.
- `99_来源清单`: `文件 / 大小 / mtime / sha256_12 / 工作表 / 行数 / 列数 / 处理 / 目标sheet`.
- A sheet kept unchanged keeps cell values only, and does **not** keep formulas / styles / column widths / merged cells (the 说明 section must say so; the original look comes from the `.Del` originals).
- Filename `<项目名>_merged_YYYYMMDD.xlsx`; the project name = the leaf slug (with no leaf, the family name is the exception).
- By default the merged workbook is **load middleware**: it goes into `Family\<family>\_PHI\<family>db`, and no readable copy is kept after loading (the Q5 default). Only on a user-named delivery does the live workbook stay in the leaf's five-file set, with the delivery convention stated in `目录说明.md`. The intermediate workbook lands in the batch staging together with the source tables, not in `_DataBase`.

## 6 Write to disk + audit trail

1. The merged workbook goes into `Family\<family>\_PHI\<family>db` by default; a named-delivery live workbook stays in the leaf's five-file set, and no other loose table stays. Originals move to `{DEL}\_by-function\<batch>\originals\<code>\<family>\<leaf>\` (relative path preserved).
2. `*-MOVED-YYYYMMDD.tsv` columns: `from / to / bytes / sha256 / status`; after moving, re-check sha256 per file (report completion only at 100%).
3. Append a 「## 散表归并（YYYY-MM-DD）」 section to the leaf / family `目录说明.md`: convention, recomputed file count / size, merged-workbook name / load destination, ledger pointer; the leaf closes out to the five-file set, and a not-loaded exception states its reason.
4. `_index.csv` note: `YYYY-MM-DD 散表归并 → Family\<family>\_PHI\<family>db` (when there is a named-delivery copy, also note `<叶>/<项目>_merged_YYYYMMDD.xlsx`).
5. `structure_check.py` all gates PASS.

**Three ledger formats (all TSV, no header; do not mix their column names)**:

| Ledger | Columns / convention |
|---|---|
| Move ledger | `src dst kind bytes sha256 moved_at`; dir rows have an empty sha256, file rows 64 hex, time ISO+0800 |
| ref-pack ledger | `kind=ref-packed`; dst = `<family>\__zip\<leaf>\<FAM>__<slug>__ref.zip` |
| De-ingest internal ledger | recorded inside the library in `meta.external`, one row each `doc|name|rows|cols|fact|archive|sha256|moved_at` |

The existing 「搬库台账」 columns are `kind rel_path dst size sha256 archive member`, which is not the same table as the three above; do not mix them.

**Archive deletion discipline**: copy per file → SHA-256 check matches → only then delete the source, status `copied_verified_source_deleted`; when a copy and the canonical file share a hash, delete only the copy and keep the canonical (`verified_match_source_deleted_canonical_kept`); when dest already holds a different sha → skip on conflict, do not overwrite.

**In-leaf packing**: the zip stays in the leaf + `<名>.files.txt` (size / md5 / relative path inside the archive); verify that zip entry names / sizes match the listing exactly and that `ZipFile.testzip()` passes fully.

## 7 Completed examples (for reference)

| Project | Source | Result | Key finding |
|---|---|---|---|
| HZ root | 10 tables | 30 sheets; main table 92 rows × 17 columns | the main table concatenates 3 segments, header rows 1/25/41, segments 2/3 have 年龄 and 性别 swapped; `Sheet1` duplicates the same people as the main table |
| SCH/ly_SCH | 12 tables (8 years, 2004–2011) | 13 sheets; imaging reports 50,329 rows | each year's 『头』 sheet is a subset of that year's main table; `2011汇总.XLS` is GBK; `sch-oho-data` ⊂ `sch-olhos` |
| OC root | 13 tables (10 ELISA + 2 metal + 1 clinical) | 6 sheets; 818 wells | 5 test items × 2 batches; main table `metal ion` ⊃ `Manganese, iron, calcium`; `Sheet2` differs from the main table in values (not merged) |
| PCOS/zar_PCOS3D | 5 tables | 8 sheets; main table 119 rows | the two tables share row order (Age equal at 118/118; the BMI difference is rounding only) |

The 77 tables of `MHE/ly_THESIS` are already loaded with the `MHE_AN` family library (`Family/MHE_AN/_PHI/MHE_ANdb`: 23 tables loaded / 12 items skipped; the original archives may still sit at `MHE_AN/_thesis/ly_THESIS/` in the live layout, target landing `__zip/thesis/<slug>/`, the entities not yet moved); loose pieces of the whole thesis (chromatograms / integrals / behavioral tests / immunohistochemistry mixed together) are bucketed by experiment type before any merge is discussed.
