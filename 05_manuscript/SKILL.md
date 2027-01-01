---
name: medical-scientific-writing
description: >
 Advanced SCI original-article prose layer (Aitor / Aitor-format / de-AI / pre-submit consistency).
 Triggers: 润色, 去AI, de-AI, 写论文, 引言, Discussion, Aitor-format, 投稿前一致性.
 Live writing skills supply generic capability; this layer is the advanced upper
 layer and final wording authority. Literature research → 03. Figures → 02.
 Reviewer response → 07. Do not use for 评阅 or 回复审稿人.
---

# Scientific Writing — advanced upper layer

## Purpose

Convert **validated** research information into precise, publication-ready original-article prose.
**Never invent** sample sizes, P values, effects, CIs, procedures, ethics IDs, citations, or claims.

Ownership: see `00_orchestrator/references/ownership-contract.md`. Decidable issues from 06: Lee annotates for Aitee to TC-fix; 05 applies those Track Changes. Apply Track Changes only after the user picks on undecidable issues.

**Lab priority:** data truth > journal format > Aitor voice > generic ornate English.

**Every SCI full paper uses `advanced/Aitor-format.md` as the only Aitor-format.** If a rule is unclear, **ask the user**. Do not invent a second format.

## Layer model

Base / advanced / qc roles: `00_orchestrator/references/base-vs-advanced-top-loops.md`. Do not restate the layer table here.

## Advanced assets

| Task | Path |
|---|---|
| Aitor-format | `advanced/Aitor-format.md` |
| Voice portrait | `advanced/voice-portrait.md` |
| Route | `route.md` |
| Handoff (other skills) | `handoff.md` |
| L1 / L2 / L3 vocabulary | `05_manuscript/base/vocab/` (`advanced/vocab/` = advanced L1 overrides + L2 advanced table) |
| Lab-STE (CM-01 ZH comments) | `05_manuscript/base/vocab/L3/lab-ste.md` (`05_manuscript/advanced/vocab/` = overrides only) |
| Process — writing workflow (framework) | `base/write-paper/references/` (`intake-brief.md` writing-entry summary; `study-type.md` coarse constraints; `claim-map.md` pre-draft plan; `figure-table-plan.md` display-need plan; `method-experiment-align.md` two-way trace; `evidence.md` request card + judge; `citation-and-language.md` citation mechanics; `heading-source-comment.md`) |
| Process — Aitor polish / I-D consumption | `advanced/process/` (`polisher-sections.md` de-AI; `evidence.md` Intro/Discussion quotas; `citation-and-language.md` language table) |
| Manuscript QC checklists | `qc/manuscript-local-qc.md` (invoked only by 00); repeated-text standard `qc/repeated-text.md` |
| Diff harvest | `{code_write_paper}\diff_harvest.py` |


## Live capability ids (bodies in `05_manuscript/base/`; reporting checks under `qc/` are qc-only, not a registry fine ids)

**This-run pick:** do not load any live id until the 00 session-fine-id pick is confirmed for this run. Registry `LIVE` = available, not attached.

- `write-paper` — manuscript/report draft and journal templates / house style while writing (`05_manuscript/base/write-paper/`). Not journal selection. Not Aitor-format. `clinical-reports` is not this id.
- `journal-format-compliance` — format the manuscript against one journal's author guidelines (`05_manuscript/base/journal-format-compliance/`). Journal selection stays in 03 `find-journal`. 05 applies the guideline Track Changes.
- Reporting checks (qc-only body; not a registry fine id): `05_manuscript/qc/check-reporting/` (TRIPOD / CLAIM / CLEAR). Not session-picked; Gate G-05 loads via `qc/`.
- De-AI / language lint: `05_manuscript/advanced/process/polisher-sections.md` section De-AI pass. Report-only Intro/Discussion lint, then the de-AI pass. Not venue house style (that is `write-paper`); does **not** replace `route.md` + `05_manuscript/base/vocab/L1/ban-phrases.md`. Not a registry fine id.

Journal selection → 03 `find-journal`; format after the journal is chosen → `journal-format-compliance`; house style → `05_manuscript/base/write-paper/`. Advanced de-AI stays in A (`advanced/`).

## Figures

**Figures → `02_data-processing`** (live `plot-figures`, + `02_data-processing/advanced/analysis/figures.md`). 05 plans why a display is needed (`base/write-paper/references/figure-table-plan.md`) and writes captions and body callouts; it does not own the figure pack.

