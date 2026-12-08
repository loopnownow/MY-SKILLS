# Changelog

- 2026-12-07 t2922u: absorb four keep-harvest extracts into skills (PR only, do not merge) — `db-library/references/db-ethics-purge-howto.md` (family DB ethics de-ingest + SKILL pointer); `lit-bank-method-digest.md` script-catalog detail + NET gate (pointer in `lit-bank.md`); `00_orchestrator/references/text-by-fineid-park-template.md` (park skeleton; pointer from `text-harvest-by-fine-id.md`); `db-library/references/leaf-dir-readme-skeleton.md` (leaf 目录说明 YAML skeleton + leaf-and-align pointer). Do not move keep; do not empty `{DEL}`; no MY-RULES / LEDGER edits. No new fine ID.

- 2026-12-07 t2896u: official data version is the release date of the root {短码}.xlsx; keep that filename stable, store dated snapshots under ref/data/, and record release and component as-of dates on a non-stat changelog sheet. Dated source archives are receipt/export dates, not the official entry-layer release number. Do not give clinical, multimodal, and QC separate version numbers. Recorded in 02_data-processing/base/clean-data/references/main-workbook-format.md (发布与快照) with a pointer in 02_data-processing/base/stats-analysis/references/analysis-workflow.md. Historical workbooks are not backfilled unless the owner names them. No new fine ID. No new ini keys.

- 2026-12-07 t2860u: formal statistics ROC defaults to **RadScore** (with Combined / designed clinical comparators); do not draw individual radiomics / LASSO feature curves unless the owner names them that turn. Suggested ini: `ROC_PLOT_FEATURES = false`, `ROC_PLOT_SCORE_CURVES = true`; `ROC_PLOT_EXCLUDE` alone does not turn off feature curves. Recorded in `02_data-processing/advanced/analysis/pipeline.md` with pointers in `02_data-processing/advanced/analysis/figures.md`, `02_data-processing/base/plot-figures/references/chart-types.md`, and `05_manuscript/qc/check-reporting/references/radiomics-reporting.md`. MY-CODES module defaults / landed project inis / re-runs unchanged until separately named. No new fine ID.

- 2026-12-07 t2851u / t2853u: immunohistochemistry ingest for the standard workbook — numeric source values stay numeric in the analysis cell (units on the header); otherwise English `Positive` / `Negative`. Blank binary IHC is filled as `Negative` with a cell-level "was missing" log (source files unchanged; the log is not a clinical result). Conflicting dual results stay empty and are not filled as negative. Ki67-like numeric markers, non-binary markers (e.g. p53 `Wild_type` / `Mutant`), non-IHC columns, and tumour-marker detection limits are out of scope. Coding table in `02_data-processing/base/clean-data/references/ihc-coding.md`; rule text in `main-workbook-format.md` §4. Historical workbooks move only when the owner names them. No new fine ID.

- 2026-12-06 t2807u: lab house rule — abbreviation expansions and the same explanatory note in figure legends / table notes need appear only once in a manuscript; later displays need not repeat them; unique not-yet-listed terms still belong on that display. QC-FIG must not flag a missing repeat. Writing pointers in `radiology-house-style.md` and `Aitor-format.md`; QC in `qc-only.md` and `figure-qa-minima.md`. Does not claim displays may be unreadable and does not override a named journal's caption rule. No new fine ID.

- 2026-12-06 t2805u / t2803u / t2804u / t2806u: QC-only comment + ban + Results/Methods role rules. Fail-only comments (no pass-record / clean-pack notes); owner delivery defaults to landed fails + bare Windows live-folder path (executors still report zero-hit packs to 00). De-AI / QC-AI scans the full `ban-terms.yaml` table (`always` + `limited_policy`), not `only` alone; hard bans are full-body (Methods/Results/legends included) even when `style_lint` skips those sections for AI-style groups; `underscores` stays the AI verb (underscore character rule stays QC-RULE). QC-RULE flags interpretive / limitation lead-ins in Results or Methods (Because / Given that / should be regarded as exploratory, …) — move judgments to Discussion; comment + 建议修改后内容; body untouched. Pointers in `00_orchestrator/workflows/qc-only.md` and `05_manuscript/qc/style-qc/style-qc.md`. No ban-terms.yaml term edits; no new fine ID.

- 2026-12-06 t2800u / t2799u / t2798u / t2797u: add independent **质控/QC** entry `00_orchestrator/workflows/qc-only.md` (00 door + existing `qc/` bodies; not a 23rd LIVE fine id). Triggers 质控 / QC / 只做质控 / 跑QC lock detect-only comments on the live manuscript (prefixes QC-AI/DATA/LIT/DISC/RULE/LEAK/FIG/CAUSE/DOCX/REP/JRN/ETHICS/SIS/AUTH/PHI/FLOW); no review scoring, polish, body edit, revision bump, Accept All, or auto handoff to 05/06. Route + counterexamples in `fast-routing.md` / `route-contract.yaml`; style-qc may run de-AI and house hard constraints outside S4 as comment-only FAIL-SOFT. No new fine ID.

- 2026-12-06 t2790u: forbid underscore characters `_` in manuscript body text (use spaces, e.g. T1 weighted); do not paste pipeline key names into the body. Recorded in `05_manuscript/base/write-paper/radiology-polishing/radiology-house-style.md`. No new fine ID.

- 2026-12-06 t2789u: fix lab default statistical seed at 66666 — hard rule in `{RULES}/zones/zone-projects.md` (控制台与 `ref\settings.ini`); skills record how: write `SEED` under `[repro]`, keep landed-project seeds, report the numeric seed in Methods prose when a stochastic step ran. Pointers in pipeline, analysis-workflow, methods, statistics, and impute. MY-CODES defaults unchanged; no project ini backfill. No new fine ID.

- 2026-12-06 t2785u: flowchart connectors must be **straight lines** — no arcs, curves, or elbow routing, and no non-zero `connectionstyle` (`arc3,rad=…`) in hand-written matplotlib. Applies to all `draw-flowchart` types (A / A′ / B / C). The shipped generators (`{code_stats}\tools\draw-flowchart\*` → `modules.flowfigure`) already draw straight edges; the arcs came from per-project scripts. New gate `tests/test_draw_flowchart_scripts.py::StraightConnectors` measures each bezier control point's perpendicular distance from its chord (tol 1e-3 px; matplotlib emits `Q` even at `rad=0`, so syntax alone gives a false positive — geometry is what is asserted). No new fine ID.

- 2026-12-06 t2784u: absorb literature-evidence workflow into existing skills (no new fine id; no six-file parallel protocol). design-lock gains a Pre-search literature plan (required before `lit-search`; not part of six-section stats-lock acceptance; literature I/E ≠ subject I/E); scope changes after full text need an owner nod before returning to `design-study`. `lit-search` always appends `ref/refer/search_log.csv` and records disputes in `ref/refer/contradictions.md`. Evidence Pack adds `locus`, `statement_type`, `owner_verified`, `conflicts_with` (verified column is not an Accept/write hard gate). Manuscript SSOT stays docx; `[EVIDENCE NEEDED]` optional. Add thin `ref/audit_log.md` template under 00. Post-draft review prefers a fresh session with manuscript + full text + Evidence Pack (support / numbers / causation / counterexamples).

- 2026-12-06 t2780u: add `only` to L1 hard-ban terms (`ban-terms.yaml` always; `ban-phrases.md` and both `de-ai-en.tsv` copies); remove it from both `approved-en.tsv` copies and lemmas (948 lemmas / 1089 entries); update Lab-STE live counts and a dated note. No new fine ID.

- 2026-12-05 t2724u: rename the harvest destination class graduate to authors; live roster is `{lib_root}\authors\authors.xlsx` (sheet authors). When a named harvest round includes a manuscript title page, upsert English name, affiliation, and address (plus email/ORCID when present on the title page). Match on 姓名, or 英文名 if there is no Chinese name; do not overwrite non-empty cells with blanks; conflicts keep the existing value and are reported to the owner. Do not backfill unnamed historical manuscripts. No new fine ID.

- 2026-12-05 t2759u: formal project statistics come only from MY-CODES (`settings.ini` + project-root workbook + `{code_modules}` results HTML). LLM / agent hand calculation is allowed only when checking landed results, or during 06 review / 07 response, against that HTML : never as a replacement, and never as new manuscript or letter numbers. `{code_modules}` additions, changes, or moves need 城城's personal approval and a detailed item list first. Pointers in analysis-workflow, html-results, and the 06 / 07 seat skills. Hard rule stays in `{RULES}/zones/zone-projects.md`. No new fine ID.

- 2026-12-05 t2745u: document standard main-workbook structure (source / entry / analysis-unit / label / config layers) in `02_data-processing/base/clean-data/references/main-workbook-format.md`; keeps the English cell-value rule from t2739u. No new fine ID.

