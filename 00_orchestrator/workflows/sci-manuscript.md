# SOP: sci-manuscript

**Owner:** `00_orchestrator`. Prediction-model SCI from existing HTML, not from scratch stats.

Use when the user picks this SOP, or write manuscript / write in my voice / full-pipeline paper (and this SOP was chosen), or directory detection finds `*-results.html` and they lock N3 WRITE.

Numbers **only** from that endpoint’s `*-results.html`. Format: `Aitor-format.md`. Missing HTML → do not start this SOP; send back to `statistics` / 02.

If `ref/project-state.yaml` exists, read `manuscript:` (journal, docx paths, reviewer_items) and `pipeline` / `qc`. Do not overwrite `settings.ini`. Set `pipeline.sop: sci-manuscript`.

## Sequence

0. **Session fine-id pick (`00`)** — every independent run needs a fine-id pick. If `session_picked_fine_ids` already covers the fine ids this task needs, reuse the session lock. Otherwise enter `00` session-pick and ask which catalog ids to attach. Load only the picked ids. Do not auto-load all catalog ids. Advanced layers are not a fine-id pick. A single-node advanced-layer edit with no live dependency does not ask. Gate **G0**.
1. **Confirm inputs** — results HTML, PNG, Figure 1 n from text. Missing n → ask, do not invent. Re-check **G-STATS**.
2. **Methods / Results (`05_manuscript`)** — advanced upper layer + Aitor. Table 1 = training vs test. Nomogram not “Combined”.
3. **Figure 1 (`02_data-processing`)** — Figure 1 is the study flowchart read from Methods (`Aitor-format.md`). STROBE / patient-flow: live `draw-flowchart`. Statistical plots / imaging panels: live `plot-figures`. Palette: `02_data-processing/advanced/analysis/figures.md` (lab palettes) / `FIG_PALETTE` in ini. Captions still 05. Do not draw Figure 1 with `plot-figures` and “no inclusion box”.
4. **Introduction / Discussion** — literature via `03_research`; 05 consumes `05_manuscript/base/write-paper/references/evidence.md` then polisher §2/§5. At plan time, state the house reference quotas from `05_manuscript/advanced/Aitor-format.md` (Introduction 20–25 refs; Discussion 20–25 **new** refs) before any search; do not derive targets from search yield. Quotas only in Aitor.
5. **De-AI (`05_manuscript`)** — `05_manuscript/base/vocab/L1/ban-phrases.md` then ai-isms. Methods stay passive. File check: current manuscript (per `{RULES}\projects\project-ref-layout.md`).
5b. **Verify refs (`03_research`)** — **G-LIT** before **G-05**, including mid-entry. `03_research/advanced/verify-refs.md`: claim→ref table + spot-check strong claims against sources. call/require 03 citation-verify — do not self-certify lit. G-LIT PASS is not citation coverage: also run the G-05 `citation-coverage` sub-check (`05_manuscript/qc/citation-coverage.md`); Introduction under 20 refs or Discussion under 20 new refs is at least a Major / owner-waiver finding. Handoff `05 → 06` if N4 PREVIEW only after this pass. A 05 pass does not waive the 06 **G-LIT** pass.
5c. **Integrity · pre-06** — after **G-05** / before Lee 06 (also when mid-entering Need06). Composition only: G-FACT (if numbers cited) + G-LIT already required + short AI-failure / manuscript-local-qc spot checklist. **Not** a new gate id. HARD block before 06 if G-FACT/G-LIT fail. See `gates.md` / `runtime-flow.mmd` node `I25`.
6. **Pre-review (`06_review`)** — Lee: statement consistency, then data consistency. Ownership: see `00_orchestrator/references/ownership-contract.md`. 03 verify-refs inside this review is **G-LIT** and cannot be skipped; a prior 05 pass does not waive it. Literature accuracy is joint with Victor. Inventable items → questions for the user. Gate **G-06**.
7. **Revise (`05_manuscript`)** after the user answers. Ownership: see `00_orchestrator/references/ownership-contract.md`. Body Track Changes → **`05_manuscript`** (Aitee). If reviewer comments need a response letter → **`07_response`** (Aitee). Do **not** route response to 06.
8. **Re-review / Verify** — 00 controls the R&R loop. Re-audit in **`06_review`** (Lee) as **verification only** (frozen Round-1 items). 06 does not write letters. Fill **R&R traceability** (`00_orchestrator/templates/rr-traceability.md`). Response-letter resolution stays in **`07_response`** (`07_response/advanced/response.md`, Aitee). Then Integrity · post-re-review lite (`I45`). Cap re-review loops at 2, then escalate like `defects[].rounds`. Do not open a new full pre-review.

## Close

Use the `00` close rules. `pipeline.stage: done` when this run's file is in place and the last gate passed, or the user says end. Stopping after the results page, or before step 6, leaves `stage` at `02` or `05`.

## Do not

- Run pipeline unless `02_data-processing` is also requested.
- Cite in Methods; cite in Intro last paragraph or Discussion first paragraph.
- Dual-write VAL_MODE into YAML.
- Draw figures inside 05.
- Start from scratch without HTML.

## Output

Overwrite the current manuscript in place (per `{RULES}\projects\project-ref-layout.md`; or a polished copy after an archive pass).
After a 05/06 Word pass, append `ref/manuscript-revision.md` (`06_review/base/word-edit.md`). Do not re-polish logged sections.

## Project `ref/` layout

Use `00_orchestrator/references/project-ref-layout.md`. Keep `ref/manuscript-revision.md` and `ref/settings.ini` at **ref root**. Put new review/citation/gate/code/results/exec artifacts in the matching subfolders; read manuscript-revision + citation ledger before re-running the same gate/layer. If `ref\review\comment-ledger.xlsx` exists, read it before QC / Word edit / response steps (see `{RULES}\projects\project-ref-layout.md` section 审稿意见台账（comment-ledger）).
