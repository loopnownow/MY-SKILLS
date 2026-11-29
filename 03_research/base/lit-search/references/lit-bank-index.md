# 书目库（`_library\lit-bank`）

`lit-bank\index.csv` 是书目唯一正式入口，本库不存 PDF。身份门与窗口细则的权威指针仍是 lit-bank 各 README。不要把书目行、作者标识或台账正文写入技能。

## 列与分层

列：`doi, pmid, year, citation_nlm, result_conclusion, themes, layer, kind, edition, verified_at, source_project, group_authors, notes`。

`layer` 是索引字段，不是目录：

- `personal`：本组已确认身份的已发英文 SCI（全部年份，不与 `base` 重复登记）。中文期刊不入该层（逐条记到库外 leftover，不在 live 索引留行）。
- `base`：DOI 核验通过的外源文献（研究文出版年 ≥ 当前年−5；指南 / 标准只收现行版，必填 `kind` + `edition`）。该层行必须有 `verified_at` 与非空 `result_conclusion`。

`themes`：管道符 `|` 连接 `themes.md` 已定义 slug，允许多标签、不互斥。标签只用于检索组织，不代表证据等级或质量。需要新标签时，先在 `themes.md` 加 slug 与一句说明，再写入索引。禁止使用未定义 slug。

`notes` 用 `; ` 连接固定 token（如 `identity=confirmed`，以及各类 `metadata=` / `content=`），不扩字段。第二单位入库须带可整批撤出的 affiliation token。

子目录里的 disposition / 台账摘录不是第二书目 SSOT。身份待核短表留在库外，不是库内记录。

## 过程

1. 本组新发写入 `layer=personal`：姓名 + 该作者节点下的单位 + 主题 / 关联作者构成证据链，只有 `identity=confirmed` 才入库。从公开书目源拼 `citation_nlm`；从摘要提炼 `result_conclusion`；先在 `themes.md` 登记再写入标签；按规范化 `doi` 去重（同 DOI 更新原行）。仅「检索命中」不算身份确认。
2. 外源核验通过写入 `layer=base`：触发自项目 `ref\citation\` 或 `verify-refs` 判 pass 的引文。过窗或被新版替代的指南不入库，移 `{DEL}` 并在 `{doc_root}\_library\MOVED-FROM.md` 记条数。
3. 写稿需要本组证据时，优先检索 `layer=personal`，再查外部 `base`。
4. `result_conclusion` 固定写成 `结果：…；结论：…；限制：…`（限制可省；分段用全角分号）。禁止由标题推断结论，禁止把相关性写成因果，禁止粘贴摘要原段。
5. 研究文过窗（QC 时 `kind=research` 且年份 < 当前年−10）与被替代指南：移 `{DEL}`，不静默删除，库内不留归档夹。
