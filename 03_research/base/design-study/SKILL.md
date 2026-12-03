---
name: "design-study"
domain: "03_research"
description: Study design, feasibility, validation blueprints.
owner: "03_research/base/design-study/MODULE.md"
---

# design-study

Capability body: [MODULE.md](MODULE.md). Do not duplicate it here.

## Hard constraints (project-start)

- When starting a project, run this chain **before** analysis: `design-study` → `lit-search` → `verify-refs`.
- Name the guideline that defines the endpoint or clinical decision (issuing body + year) before `lit-search`.
- Do not invent clinical numbers.
- Before fixing a collection window, run the check in `05_manuscript/base/write-paper/SKILL.md` § 伦理采集窗口核对.
- Project-start literature deliverables (NLM + abstracts) land under `ref/refer/` after `lit-search` / `verify-refs`.
- Persist every `design-study` result in the project `ref/` folder: write `ref/design-study.md` from [references/design-study-result.md](references/design-study-result.md). Do not leave the result only in chat.
- Before formal statistics, write `ref/design-lock.md` from [references/design-lock.md](references/design-lock.md) (keywords, research gap, hypothesis, partial citations, inclusion/exclusion, statistical path) and wait for the owner to accept it. Do not start `stats-analysis` or the statistics pipeline until that lock is accepted (`done` is not `accepted`). Optional template sections 7–8 (falsification; contribution comparison) may be filled; they are not part of lock acceptance until the owner so decides.
- During brainstorming or topic exploration, run `lit-search` (then `lit-fulltext` for obtainable full text) before locking `ref/design-lock.md` or the R3 design card. Do not lock a design on an un-searched brainstorm. Appraisal and missing-full-text handoff: `03_research/base/lit-search/references/literature.md` § Appraisal during brainstorm / exploration.
