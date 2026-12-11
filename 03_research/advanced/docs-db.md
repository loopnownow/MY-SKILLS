# `{doc_root}` document-library lookup (Victor)

**Standing rule (2026-11-29 t2405u):** searching / looking up / inventorying `{doc_root}` / `{lib_root}` is **Victor's** job. Aitor routes and monitors.

**Map first:** live tops are listed in `{doc_root}\README.md` + `STRUCTURE.md`; the full rename / retirement history (2026-09 → 2026-11, retired seats, harvest parks, moved-to-`{DEL}`) is in `{doc_root}\MOVED-FROM.md` §「2026-12-11 — 03_research 技能快照外移」. Do not re-derive path history here, and never treat a retired name as a live top.

## When

Owner (or Aitor handoff) asks to 查 / 找 / 检索 / 盘点 / 定位 anything under:

| Folder | Typical ask |
|---|---|
| `references\` | 文献全文实体（PDF/HTML，DOI 命名） + `index.csv` |
| `lit-bank\` | 书目 `index.csv`（NLM 引用、结果/结论、主题） + 重建方法 digest |
| `journals\` | 期刊池 `index.csv`、`l1-l2-map.csv`、投过白名单、投稿先验、期刊模式快照 |
| `ethics\` | 批件（含 PHI）、`approvals-index.xlsx`、extract/sections、`forms\` 表单固定字段 |
| `lab-ref-ranges\` / `scanner-registry\` | 参考区间 / 扫描仪参数工作簿 + 各自方法摘要（`{lib_root}\lab-ref-ranges\method-digest.md`、`{lib_root}\scanner-registry\method-digest.md`） |
| `glossary\` | 自有写作语料四层 + `banks\` 证据层 |
| `templates\` | 金模板（Aitor-format、ethics-blank、STROBE） + `design\` 快照 |
| `test\` / `harvest\` | bank QC（`{code_bank_qc}`）/ harvest 台账 |
| `{mem_root}` · `{github_root}` | 长期备忘 / 三仓克隆 |
| `{doc_grants}` | 标书 Word 原件 + `_digests\` |

Word originals live outside this tree: `{doc_word_archive}`.

## How

1. Start from `README.md` + `STRUCTURE.md` + the relevant `index.csv` / `<topic>\INDEX.md`; never open a retired index as live.
2. Prefer filename + index hits; open files only as needed (read-only).
3. Reply in Chinese: **paths first**, then 2-6 lines of what was found; list approval numbers for ethics.
4. `{lib_root}\ethics`: minimize PHI in chat; never commit ethics originals to GitHub.
5. Missing file → say absent; never invent a path or a value.

## Out of scope

- Web / PubMed literature → Victor (`lit-search`)
- Writing Track Changes on a live manuscript → Aitee
- Stats / puzzle assembly (拼图) → Loopnow
- Bulk bank rebuild scripts → Loopnow (coding / scripts default to 02)

Ownership SSOT: `00_orchestrator/references/ownership-contract.md` §`{doc_root}` library lookup.
