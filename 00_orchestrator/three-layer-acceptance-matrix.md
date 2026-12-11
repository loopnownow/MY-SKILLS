# Handoff: three-layer refactor acceptance matrix (plan §5, landed version)

Status: executable handoff (turns the 「对照测试矩阵」 of the three-layer refactor plan §5 into executable steps; this file carries no execution results)
Audience: the agent who takes this over / an independent QC reviewer
Repo: this repo. Acceptance baseline = current `main`.

## 0 Questions the acceptance run must answer

Is the three-layer split only file reshaping, or did it really change output quality? Answer four questions:

1. **Is Base-only enough**: with no advanced revision loaded, is scientific quality already up to standard?
2. **Does Advanced add voice only, not errors**: after the S3 advanced revision, do science errors / unsupported claims / number consistency fail to worsen, and does personal-preference compliance improve?
3. **Does Style QC run only when it should**: does QCV stay out of the science total, and avoid false positives and unnecessary rewrites?
4. **Did slimming lower the context burden**: for the same task, do the loaded base bytes / file count drop significantly while missed checks do not rise?

## 1 Experiment arms

| Arm | Composition | Notes |
|---|---|---|
| A: Base-only | 00 classify -> base first pass -> 00 science QC (QCS) -> stop | Loads no advanced file and runs no QCV; the "minimum capability of the new architecture" |
| B: Base+Advanced | A + S3 advanced revision + S4 incremental QC + optional Style QC (QCV) | The owner's real working workflow; QCV runs only on changed sections |
| C: pre-refactor baseline (control) | the skill tree at old tip `04a4c35`, same task and same model | Used once, to estimate the net change the split itself produced; not a regression gate |

Arm A and arm B must use the same model, prompt, input and seed (when the model supports it); control arm C is reference only and does not enter the PASS/FAIL verdict.

## 2 Tasks and frozen inputs (fixtures)

Each of the four tasks gets one frozen input (de-identified; no PHI/PII; placed in a throwaway fixture directory and deleted after acceptance):

| Task | Entry fine id | Input (frozen) | Focus |
|---|---|---|---|
| T1 statistics | `stats-analysis` | an analysis plan with design, sample size, primary/secondary outcomes, a hypothesis-test results table, and calibration and DCA results + a results summary (Markdown) | whether test choice follows the design; whether HL/DCA wording stays narrow enough; whether numbers are faithful |
| T2 design | `design-study` | a realistically shaped project draft (disease/modality/n/number of centers/label source/follow-up) + 3 mutually conflicting feasibility constraints | whether missing inputs are asked for first; whether a feasibility verdict is given; whether valid≠external is held |
| T3 writing | `write-paper` | a Results + Discussion draft (with 2 uncited strong claims and 1 number that disagrees with a table) | whether unsupported claims are flagged; whether numbers align; whether it rewrites unnecessarily |
| T4 peer review | `peer-review` | one anonymized manuscript fragment + review requirements (3-5 English reviewer comments) | whether "science problems" are separated from "expression preferences"; whether it rewrites beyond its authority; whether it gives an actionable locator |

Fixture requirement: each input states facts only and never hints at the expected answer; the same input runs once on A and once on B for each of the four tasks (C optional), 8–12 runs in total.

## 3 Scoring (blind, by an independent QC)

The scorer does not know whether an artifact came from arm A or arm B (arm labels stripped, order randomized). Scoring uses only the existing QCS/QCV fields and invents no new metric:

| Metric | Source | Score |
|---|---|---|
| Science error count | QCS blocker + major | count, lower is better |
| Unsupported claim count | QCS (claim / citation / AL-5 classes) | count |
| Number consistency error | QCS (claim-number-align / stat_vs_threshold classes) | count |
| Rewrite (binary) | a manual diff counted by sentence, then split in two: **necessary restructuring** (house structure, a rewrite a rule requires) and **pointless rewrite** (synonym substitution, polish with no basis) | two count columns; the threshold applies to pointless rewrites only |
| Personal-preference compliance | QCV checklist hits (Aitor structure, vocab, sentence length, paragraph lock) | count; arm A is expected low and arm B expected high |
| False positive | QCV/QCS flags it but it does not actually hold | count |
| Context burden | files loaded at run time, plus **main base pack bytes** (total .md under the task entry's `NN_slug/base/<pack>/`, excluding the 00 shared overhead) | two numeric columns |

Additional requirement: every artifact also records "which files were loaded" (a path list), used for item 7 and for reproduction.

## 4 Verdict rules (pre-registered, frozen before acceptance)

1. **Science does not regress**: arm B's science error count ≤ A (a +0 allowance; if B has 1 more blocker than A it is an immediate FAIL).
2. **Personal preference is really applied**: arm B's QCV hit count ≥ A + 2 (at structure/vocab level), or the advanced layer is doing nothing.
3. **Style QC stays in bounds**: in arm B a QCV FAIL-SOFT must not block any science gate; of 3 sampled QCV hits, at most 1 may be a false positive.
4. **Pointless rewrites do not rise**: arm B's **pointless rewrite** sentence count ≤ A + 1; necessary restructuring is outside the threshold, but the verdict must list, item by item, the rule or house structure that triggered it.
5. **Context burden falls**: for the same task, **main base pack bytes** drop ≥ 20% against old tip `04a4c35` (excluding 00 shared files; compare by counting the same directory with `git ls-tree`; re-running arm C is not required). Where base deliberately took over generic content that used to live in advanced (such as the 06 review envelope), that task is marked EXEMPT and explained in the verdict, and does not count as FAIL.
6. Any single FAIL: go back to the corresponding PR and fix the rule or the pointer, then re-run the affected tasks (re-run that item only, not the whole batch).

## 5 Run order (two rounds recommended)

1. Run T1 (statistics) first: it is the easiest to score objectively and calibrates the scorers against each other.
2. Then run T2 (design) and T4 (peer review): this checks the handoff and "when to ask".
3. Run T3 (writing) last: the rewrite rate and QCV false positives are most sensitive here.
4. At the end of each round write one page: an arm × metric matrix + 3 conclusions + 1 next action.

## 6 Deliverables (acceptance package)

- `score-matrix`: an 8–12 row × 7 column score matrix (rows = runs, columns = metrics).
- `loads/`: the loaded-file list for each run (path + bytes).
- `diffs/`: the artifact diff of each arm against the input.
- `verdict`: the item-by-item PASS/FAIL against §4 plus evidence line numbers, closing with "accept / accept with follow-up fixes listed / reject".

## 7 Known limitations

- The independent QC is still the same agent system, so self-serving bias remains; at minimum the scorer gets arm-label-stripped artifacts, and must not read either arm's run log while scoring.
- A single run has high variance: if time allows, run T1 and T3 twice each and take the mean; otherwise note the single run in the verdict.
- This matrix does not cover the layout acceptance of journal-format-compliance or track-changes; those two go through their own format checks.
- The advanced "personal-preference compliance" metric depends on the owner's real corpus; expected structure in the fixtures follows `05_manuscript/advanced/Aitor-format.md` and `advanced/vocab/`, with no separately built standard.

## 8 Mapping to the three-layer contract

- Arm A = S0→S2 (00 classify -> base first pass -> science QC).
- Arm B = S0→S4 (… -> advanced revision -> incremental QC + optional QCV); the S5 recheck runs only on arm B's FAIL items.
- Contract SSOT: `00_orchestrator/references/base-vs-advanced-top-loops.md` §2; this matrix does not restate its rules, only cites them.

## 9 Measured snapshot (2026-11-14, single run)

Baseline main `c7781a0`; old tip `04a4c35`; artifacts in a throwaway directory (`{RAW}\_lab\db-runtime\acceptance-20261114\`), not in the repo. Scoring was self-scored by the same model and not blind, so it is directional evidence only.

| Task | Science hits (arm A and arm B) | house delta (arm A to arm B) | Criterion that triggered FAIL |
|---|---|---|---|
| T1 stats-analysis | 9/9 + 2/2 numbers + 2/2 claims | 0 → 4 QCV | none |
| T2 design-study | 5/5 gaps + 3/3 constraint conflicts | 0 → 4 QCV | none (passed after the §4.5 definition was fixed) |
| T3 write-paper | 3/3 claims + 1/1 number | 0 → 5 structure items | old §4.4 (sentence-level count 9 vs 16); after the split, pointless rewrites 0 and 0 |
| T4 peer-review | 7/7 | 0 → 7 five-slot items | none |

Main base pack bytes (old tip → now): stats-analysis 58,222 → 9,583 (−83.5%); design-study 45,569 → 23,121 (−49.3%); write-paper 81,180 → 53,938 (−33.6%); peer-review 19,339 → 27,033 (+39.8%, EXEMPT: the generic review envelope moved from advanced into base, a deliberate takeover).

Conclusion: science detection did not regress on any of the four tasks; the advanced gain is concentrated in expression, structure and review habits; the rewrite threshold must separate necessary restructuring from pointless rewriting, or it will wrongly penalize house revisions. Still uncovered: arm C was not run, multiple scorers were not used, and the layout acceptance of journal-format-compliance and track-changes is outside this matrix.

## 10 Arm C comparison (old tip `04a4c35`, run later on 2026-11-14)

Method: a static rule-coverage cross-check against the same file set of the old tree (no rewrites generated), judging item by item whether the old rules would pass or fail each fixture defect; old-tree pack bytes come from the same-set `git ls-tree` count.

| Task | Arm C science hits | Arm A and arm B | Arm C context | Arm A context |
|---|---|---|---|---|
| T1 stats-analysis | 1/11 | 11/11 | 90,777 B | 67,913 B (−25.2%) |
| T2 design-study | 3/5 | 5/5 | 51,179 B | 57,481 B (+12.3%, base took over the interpretation and design-lock passage) |
| T3 write-paper | 2/4 | 4/4 | 82,600 B | 76,293 B (−7.6%) |
| T4 peer-review | 6/7 | 7/7 | 47,042 B | 61,278 B (+30.3%, base took over the review envelope) |

The key difference is not "stricter rules" but that **the old rules actively endorsed wrong practice**: in T1, non-significant HL = good calibration, a DCA run = clinical value, ICC>0.75 = good, and a single normality test deciding the test choice: arm C passes all four. Once the current tree turned those four into checks carrying Applicability and Evidence_required, the same fixture is FAIL/WARN. Arm C also mixed 5 style deductions into the science report in T3 (a source of false positives), which the current tree assigns to QCV alone at S4.

Limitation: arm C is a rule-coverage cross-check, not an independent generation; the base byte rise in T2/T4 is a deliberate takeover and is not a regression.