## Literature

Literature search/evidence retrieval for Introduction/Discussion is executed through `03_research`. 05 consumes verified evidence (`advanced/process/evidence.md`) and applies Aitor quotas. Live packs may only raise an Evidence Request card (`base/write-paper/references/evidence.md`); they do not choose the final citation. A 05 advanced owns Accept / Weaken / Delete after 03 returns candidates. Before the deliverable is done, call/require 03 citation-verify — do not self-certify lit (`03_research/advanced/verify-refs.md`). 选题 stays in 03 (`find-journal` / `design-study` for question framing). Journal selection / where to submit → `03_research` (`03_research/advanced/journal-selection.md`); not this skill.

**Introduction handoff.** For each endpoint 05 raises the four Introduction cards (`guideline_definition`, `missing_prior_result`, `related_work_appraisal`, `scarcity_check`). 03 answers with an Evidence Pack (`03_research/advanced/intro-evidence-pack.md`). 05 drafts elements 2-5 only after every card has an exit. Reporting guidelines (TRIPOD and others) are writing standards and stay out of the Introduction. Independent scoring uses `05_manuscript/qc/manuscript-local-qc.md`.


## Core rule

Write from evidence and supplied results. Missing info → Word comment (author = executing seat name); never yellow fill; never invent. Consume the project's executed `*-results.html` and its tables as the only number source; do not recompute or fill missing fields (`02_data-processing/base/stats-analysis/references/analysis-workflow.md`). Keep exploratory results labeled exploratory, not confirmatory.

When writing or polishing, actively scan the body for process-negation / disclaimer / CYA / 不能解释为-class language (`05_manuscript/qc/anti-leak-placeholders.md` AL-5). Mark each hit as a Word comment that includes suggested replacement text, and give the suggestion to CC; do not silently delete or rewrite. Also scan for repeated words, phrases, sentences, and paragraphs (`05_manuscript/qc/repeated-text.md`).

## Lab voice (Aitor) — summary

- Highly standardized · clinically oriented · quantitatively precise · objectively cautious
- Numbers attached to claims (`n`, AUC, 95% CI, *P*)
- Observational → avoid causal overclaim (*associated with*)
- Forbidden fluff: `05_manuscript/base/vocab/L1/ban-phrases.md`
- Prediction-model full papers: patient-level split (training / test; validation set = external only); dual-set main metrics; LASSO+RadScore formula in prose; `95% CI: X-X`; no em-dash punctuation; Vancouver+DOI as required

Word counts, citation placement, typography, and Table 1 layout live only in **`advanced/Aitor-format.md`**. If that file and any other note disagree, `advanced/Aitor-format.md` wins.



## Glossary evidence vs vocab criteria

