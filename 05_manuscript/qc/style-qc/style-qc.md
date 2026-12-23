# Style QC (QCV, soft): voice, structure, de-AI

**Class:** QCV (style/voice). **Not** a science score and never merged into one. Gate/routing owner: `00_orchestrator`; checklist body: `05_manuscript`. This report is **report-only**: hits become Word comments (author = executing seat name), never silent body rewrites, and a FAIL-SOFT never blocks a science gate (G-05 / G-FACT).

Style QC answers one question: does this draft read in the house voice and follow the house shape? It does not re-score evidence, numbers, or claims; those stay with QCS (`manuscript-local-qc.md`, `02_data-processing/qc/report-checks.md`) under G-FACT / G-STATS.

## 1 When it runs

- **S4 only**, after the advanced revision (S3) and after science QC (S2), when the run actually applied advanced style revision.
- On an explicit request: de-AI, polish, "check my voice", current-manuscript pass.
- **QC-only entry** (`00_orchestrator/workflows/qc-only.md`): may run de-AI and house hard-constraint checks outside S4 and without a prior S3 advanced revision. In that mode FAIL-SOFT yields Word comments only and does **not** return the manuscript to 05 advanced for rewrite. On this entry, also check the frameworks the base draft must follow: Introduction beats and order, Discussion inverted funnel, and the scorecards. Use the scorecards only to locate misses. Do not require a prior advanced revision. Do not write a total score or a pass record, do not edit the body, and do not return the manuscript to 05. QC-only comments are **fail-only** (no pass-record comments). Ban-term SSOT remains `05_manuscript/base/vocab/L1/ban-terms.yaml`: scan the full `always` + `limited` tables; hard bans (`always`) must be **full-body** (including Methods / Results / legends / table notes) and must not stop at `only`. `style_lint` still defaults to skipping Methods/Results for AI-style groups — QC-only must add an explicit full-body hard-ban pass (or equivalent) rather than trusting that default skip. QC-RULE also flags interpretive / limitation lead-ins inside Results or Methods (move those judgments to Discussion; comment + suggested replacement text; do not rewrite the body).
- **Never** in S1 (base first pass, no advanced loaded) and never in S2 (science QC). A base-only run skips this report. The QC-only entry is separate: it checks the base frameworks above without a prior advanced revision.
- No new gate id: this is the S4 incremental checkpoint plus the existing G-05 `style-lint` sub-check. `00_orchestrator/gates.md` still owns WHEN / PASS-FAIL.

## 2 Verdicts and evidence

| Verdict | Meaning | Effect |
|---|---|---|
| PASS | check ran, no finding | none |
| WARN | house-style drift, acceptable if intentional | comment, no block |
| FAIL-SOFT | clear house-voice/format breach | comment, returns to 05 advanced revision; **QC-only entry:** fail-only comment — do not return to 05 advanced rewrite; do not write pass-record comments |
| UNVERIFIABLE | the check could not run (e.g. `style_lint.py` not run) | must be named as such; never reported as PASS |

Every check names its evidence: `style_lint.py --json` output, a paragraph map, a filled scorecard sheet, or the manuscript text. No evidence, no PASS.

## 3 Checks (QCV)

