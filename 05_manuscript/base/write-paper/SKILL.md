---
name: "write-paper"
domain: "05_manuscript"
description: Generic IMRAD draft plus venue house style / article shape. Language polish is another id. 选刊 stays in find-journal.
owner: "05_manuscript/base/write-paper/MODULE.md"
---

# write-paper

**Hard rule (writing):** process 否定句 / 未做类 / 不能解释为 / CYA hedges → Word 批注 only + 建议修改后内容; never body. Actively scan; do not silently delete or rewrite. See MODULE Hard rules §8 / AL-5.

**Hard rule (numbers):** take n, estimates, CI, and P only from the project's executed results HTML and its tables; do not recompute or invent missing fields. Do not describe an exploratory analysis as confirmatory. Canonical: `02_data-processing/base/stats-analysis/references/analysis-workflow.md`.

**Hard rule (format):** do not change the source manuscript's layout when writing; new-draft body defaults live in Rules. SSOT → `{RULES}\projects\manuscript-docx.md` §1 版式（不改原稿版式 + 新写稿正文默认）. Practice stays in `05_manuscript/advanced/Aitor-format.md` and `journal-format-compliance/references/house-style-defaults.md`.

Capability body: [MODULE.md](MODULE.md). Do not duplicate it here.

Venue shape is in this pack (MODULE mode `venue-shape`): `05_manuscript/advanced/venue/journal-family-writing-style.md`, `05_manuscript/advanced/venue/nature-family-shape.md`, `radiology-polishing/`, `references/journal-patterns-2023-2026.md`. Not a handoff. Not 选刊.

| Introduction | [radiology-writing/introduction.md](radiology-writing/introduction.md) |

## Vocab load (2026-10-17)

**First-pass must load** `05_manuscript/base/vocab/` (L1/L2/L3) before drafting. On top of it, `05_manuscript/advanced/vocab/` supplies the advanced L1 overrides and the L2 advanced phrase table (`05_manuscript/advanced/vocab/L2/preferred-advanced.md`); base stays canonical. See A gates.md check (b).

## Intake Brief

Before `draft-section` / `full-imrad`, gather a short writing-entry summary: `05_manuscript/base/write-paper/references/intake-brief.md`. It is not a QC gate or a new form. Then the study-type route.

## Study-type route

Before `draft-section` / `full-imrad`, load coarse study-type constraints: `05_manuscript/base/write-paper/references/study-type.md` (part of `05_manuscript/route.md`, not a second router). Then the Claim Map.

## Claim Map (pre-draft)

Before `draft-section` / `full-imrad`, build or refresh the claim-evidence plan: `05_manuscript/base/write-paper/references/claim-map.md`. It does not replace `evidence.md` or the claim QC files.

## Evidence and manuscript SSOT

Write from the verified Evidence Pack and this study's results HTML. Missing support → Evidence Request comment and Accept / Weaken / Delete (`05_manuscript/base/write-paper/references/evidence.md`); never invent citations or numbers. The manuscript SSOT is the Word `.docx` 通稿 — do not migrate the draft to a Markdown manuscript file as SSOT. `[EVIDENCE NEEDED]` is an optional shorthand for an Evidence Request, not a required body marker. `owner_verified` on a pack row records the owner's nod; it does not by itself block Accept or drafting.

## Figure and table plan

After the Claim Map, plan which main-text displays are needed and why: `05_manuscript/base/write-paper/references/figure-table-plan.md`. 02 still generates the graphics.

## Method-experiment alignment

When drafting or revising Methods, Results, or Discussion, run the two-way trace: `05_manuscript/base/write-paper/references/method-experiment-align.md`. It is not a QC gate.

## 伦理采集窗口核对

起草、改稿或核对写有数据采集时段的稿件（方法、伦理声明或流程图）时必须做本核对。设计阶段的说明仍见 `03_research/advanced/ethics.md` § Ethics validity period / 伦理期；**稿面窗口核对以本节为主条**。本条与伦理批件归位的日期门槛（≥2023-11-10）不是同一件事，不要写混。

先对出三件事，缺则报缺、不编造：

1. **批准日**
2. **批件载明的采集起止**（批件另写了采集窗口用该窗口；若只印了有效期 / 伦理期、没有另写采集窗口，则以该有效期作为批件窗口；不得把有效期起算日回填成批准日，也不得把稿面采集期回填成批件日期）
3. **稿面采集起止**（含流程图）

区间按闭区间：批准日当日计入，除非批件写明次日生效；结束日当日也计入。

| 设计 | 规则 |
|---|---|
| 前瞻性 | 稿面起点不早于批准日；若批件另有起始日，则取较晚者。终点不晚于批件载明的结束日。 |
| 回顾性 | 终点不晚于批件载明的结束日。若批件写了回顾起点，稿面起点也不早于该日。起点可以早于批准日，不要求批准之后才开始采集。 |

前瞻加回顾的研究按段分别套。有修正或延期批件时，以当前有效窗口为准。

对不上只向城城报（写出稿面窗口、批准日、批件窗口和差在哪一端），不擅自改稿面时间，也不在聊天、备忘录或记忆里写批件号。城城当轮裁定后按其书写。
