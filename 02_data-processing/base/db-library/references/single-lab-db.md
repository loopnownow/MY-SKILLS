# Single-lab merge and core-6t structure (single-lab-db)

Applies to: merging family libraries from the RULES 「1+N：一库一工程」 arrangement (one library per family) into 1 laboratory library (core-6t). The prerequisite gate (four places changed in the same batch + owner sign-off) is in [MODULE.md](../MODULE.md) "Single-lab switch gate"; this file covers only structure, criteria, and implementation.

## 1 Decision and baseline

- The 21 family libraries have identical schemas, the product of 21 batch loads → they can be merged, and should be merged into 1 library.
- Measured baseline (read-only `COUNT(*)`): 21 libraries / 60 project / 342 doc / 1257 sheet / fact 4,837,262 / entity 53,099 / blob 103.4 MiB, 528 MiB on disk.
- Dedupe has already run one round: 145 tables (65,830 rows) are marked `dup` / `subset`, saving 264 MiB of blob. Do not repeat it.
- Two options: A keeps the existing multiple libraries as the load layer and builds a separate analysis library (small change, double disk); B merges straight into 1 library (requires the four gates changed in the same batch + owner sign-off). Implement per §6.

## 2 core-6t structure

7 real tables:

| Table | Content |
|---|---|
| `meta` | key-value: convention, `rule`, leaf location on the actual disk, external de-ingest internal ledger |
| `project` | project / family / slug / leaf / short_code |
| `src` | sources (at doc or sheet level): the four `kind` classes, `header` normalized header, `role` (for example `merged`) |
| `item` | column dictionary: standard column name, unit, `alias_of` |
| `val` | values: primary key `(src_id, row_ix, item_id)`, `WITHOUT ROWID`; two columns `num` / `text` |
| `person` | an individual (a combination of attributes) |
| `person_key` | individual key: primary key `(id_type, id_value)` (globally unique) + `PRIO` |

5 read-only compatibility views (column names match the old schema): `doc` / `sheet` / `sheet_dup` / `entity` / `fact`. The views are read-only: writing through the old `doc` / `sheet` reports `cannot modify doc because it is a view`; writes must go straight to the real tables.

## 3 Identity keys: PRIO and claim tiers

PRIO (`person_key`, the smaller the number the stronger): 全院号 10 > 影像号 20 > 门诊号 30 > 住院号 40 > 病理号 50 > 医技号 60 > Patient_ID 65 > ID 70 > 样本编号 80 > 编号 85.

5 claim tiers:

| Tier | Key | Measured |
|---|---|---|
| 1 | 全院号 | 4 tables / 602 rows |
| 2 | 影像号 | 12 tables / 14,130 rows (all in EC) |
| 3 | 医技号 / 门诊号 / 住院号 / 病理号 | in PRIO order |
| 4 | 姓名 + 性别 + 年龄 (±1) | candidate confirmation only; an automatic key requires the attributes to be equal at the same time |
| 5 | 姓名 alone | must not be used as a key (same names cannot be ruled out) |

- Same `id_type + id_value` but 姓名 / 性别 conflict → do not overwrite; write `conflicts.tsv` for manual adjudication.
- `val.person_id` must allow NULL: of 1063 tables with a header, only about 50 have all three of 姓名 + 性别 + 年龄.
- The 编号-type keys are each an independent `id_type` and are not merged with one another.

## 4 Routing and override order

Four `src.kind` classes: `clinical` / `derived` / `instrument` / `public`; when it cannot be decided, `unmapped` (no delete, no rename).

Override order (whose value reaches `val` on a same-name conflict): curated (project engineering) > `_his` (HIS export) > original worksheet (`SheetN`) > `derived` (a result table does not override an original value).

- `_his` is a **source**, not an old version: 13 projects / 212 tables / 116,513 rows; 5 sampled groups have an intersection of 0 with the curated row set, so deleting on a "keep only the latest" basis would lose complementary data.
- 274 `SheetN` tables (21.8%): rename by content; when it cannot be decided, they go to `_unmapped`.
- Instrument raw exports 2,334,641 rows (48.3%) + public datasets 334,110 rows (6.9%) = 55.2% of fact rows that should not enter a narrow table.
- Wide tables / instrument tables / result tables: `ncol > 80` or `kind ≠ clinical` → they take no part in concatenation and keep only the blob (measured: 173 wide tables).

## 5 Four concatenation tiers

1. Identical sets after header normalization → union directly (534 tables / 132 groups).
2. Jaccard ≥ 0.8 and mappable within one short code → union (587 pairs).
3. Jaccard 0.6–0.8 → candidates only (841 pairs), no automatic concatenation.
4. Across short codes → automatic concatenation is banned.

Artifact: `<leaf>_<主题>_merged`; `src.header` records the normalized header; `src.role='merged'`; sources use multiple `src` rows + one union view, without storing a second wide blob.

## 6 Implementation in 7 steps

1. **Freeze** the 21 libraries (read-only + backup sha256).
2. **Build** the empty library per §2.
3. **Reload** per the §4 routing; `instrument` / `public` only register `src` (blob or de-ingest) and do not enter `val`.
4. **Identify people** per §3, filling `person` + `person_key`; build the cache as a global `_pk_cache[(kind, kn)]` and do not look it up per project scope.
5. **Concatenate** per the four tiers in §5.
6. **Gate** the four verifications (§7) + `verify_db`.
7. **Switch** the old libraries to archive; the acceptance assertion hard-codes recomputable values: SCH 部位 Top3 = 头颅 19,320 / 腰椎 5,149 / 上腹部 MRI 4,264; `001643` → 17 records.

## 7 Four migration-equivalence verifications

- `src` and `sheet` 1:1 (21/21 OK).
- Every table's blob SHA1 is identical.
- Every table's `(row_ix, item, num, text)` multiset differs by 0.
- Compatibility-view counts match the old tables; `D2` gains core-6t layout recognition.

## 8 Known pitfalls

- 44,897 entity orphans (SCH 41,979 + SCC 2,918): rebuild them under the new key during migration, do not move them as they are; archive the whole table as `tsv.zst` before deleting.
- The header comes from the first row of the blob only; `sheet.header` is unreliable (228/344 disagree); hash rows one by one with blake2b.
- `sqlite_stat1` generated by `ANALYZE` is judged by `D2` as an extra schema table.
- For repairs (entity rebuild / result-table downgrade / PHI) see [db-fix.md](db-fix.md).
