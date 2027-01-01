# AGENTS - find-journal

Authority order: `SKILL.md` -> `03_research/base/find-journal/rules/policy.md` -> `03_research/base/find-journal/rules/recommendation-workflow.md` -> this file.
If this file conflicts with `SKILL.md` / `policy.md`, **follow SKILL/policy**.

Aligned with **SKILL.md metadata.version 1.18** (10/10/10 + layer-4 default + comprehensive/general journals preferred).
Runtime pools are one table; per-project journal notes live in `ref/citation`.

## Data locations (single source)

- List gates: `data/2026/` (blacklist / graylist / whitelist-bmc-medicine / submission-urls) - in this pack.
- Runtime selection pools: `{find_journal_submission}` = `{find_journal_submission}` - `index.csv` (`layer`, `jif_2025`, `jcr_year`, `l1`, `l2`, `whitelist`, `queried_at`), `index.xlsx`, `l1-l2-map.csv`; archive under `journals\archive\<year>\`.
- Submitted / review-invite whitelist + priors: `{find_journal_submission}` (review-invite / reviewed + JCR quartile also seed `whitelist-submitted.csv`).
- Curated xlsx: `{lib_root}\_journals\医学投稿推荐_JCR2026.xlsx` (`{lib_root}\_journals\`, not in git).
- Per-project candidates: `<project>/ref/citation/journals.csv` + `_notes.md`.
- Ethics approvals (batch numbers / validity) are outside this pack: `{doc_ethics_approvals}` + `{doc_ethics_index}`.

## When to use

User asks for journal recommendation / journal selection / where to submit / JCR-JCI quartile / IF layers / APC-AIM (only after shortlist confirmed).

Owner: **Victor** - `03_research`. Bai owns the journal-selection advancement after titles are chosen. Journal selection routes through 03 `find-journal`; formatting through `05_manuscript/base/write-paper/`.

## Every journal-recommendation run

1. Blacklist first (`data/2026/blacklist.csv`): never list PLoS One / Scientific Reports / MEDICINE (LWW Baltimore).
2. Read the manuscript. **Ask before each run** whether to include 层2补 (Challenge); **default OFF**.
   - 层2 - Q1 and IF < 5 - `{find_journal_submission}\index.csv` where `layer=2-Q1且IF小于5` (Target; 10 journals)
   - 层3 - Q2 - `layer=3-Q2` (safer/steady; 10 journals)
   - 层4 - Q3 - `layer=4-Q3` (**default on**; 10 journals)
   - 层2补 - Q1 and 5 <= IF <= 10 - `layer=2补-Q1且IF5到10` (Challenge; opt-in only)
3. Do **not** use layer 1 (IF>10) unless the user asks. Prefer comprehensive / general medical journals; list a specialty journal only when the specialty match is reasonable.
4. Rank inside a layer by: 稿件匹配度 (MJF/MFI, highest) -> BMC/Medicine whitelist -> 投稿易投指数 (JESI/JEI) -> capacity signal (annual volume, weak tie-breaker). Use dynamic weights when user constraints differ (speed / Q1 / APC); no fixed weights as policy. Do not use a curated submission-ease index in ranking/JDI.
   - Similar-article check, round 2: round 1 ranks first and does not search. In round 2, no similar article in the last 3-5 years -> lower it inside its layer; write 「近年未见类似文章，已降级」. Full rule: `SKILL.md` step 4 "Similar-article round".
5. Phase-1 columns: checkbox | journal full name | 2025 JIF | annual volume | acceptance rate | desk-reject rate | review rate | match reason | 稿件匹配度 | 投稿易投指数(may carry a missing marker)
   - No layer/strategy column (layer in section titles; keep data-layer/data-tier on checkboxes). Chinese score headers; always show rate columns (blank/`-` if unknown). Do **not** show confidence / ISO / JIF quartile / JCI quartile.
   - JESI: always from available A/R/P + MJF; partial scores marked in-cell (`*` + `缺:...`); never invent rates. See `jesi-model.md`.
   - JIF / volume / rates are display-only; never persist them into `data/2026/submission-urls.csv`.
   - Per-layer default count: 10. Prefer comprehensive / general medical journals; list a specialty journal only when the specialty match is reasonable.
6. No AIM / author instructions / APC in phase 1. Then ask the user to circle the candidate journals.
7. Phase 2 only after confirmation - see `03_research/base/find-journal/rules/aim-author-checklist.md`.
   - User HTML short table: journal full name | JCR quartile | impact factor | annual volume | submission URL/author instructions.
   - Show full URLs (not a bare 「投稿须知」). Short table omits ISO, OA, confidence, per-journal detail, APC.
   - Quartile/IF/volume display-only; portal URLs -> `data/2026/submission-urls.csv`.
8. Pipeline: optional external candidate pool -> metrics -> fit -> JESI -> prior (`modules.md`, `jesi-model.md`). External recommender = query provider only.
9. Delivery: HTML for the user; write submission URLs only back to `data/2026/submission-urls.csv`; optional prior lines -> `{find_journal_submission}\submission-prior.jsonl`.
10. Risk: **Unknown != Low Risk.**

## Display hard rules (v1.16)

- BMC/Medicine/MDPI whitelist priority (`data/2026/whitelist-bmc-medicine.csv`); no 「可疑」/red flag; LWW MEDICINE stays blacklisted. MDPI via publisher/publisher_group.
- Phase-1 HTML: only 投稿易投指数 >= 80 gets yellow highlight.

## Do not

- Recommend the three blacklist titles.
- Collapse default layers into one top-N list.
- Route formatting / house style to `write-paper` (journal selection goes to 03 `find-journal`).
- Invent word limits or APC; invent missing risk as "low".
- Persist annually updated IF / JCR-JCI-CAS / APC / review-time / volume into CSV/DB-like files. The yearly screening cache `journals\index.csv` is the single approved exception: rebuilt yearly, never hand-edited.
- Install an external journal-recommender as a live skill; copy fixed Fit Score weights or abstract->CAS prediction.
- Scatter journal notes as `.md` / `.json` / `.html` inside a project's `ref/`; merge into `ref/citation/_notes.md` and archive originals under `ref/tmp/`.

## Wording

- Say this repo, never 「空挂」.

## Journal format compliance (nested)

`find-journal` owns journal selection. After the candidate journals are chosen, hand off to `05_manuscript/base/journal-format-compliance/SKILL.md` for guideline plan + Track Changes.
