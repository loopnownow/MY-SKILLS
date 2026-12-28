---
name: "db-library"
domain: "02_data-processing"
description: >
  _DataBase family library (SQLite) and loose-table merging: dedupe + align + merge
  same-project xlsx/xls/csv into <project>_merged_YYYYMMDD.xlsx, or load into
  <family>\_PHI\<family>db; archives to <family>\__zip\<leaf>\ (in-archive tables
  unpacked into the db, non-table members stay with the archive; __zip hierarchy ≤2
  except the thesis branch __zip\thesis\<slug>\; no ethics/raw subfolders; do not
  create _thesis), live leaf keeps the four-file set (db, workbook, map.csv, 目录说明.md), leaf raw packed per unit,
  originals to {DEL} with sha256 ledger. Single-lab merge (multi-family → 1 lib,
  core-6t schema: 7 real tables + 5 read-only compat views) and in-place db repair
  (entity rebuild/drop, derived sheets, PHI pseudonymisation).
  Triggers: 散表合并, 去重, 建库, _PHI, 短码库, 家族库, 入库, 台账, REVOKED, merged,
  压缩档, 解档, __zip, 叶说明, raw 压档, 单库, 6t, 修库, verify_db.
owner: "02_data-processing/base/db-library/MODULE.md"
---

# db-library

Capability body: [MODULE.md](MODULE.md). Do not duplicate it here.

Recipes:

- [references/merge-tables.md](references/merge-tables.md): loose-table merge (three types, header-driven, pitfalls, merged-workbook convention = load middleware or named delivery, version arbitration, ledger in three forms)
- [references/build-db.md](references/build-db.md): family library (schema, three-layer dedupe, wide-table rules, unpack and load archives, QA, rebuild)
- [references/single-lab-db.md](references/single-lab-db.md): single-lab merge and core-6t (structure, identity-key PRIO, routing, four concatenation tiers, 7 steps, four migration verifications)
- [references/db-fix.md](references/db-fix.md): in-library repair (hard rules, four repair classes, post-repair self-check, pseudonymisation discipline)
- [references/load-pipeline.md](references/load-pipeline.md): new library (contract-driven): freeze `map.csv` / `qc_codes.tsv` / `schema.sql` first, then build the empty library, register sources, build identity, clean, backfill, close out. Hard constraints in `{RULES}\database\db-build-contract.md`, criteria in `{RULES}\database\db-gates.md` D93–D99 (not yet mechanized / report-only)
- [references/precheck.md](references/precheck.md): 15 pre-build self-checks (column names and cohorts, merge conservation, PHI dual criterion, generated readme)
- [references/leaf-and-align.md](references/leaf-and-align.md): the live four-file set inside a leaf, official-modality empty stubs and custom pairs, read-only lab-alignment scripts
- [references/db-ethics-purge-howto.md](references/db-ethics-purge-howto.md): moving ethics material out of a DB (not ingested; only index rows are touched, approval-letter entities are not deleted)
- [references/leaf-dir-readme-skeleton.md](references/leaf-dir-readme-skeleton.md): leaf `目录说明.md` startup-contract skeleton (YAML head + sources/exceptions/pending)

Hard pointers:

- Path / audit trail / gate contracts → `{RULES}\database\db-library-layout.md` (「家族桶落点」「家族库 `_PHI`」「散表归并与表格入库」「台账落点」)
- Build hard constraints → `{RULES}\database\db-build-contract.md` (contracts 1–10, laws 1–5); this skill does not restate the bans, only the steps
- Clinical base-table cleaning, missing values, ID integrity → `clean-data` (this skill only builds libraries and merges)

## Two kinds of family library

- **Families with PHI:** one family, one `<family>\_PHI\<family>db`; identity lands only in `id` / `id_number` on the library side (the project-workbook worksheet `phi` is the project-side exception in MY-RULES `My rule.md` §P1); PHI never sinks into a sub-library `<family>\<slug>\<slug>db`. Only `{RAW}\<family>\` counts as a live path. A family library keeps no `dict` table; the format source of truth is `{RAW}\dict.db`.
- **Current project workbooks and the fixed `phi` sheet:** per CC 2026-12-28, every current subproject workbook `<slug>.xlsx` carries the fixed lowercase `phi` worksheet; it has one row per `person` row, in person-table order, with `Patient_ID` = `uid` = `family_uid`, and identity values mirror the family `<family>\_PHI\<family>db` (`id` row plus `id_number` by kind). The family `_PHI` library remains the identity source; the project-side sheet is fixed non-statistical, and its detailed format and source mapping are in `02_data-processing/base/clean-data/references/main-workbook-format.md`. Adding `phi` alone does not turn a historical workbook into a v1 seven-sheet contract workbook.
- **Families without PHI:** do not create `id` / `id_number` identity tables; the family library keeps only `meta` / `ref_project` (no `dict`). Family-level registration uses a **family code** plus a `ref_project` mapping; a sub-library records the family code it belongs to in `meta.family_code`; cross-library references use the family code, not `family_uid`. `id` / `id_number` / `family_uid` and the D24 / D27 / D54 / D63 / D75 rules that depend on them constrain families with PHI only.
- **`OTHERS` is treated as a family with PHI** (consistent with `{RULES}\database\db-library-layout.md`): `_PHI\OTHERSdb` keeps `id` / `id_number`, and PHI is not split into a sub-library; identity is not merged up to family level. Landing paths / library file naming / gates → `{RULES}\database\db-library-layout.md` (「家族桶落点」「家族库 `_PHI`」).
