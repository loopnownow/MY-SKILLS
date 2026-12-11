---
name: "write-paper"
domain: "05_manuscript"
trigger: ["SCI写作", "写引言", "写讨论", "IMRAD", "起草全文", "期刊体例", "Nature family", "house style", "venue template"]
inputs: ["results_tables", "draft"]
outputs: ["imrad_draft", "venue_shape"]
quality_control: "numbers only from supplied results; no invented n/AUC/ethics IDs"
owner: "05_manuscript/base/write-paper/MODULE.md"
---

trigger is documentation only; not independently discoverable.

# IMRAD draft and venue shape (thin contract)

Draft and revise **scientific prose** (Title / Abstract / Introduction / Methods / Results /
Discussion), plus venue house style and article shape once a journal family is known.

**Contract only.** This pack states what a draft must contain and which files to open. *How* to write it (beats, word bands, sentence length, paragraph lock, typography, quotas, house voice) is `05_manuscript/advanced/Aitor-format.md` plus `05_manuscript/advanced/voice-portrait.md`. Do not restate a recipe here; a new recipe belongs in `05_manuscript/advanced/`.

**Not in this pack (stay in `05_manuscript/advanced/`, or other fine ids):**

- Advanced house format / title-page defaults
- de-AI forbidden lists and detectors
- Lab ethics IRB wording and author-line defaults
- Language polish / De-AI → `05_manuscript/advanced/process/polisher-sections.md` section De-AI pass
- Journal selection / where to submit → `03_research` (journal-selection) / `lit-search`. Do not add `journal-selection.md` here.
- TRIPOD / CLAIM / CLEAR checklists → `05_manuscript/qc/check-reporting/` (qc-only; absorbed retired fine id check-reporting)
- Self-audit → `self-review`; other-paper review → `peer-review`; response → `revise`

## When to use

- Draft or rewrite IMRAD sections from supplied facts
- Shape a draft to a named venue family (article shape / house voice — not journal selection)
- Keep observational language (`associated with`) unless the design supports causation
- Export a Methods skeleton from `methods_template_export.md`

**Do not use this module** for polish-only passes, journal selection, or reviewer response.

**Before drafting:** first gather the writing-entry summary in `05_manuscript/base/write-paper/references/intake-brief.md` (not a QC gate or a new form). Then load `05_manuscript/base/write-paper/references/study-type.md` (coarse study-type constraints on the existing 05 route, not a second router). Then build or refresh the claim-evidence map in `05_manuscript/base/write-paper/references/claim-map.md`. Then plan main-text figures and tables in `05_manuscript/base/write-paper/references/figure-table-plan.md` (why a display is needed; 02 generates it). When drafting Methods, Results, or Discussion, run the two-way alignment in `05_manuscript/base/write-paper/references/method-experiment-align.md` (not a QC gate). Literature gaps go through `05_manuscript/base/write-paper/references/evidence.md`. Claim QC stays in `05_manuscript/qc/` (`result-to-claim.md`, `paper-claim-audit-gate.md`, `claim-number-align.md`).

## Hard bans

1. Numbers stick to assertions (n, AUC, CI, *P*); no empty claims
2. Introduction shape is not stated here: funnel beats and paragraph order live in `05_manuscript/advanced/Aitor-format.md` § Introduction (pack stub `radiology-writing/introduction.md`)
3. Observational designs: *associated with*, not causal verbs
4. Consistent terms; expand abbreviations at first use
5. Sentence length and rhythm live in `05_manuscript/advanced/Aitor-format.md` § Introduction (sentence length) and `05_manuscript/advanced/voice-portrait.md` § 3
6. Do not invent results, citations, ethics numbers, or unrun experiments
7. Missing facts → comments / open questions, never fabricated body text
8. **Negation / incompleteness (owner 2026-10-23 / 2026-12-03):** Process-negation, 不能解释为-class interpretation hedges, and CYA stacks (e.g. 「没有执行」「不能解释为」; *we did not* / *not performed* / *should not be interpreted as* / *is not a replacement for*) **must not appear in the body** (manuscript, revised manuscript, or response letter). Put them **only** in Word comments (author = executing seat name), and every such comment **must** include **suggested replacement text**. Actively scan; report the suggestion to CC; do not silently delete or rewrite. Bare flags fail. Does **not** ban empirical negative findings that are study results (e.g. *no significant difference*, *X was not associated with Y*). 03 must not write this class. Canonical: `05_manuscript/qc/anti-leak-placeholders.md` AL-5; `07_response/qc/disclaimer-comment-only.md`.
9. Patient-level split language when the study is predictive
10. Dual-set reporting when the user supplied both training and test metrics
11. Reporting guidelines (TRIPOD, CLAIM, CLEAR) are not named in the Introduction; route to `05_manuscript/qc/check-reporting/` (qc-only)
12. Related studies are synthesized, not listed: structure bans (no repeated frames, at most one triplet per paragraph) live in `05_manuscript/advanced/Aitor-format.md` § Introduction


