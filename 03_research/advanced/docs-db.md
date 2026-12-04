# `{doc_root}` document-library lookup (Victor)

**Standing rule (2026-11-29 t2405u):** searching / looking up / inventorying `{doc_root}` / `{lib_root}` is **Victor’s** job. Aitor routes and monitors. (2026-10-21 Bai assignment retired.)

**Tree revision (2026-10-23):** machine library is **`{lib_root}`** (same as `{doc_root}` after flatten; former nested `{lib_root}/`, itself renamed from `03-research/`; skill seat `03_research` unchanged). SSOT lit index: `{lib_root}\lit-bank\index.csv`. **Method absorb (2026-10-23):** `{lib_root}\{lab-ref-method,lit-bank-method,lab-ste,scanner-registry}` + `study-design\fill-protocol\ethics-form-pack.md`（已吸收；原路径已不在 `_library`） → digests in `03_research/advanced/references/` + `fill-protocol/ethics-form-pack-digest.md` + expanded `05_manuscript/base/vocab/L3/`; methods originals `{DEL}\_keep-do-not-purge\_by-function\20261129-intake\_lab\originals\_Docs-library-methods-20261023` (retired library-methods originals) (`lit-corpus-method\` etc.; `{DEL}\_by-project\library-methods-20261023\` **absent**); durable a retired harvest-sources park under `{del_root}` (includes `lit-bank-method\`). Live scanner xlsx → `{lib_root}\scanner-registry\scanner-parameter-registry.xlsx` (t1553u; was briefly under `templates\`). Figure palettes **absorbed 2026-11-01 (t1560u) / landed t1712u** → `{SKILLS}\02_data-processing\base\plot-figures\references\lab-palettes.md` （`_library\figures` 已退役 → park `harvest-sources-park\library-figures-20261023\`）. Ethics / lab-ref-ranges / lit-bank data **untouched**.

**Live tops (t2397u):** lookup starts at `{lib_root}` / `{doc_root}`（含 `glossary` / `references` / `ethics` / `journals` 等摊平席）, `templates`, `test`, `harvest`. mem 在 `{mem_root}`；三仓在 `{github_root}`。 `_bank` **retired 2026-11-01** → `{lib_root}\glossary`（四层 + sections 指针页）+ `{lib_root}\glossary\banks`（证据层）；`_code` **retired 2026-11-01** → `{code_stats}`. Older names (`00-inbox`, `01-thesis`, `02-manuscripts`, `03-review-replies`, `04-lab-reference`, `05-grants`, `06-review-bank`, `07-ethics`, `doc-word`) are **retired**. Human seats `03-research` / `05-manuscript` / `06-review` / `07-response` are **retired** (parked under `{DEL}\_keep-do-not-purge\_by-function\20261129-intake\_lab\originals\_Docs-03-07-seats-20261023` (retired 03-07 seat originals)) — do not treat those folder names as live `{doc_root}` tops. Map table: `{doc_root}\README.md` + `STRUCTURE.md`.

## When

Owner (or Aitor handoff) asks to 查 / 找 / 检索 / 盘点 / 定位 anything that lives in:

| Folder | Typical ask |
|---|---|
| `_library` (ex-`03-research`) | lit-bank library, 选刊, ethics (incl. PHI), ~~lab-ste~~（absorbed 2026-10-23；全本 2026-11-14 进技能仓 = `{doc_lab_ste}`）/ lab-ref-method / lit-bank-method / scanner-registry（方法原文：`{DEL}\_keep-do-not-purge\_by-function\harvest-park-retired-20261114\harvest-sources-park\library-methods-20261023`） / lab-ref-ranges, study-design (STROBE→templates; fill-protocol digest); ~~papers/fulltext/grants~~ → HISTORIC `{DEL}\_by-project\library-ftp-20261023\`（已清；耐久 = Word 原件 `{doc_grants}`） (digest: grant-* digests under `03_research/advanced/references/` + `papers-card-schema.md`; durable = `{doc_grants}`). Scanner gap (Skyra / Sensation **not found**; do not invent parameters): `references/scanner-registry-digest.md` |
| `{lib_root}\glossary`（ex-`_bank`, 2026-11-01） | 自有写作语料：四层 `words/` `sentences/` `paragraphs/` + `sections/` 指针页 + `index.csv` 13 列（全席位根 = `{doc_glossary}`）；证据层 `banks\`（jsonl + `glossary.db` FTS；GATES.md 已清）。审稿文本 `{doc_glossary}\banks\review-text.jsonl`（+ `REVIEW-TEXT.tsv`）；回复 `{doc_glossary}\banks\flattened.jsonl`；段落层 `{doc_glossary}\banks\paras.jsonl` |
| `templates` | skill-pinned gold templates (`Aitor-format-gold-response.docx`, `ethics-blank`, STROBE); scanner xlsx live under `{lib_root}\scanner-registry\`；palettes → `02_data-processing/base/plot-figures/references/lab-palettes.md` |
| `mem` | long-term memos (not a second Rules/Skills tree) |
| `{github_root}` | clones: MY-SKILLS `{skills_git}`, MY-RULES `{rules_git}`; stats engine + tools `{code_stats}`（retired path: `_Docs\_code`，2026-11-01, t1521u） |
| `test` | bank QC `{code_bank_qc}` |
| `harvest` | harvest SSOT `{doc_skill_harvest}`; durable park `{del_root}` |

**Word originals** are not inside the `{doc_root}` tree: `{doc_word_archive}`（原 `{DEL}\_by-project\word-sources\` park 已清；t1490u）。

**Moved to `{DEL}`（`.Del`）(not live):** `03-research\briefs` (historical; now under `{DEL}\_keep-do-not-purge\_by-function\20261129-intake\_lab\originals\_Docs-struct-20261022\03-research\briefs`), `07-response\reply-units`, `_bank\md-build` → `{DEL}\_keep-do-not-purge\_by-function\20261129-intake\_lab\originals\_Docs-struct-20261022` (retired structure originals) (folder shrink 2026-10-23). Former `05-manuscript` / `06-review` / `07-response` human seats are under `{DEL}\_keep-do-not-purge\_by-function\20261129-intake\_lab\originals\_Docs-03-07-seats-20261023` (retired 03-07 seat originals), not live tops.

## How

1. Start from README + STRUCTURE + the relevant index when present: grant digests under `03_research/advanced/references/`（HISTORIC park grants index cleared；t1490u） / skill `grant-index-digest.md`; live review text `{doc_glossary}\banks\review-text.jsonl`; `<topic>\INDEX.md`. Do not open retired `06-review\00-index.csv` as a live index.
2. Prefer filename + index hits; open files only as needed (read-only).
3. Reply in Chinese: **paths first**, then 2-6 lines of what was found; list approval numbers for ethics.
4. `{lib_root}\ethics`: minimize PHI in chat; never commit ethics originals to GitHub. JIEC2025-S79 follow-up review locked files — do not edit.

## Out of scope

- Web / PubMed literature → Victor
- Writing Track Changes on a live manuscript → Aitee
- Stats / puzzle assembly (拼图) → Loopnow
- Bulk bank rebuild scripts → Loopnow (coding / scripts default to 02)

Ownership SSOT: `00_orchestrator/references/ownership-contract.md` §`{doc_root}` library lookup.
