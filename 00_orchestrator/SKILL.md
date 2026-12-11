---
name: medical-research-orchestrator
description: >
  Intent-classify the task, run a skill chain, and close QC (file gates + local
  recovery). Also owns the routing index: fine-id registry, session
  picks, and composite SOPs. Use for end-to-end or multi-stage work. Do not use
  when a single domain skill is enough. Do not do literature, stats, writing, or
  review here.
---

# Medical Research Orchestrator

00 is the lab dispatcher. The live loop is **intent classify → skill chain → QC gate → local recovery**.
It does not duplicate research, statistical, imaging, writing, or discovery rules.

**Sole official runtime map:** [`runtime-flow.mmd`](runtime-flow.mmd) (how to read the map [`runtime-flow.md`](runtime-flow.md)). Entry / QC / local rollback follow this diagram; when updating the flow **edit only this one mmd**. Gate text SSOT [`gates.md`](gates.md). Diagram nodes use gate ids directly (`G0`, `G-STATS`, `G-05`, `G-LIT`, …).

**Seats (07_response owns response letters):** 03 Victor · 02 Loopnow · 05 Aitee · 06 Lee · 00 Aitor (QC) · portal submit + ethics forms Bai (`fill-protocol` path stays under 03; off 00 main loop). Mid-entry allowed. Per-paper channel seats all six (max). Ownership: see `00_orchestrator/references/ownership-contract.md`. Do not adopt an external `orchestrate` pack as a third SOP.

**Wall-clock estimate / sub-agents:** Before starting a project or task, estimate wall-clock runtime in good faith; do not inflate or deflate the estimate in order to open or avoid sub-agents. Short tasks still finish in place. If the estimate exceeds 1 hour, Aitor (00, lab dispatcher) opens sub-agents under the current seating system to run parallelizable parts and shorten wall clock. "Sub-agent" means a specialist bot / child agent dispatched by 00 (Loopnow / Victor / Aitee / Lee / Bai and other on-seat executor sub-agents); do not create ad-hoc accounts or bypass seats. Each dispatched part still follows one task → one executor. Coding / scripts / `MY-CODES` still default to Loopnow. Write-disk authorization and three-repo merge (「合」 / 「推合」) stay in `{RULES}\My rule.md` and are not relaxed here. Rule SSOT: `{RULES}\My rule.md` §7; dispatch alignment: [`references/ownership-contract.md`](references/ownership-contract.md).

**Comments / conflicts:** Word author field is the executing seat's display name (`Aitor`, `Bai`, `Loopnow`, `Aitee`, `Victor`, `Lee`); **A** is the owner only. Prefix rules → `06_review/advanced/review.md` §0. Assistant vs lab conflict stays in the comment with an edit plan; **the user decides**.

**Citation / G-LIT:** before 05 done and inside every 06, 03 runs `03_research/advanced/verify-refs.md`. 05 and 06 call/require 03 citation-verify — do not self-certify lit. Mid-entry does not waive it. On fail: dual plan in comments (revise/weaken/delete + optional further 03 search); prefer `05_manuscript/base/write-paper/references/evidence.md`. **00** decides at QC whether further search runs; **05** keeps Accept/Weaken/Delete on wording. Record `manuscript.citation_verify` in `templates/project-state.yaml`.

**Standing delivery:** [`references/standing-delivery.md`](references/standing-delivery.md).
**Project `ref/` layout:** [`references/project-ref-layout.md`](references/project-ref-layout.md).
**External executor monitoring:** [`references/handoff-monitor.md`](references/handoff-monitor.md).

## 0 Index & registry

00 owns the routing index. **coarse id = execution seat** (`02_data-processing` · `03_research` · `05_manuscript` · `06_review` · `07_response`). A fine id carries **no** coarse field — its bucket is its `a_domain`, so a bucket cannot drift from its seat. Bodies stay in-repo under `NN_slug/base/` (`source: my-skills`); this seat only indexes, routes, and gates.

| File | Role |
|---|---|
| [`registry.yaml`](registry.yaml) | id SSOT: `coarse_ids` = the five seats (each with `specialist_hint`), `fine_ids` (status `LIVE`), `local_packs`. Only executor exception: `fill-protocol` → Bai. Do not maintain a separate bot-name table. |
| [`references/base-vs-advanced-top-loops.md`](references/base-vs-advanced-top-loops.md) | three-layer contract SSOT: base thin protocol -> QC gate -> advanced revision; run order S0-S5 |
| [`references/id-rules.md`](references/id-rules.md) | canonical ID rule |
| [`references/session-pick.md`](references/session-pick.md) | ask-each-run fine-id pick, resolution order, empty-path protocol; post-merge `git pull` on the clone |
| [`references/hard-rules.md`](references/hard-rules.md) | forbidden combinations, fine-id expansion |
| [`references/capability-contract.example.yaml`](references/capability-contract.example.yaml) | example contract for a new pack (proposal side) |
| [`workflows/`](workflows/README.md) | 6 composite SOPs + README |
| [`harvest/SKILL.md`](harvest/SKILL.md) | harvest extraction body (non-routable; intake QC and destinations) |