| QC_ID | Target | Condition | Evidence | Severity | Repair anchor |
|---|---|---|---|---|---|
| QCV-VOC-1 | vocabulary / constructions / dash cadence / rule-of-three | any of the four `style_lint.py` groups fails | lint JSON | FAIL-SOFT | `05_manuscript/base/vocab/L1/ban-terms.yaml` (+ `ban-phrases.md` for why) |
| QCV-VOC-2 | AI-pattern reading beyond the machine list | pattern from `05_manuscript/base/vocab/L1/patterns.md` Tier 1-3 still present after revision | annotated excerpt | WARN only (judgement call) | `patterns.md`; de-AI pass below |
| QCV-STR-1 | Introduction map | a beat of the eight is moved or missing, or the Introduction is neither 4 nor 5 body paragraphs; do not fail on paragraph count alone when the count is 4 or 5 and the eight beats keep their order | paragraph map (one line per paragraph) | FAIL-SOFT | `05_manuscript/advanced/Aitor-format.md` § Introduction |
| QCV-STR-2 | Discussion shape | not the inverted funnel (findings without cites/numbers → contrast → hedged mechanism → clinical use → Limitations paragraph → Conclusion), or aims unanswered | paragraph map + aim table | FAIL-SOFT | `Aitor-format.md` § Discussion |
| QCV-STR-3 | paragraph lock | one sentence per line / per paragraph in IMRAD body | layout excerpt | FAIL-SOFT | `05_manuscript/advanced/voice-portrait.md` "Paragraph lock" |
| QCV-LEN-1 | sentence band | any Introduction or Discussion sentence outside 10-30 words, except a fixed technical expression under 10 words; do not wait until more than 10% of sentences are outside the band | sentence-length histogram | WARN | `05_manuscript/advanced/Aitor-format.md` § Introduction (≤800 words) |
| QCV-FMT-1 | house format numbers | word bands, 20-25 refs, including under-quota on an already-written manuscript, Table 1 shape, typography diverge from house defaults | side-by-side table | FAIL-SOFT | `Aitor-format.md` § DOCX typography / § Tables / § Figures |
| QCV-HED-1 | calibrated hedging | unhedged mechanism claim in Discussion, or stacked empty hedges | sentence list | WARN | `05_manuscript/advanced/references/style-guardrails.md` § Hedging calibration; science side = QCS `no_causal_overclaim_observational` |
| QCV-DEAI-1 | de-AI pass | de-AI procedure not run, or banned strings remain in body/legends | before/after table + lint | FAIL-SOFT | `05_manuscript/advanced/process/polisher-sections.md` § De-AI pass |
| QCV-SCORE-1 | Introduction scorecard | score below PASS band | filled sheet (`scorecards.md` § Introduction) | FAIL-SOFT if < 45; WARN if 45-59 | `scorecards.md` |
| QCV-SCORE-2 | Discussion scorecard | score below PASS band | filled sheet (`scorecards.md` § Discussion) | FAIL-SOFT if < 45; WARN if 45-59 | `scorecards.md` |
| QCV-LEN-2 | sentence-pattern repetition | a run of sentences in one paragraph opens with the same words or the same frame | located excerpt + paragraph map | WARN | Introduction hits may already be coded as FLU-1 on the existing scorecard; do not add a second total |
| QCV-CONN-1 | high-frequency conjunctions and template phrases | a dense run of stock transitions or template stems in one span | located excerpt | WARN | `05_manuscript/base/vocab/L1/ban-phrases.md` / `05_manuscript/base/vocab/L1/patterns.md`; do not ban a conjunction as such |
| QCV-ABBR-1 | abbreviation definition and consistency | first use lacks a definition, or later use expands differently | located first-use and later-use excerpts | WARN | house or venue abbreviation practice; do not invent a new exemption list |
| QCV-NUM-1 | number, percentage, or *P* / AUC format | a numeral, percent, or *P* / AUC string diverges from the confirmed venue plus house decimals | located excerpt | WARN | `05_manuscript/advanced/Aitor-format.md` § Results (decimals); venue house style, with `05_manuscript/advanced/references/stat-reporting.md` as the Radiology/AMA quick reference. Do not invent a third precision rule. |
| QCV-REP-1 | vocabulary over-repetition | the same non-structural word is repeated densely in a short span | located excerpt + counts | WARN | do not flag required technical repeats (endpoint names, group labels, AUC). Exact duplicated words/sentences/paragraphs are QC-DUP (`05_manuscript/qc/repeated-text.md`), not a QCV score |
| QCV-SEC-1 | Results scope | Results states a mechanism interpretation that the supplied data do not support, or states it as if it were a result | located excerpt | WARN | `05_manuscript/advanced/Aitor-format.md` § Results; if the sentence claims an untested result, hand to QCS, do not score the science here |
| QCV-SEC-2 | Discussion distinctions | this study's observations, prior evidence, and mechanism inference are not kept distinct, or negative findings / limitations are dropped without a recorded reason | paragraph map + excerpts | WARN | `05_manuscript/advanced/Aitor-format.md` § Discussion; `scorecards.md` D-MECH / D-LIM. Keep negatives and the Limitations paragraph. |
| QCV-SEC-3 | Conclusion scope | Conclusion does not answer the study aim, introduces a result that is not in Results, or writes a potential use as proven clinical benefit | located excerpt | WARN | `05_manuscript/advanced/Aitor-format.md` § Discussion (Conclusion); D-CRAFT-1. Overclaim of benefit also goes to QCS. |
| QCV-SEC-4 | Abstract scope | A required purpose / methods / key-result / conclusion element is missing when the confirmed venue expects it; a key result lacks a needed quantity; or the conclusion goes beyond the results | located excerpt | WARN | Confirmed venue abstract rules, then house shape in `Aitor-format.md`. Do not import an external word or sentence cutoff. Do not ban limitations in the Abstract. Science overclaim also goes to QCS. |
| QCV-SEC-5 | Introduction scope | The introduction does not converge from the clinical or scientific problem to a specific gap and then the aim; a vague “research is limited” stands in for an accurate prior-work claim; or the section is an unfiltered literature dump | paragraph map + excerpts | WARN | `Aitor-format.md` § Introduction and the existing QCV-STR-1 map. Do not invent a sixth body paragraph or a second funnel. Citation completeness stays with evidence / QCS. |
| QCV-SEC-6 | Methods scope | The prose invents an unperformed step for style, or the section voice is inconsistent with reporting what was actually done | located excerpt | WARN | `Aitor-format.md` / `write-paper` Methods. Do not add a missing method to close a style finding. A missing or inconsistent method is handed to QCS, not scored as science here. |
| QCV-NUM-2 | numerical density | A sentence or short span stacks many numbers, percentages, or *P* values so the prose is hard to read | located excerpt | WARN | Suggest splitting the sentence or moving detail to a table. Format stays with QCV-NUM-1; number-to-source consistency stays with QCS. |
| QCV-NUM-3 | Results table duplication | Results prose restates a mean±SD, versus pair, or other value already reported in a table; or a comparison parenthesis keeps more than the *P* value | located excerpt + the table cell | WARN | `05_manuscript/base/write-paper/radiology-writing/results.md`; `Aitor-format.md` § Results. Write who is higher/lower `(P = …)` or that there was no statistically significant difference. Do not ban numbers that are not in a table. |
| QCV-NUM-4 | Discussion number restatement | Discussion (including key findings or literature contrast) restates a mean±SD, versus pair, AUC, or other value already reported in a table or in Results | located excerpt + the table or Results sentence | WARN | `05_manuscript/base/write-paper/radiology-writing/discussion.md`; `Aitor-format.md` § Discussion. Write a comparative conclusion (who is higher/lower, or whether there was a statistically significant difference) and the interpretation. Direction and significance may stay; do not recopy the specific result values. Literature numbers that are not this study's results may still appear when contrasting prior work. |
| QCV-NUM-5 | *P* < 0.001 floor | A *P* value less than 0.001 is written as an exact figure (e.g. `P = 0.00003`, `P = 2.1e-5`, or `P = .000`) instead of the floor form | located excerpt | WARN | `05_manuscript/base/write-paper/radiology-writing/results.md`; `Aitor-format.md` § Results. Write `P < 0.001` (house form; use `P < .001` if the confirmed venue omits the leading zero). When *P* is 0.001 or greater, keep reporting the exact *P* as already specified. |
| QCV-MOD-1 | evaluative modifiers | A dense or unsupported use of evaluative modifiers (for example *novel*, *remarkable*, *unprecedented*, *excellent*, *robust* as praise) | located excerpt | WARN | Ask whether nearby data support the wording; do not auto-ban the word. House phrase bans stay in `ban-phrases.md` / `ban-terms.yaml`. |
| QCV-TENSE-1 | tense and voice by section | Tense or voice is inconsistent with the section's function (Methods reporting what was done; Results reporting findings) | located excerpt + paragraph map | WARN | Follow section function and the confirmed venue. Do not enforce a fixed passive-voice ratio, and do not switch voice only to enter a word band. |

