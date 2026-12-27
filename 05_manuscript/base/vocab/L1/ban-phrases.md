# Forbidden / replace table (lab SCI)

**Owner:** manuscript-core. Apply on every polish/draft/de-ai pass.
**Authority (skill SSOT):** standing body/comment bans live in `05_manuscript/qc/manuscript-local-qc.md`. This file is the phrase/table detail (`ban-terms.yaml` = machine source). Do not fork standing bans here.

## Exception checks (before applying a ban)

1. **Quoted from a source** — Hard-ban terms are allowed only when literally quoted from a cited source.
2. **Technical stem collision** — Keep discipline nouns that share a banned stem (e.g. imaging *attenuation*; metric names like *relative CBF* / *relCBF*). Rewrite only when the surrounding prose uses the banned word as comparison/hype.
3. **Keep list** — Sequence/gene/anatomy terms, reporting-guideline language (STROBE/TRIPOD/CLAIM), and calibrated Discussion hedges (*may* / *might* / *could* / *suggest*) stay; see **Keep (discipline-specific)** below.


**Machine source = `ban-terms.yaml`; edit the yaml first, then regenerate/sync tables and linters.** This file is for humans. Machine enforcement of hard-ban terms follows `05_manuscript/base/vocab/L1/ban-terms.yaml` (advanced/vocab is pointer-only) as authority (`{CODES}\tools\orchestrator\style_lint.py` reads it at runtime, and `SKILLS_ROOT` must point at this repo).

## Hard ban (unless literally quoted from a source)

| Avoid | Prefer |
|-------|--------|
| delve / dive deep | examine / assess |
| landscape | field / setting |
| pivotal / crucial / critical (hype) | important / key (sparingly) or name the finding |
| robust (vague) | name the metric (higher AUC, narrower CI) |
| comprehensive | complete / included X-Y |
| leverage | use |
| framework (vague AI prose) | approach |
| labeled / labelled (vague AI prose) | classified as / assigned to / named; abstract parts: headed Objective/Methods/… |
| locked (vague AI prose) | fixed / decided / settled / finalized |
| seamless | without additional steps / integrated |
| groundbreaking / state-of-the-art | drop or prove novelty with citation |
| surprisingly / remarkably | delete |
| proved | demonstrated |
| superior | outperformed / higher AUC than |
| will (prediction of clinical impact) | may / could |
| It is worth noting that | delete; state the fact |
| furthermore / moreover (stacked) | vary or cut |
| elucidat* (elucidate / elucidating / elucidated) | purpose/aim: exploring; mechanism-unknown: remain unclear (not explain / clarify) |
| attenuated | reduced / lower / decreased |
| disentangled / disentangle* | separated / distinguished / isolated / teased apart (plain wording) |
| only | drop the adverb, or name the restriction (limited to / restricted to / n patients); not only X but also Y → X and Y |
| Semicolon `;` (U+003B) and full-width `；` (U+FF1B) in the manuscript body, including the abstract, figure titles, figure legends, and table notes | Period, comma, or parentheses |
| Slash `/` (U+002F) and full-width `／` (U+FF0F) joining two words, such as `and/or`, `male/female`, `training/test` | *and* or *or*, or write the two words |
| `e.g.`, `e.g`, `E.g.`, and a comma immediately after, such as `e.g.,` (not `i.e.`) | `including`. `modalities, e.g., MRI and CT` becomes `modalities, including MRI and CT`; `(e.g., MRI)` becomes `(including MRI)`. If `including` does not fit, rewrite the sentence so `including` fits. Do not keep `e.g.`, and do not change it to `for example` |

| novel | (drop, or name what changed) |
| notably | delete; state the fact |
| interestingly | delete; state the fact |
| importantly | delete, or restructure so the load-bearing sentence carries its own weight |

**Policy:** *novel*, *notably*, *interestingly*, *importantly* are **banned**. Bank counts do not lift the ban.

**Only:** AI-ism. Ban *only*. Prefer dropping the adverb, or naming the restriction (*limited to* / *restricted to* / *n patients*). Rewrite *not only X but also Y* as *X and Y*. Formal *if and only if* still contains the word; rewrite as *precisely when* / *exactly when*. The quoted-source exception above still applies.

