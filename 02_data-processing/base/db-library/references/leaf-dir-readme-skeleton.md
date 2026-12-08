# Leaf `目录说明.md` — startup-contract skeleton

**Absorbed:** t2922u keep harvest (extract 4). Whole build trees stay H2/H3 leave-keep. Live generator remains `gen_readme.py` (see [leaf-and-align.md](leaf-and-align.md)); this page keeps the copyable YAML + 来源/例外/待定 skeleton for early-stage leaves.

**来源：** db5t-build 同构文件（只抽一份样例；不镜像整树）。
**分类：** 构建产物树整体 H2/H3 留 keep。

## elements
YAML 键：family, slug, db, built_at, schema_source, dict_owner。正文：来源/例外/待定。

## process
1. 复制骨架填 family/slug/db。
2. schema_source 指现行 schema。
3. dict_owner 指家族 dict.db 活根（不得写 {DEL}）。
4. 收口补全例外/待定。

## cautions
- db5t-build / path-mi-recode / _lab 大包留 keep，不迁 harvested。
- 活依赖不得指向 {DEL} 内 stage/wip。

## skeleton
```markdown
---
family: SCC
slug: mlh_AKSK
db: mlh_AKSKdb
built_at: 2026-11-28T15:51:48+08:00
schema_source: schema-v1.md（schema.sql 反编译）
dict_owner: {RAW}\Family\dict.db
---

# mlh_AKSK

## 来源

- 原始文件：待登 src 表（src_id + src_row 回溯；原始文件入 `__zip\`，叶内不留）
- map.csv：`_work\map.csv`（开工契约，收口随库）

## 例外

- 未入库文件：无
- 未纳入列：无

## 待定

- 回填未开始；本文件随阶段 5/6 收口补全
```

