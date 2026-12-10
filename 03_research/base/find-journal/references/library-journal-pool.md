# 期刊池库形（`{lib_root}\journals`）

选刊流程与名单本体仍以本技能 `rules\` 与 `data\<year>\` 为准。本页只补中央期刊池的列契约与年更口径。不要把期刊全量行或源工作簿正文抽进技能。

## 列契约

- `journals\index.csv` 是单表期刊池 SSOT，UTF-8 无 BOM。关键列包括：`journal, iso, issn, eissn, jcr_year, metric_year, layer, quartile_jif, quartile_jci, jif_2025, jif5, jci, jif_percentile, articles, citations, discipline, publisher, publisher_group, oa_mode, apc_note, l1, l2, l1_source, whitelist, gate, queried_at, source`。
- `jcr_year` = JCR 版本年；`metric_year` = 指标年（二者不必相同）。
- `layer` 现役写法：`1-Q1且IF大于10` / `2-Q1且IF小于5` / `2补-Q1且IF5到10` / `3-Q2` / `4-Q3`。
- `whitelist` 多值用分号 `;` 分隔（禁止逗号）：`submitted` / `reviewed` / `bmc` / `mdpi`。
- `gate`：`blacklist` / `graylist` / 空。名单本体不在本库，仍在技能 `data\<year>\`。
- `l1` / `l2` 按 `{RULES}\library\library-taxonomy.md`；学科只能定到 L1 时 `l2` 可空，需按课题再定。
- `l1-l2-map.csv` 列：`discipline, journals_in_category, l1, l2, source, note`。`source=default_other` 的行待主人细化。

选刊侧私有表打平在 `journals\`，不建年夹：`whitelist-submitted.csv` 与 `submission-prior.jsonl`（累计追加，不按年分夹）。`submission-prior` 不要写入影响因子、分区或卷期字段。本库不存 `submission-urls.csv`、不存文献 PDF、不恢复派生 `index.xlsx`。可保留官方期刊目录 PDF 与 JCR 源工作簿（gitignore 可变源表）；二者不替代 `index.csv`。

## 过程

1. 跨年后 **7 月**（新 JCR 发布后）按当年版整表重建 `index.csv`，同步改 `jcr_year` / `metric_year` / `queried_at`，不逐行手改。
2. 重建前把旧 `index.csv`（及若有的分层 CSV）移 `{DEL}`，在 `{lib_root}\MOVED-FROM.md` 记一行。库内不留 `archive\`。
3. `reviewed` 标签在 7 月年更时写入 `index.csv`；日常追加只改白名单表。
4. 选刊时读本库 `index.csv` + 技能侧 list gates / 投稿 URL，不要把分区写回 URL 表。
5. 子工程候选刊只用表格 + 笔记，被替代原稿进 `ref\tmp\`。
