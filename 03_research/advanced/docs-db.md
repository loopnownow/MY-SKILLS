# `{doc_root}` document-library lookup (Victor)

**Standing rule (2026-11-29 t2405u):** searching / looking up / inventorying `{doc_root}` / `{lib_root}` is **Victor's** job. Aitor routes and monitors.

**Map first:** live tops are listed in `{doc_root}\README.md` + `STRUCTURE.md`; the full rename / retirement history (2026-09 → 2026-11, retired seats, harvest parks, moved-to-`{DEL}`) is in `{doc_root}\MOVED-FROM.md` §「2026-12-11 — 03_research 技能快照外移」. Do not re-derive path history here, and never treat a retired name as a live top.

## When

Owner (or Aitor handoff) asks to 查 / 找 / 检索 / 盘点 / 定位 (search / find / retrieve / inventory / locate) anything under:

| Folder | Typical ask |
|---|---|
| `references\` | Full-text literature entities (PDF/HTML, DOI-named) + `index.csv` |
| `lit-bank\` | Bibliographic `index.csv` (NLM citations, result/conclusion, themes) + rebuild-method digest |
| `journals\` | Journal pool `index.csv`, `l1-l2-map.csv`, submitted whitelist, submission priors, journal-pattern snapshot |
| `ethics\` | Approval letters (with PHI), `approvals-index.xlsx`, extract/sections, `forms\` fixed form fields |
| `lab-ref-ranges\` / `scanner-registry\` | Reference-interval / scanner-parameter workbooks + each method digest (`{lib_root}\lab-ref-ranges\method-digest.md`, `{lib_root}\scanner-registry\method-digest.md`) |
| `glossary\` | In-house writing corpus in four layers + `banks\` evidence layer |
| `templates\` | Gold templates (Aitor-format, ethics-blank, STROBE) + `design\` snapshot |
| `test\` / `harvest\` | bank QC (`{code_bank_qc}`) / harvest ledger |
| `{mem_root}` · `{github_root}` | Long-term memo / three-repo clones |
| `{doc_grants}` | Grant-proposal Word originals + `_digests\` |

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
- Stats / puzzle assembly → Loopnow
- Bulk bank rebuild scripts → Loopnow (coding / scripts default to 02)

Ownership SSOT: `00_orchestrator/references/ownership-contract.md` §`{doc_root}` library lookup.