Pass bands for the two 70-point scorecards: FAIL-SOFT < 45, WARN 45-59, PASS >= 60. A FAIL-SOFT means "revise with advanced", not "reject the science".

## 4 Report shape

Write one block per check, on the same page as (but separate from) the QCS report:

```yaml
QCV-VOC-1: PASS        # evidence: style_lint.json run 14:02, 4/4 groups
QCV-STR-1: WARN        # evidence: paragraph map, para 3 merges methods+related studies
QCV-SCORE-1: 54 WARN   # evidence: scorecards.md sheet, LOG-2 x2
```

Then one summary line: `QCV: n PASS / n WARN / n FAIL-SOFT` — **never** merged with `QCS`. Word comments carry the tag `style-lint` (or the QCV ID) and author = executing seat name; suggestions give the preferred wording, they do not overwrite the body.

Every locatable or section finding is recorded as its own row, not only as a scorecard total:

```text
ID | Location | Type | Excerpt | Reason | Direction | Verdict
```

Location is a heading plus a short quote from the manuscript. Direction is a suggested revision path; it must not change the scientific meaning to raise a score.

## 5 Load order (with the three layers)

S1 base first pass (no advanced) → S2 science QC (`manuscript-local-qc.md`, `report-checks.md`) → S3 advanced revision (only if needed) → **S4 this report + incremental QCS on the changed sentences** → S5 re-gate. The normative run order is SSOT in `00_orchestrator/references/base-vs-advanced-top-loops.md` §2.

