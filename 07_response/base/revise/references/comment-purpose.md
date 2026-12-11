---
name: comment-purpose
description: >
  Purpose-first classification SSOT for reviewer comments. One atomic comment →
  one purpose (REVISE / DISCUSS / SUPPLEMENT / PROVIDE) plus orthogonal premise
  and landing axes, then a canonical action code. Supersedes the classification
  blocks in action-mapping.md and comment-taxonomy.md.
owner: "07_response/base/revise/MODULE.md"
---

# Comment purpose (purpose-classification SSOT)

Use this file **first**, before `action-mapping.md` and before drafting prose. A
comment's purpose drives the whole response path; severity/domain only rank and
route it.

## Step 1 — Atomize

Split each reviewer/editor comment into atomic items (`R1-1a`, `R1-1b`, …). One
comment that asks "clarify X and validate Y" is two items with two purposes. One
item → one purpose → one action code → one reply row.

## Step 2 — Judge purpose (main axis)

| Purpose | What the reviewer wants you to do | Sub-types | Typical trigger |
|---|---|---|---|
| `REVISE` modify | change existing content, without challenging the evidence chain | wording/presentation · citation · reporting-guideline · **correct-error** | "clarify/rephrase", "cite", "add the p/CI", "follow STROBE", "legend unclear", "X is wrong" |
| `DISCUSS` discuss | clarify / defend / challenge novelty and positioning | clarify-QA · justify · novelty/positioning | "why", "claim X but", "could be explained by", "novelty limited", "I disagree" |
| `SUPPLEMENT` supplement evidence | wants more evidence to support one claim | **3a existing-data** · **3b new-experiment** | "add sensitivity/subgroup", "show AUC", "validate in cohort", "animal/primary cells", "knockdown" |
| `PROVIDE` provide/register | a deliverable / transparency statement, neither a manuscript revision nor a new experiment | data/code/materials · accession · ethics/consent · declarations | "provide accession/data/code", "ethics number", "raw images", "availability statement", "COI" |

`correct-error` (the reviewer caught a factual / numeric / figure error) is a REVISE subtype but uses
the admit-then-correct posture, not the polish posture.

## Step 3 — Judge premise (premise, orthogonal)

Layered over any purpose; do not make it a 5th purpose.

| Premise | Handling |
|---|---|
| correct | accept / concede (normal path for the purpose) |
| misread (missed existing text) | CLARIFY + revise wording/placement so it is visible; never write "you missed it" |
| factual-error | polite correction with the source (table/data/guideline) + still improve wording if possible |

## Step 4 — Judge landing (destination, orthogonal)

| Landing | Meaning |
|---|---|
| manuscript revision + TC | the response requires a manuscript change (Track Changes), quoted verbatim in the letter |
| letter only | the answer lives only in the letter; no manuscript edit (common for clarify-QA) |

Never invent a "we have revised…" sentence when the landing is letter-only.

## Step 5 — Secondary axes (rank + route)

- **severity**: minor / major / blocking / unclear — sets priority; blocking items must not get a confident draft.
- **domain** (8 categories, routing only): method / statistics / interpretation / data-code-materials / citation / scope-feasibility / ethics / presentation — routes to 02 stats-figures / 03 literature / 05 prose per the ownership contract.

## Step 6 — Purpose → canonical action code

Reconciles the two divergent lists in `action-mapping.md` and
`comment-taxonomy.md`; those files should point here, not keep their own.

| Purpose (× sub) | Action code | Response shape |
|---|---|---|
| REVISE (wording/present/citation) | ACCEPT_TEXT / ACCEPT_FIGURE / ADD_CITATION | "We have revised … (p X, lines …)" + verbatim quote |
| REVISE (correct-error) | ACCEPT_TEXT (admit-then-correct posture) | thank → state what was wrong → corrected value → location |
| DISCUSS (clarify-QA) | CLARIFY | answer directly; landing letter-only unless wording needs fixing |
| DISCUSS (justify) | SOFTEN_CLAIM / CLARIFY / DISAGREE_WITH_REASON | calibrate verb + quote new sentence + location |
| DISCUSS (novelty/positioning) | DISAGREE_WITH_REASON or SOFTEN_CLAIM | may route to resubmission gate, not ordinary revision |
| SUPPLEMENT (3a existing-data) | ADD_RESULT / ACCEPT_ANALYSIS | report/rerun from existing data; route 02 |
| SUPPLEMENT (3b new-experiment, doable) | NEW_EXPERIMENT → AUTHOR_INPUT_NEEDED | plan (P0–P3) only; not in final letter until user_confirmed_result |
| SUPPLEMENT (3b new-experiment, performed) | ACCEPT_EXPERIMENT | report the actually-performed experiment (user_confirmed_result) + location |
| SUPPLEMENT (3b new-experiment, decline) | DECLINE_EXPERIMENT | four-beat + soften claim + limitation verbatim → `no-new-experiment.md` |
| PROVIDE | PROVIDE / AUTHOR_INPUT_NEEDED | register/deposit/state; blocking if not supplied |
| any (ethics/compliance/integrity) | BLOCKING | request exact facts; do not draft around missing compliance |

## Legacy aliases (reconcile old divergent names)

| Legacy name | Canonical |
|---|---|
| CLARIFY_EXISTING | CLARIFY |
| DISAGREE | DISAGREE_WITH_REASON |
| PARTIAL | SOFTEN_CLAIM (or DECLINE_EXPERIMENT) + explicit limitation |
| OUT_OF_SCOPE | DECLINE_EXPERIMENT |

## Pointers

- Traceability + cross-reviewer rules: `action-mapping.md`.
- Decline path: `no-new-experiment.md`; decline wording: `07_response/advanced/references/decline-templates.md`; generic English patterns: `07_response/advanced/references/reply-patterns.md`.
- Voice / opener / micro-habits: `07_response/advanced/response.md` (SSOT).
