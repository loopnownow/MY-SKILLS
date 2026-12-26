# Workflows (00)

Canonical SOP bodies for lab composites. **00 calls these files directly**; no second SOP tree lives under 03 or another seat.

| SOP | When | File |
|-----|------|------|
| statistics | image/ROI/features -> 02 HTML | `statistics.md` |
| sci-manuscript | HTML -> current manuscript (per `{RULES}\projects\project-ref-layout.md`) -> pre-review / response | `sci-manuscript.md` |
| research-exploration-loop | research gaps / topic exploration | `research-exploration-loop.md` |
| review-isolation | review isolation / simulate->self/peer | `review-isolation.md` |
| question-to-reference | question -> evidence -> design -> data -> brief (R1–R5) | `question-to-reference.md` |
| qc-only | 质控 / QC / 只做质控 / 跑QC — detect-only comments; no review or rewrite | `qc-only.md` |
| pre-submit-qc | 投稿前快速 QC / 快速 QC — Bai portal; checks the ready-to-submit manuscript and submission files before final confirmation | `pre-submit-qc.md` |

**Session fine-id pick:** every independent run needs a fine-id pick (ask-each-run). If the session lock already covers this task, reuse it. Otherwise run the 00 pick. Load only the ids picked this run. **Do not auto-load** all catalog ids.

Gate criteria: `00_orchestrator/gates.md`. 00 owns schedule / QC; SOP bodies stay here.