## 6 Boundaries

- Personal bans and house shape are **not** scientific errors. Never subtract a QCV finding from a QCS score, and never fail G-05 for a FAIL-SOFT alone.
- Style QC does not check numbers, citations, leakage, or statistics; if it spots one, hand it to QCS / G-FACT, do not score it here.
- `style_lint.py` stays report-only; the machine list stays in `05_manuscript/base/vocab/L1/ban-terms.yaml`. QC-only / de-AI must scan that full table (`always` + `limited_policy`); hard bans are full-body even though `style_lint` skips Methods/Results by default for AI-style groups. The `underscores` always probe is the AI verb, not the house ban on the `_` character.
- Locatable metrics and IMRAD section differences in this file are part of the same QCV report. They are not a second scoring system and do not block a science gate.
- Exact duplicated words, phrases, sentences, and paragraphs are QC-DUP (`05_manuscript/qc/repeated-text.md`); QCV-REP-1 covers only dense vocabulary over-repetition and QCV-LEN-2 covers repeated sentence frames.

## 7 Locatable metrics (same report, not a second scoring system)

The checks above in QCV-LEN-2, QCV-CONN-1, QCV-ABBR-1, QCV-NUM-1, QCV-NUM-2, QCV-NUM-3, QCV-NUM-4, QCV-NUM-5, QCV-REP-1, QCV-MOD-1, and QCV-TENSE-1 are quantitative or locatable supplements to this same Style QC report. They are **not a second scoring system**: they do not add a third scorecard, a new pass band, or a second total. House sentence length stays with the existing QCV-LEN-1 / FLU-3 band. Do not import an external word, sentence, or paragraph cutoff, and do not mechanically ban a punctuation mark or a sentence type.

Each auto-detectable hit must be locatable in the manuscript (heading plus excerpt). Do not report only QCV-SCORE-1 / QCV-SCORE-2 totals.

