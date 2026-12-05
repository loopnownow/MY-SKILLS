# G-STATS HTML results checklist (00 only)

**Owner:** `00_orchestrator` at Gate time.
Pass criteria extracted from `00_orchestrator/gates.md` (**G-STATS**) : no new rules.

After each `*-results.html`, 00 checks:

- [ ] HTML exists and is non-empty
- [ ] n and AUC taken from HTML (not invented)
- [ ] Split is training vs test (never Development set)
- [ ] `VAL_MODE` and columns only from `settings.ini`
- [ ] DeLong is a paired comparison, not a CI

The executed HTML and its tables are the number SSOT for 05; 05 must not recompute or invent missing fields. Official statistics come from MY-CODES only; LLM / agent hand calculation is allowed only when checking landed results, or during 06 review / 07 response, against that HTML : never as a replacement for it (`{RULES}/zones/zone-projects.md`). Formal HTML should carry analysis mode (confirmatory / extended / exploratory) and the model-specific required fields in `02_data-processing/base/stats-analysis/references/analysis-workflow.md` §3.

On fail: 02 Loopnow (local rework; max 3 recoveries). Stats definitions / reported-consistency detail: `report-checks.md` in this folder.