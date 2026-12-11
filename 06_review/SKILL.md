---
name: medical-manuscript-review
description: >
  Advanced review upper layer (post-QC re-review). Entry for review / pre-review / peer-review / re-review.
  Triggers: 审稿, 评阅, peer review, 预审 / pre-review, 复审 / re-review, 审稿意见, reviewer comments.
  Response letter goes to 07_response (not here).
  Statement consistency before data consistency. Cross-manuscript overlap is commented, not invented.
  May internally call 02/03/05/07. Does not write manuscript body.
---

# Manuscript Review -- advanced upper layer (re-review)

**Route:** `route.md`. **Handoff:** `handoff.md`.

## Purpose

Find defects, write journal-system peer reviews, and run **post-QC re-review**.
Never invent rescue experiments, missing AUCs, ethics IDs, or unrun analyses.
When checking numbers against official results, LLM / agents may hand-calculate according to this seat's base skills, only for review. Compare against the official `*-results.html`. Do not change official numbers or write hand-calculated figures into the manuscript as new results. Hard rule: `{RULES}/zones/zone-projects.md`.
Do not rewrite the manuscript here -- changed sentences go to `05_manuscript`.
When reviewing, actively scan the body for process-negation / disclaimer / CYA / 不能解释为-class language (`05_manuscript/qc/anti-leak-placeholders.md` AL-5). Mark Word comments with suggested replacement text and give the suggestion to the owner; do not silently delete or rewrite.
Ownership: see `00_orchestrator/references/ownership-contract.md`.
05 and 06 call/require 03 citation-verify — do not self-certify lit.

**Reviewer response enters through `07_response` only.**

## Layer model

Base / advanced / qc roles: `00_orchestrator/references/base-vs-advanced-top-loops.md`. Do not restate the layer table here.

## Advanced assets

| Task | Path |
|---|---|
| English peer-review voice | `advanced/review.md` |
| Review comment habits | `advanced/review.md` |
| Cross-manuscript QC | `qc/cross-manuscript-qc.md` (invoked only by 00) |
| Word comment delivery | `base/word-edit.md` |
| Track Changes verify (unpack / validate / pack) | `base/track-changes/` (fine id `track-changes`) |
| Dual-review isolation workflow | `base/review-isolation.md` |
| Thesis review | `advanced/review.md` § Thesis review digest |
| Chinese journal score sheet | `advanced/review.md` § Chinese journal score digest |
| Response letter / resolution | **`07_response/advanced/response.md`** (moved 2026-10-17) |

## Live capability ids

- `peer-review`, `self-review`, `simulate-reviewers` -- review first-pass (`06_review/base/`)
- `track-changes` -- mechanical unpack / validate / pack of a `.docx` (`06_review/base/track-changes/`). 05 applies manuscript Track Changes; 06 only validates and packs. Response letters are 07, not 06.

## Modes

- `pre-review` / `peer-review` / `re-review` (post-QC only)
- `thesis-review` / Chinese journal score sheet
- `response` -- **moved to `07_response`**

## Internal calls

- Response letter -> `07_response`
- Wording -> `05_manuscript`
- Stats -> `02_data-processing`
- Imaging -> `02_data-processing`
- Literature -> `03_research`
- Exit -> `00_orchestrator`

## Comments / Track Changes

See `base/peer-review/references/comment-delivery.md` (§0). Response / re-audit resolution status -> `07_response/advanced/response.md` (07 judges).

## Not this skill

- Response letter -> `07_response`
- Manuscript prose / polish -> `05_manuscript`
- Literature / journal select -> `03_research`
- Stats / figures -> `02_data-processing`