- 2026-12-05 t2739u: require project-root main workbook cell values to be English (headers may keep existing names; source tables under `ref\data` or `ref\` may keep the original language; do not overwrite existing English values). Recorded in `02_data-processing/base/clean-data/references/main-workbook-format.md`. No new fine ID.

- 2026-12-04 t2682u: repair 14 retired-facility alias links (figures / fulltext / papers / grants `_index` / lab-ref-method / lit-bank-method / study-design / lab-ste / find-journal 2026 /`{doc_root}` harvest floors) that still read as live `{lib_root}` paths; each now names the retired seat and its harvest-park copy (or records 「lab-ste park 未找到」). Close the CI alias-gate blind spot: the gate skipped every facility alias when its root was absent, and a GitHub runner has none of `_Library` / `_DataBase` / `.Del` / `.Mem` : `MY_SKILLS_MOCK_ROOT` now makes `tests/support.py` build a mock facility root from the new `tests/fixtures/lab-root-skeleton.txt` and repoint those aliases at it, so the gate really runs and really reddens on a broken cite. Adds `AliasGateIsLive` (facility aliases resolve, the skeleton covers every facility cite, and every skeleton entry exists on the lab tree). No new fine id; no `_Library` content write.


- 2026-12-03 t2681u: absorb t2679u-del harvest how-to into harvest (Desktop/Downloads leftover cleanup and archived `ref\tmp`), DSH skill-junction repoint (`session-pick` pointer plus `dsh-skills-junction.md`; no new fine id), preprocess-imaging (MATLAB/CAT12 park is H3; do not vendor `.m`; drop stale live ticks to removed `parallel_preprocess.m` / `run_preprocess.m`), and plot-figures (Agg, letter band, cover old panel letters). No `_Library` content write. Do not empty `{DEL}`.

- 2026-12-03 t2672u: require literature search during brainstorm / topic exploration; appraise by evidence level, keyword relevance, diagnostic criteria, guidelines, and year; obtain full text when available, otherwise keep the abstract; report important missing full texts to the owner for the owner to provide, then land them in `{lib_root}`. Pointers in literature.md, lit-search, lit-fulltext, design-study, question-to-reference, and the research-exploration loop. No new fine ID.

- 2026-12-03 t2654u: add ethics collection-window check as the write-paper main rule (prospective vs retrospective vs mixed; closed interval; report mismatches, do not silently rewrite dates or write approval numbers in chat/memo/memory). Pointers in 00, design-study, fill-protocol, ethics.md, methods, and approval-consent. Not the 2023-11-10 filing-date floor. No new fine ID.

- 2026-12-03 t2631u: absorb statistical workflow and data-processing traceability into 02/00/05 (`02_data-processing/base/stats-analysis/references/analysis-workflow.md`): analysis mode, results HTML as the 05 number SSOT with model-specific required fields, light sample-flow records on the existing workbook and `settings.ini`, and feasibility statuses without a new gate id. Pointers in clean-data, html-results, test_selection_guide, the statistics SOP, and write-paper. No new fine ID; no 04 seat; no SPSS.

- 2026-12-03 t2627u / t2623u: broaden AL-5 to interpretation hedges (不能解释为 / *should not be interpreted as*), keep it a pattern with examples rather than a closed list, require 05/06/07 to scan the body and mark Word 批注 with 建议修改后内容 for 城城, and forbid 03 from writing this class of language. Pointers in write-paper, polish, review, revise, and the 03/05/06 seat skills. No new fine ID.

- 2026-12-03 t2624u: add project-root main workbook format (`02_data-processing/base/clean-data/references/main-workbook-format.md`) and pointers from clean-data, stats-analysis, pipeline, and pre-stats hygiene. New-project default is `{project}.xlsx` with `cln`/`rad`/`qc`/`icc` and ID alignment to that project's `settings.ini`; live exceptions stay as configured. No new fine ID.

- 2026-12-02 t2617u: add 7 lya_CTA Phase 2 portal URLs to `03_research/base/find-journal/data/2026/submission-urls.csv`. No JIF, quartile, or annual volume. Clinics note flags the USP OJS banner; the International Journal of General Medicine Dove URL was not HTTP-verified this round.

- 2026-12-02 t2589u: record t2588u clinical column-role decisions in pipeline IDs and columns, add `clin-column-roles.md`, and cross-link digest / methods / stats-analysis MODULE / column-dictionary. System-skip IDs, names, `StudyDate`, group/endpoints; new-project `LABEL_COL` follows the ID column; readers and unused labs enter only when the owner names them. MY-CODES alignment is noted, not changed.

- 2026-12-01 t2581u: remove the temporary CI pin; skills F15 again checks out official MY-RULES main, now aligned on `c01fd766`.

- 2026-12-01 t2581u: temporary CI pin so skills F15 checks out MY-RULES #212 branch `aitor/t2577u-body-figures-in-project` at `048a560`; revert after both mains align on `c01fd766`.

- 2026-12-01 t2579u: format hard gate SSOT is `{RULES}\projects\manuscript-docx.md` §1 版式（不改原稿版式 + 新写稿正文默认）; add short pointers in Aitor-format, house-style-defaults, journal-format-compliance, and write-paper; update project-ref-layout `rules-mirror-of` header to `c01fd766`.

- 2026-12-01 t2506u: after comment-based revisions are finished, mark addressed comments with Word's Resolve / 解决 mark; do not delete them. Pending / 待裁断 comments stay unresolved. This is about comments, not accepting Track Changes. No new fine IDs.

- 2026-12-01 t2494u: when *P* is less than 0.001, write `P < 0.001` (or the confirmed venue's leading-zero form); do not report the exact smaller value. *P* ≥ 0.001 still uses the exact *P* as already specified. Style QC adds QCV-NUM-5 (soft).

- 2026-12-01 t2490u / t2491u: absorb remaining harvested skill-draft increments into live fine IDs (thin how-to only; unverified sample-size assumptions and one-off analysis parameters not promoted). Discussion: do not restate tabled or Results values; write comparative conclusions and interpretation; Style QC adds QCV-NUM-4 (soft).

- 2026-12-01 t2487u / t2488u: harvest 1.9 : destination classes align with live _Library folders; absorb into skills or the library first, then 抽完即搬; glossary may dest to glossary. Results: do not restate tabled values; write who is higher/lower (P = …) or no statistically significant difference; parentheses keep only the p-value. Style QC adds QCV-NUM-3 (soft).

- 2026-12-01 t2479u: harvest 1.8 : owner mark is A only (drop live Adm harvest wording; do not rewrite existing w:author); after extraction is complete, move the round folder (抽完即搬). Style QC deepened with medicalized Abstract / Introduction / Methods scope, number-density, modifier, and tense/voice checks (no CV thresholds). Study-type gains an optional argument-route field; Aitor-format gets writing-prep pointers only.

- 2026-12-01 t2478u: family-db live path is only `{RAW}\Family\<family>\_PHI\<family>db`; the pre-Family layout is retired and is not an alternate live path.
- 2026-11-30 t2445u: Word comment and Track Changes author field is the executing seat display name; author A is the owner only. Historical Adm remains harvestable on old files but is not written on new edits. Harvest 1.7 records the cutoff: do not auto-classify pre-change helper marks stored as A as owner marks, and do not rewrite existing w:author values.
- 2026-11-30 t20261130a: retarget 06 rule short pointers to `My rule.md` §3 交付落点 / §W2 and `{RULES}\projects\project-ref-layout.md`; 稿件硬闸 → `{RULES}\projects\manuscript-docx.md`.
- 2026-11-29 t2439u: add pre-stats table hygiene to clean-data / stats-analysis, a 00 S2 qc standard and gates.md row (no new gate id), and a domain-gated lab-ref review against `{lib_root}\lab-ref-ranges\`. Workspace ledger skip/re-review rules from t2438u.
- 2026-11-29 t20261129e: retarget three-layer acceptance matrix snapshot off `{DEL}` to `{RAW}\_lab\db-runtime\acceptance-20261114`.
- 2026-11-29 t20261129d: retarget db-library load-pipeline live work/replay paths from `{DEL}` to `{RAW}\_lab\db-runtime`; current library root is `{RAW}\Family` (Bai-side t169u).
- 2026-11-29 t2415u: retarget live leftovers: G-DOC no longer places `_library` under `{doc_root}`; harvest objects use `{DEL}` / `{lib_root}`; `{doc_root}` / `{lib_root}` stay the flattened `_Library` root.
- 2026-11-29 t2411u: retarget live leftover, 20261129-intake, and harvest-sources-park pointers to `{DEL}\_keep-do-not-purge\` after unique do-not-purge copies were moved (relative paths kept).
- 2026-11-29 t2405u: retarget live §7 seat zones to repo and root owners: Victor owns `{doc_root}` / `{lib_root}` including search/inventory; Loopnow owns `{RAW}` including former Aitee previews; Lee also runs MY-SKILLS mechanical CI; Bai keeps `{DEL}`, submissions, ethics, and owner email.
- 2026-11-29 t2397u: retarget live path SSOT: `{github_root}=D:\MyProjects\_GitHub`, `{doc_root}` / `{lib_root}=D:\MyProjects\_Library` (former `_library` flattened), `{mem_root}=D:\MyProjects\.Mem`. Disk cutover waits for merge.
Newest first. One short line per recent change. Full history is in git.

- 2026-11-29 t20261129c: retarget retired 03-07 seat, library-methods, and structure originals pointers from `{raw_root}\_lab\originals` to `{DEL}\_by-function\20261129-intake\_lab\originals\_Docs-03-07-seats-20261023`, `_Docs-library-methods-20261023`, and `_Docs-struct-20261022`.

- 2026-11-29 t20261129b: retarget `lit-corpus` leftover pointers to `{DEL}\_lab\originals\_leftover-20261024\_by-project\lit-corpus`, and align `docs-db.md` harvest-park to `{DEL}\_by-function\harvest-park-retired-20261114\harvest-sources-park`.

- 2026-11-29 t2385u: absorb confirmed ResearchStudio gaps into lit-search, design-study, question-to-reference, and 00 change-impact; falsification and contribution comparison stay optional in design-lock / R5.

- 2026-11-29 t20261129a: align `fulltext-catalog.md` to `<L1>\_unmapped` (`needs_owner=l2_unmapped`, do not hard-index), matching MY-RULES #199.

- 2026-11-29 t2381u: harvest skill pointers: S29 is aligned with the {DEL} working-directory policy (no longer pending).

- 2026-11-29 t2378u: harvest 1.6: tracks are a live fine id, a destination class, or 待定 (待定 is not H2); Family extract scope is broader than leaf readmes; promote updates the ledger and destinations, and moving the round folder is closeout; scripts deposit under tools\<group>\.

- 2026-11-28 t2373u: promote harvest 20261129a how-to into db-library (precheck + leaf five-file set + lab-align pointer), preprocess-imaging (imaging-library source/stage + scanner-registry), fill-protocol / find-journal / lit-search / verify-refs / lit-fulltext, and self-review / peer-review lab-ref hooks. Glossary / vocab remains pending.

- 2026-11-28 t2299u: load-pipeline 的 `map.csv` / `qc_codes.tsv` 落点改为 `{DEL}\_by-function\<batch>\_work\<slug|family>\`（库根与家族目录不建 `_work`），与 MY-RULES zone-database §8、契 1 同步。

- 2026-11-28 t2314u: CI maps lab-paths git roots onto sibling checkouts, installs matplotlib, checks out the PR head (not the merge ref) for ticket-id checks, and does not treat a hollow `{doc_root}` that only exists as the parent of those junctions as the lab `_Docs` tree.

- 2026-11-28 t2311u: add F15 `rules-mirror-of` header on the project-ref-layout runtime index; point manuscript-name / submission-pack rows at manuscript-docx.md; add GitHub Actions CI.

- 2026-11-28 t2307u PR4: slim lab-paths.yaml to aliases plus one-line glosses; merge architecture into README; seats 00/02/03/05/06/07 are stable ids; genericize institution pack slugs; move the acceptance matrix out of references; add banned-word tests.
- 2026-11-28 t2307u PR3: replace the long VERSION and INTEGRATION_MAP ledgers with this short changelog; VERSION.txt is a one-line version number; delete legacy_aliases.yaml (retired ids live in tests; 激发词 stay at entry only).
- 2026-11-28 t2307u PR2: move journal-format-compliance to 05_manuscript/base/; delete bot-route.md (registry specialist_hint is SSOT; fill-protocol → Bai); seat SKILL layer tables point at one contract; sink 02 hard rules to pipeline.md; G-VIZ-01 skips routable: false.
- 2026-11-28 t2307u: long-table suffix is now `*_value` / `<mod>_value` (MY-RULES 21a1f63; leftover docs in PR2 load-pipeline.md and MY-CODES gen_readme.py). Old `*_val` is kept only on retired DBs because `val` was confused with validation.
- 2026-11-28 t2307u PR1: unify gate and flow names to G-LIT / G-*; runtime-flow.md becomes a short legend; retire G0 provenance, hash, and cache; 当前稿 wording; MY-RULES officially retires attaching external packages as a skill source.
- 2026-11-28 t2307u: rename 03_research/advanced/citation-verify.md to verify-refs.md. The commit message on d5ed2a4 wrongly described a `_val`→`_value` load-pipeline change; that commit was only this empty rename.
- 2026-11-14: three-layer contract, acceptance matrix, and harvest pack (see git history).
- 2026-11-13: register journal-format-compliance as a LIVE fine id.
