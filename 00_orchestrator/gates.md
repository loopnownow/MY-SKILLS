# QC gates (00)

Integrity moments only. Not a checkpoint after every node.
00 checks; the specialist named in the fail column repairs. Never invent n / AUC / PMID / ethics.


## Cross-stage issue ledger

Standing problems for a project live in `ref/review/issue-ledger.yaml` (schema: [`references/issue-ledger.md`](references/issue-ledger.md); template: [`templates/issue-ledger.yaml`](templates/issue-ledger.yaml)). 00 owns the schema; seats `02`–`07` update rows. This is not a new gate id.

Register or update a row when a gate FAIL is still open at the end of the run, when `defects[].status` becomes `unresolved`, or when a specialist or the owner names a problem that will outlive this run. Do not register a fail recovered in the same run. The same problem keeps one `id` across stages.

`defects[]` in `project-state.yaml` remains this-run recovery (max 3). `accepted` means the limitation is disclosed in the manuscript, not silently closed. Response-letter items belong on `07`, not `06`.


### Gate class (HARD | QUALITY)

Light metadata on existing gate ids — **do not invent** `G-HARD` / `G-QUALITY` ids.

| class | Gates | On FAIL |
|---|---|---|
| **HARD** | G0, G-PHI, G-FACT | Block the next node until the responsible party clears the fail (or user stops). |
| **QUALITY** | G-STATS, G-05, G-06, G-07, G-LIT, G-CODE, G-DOC, G-JUNK | Local rework at the responsible node (existing recovery: max 3, then `unresolved`). Do not restart already-correct stages. |

