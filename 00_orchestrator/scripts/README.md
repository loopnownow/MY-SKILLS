# 00_orchestrator\scripts

**Runnable scripts moved out of this repo (2026-11-01, t1521u P3).** No second copy lives here.

| Original script | Current location | How to run |
|---|---|---|
| `style_lint.py` (G-05 sub-check) | `{CODES}\tools\orchestrator\style_lint.py` | `SKILLS_ROOT=<this repo> python {CODES}\tools\orchestrator\style_lint.py <manuscript.md> --json` |

It **reads this repo at run time** (`05_manuscript/base/vocab/L1/ban-terms.yaml`), so `SKILLS_ROOT` (or `MY_SKILLS`)
must point at this repo first; a missing variable exits non-zero, with no path guessing and no cache fallback. The rule bodies stay in `00_orchestrator/references/style-tells.md`
and the G-05 section of `00_orchestrator/gates.md`.
