---
name: "revise"
domain: "07_response"
trigger: ["回复审稿人", "point-by-point", "回信", "rebuttal", "校样", "proof"]
outputs: ["response_letter", "revision_checklist"]
owner: "07_response/base/revise/MODULE.md"
---

trigger is documentation only; not independently discoverable.

# Reviewer response (point-by-point)

Draft a submittable point-by-point letter. Self-audit is `self-review`. Other-paper
review is `peer-review`. Contract only: the letter voice and opener templates are `07_response/advanced/response.md`; the resolution protocol is `references/resolution-protocol.md`; scores are `07_response/qc/`.

## When to open

| File | Open when |
|---|---|
| [mode-3-response.md](references/mode-3-response.md) | Letter skeleton and workflow |
| [rebuttal-protocol.md](references/rebuttal-protocol.md) | Full protocol: atomize, three hard gates, analysis triad, journal default, checklist + claim-audit handoff |
| [action-mapping.md](references/action-mapping.md) | Map each comment to a manuscript action |
| [response-audit-gate.md](references/response-audit-gate.md) | Provenance / commitment / coverage gates + locatable ledger |
| [response.md](references/response.md) | Common imaging-AI comment routes |
| [proof-mode.md](references/proof-mode.md) | Journal proof queries: taxonomy, reply skeletons, three gates, metadata checklist |
| [docx-comment-repair.md](references/docx-comment-repair.md) | Filling placeholders, batch-inserting or cleaning Word comments, verifying tracked-change claims |
| [external-principles.md](references/external-principles.md) | Cross-pack principles (non-fine id): reviewer isolation + anti-bloat |

## Hard rules

- One comment → one response. Do not invent unrun experiments.
- Sentence rewrites → `write-paper` / advanced De-AI.
- Tone-only softening of an existing letter → `tighten-response` mode `tone-polish`. This pack keeps point-by-point structure.
- After letter changes numbers → `06_review/base/self-review/references/paper-claim-audit.md`.
- Editing an existing response letter uses Track Changes; see `07_response/advanced/response.md` Hard rules and `{RULES}\projects\manuscript-docx.md` (after §M1).
- **Negation / incompleteness:** Process negation that flags work not done or CYA hedges (e.g. 「某某未做」「我们未做」「未进行…»; *we did not* / *not performed* / *was not done* / *not examined*) **must not appear in the body** (manuscript, revised manuscript, or response letter). Put them **only** in Word comments (author = executing seat name), and every such comment **must** include **suggested replacement text**. Bare flags fail. Does **not** ban empirical negative findings that are study results (e.g. *no significant difference*, *X was not associated with Y*). Canonical: `05_manuscript/qc/anti-leak-placeholders.md` AL-5; `07_response/qc/disclaimer-comment-only.md`.
- **Proof mode:** journal proof queries route to `references/proof-mode.md`. Three gates apply before the file is returned: G-P1 every query answered and no empty reply, G-P2 every claimed fix locatable in text or figure, G-P3 no contradiction between replies or with the text. Proof stage forbids layout changes, comment deletion, authorship or affiliation re-assignment, and EndNote reference re-ordering.
