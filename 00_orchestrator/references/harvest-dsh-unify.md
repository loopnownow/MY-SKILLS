# Harvest digest — DSH dotdir unify (DSH dotdir 并轨)

- harvest: t2901u round `{DEL}\harvest-park\rounds\20261208a-del-floor\HARVEST-destination-class-dsh-unify.md`; 「进skills」by 城城 t2903u
- track: destination class (rules / codes disk-alias policy)
- evidence_type: 成功案例 + 失败返工（坑已修）
- 归属: R / Cap
- disposition: 已进skills 提案（t2903u PR）
- sources (now under harvested): `{DEL}\harvested\_by-function\ds-unify-20261204\README.md`, `{DEL}\harvested\_by-function\ds-unify-20261204\unify-dsh-dotdirs.bat`

Thin how-to digest. No library content from old `.dsh` trees.

## 语料库要素

- `DSH_HOME` 可在 `D:\DS\.dsh`，但 mneme / office-kit 常按 `HOME` → `%USERPROFILE%\.dsh`，造成 memory / office 与 profiles 劈盘。
- 劈盘时的并轨动作：把 C 侧 `memory` / `office` **复制**到 D 侧 `DSH_HOME`，校验大小；C 侧改名 `*.old-unified`；再在原路径建 **junction** 指回 D 侧。
- 判 junction：用 PowerShell `(Get-Item -Force -LiteralPath '...').LinkType`，**不要**用 `fsutil reparsepoint query`（本机对非重解析点也常 errorlevel 0）。
- 批处理文件保持 **全 ASCII**；中文说明只放 README。

## 过程

1. **完全退出 DSH** 后再动（托盘退出；确认相关端口无监听）。
2. 运行并轨脚本（先干跑 / 沙箱验证）。
3. 校验：复制完整、`LinkType=Junction`、经 junction 读写透传、幂等复跑 skip。
4. 回滚顺序（不能反）：
   1. 先删 junction：`Remove-Item -Force -LiteralPath 'C:\Users\loopn\.dsh\memory'`（**禁止 `-Recurse`**，否则可能删到 D 侧内容）。
   2. 把 `memory.old-unified` 改回 `memory`（office 同理）。
   3. D 侧副本保留作备份，不随回滚删。

## 注意事项

- `chcp 65001` + 非 ASCII 批处理会切错行（`xecutionPolicy` 类错）。
- `:Verify` 段的 PowerShell 单行命令旁不要插 `rem`（cmd 会把下一行拼进命令）。
- 勿用 `rmdir` / Git-Bash 通配删 junction。
- `{DEL}` 里 stale 旧 `memory.db` 可能比现用库大；缺早期记忆时作对照，勿急清。
- 只抽 how-to；`.dsh` 旧树按 H2 归 `harvested`，不抽库内容。
