---
name: question-to-reference
description: >
  03 default research spine (not a fine id; not a lit-search mega-skill).
  Stages R1-R5: Question → Evidence/Mechanism → Design → Data need → Research Brief.
  Each stage emits a card; later stages consume prior cards. Mid-chain entry allowed.
  00 chooses entry / rollback / stop; 03 owns content. lit-search is a tool under R2 only.
triggers:
  - Can this topic be done
  - How to split the research question
  - Evidence and mechanism
  - Is the data enough
  - Research exploration
  - question-to-reference
  - 头脑风暴
  - brainstorm
owner: 03_research
type: 03-workflow
---

# question-to-reference

## 0. Positioning

**This is 03’s default research exploration spine**, not a “literature search flow”.

```text
R1 Question → R2 Evidence & Mechanism → R3 Design → R4 Data need → R5 Research Brief
```

| Owns | Does not own |
|---|---|
| Content chain + stage cards | Session fine-id pick (00) |
| Mechanism labels with source class | Manuscript prose (05) |
| Data **requirements** list | Data extract / QC tables (02) |
| Hand-off asks to 02 | Final sample-size / model verdict (02) |
| | QC gate ids `G0` / `G-STATS` / … (00) |

**Hard split with 00**

- **03** = research content chain (R1-R5) and card quality.
- **00** = which stage to enter, whether to reuse completed cards, when to roll back, when to STOP, L1/L2 budgets (`00_orchestrator/workflows/research-exploration-loop.md`).

Stage ids are **R1-R5** (research). Do **not** call them G1-G5 — that collides with QC gates (`G0`, `G-PHI`, `G-STATS`, …).

**One workflow file only.** Do not re-implement PubMed search, MA, design engines, stats, or ETL here. Dispatch live fine ids / advanced supplements.

---

## 1. Cards (intermediate objects)

Every stage **must** leave a card. The next stage consumes cards, not chat memory.

| Stage | Core question | 03 does | Card |
|---|---|---|---|
| **R1** | What am I studying? | Split question; PICO/PECO; hypothesis; search keywords; name the bottleneck (why current methods do not solve it) | **Question Card** |
| **R2** | What does existing work say? | Retrieve (via tools); screen; verify claims; mechanism map; conflicts / gaps; compare closest prior work on the medical comparison matrix | **Evidence & Mechanism Map** |
| **R3** | How should we test it? | Design type; exposure/intervention; outcomes; confounders; bias; reporting guideline | **Study Design Card** |
| **R4** | Can current data support it? | List variables / imaging / timepoints / follow-up / missing; ask 02 | **Data Requirement Card** |
| **R5** | What can we conclude *for planning*? | Synthesize evidence + design + data conditions | **Research Brief** (reference conclusion) |

Card stubs (keep short; fill only known fields; never invent PMID / *n* / ethics):

```yaml
# Question Card (R1)
question_card:
  pico_or_peco: ""
  hypothesis: ""
  keywords: []
  bottleneck: ""    # why current methods do not solve the question
  # falsification: optional strengthening; not required in the R1 contract until the owner so decides
  falsification: ""
  status: draft | locked | blocked
  stop_reason: ""   # if blocked
```

```yaml
# Evidence & Mechanism Map (R2)
evidence_map:
  claims: []        # claim → source → population → endpoint → effect → conflict
  mechanisms: []    # claim → source → class: direct | indirect | hypothesis | unknown
  gaps: []
  # comparison: optional rows using the medical comparison matrix in lit-search references/literature.md
  comparison: []    # citation → overlap axes → difference → grade High|Moderate|Low|Uncertain
  status: draft | locked | blocked
```

```yaml
# Study Design Card (R3)
design_card:
  design_type: ""
  population: ""
  exposure_or_intervention: ""
  outcomes: []
  confounders: []
  bias_risks: []
  reporting_guideline: ""
  status: draft | locked | blocked
```

```yaml
# Data Requirement Card (R4)
data_requirement:
  required: []      # must-have variables / series / events
  optional: []
  substitutes: []
  imaging: []
  timepoints: []
  follow_up: ""
  feasibility_ask:
    to_02: ""       # obtain / process?
    to_04: ""       # stats support?
  verdict_from_handoff: ""  # yes | partial | no | pending
  status: draft | locked | blocked
```