**Disentangled:** AI-ism. Ban *disentangle / disentangled / disentangling*. Prefer *separated*, *distinguished*, *isolated*, or plain *teased apart*.

**Attenuated:** AI-ism. Replace with *reduced*, *lower*, or *decreased*. The imaging noun *attenuation* (attenuation correction, beam attenuation) is not this ban.

## Comparison wording

Prefer *Compared* when *Relative* is a comparison word in prose.

| Avoid | Prefer |
|-------|--------|
| Relative to the clinical model, … | Compared with the clinical model, … |
| relative to controls | compared with controls |

Do **not** rewrite technical metric names (*relative CBF*, *relCBF*, and other "relative …" measures). Rewrite those only when the surrounding prose uses *relative* as a comparison word.

## Process and placeholder language (final body and legends)

Banned in the manuscript the authors call final, including figure legends. Missing facts become a Word comment (author = executing seat name). Check ids: `05_manuscript/qc/manuscript-local-qc.md`.

| Avoid | What to do |
|-------|------------|
| `TRAIN_RATIO`, `VAL_MODE`, `settings.ini` keys, other pipeline tokens | Write the procedure in words, or comment if the value is unknown |
| as stated by the source / according to the HTML / the source says | State the fact. The lab file stays off the page |
| 待补 / 待补充 / TBD / XX / `[parameter]` / empty query strings | Comment. Do not leave the placeholder in prose |
| 标签未与方案核对 and other internal QC labels | Comment only. Never in the body |
| The same disclaimer pasted again | Keep one locus |

## Commentary voice (body ban)

Do not tell the reader how **not** to read the paper. Ban in the body:

- they should not be summarized as
- is not reported as
- should not be read as
- should not be interpreted as / cannot be taken as / 不能解释为 / 不应视为
- is not a replacement for
- given this extent
- should not be described as
- rhetorical *rather than* / *but not by* that steer interpretation

Observational contrast may still use *associated with*. Do **not** blanket-ban factual *rather than* / *but not by* (e.g. *but not by sex*).

## Adverbs (new writing and polish)

Reduce adverb use. Short rule, not a lexicon: cut decorative *-ly* softeners and intensifiers. Do **not** ban statistical *significantly* when it is p-value language (already governed in `02_data-processing/qc/report-checks.md` / Results reporting).

## Lab-unused stock (0 hits in 389 unique drafts, 2026-08-28)

These are not recommended. Harvest of 389 unique drafts found **0** uses. Do not recommend; do not insert.

| Avoid | Prefer |
|-------|--------|
| suggesting its potential | name the task (`could assist [task]`) or drop the clause |
| demonstrated good performance | report `AUC of X (95% CI: X-X)` in training **and** test |

See `05_manuscript/advanced/vocab/L2/preferred-bank.md` §1c.

## Also cut (general-prose overlap)

- Throat-clearing: "Here is…", "In this section we…"
- Binary contrast templates: "Not X, but Y" when Y alone suffices
- Em-dash (—, Unicode U+2014) and spaced --: **hard ban**. Prefer parentheses (…). En-dash (U+2013) is **allowed** for ranges, CIs and page spans (`5–10 mm`, `95% CI: X–X`, `123–145`); ASCII hyphen is fine too. Unicode minus (U+2212, `−`) is **allowed** for signed numbers and difference spans (`−0.32`, `Q3−Q1`); do not force conversion from ASCII `-`.
- Approximately-equal sign (≈, U+2248): **hard ban**. Prefer about / approximately / an exact number.
- Symmetrical three-item lists used as style filler
- Pull-quote one-liners ending every paragraph

## Discourage (not recommended; not hard-ban)

Prefer rewrite; do not fail a style gate on a single hit.

| Avoid / minimize | Prefer | Keep when |
|------------------|--------|-----------|
| Colon (:) as a mid-sentence or rhetorical hinge (The point: X.) | Period, or two short sentences | Title-page / abstract **labels** (Objective: Methods: Corresponding author:), 95% CI: X-X, Highlights / Abbreviations labels (bold through the colon) |

## Semicolon and slash (hard ban)

