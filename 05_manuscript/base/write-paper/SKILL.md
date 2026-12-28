---
name: "write-paper"
domain: "05_manuscript"
description: Generic IMRAD draft plus venue house style / article shape. Language polish is another id. 选刊 stays in find-journal.
owner: "05_manuscript/base/write-paper/MODULE.md"
---

# write-paper

**Hard rule (writing):** process negation sentences / 未做-class / 不能解释为 / CYA hedges → Word comments only + suggested replacement text; never the body. Actively scan; do not silently delete or rewrite. See MODULE Hard rules §8 / AL-5.

**Hard rule (numbers):** take n, estimates, CI, and P only from the project's executed results HTML and its tables; do not recompute or invent missing fields. Do not describe an exploratory analysis as confirmatory. Canonical: `02_data-processing/base/stats-analysis/references/analysis-workflow.md`.

**Hard rule (format):** do not change the source manuscript's layout when writing; new-draft body defaults live in Rules. SSOT → `{RULES}\projects\manuscript-docx.md` §1 版式 (do not change the source manuscript layout + new-draft body defaults). Practice stays in `05_manuscript/advanced/Aitor-format.md` and `journal-format-compliance/references/house-style-defaults.md`.

**Hard rule (naming):** use standard scientific names for data sets (`External data set` / `Internal data set`; `external training set` / `internal training set` / `validation set` / `test set` as the context requires), defined once at first mention and used consistently. Never use internal project codes, dataset short names, file names, folder names, local paths, or file extensions (`ePIC`, `iPIC`, `_V1`, `_clean`, `.xlsx`, `ref\…`) in the manuscript, tables, figure legends, or supplementary files; keep the internal-code-to-wording mapping in project internal docs. Official public database names, accession numbers, URLs/DOIs, software and instrument models, and units keep their original form. Rule SSOT → `{RULES}\projects\manuscript-docx.md` §M7.

Capability body: [MODULE.md](MODULE.md). Do not duplicate it here.

Venue shape is in this pack (MODULE mode `venue-shape`): `05_manuscript/advanced/venue/journal-family-writing-style.md`, `05_manuscript/advanced/venue/nature-family-shape.md`, `radiology-polishing/`, `references/journal-patterns-2023-2026.md`. Not a handoff. Not journal selection.

| Introduction | [radiology-writing/introduction.md](radiology-writing/introduction.md) |

## Vocab load

**First-pass must load** `05_manuscript/base/vocab/` (L1/L2/L3) before drafting. On top of it, `05_manuscript/advanced/vocab/` supplies the advanced L1 overrides and the L2 advanced phrase table (`05_manuscript/advanced/vocab/L2/preferred-advanced.md`); base stays canonical. See A gates.md check (b).

## Intake Brief

Before `draft-section` / `full-imrad`, gather a short writing-entry summary: `05_manuscript/base/write-paper/references/intake-brief.md`. It is not a QC gate or a new form. Then the study-type route.

## Study-type route

Before `draft-section` / `full-imrad`, load coarse study-type constraints: `05_manuscript/base/write-paper/references/study-type.md` (part of `05_manuscript/route.md`, not a second router). Then the Claim Map.

## Claim Map (pre-draft)

Before `draft-section` / `full-imrad`, build or refresh the claim-evidence plan: `05_manuscript/base/write-paper/references/claim-map.md`. It does not replace `evidence.md` or the claim QC files.

## Evidence and manuscript SSOT

Write from the verified Evidence Pack and this study's results HTML. Missing support → Evidence Request comment and Accept / Weaken / Delete (`05_manuscript/base/write-paper/references/evidence.md`); never invent citations or numbers. The manuscript SSOT is the Word `.docx` master manuscript — do not migrate the draft to a Markdown manuscript file as SSOT. `[EVIDENCE NEEDED]` is an optional shorthand for an Evidence Request, not a required body marker. `owner_verified` on a pack row records the owner's nod; it does not by itself block Accept or drafting.

## Figure and table plan

After the Claim Map, plan which main-text displays are needed and why: `05_manuscript/base/write-paper/references/figure-table-plan.md`. 02 still generates the graphics.

## Method-experiment alignment

When drafting or revising Methods, Results, or Discussion, run the two-way trace: `05_manuscript/base/write-paper/references/method-experiment-align.md`. It is not a QC gate.

## Ethics collection-window check

Run this check whenever you draft, revise, or verify a manuscript that states a data-collection window (Methods, ethics statement, or flowchart). Design-stage notes remain in `03_research/advanced/ethics.md` § Ethics validity period; **this section is the master rule for the manuscript-face window check**. This item and the date threshold for ethics-approval placement (≥2023-11-10) are not the same thing; do not conflate them.

Reconcile three items first; report what is missing, never invent:

1. **Approval date**
2. **Collection start and end stated on the approval** (if the approval states its own collection window, use that window; if it prints only a validity period, with no separate collection window, use that validity period as the approval window; never back-fill the validity-period start date as the approval date, and never back-fill the manuscript collection period as the approval date)
3. **Manuscript-face collection start and end** (including the flowchart)

Treat intervals as closed: the approval date itself counts, unless the approval states that it takes effect the next day; the end date itself also counts.

| Design | Rule |
|---|---|
| Prospective | The manuscript start is not earlier than the approval date; if the approval states another start date, take the later one. The end is not later than the end date stated on the approval. |
| Retrospective | The end is not later than the end date stated on the approval. If the approval states a retrospective start, the manuscript start is not earlier than that date either. The start may precede the approval date; collection need not begin after approval. |

Apply the rules per segment when a study is both prospective and retrospective. When an amended or extended approval exists, the currently effective window governs.

When they do not reconcile, report to CC only (state the manuscript-face window, the approval date, the approval window, and which end differs); do not change the manuscript-face dates on your own, and do not write the approval number in chat, memos, or memory. Once CC rules in that turn, write what was ruled.