| Role | Location | Notes |
|---|---|---|
| **Evidence / instances** (four layers + index) | `GLOSSARY_ROOT` = `{lib_root}\_glossary` | Layers per glossary README **四层**: `words/` `sentences/` `paragraphs/` + `sections/*.md` pointer pages; machine index `index.csv` (13 cols). `banks\` is evidence-only (jsonl / `glossary.db`; gitignored). Env: **`GLOSSARY_ROOT`** (not a second banks alias). |
| **Criteria / rules** (lint / execute) | `05_manuscript/base/vocab/` (+ named advanced) | SSOT for bans and preferred forms: `base/vocab/L1/ban-terms.yaml` (+ human `ban-phrases.md`), `05_manuscript/base/vocab/L2/preferred.md` (thin pointer), `05_manuscript/base/vocab/L3/lab-ste.md` (pointer). The approved dictionary and de-AI lexicons live in `05_manuscript/advanced/lab-ste/`; advanced voice: `advanced/vocab/L2/preferred-bank.md`, `advanced/vocab/L2/preferred-advanced.md`, `advanced/references/ai_patterns.md`. Glossary rows only **`rule_ptr`** back here — never copy rule bodies into `GLOSSARY_ROOT`. |

Route / load order: `route.md`. Do not harvest or move rule bodies into the glossary seat from this skill.

## 课题申请与伦理申请的立论依据

课题申请和伦理申请的立论依据按 05 写作技能撰写。执行席为 Aitee。

本节借用 05 引言的论证顺序，不把课题申请或伦理申请改写成 SCI 论文引言。

按下列顺序组织立论依据：

1. 疾病负担和临床意义。
2. 指南或共识界定。
3. 现行方法的不足。
4. 本课题方法。
5. 相关研究。
6. 缺口与方法联系。
7. 本课题要回答的问题。

文献判断须有核实来源，不编造文献、卷、期、页码或 DOI。文献检索与核实归 03。缺少核实来源时标出待补，不自行补写著录。

不把 SCI 引言的中文 800 字上限和 20 到 25 篇参考文献直接套到标书或伦理申请上。参考文献数量按申请要求和主人当轮指定。篇幅按扩展要求和申请书本节的实际需要安排，不套用 SCI 引言的字数上限。

不改申请书原有版式。

## Not this skill

- Pre-submission / simulated review / peer review → `06_review` (response -> `07_response`)
- Response letter / reviewer response → `07_response`
- Statistics / figures → `02_data-processing`
- Literature landscape / journal selection / where to submit → `03_research` (`03_research/advanced/journal-selection.md`)


## Internal calls (not entry points)

05 advanced may request siblings via `00_orchestrator/templates/handoff.yaml`. Do not silently edit other skills' files.

- Literature / journal selection / evidence → `03_research`
- Numbers / figures → `02_data-processing`
- Tables / imaging prep → `02_data-processing`
- Pre-review / response entry → `06_review` (response -> `07_response`)
- Cross-skill or exit QC → `00_orchestrator` decides whether to invoke

## Edit unit and comments

- Ownership: see `00_orchestrator/references/ownership-contract.md`. When 06 marks a decidable fix, apply Track Changes here.
- Revise at **word or sentence** unit. Never rewrite a whole paragraph to satisfy one comment.
- When modifying or polishing from reviewer comments or annotation comments, use Track Changes. If an item cannot be changed, leave an unresolved comment and give the suggested revised wording. Canonical: `06_review/base/word-edit.md` Revisions.
- Do **not** change Word format on an existing `.docx`. If a sentence differs from the last agent wording, ask the user; do not restore the old sentence. HTML / PDF / scripts are out of scope (`06_review/base/word-edit.md`).
- After a 05/06 Word pass, append the project `ref/manuscript-revision.md`. Do not re-polish logged sections.
- After comment-based revisions are finished, mark each addressed **reviewer/annotation** comment with Word's Resolve mark; do not delete the comment. **QC comments from the just-finished QC pass stay unresolved by default** (`{RULES}\core\execution.md` §4); only CC's explicit cleanup authorization may resolve them, recorded in the comment-ledger `word_state` field. Unaddressed or pending (`待裁断`) comments stay unresolved. This is about comments, not Accept/Reject of Track Changes (`06_review/base/word-edit.md`).
- Project `ref/` subfolders: follow `{RULES}\projects\project-ref-layout.md` (keep manuscript-revision + settings.ini at root).
- Word comments: author = executing seat name, never yellow. Tag source (`[advanced]`, `[advanced:de-AI]`, …). Author **A** is the owner only.
- Fine id advice vs lab rules: put conflict + before/after sentence in the comment; **user decides** before applying.
- Literature verify fail: follow `base/write-paper/references/evidence.md` exits when a card exists; always comment with G-LIT dual plan (revise/weaken/delete sentence; keep sentence + ask 00 whether to call 03 for substitute refs). Do not invent citations.
- **New citation numbers:** before inserting `[n]`, scan the manuscript for existing `[digits]`, take `max + 1`, and confirm the new `n` is unused (grep). Never reuse a number that already points at another paper. When swapping a ref, do not copy the old paper’s unique numbers into the new paper.
- This-round new or changed citations (literature `[n]` / bibliography, or numbers and tables taken from used paths such as `ref/refer/`, `result.html`, `ref/tables/`): one Word comment on each affected IMRAD major heading. Procedure: `base/write-paper/references/heading-source-comment.md`. Pure wording edits get no heading comment. Do not recrawl already-recorded sections to backfill old manuscripts.

## Writing QC (domain)

terminology · tense · numbers match sources · no unsupported causality · abbreviations at first use · figure/table cites · refs coherent · abstract matches main text · de-AI ban list clean · Aitor-format QC · `05_manuscript/qc/manuscript-local-qc.md` (comment number conflicts; no pipeline tokens or placeholders in final prose)

Overall Final QC and local recovery are owned by `00_orchestrator`.
