---
name: "design-study"
domain: "03_research"
description: >-
  Study design, feasibility, validation blueprints. Also clinical translation, reader studies,
  prospective/real-world plans, PACS/RIS workflow and deployment readiness. Triggers: 研究设计, 可行性, 样本量框架, 读者研究, reader study, 临床转化,
  clinical translation, 前瞻性验证, PACS/RIS, deployment readiness.
owner: "03_research/base/design-study/MODULE.md"
---

# design-study

Capability body: [MODULE.md](MODULE.md). Do not duplicate it here.

## Hard constraints (project-start)

- When starting a project, run this chain **before** analysis: `design-study` → `lit-search` → `verify-refs`.
- A clinician-impact claim needs a designed reader study; a deployment claim needs prospective/real-world evidence. Retrospective AUC is not clinical readiness.
- Name the guideline that defines the endpoint or clinical decision (issuing body + year) before `lit-search`.
- Do not invent clinical numbers.
- Before fixing a collection window, run the check in `05_manuscript/base/write-paper/SKILL.md` § Ethics collection-window check.
- Project-start literature deliverables (NLM + abstracts) land under `ref/refer/` after `lit-search` / `verify-refs`.
- Persist every `design-study` result in the project `ref/` folder: write `ref/design-study.md` from [references/design-study-result.md](references/design-study-result.md). Do not leave the result only in chat.
- Before formal statistics, write `ref/design-lock.md` from [references/design-lock.md](references/design-lock.md) (keywords, research gap, hypothesis, partial citations, subject inclusion/exclusion, statistical path) and wait for the owner to accept it. Do not start `stats-analysis` or the statistics pipeline until that lock is accepted (`done` is not `accepted`). Optional template sections 7–8 (falsification; contribution comparison) may be filled; they are not part of lock acceptance until the owner so decides.
- Before `lit-search`, fill the **Pre-search literature plan** in `ref/design-lock.md` (research question for the search, literature inclusion/exclusion, evidence grade plan). That block is required before search and is **not** one of the six stats-lock acceptance sections. Literature I/E ≠ subject I/E (§5).
- During brainstorming or topic exploration, run `lit-search` (then `lit-fulltext` for obtainable full text) before locking the six-section stats lock or the R3 design card. Do not lock a design on an un-searched brainstorm. Appraisal and missing-full-text handoff: `03_research/base/lit-search/references/literature.md` § Appraisal during brainstorm / exploration. Owner questions during brainstorming: `00_orchestrator/workflows/question-to-reference.md` § R1 Brainstorming.
- After `lit-fulltext`, returning to `design-study` to refresh the blueprint or lock is allowed. If full-text reading shows the research question or literature scope must widen or shrink, **stop and ask the owner**; update `ref/design-lock.md` only after the owner nods. Do not silently expand, shrink, or reframe the question during search.