Rule home: `{RULES}\core\execution.md` §5 「标点」. Scope: manuscript body, including the abstract, figure titles, figure legends, and table notes. The same ban covers review text we write (simulate-reviewers, peer-review, self-review, and manuscript comments) and the reply body of a response letter.

- Semicolon `;` (U+003B) and full-width `；` (U+FF1B): **hard ban**. Use a period, comma, or parentheses.
- Slash `/` (U+002F) and full-width `／` (U+FF0F) joining two words, such as `and/or`, `male/female`, `training/test`: **hard ban**. Write *and* or *or*, or write the two words.
- Backslash `\` is not part of this ban.
- Colon stays **discourage** (not recommended), not a hard ban.

Exceptions, kept as written:

- A reviewer or editor comment quoted verbatim in a response letter stays 100% unchanged. A semicolon or slash in that quoted text is not changed or deleted.
- A semicolon or slash already present in faithfully quoted source text, a reference title, or a formula stays. A semicolon already present in an identifier or a URL stays. A slash in a URL, a DOI, or a file path stays.
- A slash in a unit or a rate stays, such as `g/L`, `mg/L`, `mL/min`.
- A semicolon between the year and the volume in a reference entry stays, such as `2022;101(5):524-531`. This is reference formatting, not a clause break in prose.
- When the target journal explicitly requires a semicolon between keywords, the keyword line keeps that separator. When the journal has no such requirement, keywords do not use a semicolon.
- Do not retrospectively edit an old manuscript, an old review, or an old response letter that is already written, unless 城城 names that item in the current turn.

## e.g. (hard ban)

Rule home: `{RULES}\core\execution.md` §5 「标点」. `e.g.` is an AI-banned wording. Examples use `including` instead. Machine source: `ban-terms.yaml` (`always`, probe `e.g.`).

- Match `e.g.`, `e.g`, `E.g.`, and a comma immediately after, such as `e.g.,`. `i.e.` is not part of this ban, because it means "that is", not an example.
- Replace an example use with `including`. `modalities, e.g., MRI and CT` becomes `modalities, including MRI and CT`. Parenthetical `(e.g., MRI)` becomes `(including MRI)`.
- If `including` does not fit, rewrite the sentence so `including` fits. Do not keep `e.g.`, and do not change it to `for example`.
- Scope is the same as the semicolon and slash ban: manuscript body, including the abstract, figure titles, figure legends, and table notes; review text we write (simulate-reviewers, peer-review, self-review, and manuscript comments); and the reply body of a response letter.

Exceptions, kept as written:

- A reviewer or editor comment quoted verbatim in a response letter stays unchanged, including any `e.g.` in it.
- `e.g.` already present in faithfully quoted source text or a reference title stays.
- `e.g.` used as an example marker inside rules and skills prose stays.
- Do not retrospectively edit an already written old manuscript, unless 城城 names that item in the current turn.

QC only detects `e.g.` and writes a comment. QC itself does not rewrite the manuscript in the QC step.

## Keep (discipline-specific)


- Sequence names, gene symbols, anatomical terms
- Reporting-guideline language (STROBE/TRIPOD/CLAIM)
- Calibrated hedges in Discussion only: may, might, could, suggest

See also: parent hard rules.


## Meta-narration / pipeline self-talk / QC-in-body

Banned in manuscript **body** and figure legends (put in Word comment, author = executing seat name, if needed). From Grok-session triage; not already covered by the pipeline-token row above.

| Avoid | What to do |
|-------|------------|
| Meta draft banners (“Working manuscript draft covering…”, “Do not submit until…”) | Delete; never ship tool status as prose |
| Pipeline self-narration (“The present clinical matrix stored a binary Group column…”, console/HTML process paragraphs) | Rewrite as Methods facts, or comment |
| QC intermediate dumps in body (e.g. `QC_MI_Warn 0.0674`, mutual-information registration warning counts) | Comment / QC report only |
| “A formal a priori sample-size calculation was not performed.” when an estimate exists | Use the post hoc / performed estimate wording |
| “the band limits are not stated in the current draft” style gap-exposure | Move to a Word comment with suggested fix |

Language polish: no separate advanced digest — these bans live here.
