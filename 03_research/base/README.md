# 03_research/base

Thin contracts in this repo (scope, bans, phase names, pointers). The recipe and the authority live in `03_research/advanced/`; each pack keeps its own data library (`rules/`, `data/`, `references/`), which is data and not the contract.

- design-study (house recipe: `03_research/advanced/radiology-design.md`; design/blueprints/ethics references in `03_research/base/design-study/references/`)
- clinical-translation absorbed 2026-12-11 into design-study (§ Clinical utility; pages under `design-study/references/clinical-translation/`) — not a fine id
- fill-protocol (Jinshan forms: `03_research/advanced/fill-protocol/`)
- find-journal (selection SOP: `03_research/advanced/journal-selection.md`)
- lit-search (workflow: `03_research/advanced/lit-bank.md`)
- verify-refs (protocol: `03_research/advanced/verify-refs.md`)
- lit-fulltext

Do not create these directory names (retired names are not runtime ids; see `tests/retired_ids.py`; live prose carries no archive labels):
lit-review, lit-cite, frontier-ideate, frontier-hypothesize.

Thin routers (capability, not full products):

- `lit-pipeline-router.md` — multi-source search → score → card (no cron product)
- `verify-refs/references/doi-crossref-field-audit.md` — DOI-first Crossref field audit
