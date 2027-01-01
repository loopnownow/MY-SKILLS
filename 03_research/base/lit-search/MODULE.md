---
name: "lit-search"
domain: "03_research"
trigger: ["文献检索", "PubMed", "search"]
outputs: ["search_set"]
owner: "03_research/base/lit-search/MODULE.md"
---

# Literature search

Contract only for lit-search (query and screening): scope, bans, phase names, and pointers. The house working method and the revision authority live in `03_research/advanced/`; this file does not restate a procedure. Pack data (`rules/`, `data/`, `references/`) stays beside it as data.

Generic search / source hierarchy / public datasets for radiology AI.
Advanced search logs and the lit bank stay in `03_research/advanced/`.

## Open these files

| File | Open when |
|---|---|
| [references/literature.md](references/literature.md) | Searching, screening or organizing literature; concept combinations, source hierarchy, 2023-2026 evidence layer; complementary search directions; medical comparison matrix (prior-art); appraisal during brainstorm / exploration; **Search log** (`ref/refer/search_log.csv` every run); scope lock vs design-lock Pre-search plan |
| [references/search_log.template.csv](references/search_log.template.csv) | Header template copied to the project as `ref/refer/search_log.csv` on first use |
| [references/contradictions.md](references/contradictions.md) | Template for `ref/refer/contradictions.md`: mutually contradictory findings to keep visible in Intro/Discussion |
| [references/public-datasets.md](references/public-datasets.md) | Public datasets (TCIA, TCGA, GEO, CPTAC, IDC), external-validation cohorts, public-data mechanism work |
| [references/sources.md](references/sources.md) | The user asks why a rule exists, or advice turns on a current reporting guideline |
| [references/library-intake.md](references/library-intake.md) | Sending search results into `_library`: the three-field intake gate (DOI, L1/L2, `source_project`), family L1/L2 choice, project-side pointers only, and the two-ledger split (bibliography pool vs entity index). `search_log.csv` is a strategy ledger, not a retrieval snapshot |

## Handoffs

- Read full text / verify a DOI → `verify-refs`
- Retraction status of a cited paper → `verify-refs` (integrity stage)
- Full text / OA PDF batch → `lit-fulltext`
- journal selection → `find-journal` (not this pack)
- Advanced lit bank and intake → `03_research/advanced/lit-bank.md`, `03_research/advanced/intake.md`

Bibliographic intake in `{lib_root}\_references\_lit-bank`: [references/lit-bank-index.md](references/lit-bank-index.md).