Do not rewrite scientific meaning to raise a score. Do not shorten a precise medical sentence, or switch it to passive, only to enter the house word band.

Number and *P* / AUC format follow the confirmed target venue plus `05_manuscript/advanced/Aitor-format.md` § Results (decimals). `05_manuscript/advanced/references/stat-reporting.md` is the Radiology/AMA quick reference; it does not override a confirmed venue or the house decimal rule. If those sources already disagree, comment the conflict; do not invent a third rule. AI-prose bans such as *labeled* / *labelled* and *locked* stay in `05_manuscript/base/vocab/L1/ban-phrases.md` (and `ban-terms.yaml`); cite them, do not restack a conflicting list here.

## 8 Section differences

These are writing-scope checks on the existing IMRAD house shape (`05_manuscript/advanced/Aitor-format.md`), not a new section template.

- **Abstract (QCV-SEC-4).** Check that purpose, methods, key results, and a conclusion are present when the confirmed venue expects them; that a main result includes a needed quantity; and that the conclusion stays inside the results. Word count and structure follow the confirmed venue, not an imported cutoff.
- **Introduction (QCV-SEC-5).** Check that the section converges from the clinical or scientific problem to a specific gap and then the aim; that prior work is stated accurately rather than as a vague “research is limited”; and that it is not an unfiltered literature dump. The house five-paragraph / eight-beat map stays with QCV-STR-1; this check does not invent a second funnel.
- **Methods (QCV-SEC-6).** Check that the prose can be read as a report of what was actually done, and that style revision does not invent an unperformed step. Missing or inconsistent methods are handed to QCS.
- **Results (QCV-SEC-1, QCV-NUM-3, QCV-NUM-5).** Report what the supplied data show. Do not front-load a mechanism interpretation that the data do not support, and do not write that interpretation as if it were a result. Do not restate tabled values (means ± SD, versus pairs) in the prose; write who is higher or lower `(P = …)` or that there was no statistically significant difference. Parentheses should keep only the *P* value. When *P* is less than 0.001, write `P < 0.001` (or the venue's leading-zero form), not the exact smaller value. Numbers that are not in a table may still appear in the text.
- **Discussion (QCV-SEC-2, QCV-NUM-4, QCV-NUM-5).** Keep this study's observations, prior evidence, and mechanism inference distinct. Retain negative findings and the Limitations paragraph. Hedging of mechanism stays aligned with QCV-HED-1 and D-MECH-1. Do not restate values already given in a table or in Results; write a comparative conclusion and the interpretation. Direction and significance may stay; do not recopy the specific result values. If a *P* value is written, values below 0.001 use the floor form, not the exact figure. Literature numbers that are not this study's results may still appear when contrasting prior work.
- **Conclusion (QCV-SEC-3).** Answer the study aim directly. Do not introduce a result that is not in Results. A potential clinical use is not proven clinical benefit.

Do not impose a blanket ban on limitations in the Abstract or Introduction.

Claim Map, study-type, and figure-table-plan stay in `05_manuscript/advanced/process/`. This report does not copy those rule bodies. Science support of claims stays with QCS.

## 9 Human judgement (do not auto-verdict)

The following questions require a human reading. A detector may surface a candidate excerpt, but do not auto-assign PASS, WARN, or FAIL-SOFT on the question itself:

- whether the argument actually holds
- whether a proposed mechanism is scientifically reasonable
- whether the tone is too strong (beyond locating an unhedged verb already in QCV-HED-1)
- whether a sentence is factually accurate
- whether the wording fits the target journal's discipline

Tag such candidates for review. Do not pretend they were machine-decided.

*Covers Abstract / Introduction / Methods scope, numerical density, evaluative modifiers, tense/voice-by-section, Results table duplication, and Discussion number restatement inside this Style QC (not a second scoring system, no CV thresholds). P < 0.001 floor. Method reference: [gulucaptain/Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill). See `NOTICE`.*
