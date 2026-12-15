# MY-SKILLS

Live medical and imaging research skill library. Seats `00`, `02`, `03`, `05`, `06`, and `07` are stable ids, not a sequence.

## What lives here

| Repo | Content |
|---|---|
| **MY-RULES** | Standing operating policy |
| **MY-SKILLS** (this repo) | Skill prose: `NN_slug/base/` capability bodies + `advanced/` revision layer + `qc/` gate standards |
| **MY-CODES** | All-seat runnable code: `modules/` + `tools/` |

This repo treats prose as SSOT and keeps no runnable code besides its tests. Code lives in `{CODES}` and is cited by path aliases (`{CODES}` / `{code_modules}` / `{code_model_validation}`); human docs live under `{doc_root}`. `{RULES}\paths.yaml` is the live alias SSOT; `{RULES}\core\skills.md` and `{RULES}\My rule.md` govern changes and priority.

## SSOT pointers

| Subject | Read |
|---|---|
| Ids, paths, statuses, counts | `00_orchestrator/registry.yaml` |
| Routing, flow, QC, gates | `00_orchestrator/SKILL.md`, `00_orchestrator/references/fast-routing.md`, `00_orchestrator/route-contract.yaml`, `00_orchestrator/gates.md`, `00_orchestrator/runtime-flow.mmd` |
| Session pick | `00_orchestrator/references/session-pick.md` (`ask-each-run`) |
| Ownership and handoff | `00_orchestrator/references/ownership-contract.md`, `00_orchestrator/templates/handoff.yaml` |
| Three-layer contract | `00_orchestrator/references/base-vs-advanced-top-loops.md` |

**registry / index / session-pick** are owned by `00_orchestrator`.

## Repo contract

Capability bodies live in-repo under `NN_slug/base/`; `advanced/` holds the revision layer (voice, habits, confirmed methods); `qc/` holds gate standards. The non-routable `check-reporting` body is at `05_manuscript/qc/check-reporting/`. A fine id uses one in-repo path. The `figure-engine` skill does not exist: figures are the live fine ids `draw-flowchart` and `plot-figures`.

Paths under the six seat roots (`00_orchestrator`, `02_data-processing`, `03_research`, `05_manuscript`, `06_review`, `07_response`) are at most five parts from the repo root, except `NN_slug/base/**`.

License: MIT (`LICENSE`). Third-party notices: `NOTICE`. Release notes: `CHANGELOG.md`. Version: `VERSION.txt`.

Tests: `python -B -m pytest tests/` (or `unittest discover -s tests`; `-B` keeps `__pycache__` out; needs `pyyaml`).
