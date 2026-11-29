# 写稿数值可压性（lab-ref-ranges）

用途：写稿 / 审稿时核对应变量是否可压。**不是**临床决策支持，不能替代机构 LIS 或医师判断。禁止用本库自动改写稿件数字。

## 工作簿契约

工作簿 SSOT：`{lib_root}\lab-ref-ranges\lab-reference-ranges.xlsx`，与 `schema.yaml` 一致。六张表：`01_query` / `02_alias_map` / `03_sources` / `04_gaps` / `05_dictionary` / `06_qc_rules`。

- `record_id` 模式：`^(LAB|CLN|PTH)\d{2}-\d{2}([a-z0-9-]*)?$`。
- 枚举：`category` = lab|clinical|pathology|score；`context` = ri_normal|cohort_control|cohort_disease|study_cutoff|path_category；`population` 按地区或 `unspecified`；`confidence` = quoted|mapped|lit_filled|gap；`source_tier` 区分稿件、论文、现场规程、指南与文献；`check_role` = unit_guard|physio_ceiling|claim_crosscheck|display_only。
- `01_query` 列组：身份与别名、上下文、可空数值（均数 / 分位 / 区间 / 截断）、出处与质控。
- 匹配前先做别名解析（`alias-map.tsv`）。
- 公开指南来源映射只把标准号对应到一组 `canonical_id`；locus 仍须确认处保持 gap，不编造。

失败码（只出评论，不改稿）：`LAB-RI-MISMATCH` / `LAB-UNIT-MISMATCH` / `CN-R-UNPROVENANCED` / `LAB-PHYSIO-SOFT` / `LAB-EXTREME-REVIEW` / `LAB-CONTEXT-CONFUSED`。

重建脚本指针（MY-CODES `tools\lab-reference\`）：提取提及 → 重建工作簿。使用时按 `canonical_id` × `context` × `population` × `confidence` 过滤。优先匹配本地或本国行；仅当稿件引用西方指南时才用相应行。中、西方区间必须分行，禁止用西方值覆盖本国行。

## 上下文再分类

- 有均数 / 中位数 / SD / IQR 的 Table-1 描述 → `cohort_*`，不要标成 `study_cutoff`。
- 真二分（不等式阈值或「阈值 / 截断 / 诊断标准」用语）才保留 `study_cutoff`。
- 病理分类默认 `path_category`（伴明确 IHC 百分阈值者除外）。
- 对照或健康关键词 → `cohort_control`，否则常默认 `cohort_disease`（可人工拆行）。

缺区间进 `04_gaps`。没有制度区间就保持 gap。现场规程摘录只在主人批准后、且去标识后存放。禁止把含 PHI 的 LIS 导出放进现场席。

## 注意事项

- **永远不要编造** 区间或描述统计。空白 + `04_gaps` 优于假数。
- 硬门禁不得仅因参考区间不符就阻断合并且无人工覆盖路径。
- 不要把队列 Table-1 描述统计当成机构参考区间，也不要把作者二分阈值当成 LIS 区间。这是过程失败（`LAB-CONTEXT-CONFUSED`），不是改数的理由。
- 工作簿与提及清单、提取日志是数据体，本技能不抽数值或稿件文件名。
