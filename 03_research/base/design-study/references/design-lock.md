# Design lock (pre-stats)

Copy this file to the project as `ref/design-lock.md` on first use (copy-on-need). Victor (`design-study`) drafts it. Formal statistics start only after the owner accepts it. `done` is not `accepted`.

Project:
Stage: drafted | accepted
Drafted by:
Accepted by:
Accepted on:

Sources used (list files under `ref/refer/`, and any table in the project root or `ref/data/`):

Mark a section unknown rather than inventing n, ethics IDs, citations, or results.

**Stats-lock acceptance** still means sections **1-6** below are complete or explicitly unknown, and the owner has accepted. Optional sections 7-8 do not change acceptance until the owner so decides.

**Pre-search literature plan** (block below, before section 1) must exist before `lit-search`. It is **not** one of the six stats-lock acceptance sections: an already-accepted lock stays valid without this block. Fill or refresh it before the next literature search. Literature inclusion/exclusion here is **not** the subject inclusion/exclusion in section 5.

## Pre-search literature plan (required before `lit-search`; not a stats-lock acceptance field)

- Research question for this search (align with section 3; do not silently widen or shrink):
- Literature inclusion:
- Literature exclusion:
- Evidence grade plan (preferred / required levels; e.g. guideline -> systematic review -> RCT -> prospective -> other):
- Locked before search on:
- Owner nod if scope later changes (date / note):

## 1. Keywords

- zh:
- en:
- search strings:

## 2. Research gap

Point to items in `ref/refer/` or to search hits. No empty rhetoric.

## 3. Hypothesis

- Primary (testable; matches the endpoint):
- Secondary (optional):

## 4. Partial citations

Never invent PMID, DOI, or year. Verify before listing.

### Diagnostic gold standard

-

### Related research (last 5 years)

-

### Latest guideline

- Issuing body + year:
- Definition used for grouping, inclusion, or endpoint:

## 5. Inclusion / exclusion (subjects / cohort — not literature)

Subject and cohort criteria only. Literature inclusion/exclusion lives in **Pre-search literature plan** above; do not merge the two.

Paraphrase the named guideline. Map each criterion to a data field when a table exists in the project root or `ref/data`.

- Inclusion:
- Exclusion:
- Field mapping:
- Unknowns:

## 6. Statistical path

Write from actual variables in the data table(s). Do not invent n. In `Missingness`, report missing n (%) for every column (not only the pipeline's >50% drop receipt). Any column with <100% completeness is an owner decision with a recommended handling; complete-case is not assumed. A single-cell missing that conflicts with a legacy coded value or another source field must be flagged for the owner to resolve.

- Endpoint:
- Grouping / comparator:
- Planned tests or models:
- Missingness:
- Validation / split:
- Binding constraint:
- Unknowns:

## 7. Falsification (optional strengthening — not yet a required lock field)

Pending owner confirmation whether this section becomes required. Until then, filling it does not change lock acceptance. The experiment-QC check `ML-H-1` / `ML-H-2` in `02_data-processing/qc/ml-experiment-checklist.md` already asks for a falsifiable hypothesis when one is stated; this section is the 03 design-time record, not a new fine id.

- Observations or results that would refute the primary hypothesis:
- Confirmatory vs exploratory analyses:

## 8. Contribution comparison (optional strengthening — not yet a required lock field)

Pending owner confirmation whether this section becomes required. Until then, filling it does not change lock acceptance. Compare the planned study with the closest verified prior work using the medical comparison matrix in `03_research/base/lit-search/references/literature.md`. Do not claim novelty solely because a search returned no exact match. Do not invent citations.

- Closest prior work (verified citations only):
- Overlap axes:
- Demonstrable differences:
- Overlap grade (High / Moderate / Low / Uncertain) and the evidence for it:
