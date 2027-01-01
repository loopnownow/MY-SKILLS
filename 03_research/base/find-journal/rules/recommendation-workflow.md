# Recommendation workflow

## Live blacklist

PLoS One, Scientific Reports, MEDICINE (LWW Baltimore). Never recommend.

## Live lists (order)

1. **Blacklist** — never recommend (`blacklist.csv`).
2. **Graylist** — not recommended when better options exist (`graylist.csv`; includes **Frontiers family** by publisher/title pattern). Fill layers with non-gray first; only use gray if the layer would otherwise be short (reasonable fit) or the user asks; mark 「灰名单/不推荐」; no boost.
3. **Submitted / review-invite whitelist** — `{find_journal_submission}\whitelist-submitted.csv` (seeded from `data/2026/submission-urls.csv`, and from review-invite / reviewed titles that have a JCR quartile). Stronger boost inside layer after MJF.
4. **BMC/Medicine/MDPI pattern whitelist** — `whitelist-bmc-medicine.csv`: titles/ISO containing **BMC** or **Medicine**, or publisher/publisher_group **MDPI** (case-insensitive). Priority boost inside layer after MJF. Never include LWW MEDICINE.

## Decision flow (ChatGPT architecture mapped to this pack)

External tools supply **candidates and current evidence**; MY-SKILLS owns the decision.

```text
[Optional] External journal-recommender / query fine ids
        → Candidate journal pool + current metadata
        → Journal Difficulty (JDI) + Manuscript Fit (MJF) + Risk
        → MY-SKILLS decision (modules.md / jesi-model.md)
        → Challenge / Target / Safety / Not recommended
```

| Step | Owner | Pack mapping |
|---|---|---|
| Candidate pool + live metrics | 03 query fine ids (`query-sources.md`) | Layer CSVs = yearly screening pool; live APIs for rates/APC/AIM |
| Difficulty + Capacity | 04 `jesi-calculator` / JDI · JCI-C · JEI | `jesi-model.md` |
| Fit | 04 `manuscript-fit-analyzer` / **MJF (=MFI)** | Scope, methods, recent papers |
| Risk | 04 Risk Assessment | **Unknown ≠ Low Risk** |
| Advanced prior | 04 `submission-prior-logger` / **PAI** | `submission-prior.jsonl` |
| Final tier + layer tables | 04 decision + this workflow | Challenge / Target / Safety → layers below |

Do **not** let an external Fit Score or fixed-weight template pick the final list.

## Every paper: default three layers, **ten** each (+ optional 层2补 / Challenge)

Order of tables (v1.16)

1. 层2, Q1, IF<5: **10 titles** → primary **Target** band
2. 层3, Q2: **10 titles** → **safer/steady** band
3. 层4, Q3: **10 titles** → **default on** (broader Q3 pool)
4. 层2补, Q1, 5≤IF≤10: **10 titles if opted in** → **Challenge**; **ask before each use**; **default OFF**

Note: default table order is 层2 → 层3 → 层4. 层2补 is Challenge/optional stretch. Prefer comprehensive / general medical journals; list a specialty journal only when the specialty match is reasonable.

Tier labels must be driven by **Journal Ease (JEI/JESI) × MJF × PAI × Practicality − Risk**, not IF/CAS alone.

Score inside a layer by **稿件匹配度** (MJF/MFI, highest) → **submitted / review-invite whitelist** (`whitelist-submitted.csv`) → **BMC/Medicine/MDPI pattern** (`whitelist-bmc-medicine.csv`) → **投稿易投指数** (JESI) → capacity signal. Prefer non-gray; skip Frontiers/graylist when better matches fill the layer. Do not use a curated submission-ease index. Use **dynamic weights** when the user states constraints (speed / Q1 / APC).

**Similar-article check, round 2:** round 1 ranks by the criteria above and does not search. Round 2 searches each candidate journal for similar articles from the last 3-5 years. No similar article → lower it inside its layer and write 「近年未见类似文章，已降级」 in the match reason column. Full rule: `SKILL.md` step 4 "Similar-article round".

## Manuscript ceiling before the layer tables

Before building the Phase-1 layer tables, set a reachable layer ceiling for this manuscript from its current state, its prior review comments, and its own rejection history. Then build the tables with the procedure above, inside that ceiling. List gates, layer definitions, and Phase-1 columns do not change.

1. **Current manuscript state.** Sort the open problems into three kinds: wording and reporting problems that can be revised; analyses that could be added but will not be added; and hard flaws that cannot be revised or supplemented, for example single-center with no external validation, a missing key experiment that cannot be done, or a design bias that cannot be corrected. Only the third kind can lower the ceiling. Problems that can be revised are listed as pre-submit fixes and do not lower the quartile.
2. **Prior review comments.** Read the project's `ref\review\comment-ledger.xlsx` and the decision letter of each round. Separate an editorial desk rejection from a rejection after review. A desk rejection for scope mismatch excludes that journal or that journal class only; it does not lower the quartile. After review, if the reviewers affirmed the main result and asked only for additional analyses, the ceiling may stay. If the reviewers denied the design, novelty, or core conclusion, and those points cannot be fixed, lower the ceiling by one tier. If the reviewers gave an explicit rating, use that rating as the reference; do not invent a score.
3. **This manuscript's rejections.** From `ref\submission-*` and the decision letters, list the journals that rejected this manuscript, the quartile at that time, and the rejection type. Do not recommend a journal that already rejected this manuscript, unless the editor explicitly invited a transfer or resubmission. A same-tier journal from the same publisher is not excluded automatically, but the reason must say that a sister journal recently rejected the manuscript. Consecutive quality rejections in the same quartile lower the ceiling by one further tier. A rejection for format, scope, or article type does not lower the quartile.
4. **Map the ceiling to the layers.**
   - If there is no unfixable hard flaw and prior reviews did not deny the core conclusion, the primary target stays 层2 (Q1, IF<5).
   - One unfixable hard flaw moves the primary target to 层3 (Q2) only when the reviewers already treated that flaw as a core problem. If the reviewers did not treat it as core, or there is no review record, that one flaw does not by itself lower the tier. One post-review rejection for quality also moves the primary target to 层3. In both cases 层2 is then stretch only.
   - Multiple unfixable hard flaws, or consecutive quality rejections in the same quartile, move the primary target to 层4 (Q3).
   - 层2补 and layer 1 (IF>10) are still added only when the user asks.
5. **State the basis.** In the recommendation reason, use one or two sentences to say how the ceiling was set: which hard flaws cannot be fixed, how which review round rated the manuscript, which journals rejected it, and which rejection type each was. If an item has no record, write 「未见记录」 and do not infer it.

## Candidate shortlist (project-side, before formatting)

When the ask is "which journals should I target" for one paper, the decision trail is a shortlist file on the project side; the pack's tables are not the trail.

1. Filter the yearly pool (`{lib_root}\_journals\index.csv`) by the paper's L1/L2 and quartile band, take 5–7 titles, write one per line: `<full journal name> (IF: x.xxx)`.
2. Add quartile basis, APC and review cycle per title only when confirmed; uncertain fields stay blank (no invented numbers).
3. Normalize names against `index.csv` and confirm each shortlist row matches a pool row; a name without a pool row is not recommended outward.
4. After the author picks a target, move to author instructions and format for that one journal (`journal-format-compliance`); the shortlist stops being an output at that point.

Shortlist persistence rules (two layers, year-stamped numbers): `persistence.md`.

## Four-module pipeline

```text
sci-metrics-retriever → manuscript-fit-analyzer → jesi-calculator → submission-prior-logger
```

Details: `modules.md`, formulas: `jesi-model.md`, sources: `query-sources.md`, persist: `persistence.md`.

## Two phases

**Phase 1:** tables for 层2 + 层3 + 层4 (**10 rows each** by default); **ask before each run** whether to add 层2补 (**default OFF**); columns: checkbox | journal full name | 2025 JIF | annual volume | acceptance rate | desk-reject rate | review rate | match reason | 稿件匹配度 | 投稿易投指数(may carry a missing marker). No layer/strategy column (titles carry layer; checkboxes keep data-layer/data-tier). Always show rate columns (blank if unknown). JESI always from available metrics; mark partial with in-cell `*` + `缺:…` (`jesi-model.md`). No curated submission-ease index. No confidence/ISO/JIF quartile/JCI quartile columns. Prefer comprehensive / general medical journals; list a specialty journal only when the specialty match is reasonable. No live AIM/fee lookup. Prefer HTML delivery. Do not write yearly metrics/rates into `data/2026/submission-urls.csv`.

**Phase 2:** only confirmed titles (`aim-author-checklist.md`). **User delivery HTML = per-paper short table** with columns only: journal full name｜JCR quartile｜impact factor｜annual volume｜submission URL/author instructions. Put portal + author-instruction **full URLs** in the last column (visible URL text). **Omit** ISO, OA, confidence, per-journal detail, APC from that short table. Quartile/IF/volume display-only; persist portal URLs to `data/2026/submission-urls.csv` (URL fields only). Optionally log outcomes later to `submission-prior.jsonl`.

## Phase-1 HTML marks (v1.15)
- Yellow highlight **only** when 投稿易投指数 ≥ 80.
- Load blacklist → graylist → whitelist-submitted → BMC/Medicine/MDPI pattern on every Phase-1 run.
- **Submitted / review-invite** boost stronger than BMC/Medicine/MDPI pattern; **do not** mark 「可疑」 / red for either whitelist.
- Graylist (incl. Frontiers): use only if layer short or user asks; LWW MEDICINE stays blacklisted.
