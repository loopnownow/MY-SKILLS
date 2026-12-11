# G-STATS HTML results checklist (00 only)

**Owner:** `00_orchestrator` at Gate time.
Pass criteria extracted from `00_orchestrator/gates.md` (**G-STATS**) : no new rules.

After each `*-results.html`, 00 checks:

- [ ] HTML exists and is non-empty
- [ ] n and AUC taken from HTML (not invented)
- [ ] Split is training vs test (never Development set)
- [ ] `VAL_MODE` and columns only from `settings.ini`
- [ ] DeLong is a paired comparison, not a CI

The executed results artifact landed by MY-CODES in this run and its tables are the number SSOT for 05; 05 must not recompute or invent missing fields. Agents / LLM doing subproject / project statistics, when main data exists, and for 02 QC / advance, must use MY-CODES; do not replace the formal landing with LLM / agent hand calculation, hand stitching, or a project-local temporary script. Review, checking, QC articles, 07 response, and 02 base may hand-calculate, only for checking and review; they must compare against the formal results, must not change official numbers, and must not write them into the manuscript as new results (`{RULES}/zones/zone-projects.md`). Formal results should carry analysis mode (confirmatory / extended / exploratory) and the model-specific required fields in `02_data-processing/base/stats-analysis/references/analysis-workflow.md` §3.

## Result delivery format: PDF default, HTML for human runs

- Results produced by agents / MY-CODES default to **PDF**. When a human runs statistics from the HTML UI, results still default to **HTML**.
- Formal numbers still come from the MY-CODES result artifacts landed in this run. The default delivery form is PDF; HTML remains the UI / human-run product and a check draft. Do not treat HTML as the only number source by format.
- Until the MY-CODES results PDF exists, the checklist above is run on the landed HTML. Once agents / MY-CODES land a results PDF, the same checklist items apply to that PDF.
- Automatic PDF export of the results report is not yet in `{code_modules}`; until that is named and added, the landed HTML stays the check draft. Adding it to the pipeline is a separately named `{code_modules}` item and needs CC's personal approval with a detailed item list first.

On fail: 02 Loopnow (local rework; max 3 recoveries). Stats definitions / reported-consistency detail: `report-checks.md` in this folder.