Registry edits are propose-only: a proposal here, the user confirms. Never auto-add. Never change `registry.yaml` because one run wanted a path that is not indexed.

## 1. Intent classify

Pick the smallest skill set. One bounded task → that domain skill, not 00.

### Directory detection (before asking)

Look in the working project folder. Echo one lock line when the artifact is clear.

| Artifact found | Implies |
|---|---|
| `settings.ini` | lab project; 02, not a new scaffold |
| `*-results.html` | numbers exist; may enter `sci-manuscript` |
| current manuscript (per `{RULES}\projects\project-ref-layout.md`) | writing underway; 05, then maybe 06 |
| reviewer letter / reviewer comments | `06_review` (review) or `07_response` (response letter) |
| imaging / ROI / features, no HTML | `statistics` unless the user says otherwise |
| `ref/project-state.yaml` | read `pipeline.stage` and `qc`; do not re-init |

`*-results.html` and a reviewer letter in the same folder, and the user did not name the entry: ask which station. One bounded task still goes to that skill, not the full SOP.

If detection is unclear, ask **one** question or render **one** decision node. Never two in the same turn. (Plan-card exception: [`references/plan-and-grilling.md`](references/plan-and-grilling.md).)

**Plan card / flowchart approval / N1-N4:** [`references/plan-and-grilling.md`](references/plan-and-grilling.md). **Grilling policy:** MY-RULES `My rule.md` §2.1 (grilling). Never `--e2e`. N2 (PHI) applies before 02 tables or clinical extraction.

### Fast routing (single-skill)

SSOT: [`references/fast-routing.md`](references/fast-routing.md) (must match `route-contract.yaml`).

质控 / QC / 只做质控 / 跑QC locks [`workflows/qc-only.md`](workflows/qc-only.md) (comments-only detect pack; not 05 write/polish, not 06 pre-review/review).

## 2. Skill chain

### Routing

Ids: `02_data-processing` · `03_research` · `05_manuscript` · `06_review` · `07_response`; `00_orchestrator` is this control plane (registry, flow order, QC), not a domain seat. Scope = each skill's `SKILL.md`. **Literature enters 03 only.** **Reviewer response enters 07 only** (`07_response`). No archive-as-standalone routes.

### Session fine-id pick

Every independent run needs a fine-id pick. If `fine_ids.session_picked_fine_ids` already covers the fine ids this task needs, reuse the session lock. Otherwise read [`registry.yaml`](registry.yaml) and ask which catalog fine ids to attach, then load only those. Do not auto-load all catalog ids. Advanced layers are not a fine-id pick. A single-node advanced-layer task with no live dependency does not ask.

**Auto-discovery:** only `00_orchestrator`-`07_response` (including nested packs).

**Review / polish on a `.docx`:** follow [`references/fine-id-review-polish-recipe.md`](references/fine-id-review-polish-recipe.md).

### Composite workflows

SOPs in `workflows/` (ask which on "full-pipeline" / N1 unless directory detection locked it). `qc-only` is a direct lock from 质控/QC triggers (no ask whether to review or rewrite). `statistics` stops at HTML and **offers** `sci-manuscript` (N3). `sci-manuscript` requires HTML. New capability → registry proposal in this seat (§0); never auto-add. Writing/review SOP legs always require 03 verify-refs (G-LIT).

### Data-flow contract

| Node | Writes (must exist before next) | Next reads |
|---|---|---|
| 02 (data) | analysis-ready table / aligned IDs | 02 (stats) |
| 02 (stats) | one `*-results.html` per endpoint (analysis mode + required fields: `02_data-processing/base/stats-analysis/references/analysis-workflow.md`) | 05 (numbers **only** from HTML; do not invent missing fields) |
| 05 | current manuscript (per `{RULES}\projects\project-ref-layout.md`) | 06 |
| 06 | pre-review / re-review; inventable items = questions | user, then 05 for sentences |
| 07 | response letter / resolution status | user, then 05 for sentences |
| 00 | `ref/project-state.yaml` + last `handoff.yaml` | every later node |