```yaml
# Research Brief (R5) — NOT a paper Conclusion
research_brief:
  current_evidence: ""
  evidence_gap: ""
  proposed_question: ""
  feasible_design: ""
  data_limits_or_stops: ""
  reference_conclusion: ""
  # optional strengthening — not required in the R5 contract until the owner so decides
  falsification: ""
  contribution_comparison: ""
  status: draft | locked | handoff
```

Prefer storing under `<project>/ref/` (e.g. extend `project-state.yaml` or sibling `research-cards.yaml`). Do not fork a second global schema without a CHG.

---

## 2. Mid-chain entry (not a forced linear run)

```text
                ┌──────────────┐
                │ R1 Question  │
                └──────┬───────┘
                       ↓
                ┌──────────────┐
                │ R2 Evidence  │
                └──────┬───────┘
                       ↓
                ┌──────────────┐
                │ R3 Design    │
                └──────┬───────┘
                       ↓
                ┌──────────────┐
                │ R4 Data need │
                └──────┬───────┘
                       ↓
                ┌──────────────┐
                │ R5 Brief     │
                └──────────────┘

       ↑              ↑              ↑
   unclear Q     design hole      data short
       └──────── return to stage ──────┘
```

**00** inspects what already exists (cards, cohort description, locked hypothesis). **Do not** restart at R1 when later cards are already valid.

Examples:

- “Cirrhosis patients + CT, collateral/complication idea” → often enter **R1** (question still fuzzy) then R2→R5.
- “Splenorenal shunt vs variceal bleed locked; check if current data can support it” → enter **R2/R3 as needed**, focus **R4**; skip a locked R1.

Reuse rule: completed card with intact sources → do not re-run that stage without cause (aligns with 00 exploration-loop reusable work).

---

## 3. Stage rules

### R1 — Question Card

- Output a testable question (PICO/PECO) + hypothesis + keyword set.
- Name the bottleneck: why current methods do not adequately solve the question.
- Do not choose a model or algorithm first and then back-fill the question.
- Optional strengthening (not required in the R1 contract until the owner so decides): name observations that would falsify the primary hypothesis, and distinguish confirmatory from exploratory analyses.
- **STOP** if the question cannot be made testable after one clarify round.
- Brainstorming (头脑风暴) is not complete at R1 alone. Once a keyword / PICO set exists, continue into R2 literature search in the same exploration. Do not lock R3 design on an un-searched brainstorm.

#### R1 Brainstorming

Look up first, then ask the owner. When the trigger is 头脑风暴 / brainstorm (or equivalent topic exploration):