## Modes

| Mode | Open |
|------|------|
| `draft-section` | this file + [section-templates.md](references/section-templates.md) + [radiology-writing/](radiology-writing/) |
| `full-imrad` | [mode-1-sci.md](references/mode-1-sci.md) + [pipeline-stages.md](references/pipeline-stages.md) (prediction papers) |
| `methods-skeleton` | [methods_template_export.md](references/methods_template_export.md) + [radiology-writing/methods.md](radiology-writing/methods.md) |
| `ethics-sentence` | [radiology-ethics/approval-consent.md](radiology-ethics/approval-consent.md) — placeholders only; no lab default IRB |
| `outline` | [mode-academic-pipeline.md](references/mode-academic-pipeline.md) |
| `polish` | **handoff** → advanced De-AI |
| `venue-shape` | this file + [journal-family-writing-style.md](../../advanced/venue/journal-family-writing-style.md) + [nature-family-shape.md](../../advanced/venue/nature-family-shape.md) + [radiology-polishing/](radiology-polishing/) + [journal-patterns-2023-2026.md](references/journal-patterns-2023-2026.md) |
| `reporting` | **handoff** → `05_manuscript/qc/check-reporting/` (qc-only) |

## IMRAD map

| Section | File |
|---------|------|
| Abstract | [radiology-writing/structured-abstract.md](radiology-writing/structured-abstract.md) |
| Front matter slots | [references/front-matter-spec.md](references/front-matter-spec.md) |
| Architecture | [radiology-writing/article-architecture.md](radiology-writing/article-architecture.md) |
| Methods | [radiology-writing/methods.md](radiology-writing/methods.md); alignment: `05_manuscript/base/write-paper/references/method-experiment-align.md` |
| Results | [radiology-writing/results.md](radiology-writing/results.md); alignment: `05_manuscript/base/write-paper/references/method-experiment-align.md` |
| Discussion | [radiology-writing/discussion.md](radiology-writing/discussion.md) |
| Citation gate | [radiology-citation/claim-verification-gate.md](radiology-citation/claim-verification-gate.md) |
| Figures | need / claim: `05_manuscript/base/write-paper/references/figure-table-plan.md`; production: patient-flow → `draw-flowchart`; plots → `plot-figures` |

## Contract vs pack data

Files under `radiology-writing/`, `radiology-polishing/`, `radiology-citation/`, and `references/` are **reference data** (venue tables, section prompts, upstream principles). They are not the contract and do not hold authority: beats, bands, typography, and house voice stay in `05_manuscript/advanced/`.

## Venue shape (in-skill)

Use after the target journal family is known (Radiology-family vs Nature-family article shape, house voice, word and figure budgets). House authority: `05_manuscript/advanced/Aitor-format.md`; the pack files below are its data set. This is not journal selection. Journal lists (blacklist / graylist / whitelist) stay in `03_research/base/find-journal/`.

| File | Open when |
|---|---|
| `05_manuscript/advanced/venue/journal-family-writing-style.md` | Journal-family wording and counts for a named family (JCO, NEJM AI, ...); verify against the live guide |
| `05_manuscript/advanced/venue/nature-family-shape.md` | Nature-portfolio shape (unstructured abstract, Extended Data, Methods placement) |
| `radiology-polishing/radiology-house-style.md` | Radiology-family voice, spelling, abbreviations, and Nature-family deltas |
| `05_manuscript/advanced/venue/venue-voice-and-house-style.md` | Venue voice and tone once the target venue is known |
| `references/journal-patterns-2023-2026.md` | Dated venue-family writing patterns (not a submit-here list) |

## Envelope

```text
Skill: write-paper
Subtask: draft-section | full-imrad | methods-skeleton | outline | venue-shape
Venue: (unknown unless user named one)

[Draft]

Missing inputs:
- ...

Next: advanced De-AI (language) · venue-shape (in this pack) · self-review (self-audit)
```
