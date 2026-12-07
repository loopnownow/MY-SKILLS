# Harvest digest — project-ref ingest (手稿母本入库)

- harvest: t2901u round `{DEL}\harvest-park\rounds\20261208a-del-floor\HARVEST-destination-class-project-ingest.md`; 「进skills」by 城城 t2903u
- track: destination class (project-ref; script proposal `{code_root}\tools`)
- evidence_type: 用户纠正 + 成功案例
- 归属: R / Cap
- disposition: 已进skills 提案（t2903u PR）
- sources (script bodies, now under harvested): `{DEL}\harvested\_by-function\ingest_downloads_20261205.py`, `{DEL}\harvested\_by-function\ingest_fill_20261205.py`, `{DEL}\harvested\_by-function\append_ingest_ledger_20261205.py`

Thin digest: policy and gates only. No unpublished manuscript text.

## 语料库要素

- 城城 2026-12-05 口径：**子工程文件的入库 = 进 `<子工程>/ref/tmp`**。
- 入库件 = 收到的母本原件本身：保原名、保字节；不改名、不改内容、不覆盖既有件。
- 已入库判据：`ref/tmp` **任意层级**存在同 sha256 的 `.docx`（含轮次子夹）；平铺层 `<收到时文件名>` 是正式落点。
- 下载夹余份 / 重复件：只移 `{DEL}`（§X1 只移不删）。
- 默认 dry-run；`--apply` 才写盘。
- 台账：子工程 CHANGELOG / 入库行 append-only，保行尾风格；已有同哈希台账则不追加。

## 过程

1. 列出 Downloads（或回收桶）候选：`(原件名, 子工程相对路径, 期望 sha256)`。
2. 校验源件存在且 sha256 与期望一致；不符则 ABORT 该件。
3. 扫描 `<proj>/ref/tmp/**/*.docx` 是否已有同哈希：
   - 已有 → 判定已入库；计划把下载夹余份 MOVE 到 `{DEL}`。
   - 无 → 计划 MOVE 到 `ref/tmp/<原件名>` 平铺层；若平铺层同名已占用 → ABORT，人工处置。
4. 打印汇总；无 `--apply` 则退出。
5. `--apply`：`mkdir` 目标父目录 → 移动 → 再 hash 目标并确认源已离开原位。
6. 需要时另跑 append-only 台账，按子工程追加一行（路径、字节、sha256、来源）。

## 注意事项

- 入库 ≠ 改名后的工程件，也 ≠ `ref/review` 的 `-org` 副本。
- 禁止覆盖；目标突现占用则跳过并标 FAIL。
- 未发表手稿全文、批注体不进 harvest 草稿 / skills；本抽只保留过程口径。
- 一次性硬编码 ITEMS 的脚本本体可留 `{DEL}`；**可复用的是口径与门闩**。
- 业主标记只认 **A**；不新写 Adm；不抽 PHI。