1. **Look up first.** Read project data, locked design notes, and literature as usual. Do not ask the owner for facts already on disk. Keep the literature-search requirement above.
2. **Adjust from the conversation.** Read what the owner and agents already said on this question. Owner-settled primary endpoint, included population, inclusion/exclusion, priority line, and dropped directions are restated, not re-asked. Agent proposals the owner has not confirmed stay candidates. Re-adjust after each owner answer and after data changes.
3. **What existing data can support.** Inspect the project root workbook `{短码}.xlsx` (sheets and columns), `ref/settings.ini` outcome and grouping keys, and existing results. Label each candidate direction: (a) doable from existing columns; (b) needs a field fill or recode; (c) not doable with the current format. Do not place the primary endpoint on a field absent from the workbook. Report missing n (%) for every column (not only the pipeline's >50% drop receipt): any column with <100% completeness becomes an owner question, complete-case is not assumed, and a single missing cell conflicting with a legacy coded value or another source field must be flagged for the owner to resolve. Brainstorming judges feasibility only — no formal stats run and no data edits.
4. **Supplement advice — separate supplementable from not.**
   - **Supplementable:** the item already exists in this project's source tables, `ref/data`, the family library, or an export the owner can still provide, and it joins on an ID already used by the project. Name the column, the source, the join ID, and which direction / endpoint / inclusion-exclusion criterion it unlocks. Advice only — do not edit tables or fill values during brainstorming.
   - **Not supplementable:** nowhere present, no joinable ID, or would need new collection or new scans. Suggest an on-table surrogate endpoint or grouping, a narrower population, or list the direction as one to drop. Missing whole columns are not filled by imputation. A column that exists with sparse cells may support a complete-case note; do not call that a completed fill.
   - **Present but few events:** label **doable but underpowered**, not supplementable.
5. **Ethics before population, inclusion/exclusion, and supplements.** Check the project's existing ethics in `{lib_root}/ethics/approvals-index.xlsx` and the approval PDF: approval date and the stated collection window (or validity / ethics period if that is all printed). Amended or extended approvals use the currently effective window. Date mismatch: report which side differs; do not change manuscript-face dates; do not back-fill approval dates from the manuscript; report missing dates, never invent; do not write the approval number in chat or memos. Prospective: start not earlier than the approval date. Retrospective: start may precede approval; end not later than the approval end. A source item whose aligned collection date falls outside the approval window, or that needs new collection or new scans, is **not** supplementable under current ethics — suggest a window change, an amended approval, or dropping the direction; the owner decides. Date rules point to `05_manuscript/base/write-paper/SKILL.md` § Ethics collection-window check (and `03_research/advanced/ethics.md`, `{RULES}/projects/project-fact-lookup.md`); do not invent a second date rule.
6. **Separate literature inclusion/exclusion from subject inclusion/exclusion.** Do not treat the search scope as the enrollment criteria.
7. **Fixed four-block output, then numbered questions.** Every brainstorm round delivers, in order: (1) candidate directions after conversation adjust; (2) what existing data can support; (3) supplement advice (supplementable vs not); (4) whether the ethics window covers the plan. Then ask the owner.
8. **Must ask the owner.** Number the questions; each carries a recommended default. Cover: primary endpoint; included population; inclusion/exclusion (emphasize; map each proposed criterion to an existing data column and flag any that do not map); which line to prioritize; which directions to drop. Already settled items are restated, not re-asked. Attach supplement advice to the matching question.
9. **Stay draft until the owner answers.** Do not lock design and do not write `design-lock` from an unanswered brainstorm.
10. **R4 still stops** when a must-have field is absent and no owner-accepted substitute exists (see R4 below).
11. **Closest comparator papers.** Brainstorming must find the most relevant literature: at least 1-2 papers. Using the existing `direct` tier, evidence level, and year, choose the studies closest to this question's population, endpoint, and methods. If only one paper is truly close, use that one; do not fill the count with background literature. A current diagnostic standard or guideline that decides the endpoint is kept separately and does not count toward these 1-2 comparator studies.
12. **Full text before contrast.** Download the full text before comparing. Check `D:\MyProjects\_Library\references` first, then open access. If the full text cannot be downloaded, tell 城城 the title, DOI or PMID, and why that paper is the most relevant. When only the abstract is available, mark the contrast as unfinished, and do not write abstract conclusions as verified differences.
13. **Sci-Hub.** Sci-Hub may be used for one article only after 城城 explicitly approves that article. Without that approval, do not download from Sci-Hub automatically and do not script it. Land an obtained PDF in the literature library under the existing intake rules; the project keeps only a `DOI_*.md` pointer and does not keep a PDF copy.
14. **Candidate highlights from the full text.** From the full text, write the differences from the closest studies, the improvements, and the gap filled, as candidate highlights of the current article. Each item names which paper and which place in the full text supports it. Do not invent a difference that the full text does not state.
15. **Highlights in the four-block output.** Put these highlights into the existing four-block brainstorm output as part of the candidate directions. Still ask 城城 numbered questions, each with a recommended default. Until 城城 answers, the directions stay draft: do not lock design and do not write `design-lock`.

### R2 — Evidence & Mechanism Map (`lit-search` is a tool here only)

```text
R2
├─ literature retrieval     → fine id lit-search (and session-picked helpers)
├─ evidence screening
├─ claim verification       → verify-refs when live / needed
├─ mechanism synthesis
├─ contradictory evidence
└─ evidence gap
```

**Mechanism lock**

```text
Mechanism claim
  → must have source
  → source must actually address that mechanism
  → class each edge: direct | indirect | hypothesis | unknown
```

03 **may** propose a mechanism hypothesis. 03 **must not** write a guess as literature fact.

Retrieval uses fine id `lit-search` only (plus session-picked helpers such as `verify-refs`). Follow complementary search directions, the medical comparison matrix, and the brainstorm / exploration appraisal rule in `03_research/base/lit-search/references/literature.md` (evidence level, relevance to keywords or related content, diagnostic criteria, guidelines, and year). Do not claim "first" or "fills a gap" solely because a search returned no exact match. Keep contrary or negative studies on the record. This is not a new fine id and not a 05 writing task.

Obtain full text when it is available (`lit-fulltext`) and land it in the library. If full text cannot be obtained, keep the abstract and bibliographic record. Important items without full text (current diagnostic criteria or guideline; or `direct` relevance at systematic review / RCT / key prospective level) must be reported to the owner so the owner can provide the file; then land it in `{lib_root}`. Do not drop those records, and do not hand the owner the entire paywalled list.

**STOP / RETURN R1** if core hypothesis has no usable support and cannot be reframed.

### R3 — Study Design Card

- Design type, exposure/intervention, outcomes, confounders, bias, reporting guideline.
- Use live design capability + `03_research/advanced/radiology-design.md` when imaging-specific.
- **RETURN R1/R2** if bias or endpoint definition is unresolvable with current evidence.

### R4 — Data Requirement Card + feasibility gate

```text
R3 design needs
  → R4 lists required / optional / substitutes
  → hand off:
       03: What data are needed?
       02: Can we obtain/process them?
       02: Can they support the analysis?
  → yes | partial | no
```

03 **does not** extract HIS/PACS tables and **does not** give the final statistical go/no-go.

**STOP** if a must-have field is absent and no substitute is accepted by the user.

### R5 — Research Brief (reference conclusion)

Answer only:

1. Current evidence
2. Evidence gap
3. Proposed research question
4. Feasible study design
5. Data limitations / stopping conditions

Then **HANDOFF** (02/05 as appropriate). Never emit Introduction/Discussion prose here.

Optional strengthening (not required in the R5 brief contract until the owner so decides): (6) falsification conditions for the primary hypothesis; (7) a contribution comparison against closest verified prior work, using the medical comparison matrix in `03_research/base/lit-search/references/literature.md`. Do not raise these optional fields to a second brief schema.

---

## 4. Dispatch map (existing capabilities only)

| Stage | Call (examples) | Do not |
|---|---|---|
| R1 | `design-study`; `03_research/advanced/intake.md` | Invent endpoints |
| R2 | `lit-search`; optional `verify-refs` / `stats-analysis` / `paper-lookup` if session-picked | Treat lit-search as the whole of 03 |
| R3 | live design ids; `03_research/advanced/radiology-design.md` | Write 05 prose |
| R4 | emit Data Requirement Card → **02** | Run 02 ETL / models inside 03 |
| R5 | synthesize cards → Research Brief | Paper Conclusion section |

No new fine ids for R1-R5.

---

## 5. Stop / return / handoff

| Stage | Stop or return when |
|---|---|
| R1 | Cannot form a testable question → **STOP** |
| R2 | No usable support for core claim → **STOP** or **RETURN R1** |
| R3 | Unfixable bias / endpoint hole → **RETURN R1/R2** |
| R4 | Must-have data missing → **STOP** |
| R5 | Brief locked → **HANDOFF** |

00 records stop reasons in project state / defects; do not silently continue.

---

## 6. Relation to other SOPs

| SOP | Role |
|---|---|
| This file | 03 content spine + cards |
| `00_orchestrator/workflows/research-exploration-loop.md` | Entry node, reuse, L1/L2, structural QC |
| `03_research/advanced/intro-evidence-pack.md` | 05-driven Intro cards — later, narrower than this spine |
| `03_research/advanced/journal-selection.md` | journal selection — not this chain |

---

## 7. CHG note

Expanding cards into a second global schema or new fine ids needs a new CHG + user nod.
