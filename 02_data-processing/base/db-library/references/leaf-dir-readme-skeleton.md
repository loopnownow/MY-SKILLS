# Leaf `目录说明.md`: startup-contract skeleton

**Absorbed:** t2922u keep harvest (extract 4). Whole build trees stay H2/H3 leave-keep. Live generator remains `gen_readme.py` (see [leaf-and-align.md](leaf-and-align.md)); this page keeps the copyable YAML + sources/exceptions/pending skeleton for early-stage leaves.

**Source:** db5t-build isomorphic files (one sample extracted only; the whole tree is not mirrored).
**Class:** build-artifact trees are H2/H3 leave-keep as a whole.

## elements
YAML keys: family, slug, db, built_at, schema_source, dict_owner. Body: sources/exceptions/pending.

## process
1. Copy the skeleton and fill family/slug/db.
2. `schema_source` points at the live schema.
3. `dict_owner` points at the live family `dict.db` root (must not write {DEL}).
4. At closeout, complete exceptions/pending.

## cautions
- db5t-build / path-mi-recode / _lab large packages stay keep; do not migrate them to harvested.
- A live dependency must not point at stage/wip inside {DEL}.

## skeleton
```markdown
---
family: SCC
slug: mlh_AKSK
db: mlh_AKSKdb
built_at: 2026-11-28T15:51:48+08:00
schema_source: schema-v1.md (decompiled from schema.sql)
dict_owner: {RAW}\Family\dict.db
---

# mlh_AKSK

## 来源

- Source files: pending registration in the src table (src_id + src_row traceback; source files go into `__zip\`, not kept in the leaf)
- map.csv: `_work\map.csv` (startup contract, follows the library at closeout)

## 例外

- Files not loaded: none
- Columns not included: none

## 待定

- Backfill has not started; this file is completed at closeout with stages 5/6
```

