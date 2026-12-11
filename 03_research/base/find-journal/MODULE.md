---
name: find-journal
label_cn: 选刊推荐
mount_status: absorbed_from_A
description: Recommend medical journals from curated JCR pools; format to target AIM after user confirms.
owner: 03_research/base/find-journal/MODULE.md
---

# find-journal

Contract only for find-journal engine: scope, bans, phase names, and pointers. The house working method and the revision authority live in `03_research/advanced/`; this file does not restate a procedure. Pack data (`rules/`, `data/`, `references/`) stays beside it as data.

Capability body: [SKILL.md](SKILL.md). Rules under `rules/`; list gates under `data/2026/`; post-choice format under `05_manuscript/base/journal-format-compliance/`.

Victor seat routing lives in this pack; advanced submission priors live in `{find_journal_submission}`. Do not vendor PHI / already-submitted priors here.

Companion house-style templates: `05_manuscript/base/write-paper/` (not the journal-selection engine).

## Venue compliance (P1 absorb)

Pre-submit pass/fail: `05_manuscript/qc/venue-compliance-minima.md` + currency `05_manuscript/qc/venue-currency.md`. Do not bundle LaTeX/BST here.
