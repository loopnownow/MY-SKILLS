# ML experiment checklist (02 qc — standards only)

**Owner:** `00_orchestrator` at Gate → 02 / G-STATS when the analysis is an ML / ablation / benchmark packet.
**Domain gate:** Use when the project trains or compares models (radiomics ML, deep learning, classical ML). **NOT_APPLICABLE** for pure biostat / nomogram-only RAD runs without model ablations.
This file is a pass or fail checklist only. Do not install an external experiment pipeline, a connector, or a staged runtime.

## Soft vs hard

| Mode | Behavior |
|---|---|
| Soft (default) | Word / HTML comment with edit plan; local rework at 02 |
| HARD compose | Open central claim fail → compose with **G-FACT** / **G-STATS** before next node |

## Must-check (ML-ED)

| Id | Check | Fail → |
|---|---|---|
| ML-ED-1 | Meaningful baselines present (not random-only): ≥1 classical **and** ≥1 recent/simple-strong baseline when claim is SOTA-style | 02 |
| ML-ED-2 | Multiple seeds (min 3 preferred); report mean ± SD (or justify single-seed) | 02 |
| ML-ED-3 | Ablations isolate **one** component at a time; each ablation differs meaningfully from baseline | 02 |
| ML-ED-4 | Train / val / test (or named analysis sets) stated; never evaluate on training data as test | 02 / G-FACT |
| ML-ED-5 | Primary metric + uncertainty (CI or seed spread); wall-clock / memory reported when resource claims appear | 02 |

## Hypothesis soft-check (when hypotheses are stated)

| Id | Check | Fail → |
|---|---|---|
| ML-H-1 | Hypothesis is specific and falsifiable (outcome that would refute it is named) | 02 / 03 |
| ML-H-2 | Confirmatory vs exploratory analyses distinguished | 02 / 05 |

## Six-state emit (when assurance ≥ polished)

`PASS | WARN | FAIL | BLOCKED | NOT_APPLICABLE | ERROR` — silent skip forbidden at `submission`.

**PASS:** ML-ED-1-5 clean or commented; ML-H when hypotheses present.
**FAIL:** training-as-test, missing primary split, or central ablation claim without control → rollback **02**.

*Lab G-STATS / G-FACT remain authoritative.*
