# 全文编目补遗

全文实体唯一存放处：`references\<L1>\<L2>\<file>`。书目仍在 `lit-bank\index.csv`。L1/L2 与三库分工见 `{RULES}\library\library-taxonomy.md`。不要把 PDF 全文抽进技能。其它落点与指针约定见 [library-landing.md](library-landing.md)。

## 命名与索引

- 有 DOI 时把 `/` 换成 `_`，其余小写，扩展名保持 `.pdf` / `.html`。无 DOI：`NOID_<sha8>_<slug>.pdf`（slug 只用 ASCII）。中文原文件名不作正式名，写入 `notes`。
- `references\index.csv` 列：`doi, pmid, l1, l2, rel_path, sha256, source_project, fetched_at, notes`。`rel_path` 相对 `references\`，用反斜杠。去重键：DOI（无 DOI 时 sha256）。
- `notes` 记 `original_name=` / `moved_from=` / `doi_source=` / `doi_confirmed=` / `needs_owner=`。
- 子工程 `ref\refer\` 每篇一个指针文件，不存全文副本。

## 过程

1. 入库一律**复制不移动**源下载件（除非主人另点名）；写 `index.csv` 一行并在子工程写指针。
2. 先抽 DOI 证据（PDF 文本层或元数据），再编目。查不到 DOI 且无 PMID 的，不要擅自进库，按主人裁定整批移 `{DEL}` 并留迁移台账。
3. L1/L2 按主专科归一类，不按影像方法；次主题只写 `notes`。
4. 不属于文献全文的对象不要进本库：自有图、旧版稿与查重、学位论文或申请书、他人未发表稿、投稿附件、无文本层扫描件，应分流到子工程相应夹或拒绝席。
5. 移出进 `{DEL}` 并保留相对名；不静默删除。

## 注意事项

- 不在此库存书目卡片、伦理批件、稿件或投稿件。
- README 内 L2 枚举可能滞后；以 `{RULES}\library\library-taxonomy.md` 与主人点名的新 L2 为准。L2 判不出时目录落 `<L1>\_unmapped\`，索引标 `needs_owner=l2_unmapped`，不要硬编进 index。
- 中文期刊无 DOI 等「整批不入库」是主人裁定，不要用自动规则覆盖。
