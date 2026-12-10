# 伦理批件与分节取用

填表取用走 `{lib_root}\ethics\sections\`（栏目指针 + 短引）；短引不足再回 `extract\briefs\`。两者冲突以 briefs 为准。批件 PDF、已填方案或知情同意正文、briefs 全文与历史短引不进本技能。跨技能路径与索引列契约见 `{RULES}\library\library-taxonomy.md` §3。

## 批件路径与索引

- 路径：`ethics\approvals\<L1>\<L2>\<approval_id>_<year>_<slug>.pdf`。`year`：批准日期年 > 批号内年份 > `NOYEAR`。照片转 PDF 的 slug 加 `-photo`。来源下载旁的证件可同夹存放，**不另开索引行**。
- `approval_id` 规范化：空格改为 `-`；确缺时 `NOID` 或 `<前缀>-<year>-NOID`。
- 压缩件为现役批件；未压缩原件在 `approvals\_originals\<L1>\<L2>\`，与压缩件同名。`approvals-index.xlsx` **只登记压缩件**。压缩件与原件哈希不同属正常。
- 索引 19 列：`seq, l1, l2, approval_id, id_year, approval_date, valid_until, project_title, institution, file_name, rel_path, pages, size_kb, sha256, archive_name, original_name_zh, id_source, needs_owner, note`。
- `valid_until`：批件未载明时显式填 `NOEXP`（区分「没有」与「还没做」）。OCR 候选经人工确认后只补空、不覆盖。扫描件无文本层时，未确认前保持 `NOEXP`。
- `needs_owner` 取值：`l2_unmapped` / `l2_unmapped_confirmed` / `approval_date_missing` / `year_missing` / `metadata_missing` / `id_obscured`；空 = 已裁决。不再使用 `valid_until_missing`。
- 初批与定期跟踪审查是不同文件（可同批号、不同 year/slug），不要当成同一件去重丢掉。
- 批件批准号与申请书受理号可能差后缀；稿件与索引以批件为准，差异只记 `note`。

## 提取层与分节视图

提取层可重生成，勿手改正文：`extract\briefs\`（一文档一切段，SSOT）、`doc-role.tsv`（台账 SSOT）、`held-out.tsv`（空白模板 / 无槽 / 缺 sidecar，不进短引）、`phrases\`（跨文件去重短句；英文知情同意不出中文短句库）。phrases 建议留在 `ethics\extract\`，不进入公开技能仓。

分节视图 `sections\`：方案细页、知情同意细页、其它粗页。每页四块：栏目、填写要点（指针到本技能，不复制技能正文）、历史写法（短引，跨项目合并）、待补（禁止编造）。`sections\index.csv` 用 `needs_owner` 标记例数是否充足（空 = 足够，`thin` = 少例，`no_example` = 0 例）。

## 过程

1. 先分文档角色再抽：方案 / 初审表 / 知情同意 / 免知情 / 跟踪·修正·预审（勿与初版方案混训）/ 简历名单声明（默认不抽）。
2. 重建顺序固定、默认 dry-run：先 briefs 再 sections。旧 brief 先移 `{DEL}`，不删。增量只改命中行。
3. 无文本 sidecar 的旧二进制文稿不解析、不编造，记入 held-out。
4. 取短引只来自方案 / 知情同意 / 免知情。申请表勾选噪声高，只进其它组做字段清单，不作短引。
5. 脚本路径指针（权威副本应在 MY-CODES）：`ethics\extract\build_ethics_briefs.py`、`build_ethics_sections.py`、`apply_valid_until.py`。

## 注意事项

- 批件 PDF 只作凭证，禁止把批件 OCR 结果送进 phrases。已填申请材料原件不落 `sections\`。
- briefs 生成时去标识；sections 短引再判，命中电话、身份证或门诊住院号形态的段落整条丢弃（不留残句）。不要把标识符、批号或课题名写进技能正文。
- 空白未改写模板不进提取。官方空白以模板席为准。
