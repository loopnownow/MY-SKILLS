---
name: "lit-search"
domain: "03_research"
description: Literature search, sources, public datasets.
owner: "03_research/base/lit-search/MODULE.md"
---

# lit-search

Capability body: [MODULE.md](MODULE.md). Do not duplicate it here.

## Hard constraints (project-start)

- When invoked inside `project-start-lit`: target about **30** related papers from the last **5 years**.
- **Must include** diagnostic criteria and international guidelines.
- If related to the owner's prior publications, cite **at most 5** of those.
- Chain order: after `design-study`, then `verify-refs`, then `lit-fulltext`.
- Project-start deliverables land under `ref/refer/` (not the `ref/citation/` audit ledger).
- Brainstorming / topic exploration / question-to-reference R1-R2 must run this search. Do not lock a design on an un-searched brainstorm.
- Appraise retrieved items by evidence level, relevance to keywords or related content, diagnostic criteria, guidelines, and year. Recipe: [references/literature.md](references/literature.md) § Appraisal during brainstorm / exploration.
- Before searching, require the Pre-search literature plan in `ref/design-lock.md` (search question, literature inclusion/exclusion, evidence grade plan). Do not invent or quietly change that plan during the run. If full-text reading shows a scope change is needed, stop and ask the owner; only then return to `design-study`.
- Every search lands rows in the project `ref/refer/search_log.csv` (template: [references/search_log.template.csv](references/search_log.template.csv)). Columns and fill rules: [references/literature.md](references/literature.md) § Search log. This is a strategy ledger, not a PDF or snapshot store (see [references/library-intake.md](references/library-intake.md)).
- Record mutually contradictory findings in `ref/refer/contradictions.md` (template: [references/contradictions.md](references/contradictions.md)) and/or the Evidence Pack `conflicts_with` field. Do not collapse disputes into consensus prose.
- Obtain full text when it is available (`lit-fulltext`). If it is not, keep the abstract and bibliographic record. Important items without full text must be reported to the owner for the owner to provide, then landed in the library. Do not drop those records.

Bibliographic intake in `{lib_root}\_references\_lit-bank`: [references/lit-bank-index.md](references/lit-bank-index.md).
