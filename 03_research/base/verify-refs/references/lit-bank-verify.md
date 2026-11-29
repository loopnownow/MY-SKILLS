# 书目核验（lit-bank / 全文索引）

## 主键与字段

- 书目主键：规范化小写 `doi`；同一 DOI 只允许一行。无 DOI 的全文实体用 sha256 去重（见 `lit-fulltext`），不要编造 DOI。
- 库内引用字段 `citation_nlm`（NLM 单字符串，末尾附 `doi: 10.…`）；`doi` 列另存规范值。写稿或回复用 Vancouver 时以该字段为底稿，不另存第二份字符串。
- `base` 行必填 `verified_at`（最近一次元数据核验日期）。
- `notes` 中与核验有关的 token：`metadata=crossref-title-match` / `pubmed-metadata-verified` / `crossref-doi-resolved` / `crossref-conflict`。有刊名全称但无权威缩写时标 `journal-fullname`，不自行缩写。
- `kind=guideline` 或 `standard` 时 `edition` 必填；只留现行版。

## 过程

1. 外源引文入库前须 DOI 可解析；解析失败（不存在、截断、非目标领域、预印本 DOI 等）不写入 live 索引，清单留在库外 leftover。
2. 用权威书目源核标题、作者、年份、期刊后再写 `citation_nlm`；不编造卷期页。无摘要时仍须按规程写成 `result_conclusion`，不能照抄空值或编造。
3. 与 `layer=personal` 同 DOI 的外源行跳过，不重复登记。
4. 定期汇总项目 `ref\citation\` 账本时，更新中央 `lit-bank\index.csv` 的 `verified_at` 与 `source_project`。中央 SSOT 仍是 lit-bank，不是项目账本。
5. 全文侧：有 DOI 才作为 `references\index.csv` 的正规名；PDF 内查不到 DOI 且无 PMID 的批次按主人裁定移出，不擅自编目。

## 注意事项

- 禁止编造 DOI、卷期页、结论或期刊缩写。
- 链接或文本相似候选不是已核验真理：技能消费只信人工标记为已核验的行。
- 不要把 leftover 候选表或待核短表里的题名、文献号抄进技能。
