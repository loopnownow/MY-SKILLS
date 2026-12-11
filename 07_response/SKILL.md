---
name: medical-manuscript-response
description: >
  Advanced response-letter upper layer. Entry for response letter is 07.
  Triggers: 回复审稿人, response letter, point-by-point / 逐点回复, rebuttal, 审稿回复, cover letter, 校样 / proof.
  Final authority for point-by-point response and resolution status.
  Live revise / tighten-response use source my-skills under `07_response/base/`.
  Tone-only polish is an on-demand mode of tighten-response. Point-by-point structure stays revise.
  Re-review stays in 06. Prose Track Changes to 05. Literature to 03.
---

# Manuscript Response -- advanced upper layer

**Route:** `route.md`. **Handoff:** `handoff.md`.

## Purpose

Draft and adjudicate point-by-point response letters and resolution status.
Never invent rescue experiments, missing AUCs, ethics IDs, or unrun analyses.
When checking numbers against official results, or drafting a response, LLM / agents may hand-calculate according to this seat's base skills, only for checking and critique. Compare against the official `*-results.html`. Do not change official numbers or write hand-calculated figures into the manuscript or letter as new results. Hard rule: `{RULES}/zones/zone-projects.md`.
Do not rewrite the manuscript here -- changed sentences go to `05_manuscript`.
Ownership: see `00_orchestrator/references/ownership-contract.md`.

**Response enters through `07_response` only** (not 06).

## Layer model

Base / advanced / qc roles: `00_orchestrator/references/base-vs-advanced-top-loops.md`. Do not restate the layer table here.

## Advanced assets

| Task | Path |
|---|---|
| Response letter voice + opener templates | `advanced/response.md` |
| Resolution protocol (issue card, roles, exits) | `base/revise/references/resolution-protocol.md` |
| Route | `route.md` |
| Handoff | `handoff.md` |

## Live capability ids (bodies in `base/`; source my-skills)

- `revise` -- point-by-point structure (`07_response/base/revise/`); includes the `proof` mode for journal proofs (proof comments), see `base/revise/references/proof-mode.md`
- `tighten-response` -- tightening plus on-demand tone-polish (`07_response/base/tighten-response/`). A former tone-only pack was absorbed here; structure stays `revise`.

07 is final authority for Resolved / Partially resolved / Unresolved / New issue and letter voice.

**Exit gate: G-07** (defined in `00_orchestrator/gates.md`; class QUALITY). Every response point is either resolved with a traced manuscript change or recorded as unresolved; the letter must not claim a fix that the manuscript does not contain. 00 runs the gate; a FAIL loops back here for local rework.

## Not this skill

- Pre-review / peer-review / re-review -> `06_review`
- Manuscript prose / polish -> `05_manuscript`
- Literature -> `03_research`
- Stats / figures -> `02_data-processing`