| Id | class | When | Pass | Fail → node (max 3 recoveries) |
|---|---|---|---|---|
| G0 | HARD | every independent run that loads a fine id | fine-id pick done; loaded ids match `project-state.yaml` `fine_ids.session_picked_fine_ids` (and `handoff.yaml` `live_fine_ids`) — check the field, don't rely on memory; reuse the session lock when it already covers this task; empty fine-id set → notify then re-search, never silent fallback | 00 (re-ask pick) |
| G-PHI | HARD | before 02 tables or clinical extraction | PHI status known; no HIS host/password in git or skill files; extraction uses env `HIS_USERNAME` / `HIS_PASSWORD` on the hospital machine only | stop; user |
| G-STATS | QUALITY | after each `*-results.html` | HTML exists, non-empty; n and AUC taken from HTML; split is training vs test (never Development set); `VAL_MODE` and columns only from `settings.ini`; DeLong is a paired comparison, not a CI | 02 Loopnow |
| G-FACT | HARD | after 02 HTML and again after the current manuscript (per `{RULES}\projects\project-ref-layout.md`) (and before 06 if numbers cited) | same fact chain across 02→05→06: N / train·test split / population / outcome / model name / primary endpoint / cut-off / AUC·CI·P match the responsible upstream artifact (usually `*-results.html` or 02 handoff). Also record, when the study uses them: event count, missing count, exclusion count, analysis population, primary/secondary endpoint, time origin, reference category, OR/HR direction, units, threshold, 95% CI method, model formula. Source must be FILE / UPSTREAM / USER — never LLM guess. Do not auto-pick numbers. One FAIL = one responsible node | 02 Loopnow (stats) or 05 Aitee (prose drift); do not invent the number |
| G-05 | QUALITY | after the current manuscript (per `{RULES}\projects\project-ref-layout.md`) | docx exists; numbers match that endpoint’s HTML; Methods have no citations; Table 1 = training vs test; nomogram not “Combined”; 00 did not write prose; pre-submit checks (`05_manuscript/qc/manuscript-local-qc.md`) are clean or commented; 05 qc standards applied (`reporting-guideline-route.md` + `reporting-guidelines-router.json`, `claim-number-align.md`, `anti-leak-placeholders.md`, `repeated-text.md`, `style-spotcheck.md`, `figure-stats-legend.md`, `figure-qa-minima.md`, `refs-verified.md`, `citation-coverage.md`, `venue-compliance-minima.md`, `venue-currency.md`, `data-code-availability.md`); 03 verify-refs (`03_research/advanced/verify-refs.md`) has a claim→ref table and a strong-claim spot-check; 05 did not self-certify lit; the G-05 citation-coverage sub-check is clean or explicitly owner-waived | 05 Aitee (prose) / 03 Victor (citations) |
| G-06 | QUALITY | after Lee pre-review or re-review only | entry was 06 (pre-review / peer-review / re-review); inventable items are questions to the user; Journal selection via 03 `find-journal`; venue style via `05_manuscript/base/write-paper/`; Ownership: see `00_orchestrator/references/ownership-contract.md`. Do not silently edit the manuscript. **Reviewer response / response letter is not G-06** — enters **07 / `07_response`** (mmd `Need07`); sister-paper and consistency conflicts are commented via `06_review/qc/cross-manuscript-qc.md`, not silently rewritten; 06 qc standards applied (`editorial-decision-matrix.md`, `rr-re-review.md` on re-review, `stats-reporting-spotcheck.md`, `stats-failure-modes.md`, `forensic-consistency.md`, `technical-concern-coverage.md`, `review-release-gates.md`); 03 verify-refs ran and was not skipped (Lee: statement then data consistency; lit accuracy joint with Victor); **if this run live external review sources (Nature / peer-review / self-review packs), at least one Word comment on a pack-derived Major/Blocking item must use a skill-level prefix** (`[Nature:simulate-reviewers]`, `[peer-review]`, `[self-review]`, …) — source-only tags like bare `[Nature:]` fail; re-tag prefixes only | 06 Lee (comments) / 05 Aitee (Track Changes) / 03 Victor |
| G-07 | QUALITY | after Aitee response / response letter (Need07) | entry was 07 (`Need07`); response resolves each reviewer point or records deferral with owner; no silent Accept of unresolved items; 07 final authority; revise / tighten-response under `07_response/base/` (tone-polish is on-demand inside tighten-response; structure stays revise); G-LIT when the letter or revised ms cites literature; numbers changed in letter → hand off claim/number audit; Lee does not draft responses | 07 Aitee (letter) / 05 Aitee (Track Changes) / 03 Victor (cites) |
| G-LIT | QUALITY | verify-refs required before 05 done and inside 06; also on a literature verify fail | the verify pass itself is required (`03_research/advanced/verify-refs.md`); reference-list uniqueness is part of it: one work = one number, and a duplicate DOI/PMID/normalized title under two numbers fails and is fixed with renumbering, not left as an advisory; 05/06 do not self-certify lit; on fail, comments carry dual plan: revise/weaken/delete **and** optional further 03 substitute-ref search; Evidence Request card when used (`05_manuscript/base/write-paper/references/evidence.md`); no invented PMID/DOI; 00 decides only whether that further search runs; G-LIT PASS is not citation coverage (see the G-05 citation-coverage sub-check) | 03 Victor (verify) / 05 Aitee (wording); user decides which plan |
| G-CODE | QUALITY | when task is code review/deep QC/Deep QC/refactor release-ready processing scripts | code QC per `02_data-processing/qc/coding-qc.md`; no open Critical/P0 | 02 (advanced/coding.md / Loopnow) |
| G-JUNK | QUALITY | when QC or delivery touches a stage project (`drafting` / `pre-submit` / `reviewing`) | `*.bak` / `*.bk` / `~$*` / `- copy` / `副本` are cleanup objects, never kept inside a project: move to `ref\tmp\` or `{DEL}` with a ledger, then run the R12 check in `{RULES}\core\QC.md` (`structure_check.py`; local layout, not a chain gate) before claiming clean; a `.bak` sitting next to a live `settings.ini` is a finding, not a backup | 00 (report to user) / 02 (data-dir owner) |
| G-DOC | QUALITY | when QC or delivery touches a `目录说明.md` / README / doc under `{doc_root}` / `{lib_root}` (`test`) or `_DataBase`, or a move/rename/count change lands in a data or library dir | run the R11 checks in `{RULES}\core\QC.md` (`structure_check.py` / `audit_readme_counts.py`; local layout, not chain gates) before claiming clean; live paths must resolve to current roots and stages, counts/dates must match disk, history-only lines carry a marker word in the same sentence; stale claims are repaired in place, never left as-is | 00 (report to user) / 02 (data-dir readme) |

### G-FACT checklist

Record only. Do not auto-pick numbers. Blank stays blank or becomes one question.

- event count
- missing count
- exclusion count
- analysis population
- primary/secondary endpoint
- time origin
- reference category
- OR/HR direction
- units
- threshold
- 95% CI method
- model formula


### Soft-check Hook A — lab RI (detect only)

| Id | When | Fail → comment |
|---|---|---|
| **Hook A** (`LAB-RI` / G-FACT pre-06) | Integrity / G-FACT pre-06; manuscript states a “normal range”, “reference interval” / “reference range” / “normal value”, or a unit for a lab/clinical indicator | `LAB-RI-MISMATCH` or `LAB-UNIT-MISMATCH`: quote claim, cite nearest KB `record_id`, note population/assay caveat. Do **not** insert KB numbers. |

Lab-ref soft-check contract (detect only; **never** auto-edit manuscript numbers): `{lib_root}\_lab-ref-ranges\qc\gate-hooks.md`. Soft only — never auto-rewrite from the lab-ref KB.

G-FACT is fact-lineage completeness after 02 HTML and again after the current manuscript (per `{RULES}\projects\project-ref-layout.md`), and before 06 only if numbers are cited. 02 exit is not a G-FACT. 03 exit is not a G-FACT. There is no G-02 and no G-03. Visualization gates `G-VIZ-01` / `G-VIZ-02` are domain-held by `02_data-processing/advanced/visualization/`; 00 does not route them.

File-existence (chain, every node): expected output missing or empty → do not start the next skill.

Handoff payload: `templates/handoff.yaml`.
Prose repairs: word/sentence units only. Ownership: see `00_orchestrator/references/ownership-contract.md`. Assistant vs lab conflicts: comment with edit plan; user decides; Aitee applies Track Changes after that decision.
State: `templates/project-state.yaml` fields `pipeline` (stage includes `03`), `qc` (`last_gate` includes G-FACT / G-LIT / G-CODE), `defects` (per-defect `rounds`, max 3), `manuscript.citation_verify` (G-LIT).

### G-05 sub-check: `style-lint`

Runs on the 05 polish output, before hand-off to 06. Export the manuscript to text/markdown first
(keep the headings, so Methods / Results can be skipped).

    SKILLS_ROOT=<MY-SKILLS> python3 {CODES}\tools\orchestrator\style_lint.py <manuscript.md> --json

| exit | meaning | action |
|------|---------|--------|
| 0 | pass (4/4) | continue |
| 1 | tells found | hits -> Word comments, author = executing seat name, source tag `style-lint`, with an edit plan; **user decides**; local rework at the 05 node only; counts toward the 3-try cap; no full-chain rerun |
| 2 | input error (empty / no scannable text / non-English) | **not a pass**; bounce to the user |

Hard rules: offline only, manuscript text is never sent to any other model or service; the linter never
rewrites; Methods / Results are not scanned. Catalogue and rulings: `00_orchestrator/references/style-tells.md`.

### G-05 sub-check: `citation-coverage`

Run on the accepted/current manuscript before G-05 is done and again at 00 final QC:

    python -B {CODES}\tools\manuscript-qc\check_citation_coverage.py <manuscript.docx> --json <project>\ref\citation\citation-coverage.json

| exit | meaning | action |
|---|---|---|
| 0 | PASS | continue |
| 1 | finding: Introduction refs or Discussion new refs outside the house range (including Discussion new refs = 0) | 05 Aitee (add verified refs) / 03 Victor (supply refs), or explicit CC waiver. Record `accepted` and the reason; do not call it clean |
| 2 | input error | not a pass; fix input |

Standard: `05_manuscript/qc/citation-coverage.md`; quota source: `05_manuscript/advanced/Aitor-format.md`. Under-quota is at least Major / owner-waiver; an unlocked target journal is not an automatic waiver. This sub-check does not replace G-LIT, and G-LIT PASS does not satisfy it.

## Transversal map (not a second gate set)

ChatGPT-style Route/Fine id/Boundary/Evidence/Consistency/Artifact map onto existing gates — do **not** invent Q0-Q6 ids in runtime output:

| Cross-cut | Lives in |
|---|---|
| Route | 00 dispatch table / specialist roster |
| Fine id | **G0** |
| Boundary | each skill Boundaries + specialist roles |
| Evidence | **G-LIT** + 05 Evidence QC; no unknown-source numbers |
| Consistency | **G-FACT** |
| Artifact | file-existence chain (this file) |
| Stale-ref | meta hygiene / `references/skill-evolution.md` — **not** every manuscript run |
| Code | **G-CODE** / 02 advanced/coding.md |

Execution QC is diagnostic only: detect → name responsible node → local re-run. Never auto-edit user files or fill missing numbers.

## Change impact (recheck scope — not a new gate)

Use the existing Impact path on `runtime-flow.mmd`: locate the minimal responsible node, then local rework or roll back to the earliest affected node. This table only names typical recheck scope when an **upstream definition or result** changes. It does not add a gate id, a workflow engine, or a new status vocabulary. Keep `pipeline.stage`, card status, `defects[]`, and `issue-ledger` as they are.

If a change touches a protected design-lock item (inclusion or exclusion, primary endpoint, cutoff, covariates, missingness, imaging preprocessing, or the planned statistical path), do not silently continue. Seat 03 (`design-study`) amends `ref/design-lock.md` and waits for the owner to accept it again (`done` is not `accepted`). Do not run **G-STATS** on the new definition until that acceptance.

Record the change object, before, after, and reason. Only re-run affected nodes. If the scope is unclear, widen the check; do not assume no impact.

| Upstream change | Must recheck | Usually no automatic redo | Typical seats / fine ids |
|---|---|---|---|
| Inclusion or exclusion | Sample flow, baseline, analyses, models, results, abstract, discussion; amend design-lock | Layout-only typography | 03 `design-study`; 02 `clean-data` / `stats-analysis` / `plot-figures`; 05 `write-paper`; **G-FACT** / **G-STATS** |
| Primary endpoint | Event definition, statistical plan, models, results, conclusions, abstract; amend design-lock | Unrelated figure polish | 03 `design-study`; 02 `stats-analysis`; 05 `write-paper`; **G-FACT** / **G-STATS** |
| Cutoff | Grouping, sensitivity analyses, models, tables and figures, interpretation | Reference formatting | 02 `stats-analysis`; 05 `write-paper`; **G-FACT** |
| Covariates | Model estimates, diagnostics, result tables, discussion | Data import, if raw data are unchanged | 02 `stats-analysis`; 05 `write-paper` |
| Missingness strategy | Missingness description, analysis sample, models, sensitivity analyses | Unrelated citations | 02 `clean-data` / `stats-analysis`; 05 `write-paper` |
| Imaging preprocessing | Image QC, features or indices, statistics, models, interpretation | Typography only | 02 `preprocess-imaging`, then later 02 / 05 as affected |
| Feature selection or model | Feature stability, training and validation, performance, calibration, interpretation, clinical utility | Unaffected background prose | 02 `model-evaluation` / `stats-analysis`; 05 `write-paper` |
| Statistical numbers | Results, Abstract, Tables, Figures, Discussion, Conclusion, and the response letter if one exists | Format that does not involve those numbers | 05 `write-paper`; 07 `revise` / `tighten-response` if a letter exists (not 06); **G-FACT**; 06 re-review only when already in R&R |
| References | Citation numbers, claim-to-citation match, reference list | Original statistical analysis | 03 `verify-refs` (**G-LIT**); 05 `write-paper`. 05 and 06 do not self-certify literature |
| Title or wording polish | Title accuracy, contribution wording, consistent terms | Raw data and statistical models | 05 `write-paper` |

Response-letter wording and point-by-point tracking stay on 07. 06 comments or re-reviews; it does not write the letter. Literature search and novelty comparison stay on 03; 05 consumes verified evidence and does not open a parallel literature route.

## Manuscript local QC checklists

Science pre-submit checks: `05_manuscript/qc/manuscript-local-qc.md` (QCS). Style scorecards and the QCV report: `05_manuscript/qc/style-qc/style-qc.md` (S4 only; report-only; never merged into a science score and never a G-05 blocker). Additional 05 qc standards: `reporting-guideline-route.md` + `reporting-guidelines-router.json`, `claim-number-align.md`, `anti-leak-placeholders.md` (incl. AL-5 disclaimer→comment annotation+suggested rewrite; compose 06/07 `disclaimer-comment-only.md`), `repeated-text.md` (QC-DUP repeated words/sentences/paragraphs), `style-spotcheck.md`, `figure-stats-legend.md`, `figure-qa-minima.md`, `refs-verified.md`, `venue-compliance-minima.md`, `venue-currency.md`, `data-code-availability.md`. Cross-manuscript: `06_review/qc/cross-manuscript-qc.md`. Additional 06 qc standards: `editorial-decision-matrix.md`, `rr-re-review.md`, `stats-reporting-spotcheck.md`, `stats-failure-modes.md`, `forensic-consistency.md`, `technical-concern-coverage.md`, `review-release-gates.md`, `appraisal-tool-route.md`. Domain `qc/` holds WHAT to check (standards only; pass/fail + fail→rollback); this file holds WHEN / PASS-FAIL / who repairs. Formal Gate ownership stays here in 00.


## Top-layer QC checks

After the base thin first pass and before / during the advanced revise loops, 00 verifies (run order SSOT: `references/base-vs-advanced-top-loops.md` §2):

| Check | What | Fail -> |
|---|---|---|
| **(a) Isolated dual-review artifacts** | When `simulate-reviewers` / dual engines (`self-review` \|\| `peer-review`) ran: finding sets are **isolated**; artifacts labeled by source prefix before 06 merges | base engines re-run; 06 does not invent isolation |
| **(b) Vocab loaded on first write** | First-pass `write-paper` / qc `check-reporting/` loaded `05_manuscript/base/vocab/` before drafting. `05_manuscript/advanced/vocab/` holds the advanced L1 overrides and the L2 advanced phrase table (base stays canonical) | bounce to base write path |
| **(c) 03 verify-refs / retraction re-run needed?** | Post-QC: if refs changed or G-LIT failed -> 03 triggers `verify-refs` (integrity stage) (bodies under `03_research/base/`); else skip | 03 / base verify-refs |
| **(d) 05 polish / De-AI** | Post-QC: advanced De-AI (report-only lint, then de-AI pass) alongside Aitor-format/voice. Contract + procedure: `05_manuscript/advanced/process/polisher-sections.md` section De-AI pass (not a LIVE fine id; do not dispatch `write-paper`) | 05 Aitee |
| **(e) 07 response** | Response enters **07** (not 06). 07 final authority; revise/tighten-response stay `source: my-skills` under `07_response/base/` (tone-polish is on-demand inside tighten-response) | 07 |

S2 = science QC (QCS); S4 = incremental QC on changed sections, with the optional Style QC (QCV) split out; style never merges into a science score and never blocks a science gate.

These are checks on the existing gate set, not new gate ids.


## Integrity compositions (named nodes — not new gate ids)

Documented on `runtime-flow.mmd` as **Integrity · pre-06** (`I25`) and **Integrity · post-re-review lite** (`I45`). No new `G-*` row.

| Station | Composes | HARD block? | Notes |
|---|---|---|---|
| **Integrity · pre-06** | **G-FACT** (when numbers cited) + **G-LIT** + **05 reporting-guideline subset** (`reporting-guideline-route.md` + `reporting-guidelines-router.json`) + claim-number-align / anti-leak / repeated-text / manuscript-local-qc AI-fail lite + **figure-stats-legend** / **figure-qa-minima** / **refs-verified** / **data-code-availability** / **venue-compliance-minima** + **forensic-consistency** / **stats-failure-modes** + **assurance-audit-chain** L1-L4 as applicable (HARD compose with G-FACT on confirmed central numeric/stats P0) | **Yes** before Lee 06 if G-FACT or G-LIT or RG subset FAIL | Runs after G-05 / N4→06 and on mid-entry Need06 before P06 |
| **Integrity · post-re-review lite** | G-FACT spot-check + AI-fail lite after `P06r` | Same HARD recovery if fact/lit broken | Not a full first-pass re-run |

### MANDATORY checkpoints (see also `runtime-flow.md`)

Integrity FAIL (I25/I45), review decision (Rev / re-review verdict), and before `stage: done` are **MANDATORY** user/recorded stops. FULL / SLIM / MANDATORY tiers and the ≥4 consecutive continues → force FULL rule live in `runtime-flow.md`.

### R&R re-review

06 re-review (`P06r`) is **verification only** (frozen Round-1 items). Standards: `06_review/qc/rr-re-review.md` + decision `editorial-decision-matrix.md` + `stats-reporting-spotcheck.md` + `stats-failure-modes.md` + `forensic-consistency.md` + `review-release-gates.md`. Traceability template: `00_orchestrator/templates/rr-traceability.md`. Cap re-review loops at 2, then escalate like `defects[].rounds`.

### Assurance contract (soft)

Effort vs assurance axes and 6-state verdicts: `06_review/qc/assurance-verdicts.md`.
Five-layer audit map (experiment → claim science → paper numbers → citations → kill-argument): `06_review/qc/assurance-audit-chain.md`.
At `assurance: submission`, mandatory layers must emit `PASS | WARN | FAIL | BLOCKED | ERROR | NOT_APPLICABLE` — silent skip forbidden.
Executor must not self-judge integrity (Type-B). Compose with G-FACT / G-LIT / Integrity · pre-06; do not invent gate ids.


### Research stage map + review-loop state (soft)

These are lab process standards only. Do not install an external research runtime, a host connector, or an external paper-audit script.

| Standard | Path |
|---|---|
| W1→W3 stage map + IDEA/DESIGN_STUDY/DESIGN_LOCK/EXPERIMENT/NARRATIVE/paper contracts → Victor/Loopnow/Aitee/Lee | `03_research/qc/research-stage-artifacts.md` |
| review→fix→re-review + resumable `REVIEW_STATE` | `06_review/qc/review-loop-state.md` |
| Resubmit edit-whitelist + failure ledger | `07_response/qc/resubmit-edit-whitelist.md` |

Compose with existing Assurance contract soft section above; no new `G-*` ids.

Pre-stats design lock: `ref/design-study.md` must exist, and `ref/design-lock.md` (`DESIGN_LOCK`) must be owner-accepted before formal statistics. If missing or unaccepted, stop and do not run **G-STATS**; responsible seat is 03 (`design-study`) until the owner accepts. No new gate id.

### Pre-stats table hygiene (00 S2; no new gate id)

Standard: `02_data-processing/qc/pre-stats-table-hygiene.md`. No new `G-*` id.

| | |
|---|---|
| **When** | After `clean-data` and before `stats-analysis`, on clinical / tabular data that need structural hygiene. Imaging-only or score-only tables with no clinical lab/tabular hygiene need may be `NOT_APPLICABLE` (document the reason). |
| **Pass** | The workspace review ledger and hygiene evidence table exist, or the packet is documented `NOT_APPLICABLE`. 00 S2 has recorded PASS / WARN / FAIL / UNVERIFIABLE / `NOT_APPLICABLE` (never a silent PASS). Missingness inventory, dtype/format uniformity, and structural plausibility flags have been reviewed; no silent repairs; ledger do-not-re-review / re-review-corrected-only rules respected. |
| **Fail →** | 02 Loopnow / `clean-data` repairs. Do not start formal tests, and do not run **G-STATS**, until this pass completes or is documented `NOT_APPLICABLE`. |

This gate does **not** compare values to laboratory reference intervals. Lab-RI review stays on the existing soft-check contract (`{lib_root}\_lab-ref-ranges\qc\gate-hooks.md`, Hook C / UU-4) plus `02_data-processing/advanced/lab-ref-review.md`: detect only, never auto-rewrite numbers. Live roots are `{lab_root}` at `D:\MyProjects` and `{lib_root}` at `D:\MyProjects\_DataBase` ({RAW}). Official digest: `{lib_root}\_lab-ref-ranges\method-digest.md`.