Copy `templates/handoff.yaml` at each skill crossing. Fill only known fields. Never invent n, AUC, PMID, or ethics IDs.

### Post-skill file check

After each node, verify the expected output **file exists and is non-empty**. Missing → do not start the next skill. Log on `qc` / `defects` in `project-state.yaml`. Template: `templates/project-state.yaml`.

## 3. QC closed loop

00 owns the last gate. Fail criteria: [`gates.md`](gates.md). Complete only when the requested deliverable exists, major consistency checks pass, assumptions/limitations are visible, and files are usable.

| Gate | When |
|---|---|
| G0 | every run |
| G-PHI | before 02 tables / extraction |
| G-STATS | after `*-results.html` |
| G-FACT | after 02 HTML; again after the current manuscript (per `{RULES}\projects\project-ref-layout.md`); before 06 if numbers cited |
| G-05 | after the current manuscript (per `{RULES}\projects\project-ref-layout.md`) |
| G-06 | after pre-review / re-review (not response; response → 07) |
| G-07 | after the response letter (entry 07); qc standards in `07_response/qc/` |
| G-LIT | verify-refs before 05 done and inside 06; on fail |
| G-CODE | code deep QC / refactor release-ready |
| G-DOC | any QC / delivery touching a `目录说明.md` / README / doc, or a move·rename·count change in data or library dirs |
| G-JUNK | stage-project junk: `.bak` / `.bk` / `~$*` / `- copy` / `副本` are cleanup objects (move to `ref\tmp\` or `{DEL}` with ledger) |

Cross-cut Consistency = **G-FACT**. Evolution QC → [`references/skill-evolution.md`](references/skill-evolution.md) (propose-only; Rules keeps the one-line gate). Harvest intake → [`harvest/SKILL.md`](harvest/SKILL.md) (extract ≠ promote; collection SSOT `{doc_skill_harvest}\HARVEST-STANDARD.md`). When a manuscript or design states collection dates, 00 QC follows `05_manuscript/base/write-paper/SKILL.md` § Ethics collection-window check; do not invent dates or rewrite them without the owner's turn-level decision.

**Local recovery:** re-run **only the broken node**; reuse session fine-id lock. Re-read the registry here only for a missing dependency, stale provenance, or a new capability. Max **3** rounds on the **same defect** (`defects[].rounds`), then `status: unresolved` and stop. Do not advance `pipeline.stage` or rerun correct stages. Standing problems that outlive this run go in `ref/review/issue-ledger.yaml` ([`references/issue-ledger.md`](references/issue-ledger.md)); `defects[]` is this-run recovery only. 00 reports open and accepted issues at close, and does not write `pipeline.stage: done` while a `critical` issue is `open` or `in_progress` unless the owner stops the run. Prose repair → **word/sentence** units only. Visual: FAIL → Locate → Impact → Local/Rollback → Budget → Resume in [`runtime-flow.mmd`](runtime-flow.mmd).

**Close.** Write `pipeline.stage` from the template (`classify | 02 | 03 | 05 | 06 | qc | done`).

- end / requested file on disk + last gate passed → `done`. Do not open the next SOP.
- pause → leave `stage` at the current station; next session does not re-init.
- Stop after results / before pre-review → `02` or `05` (not `done`).

`intent → chain node → file check → integrity gate → localized defect → responsible skill → re-run that node (max 3) → gate → output`

## Research exploration

Triggers 「这个研究还能做什么」 (what else can this study do) and peers → [`workflows/research-exploration-loop.md`](workflows/research-exploration-loop.md). Not a fine id. 00 stays structural-only.

## Boundaries

**00 owns runtime decisions only:** schedule / route / pointers / flow order / QC. Domain knowledge stays in `02`-`07` (harvest for evolution). **Boundaries:** grilling policy → MY-RULES `My rule.md` §2.1 (grilling); visualization → `02_data-processing/advanced/visualization/`.

**Lab SSOT:** `{RULES}\paths.yaml` (this repo keeps only a pointer page, `references/lab-paths.yaml`). Do not vendor `MY-CODES\tools` or `{doc_root}` into this repo. Env: prefer `STATS_ROOT`. Do not recreate retired code-shell or script-root environment variables. Before adding to `00`: **runtime decision vs domain knowledge?**

Do not create a top-level skill for a disease, package, manuscript section, statistical test, metric, or imaging modality. Load selected `SKILL.md` then only required files. Fine ids: [`registry.yaml`](registry.yaml) — **this-run pick first**. 00 does not write prose, invent numbers, click submission, or absorb harvest implementation.
