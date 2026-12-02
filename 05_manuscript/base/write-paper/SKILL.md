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

Before `draft-section` / `full-imrad`, gather a short writing-entry summary: `05_manuscript/advanced/process/intake-brief.md`. It is not a QC gate or a new form. Then the study-type route.

## Study-type route

Before `draft-section` / `full-imrad`, load coarse study-type constraints: `05_manuscript/advanced/process/study-type.md` (part of `05_manuscript/advanced/route.md`, not a second router). Then the Claim Map.

## Claim Map (pre-draft)

Before `draft-section` / `full-imrad`, build or refresh the claim-evidence plan: `05_manuscript/advanced/process/claim-map.md`. It does not replace `evidence.md` or the claim QC files.

## Figure and table plan

After the Claim Map, plan which main-text displays are needed and why: `05_manuscript/advanced/process/figure-table-plan.md`. 02 still generates the graphics.

## Method-experiment alignment

When drafting or revising Methods, Results, or Discussion, run the two-way trace: `05_manuscript/advanced/process/method-experiment-align.md`. It is not a QC gate.

