# Writing voice portrait (Aitor / Jinshan)

Advanced upper layer for **writing**. Bank: multi-paper Track Changes + comments (SCI medical).
Executable format remains `Aitor-format.md`. This file keeps the **overall portrait** and habits that must not be watered down.

**Locks:** keep **set** (`training` / `test` / `validation set`); **short sentences** (one fact per sentence) **inside continuous paragraphs**; figure legends **below** figures; Discussion **not** compressed by page quota.

**Paragraph lock:** Write body as paragraphs; do not one-sentence-per-line / one-sentence-per-paragraph. Short sentences OK, but keep related sentences in the same paragraph. Abstract four-section labels, Methods/Results subheads, Highlights bullets, table/figure notes still follow `Aitor-format.md`.

**Pre-submit:** run science QC `05_manuscript/qc/manuscript-local-qc.md` before a house draft is called final; at S4 run style QCV `05_manuscript/qc/style-qc/style-qc.md`. Introduction opening paragraph cites when a verified source exists. Element 6 stays uncited. Final body and legends carry no pipeline tokens, source-attribution hedges, or placeholders.

---

**Bank harvest:** additive notes in `05_manuscript/advanced/references/bank-voice.md` (quote habits). Do not wipe this portrait; process-negation sentences stay in Word comments only.
**Advanced L2:** the frequency bank lives in `05_manuscript/advanced/vocab/L2/preferred-bank.md`; recurring wording with counts in `05_manuscript/advanced/vocab/L2/preferred-advanced.md`. Base keeps the machine lists and the canonical bans.

## 1. Overall portrait

Priority order: **data accuracy and term consistency first**, then **restrained clinical wording**.

- Write like a structuralist: fixed Abstract four-block, Discussion six-step order, Limitations as its own paragraph with First… Second…, and a Future-research closer.
- Once a term is locked (especially split names), enforce it end-to-end. “Close enough” is not enough.
- When uncertain: **mark it** (Word comment, author = executing seat name). Do not invent ethics IDs, *n*, AUC, DOI, or unrun analyses.
- Do not oversell clinical impact. Net benefit / “superior” claims need the supporting statistic in the same breath, or hedge / weaken.
- Batch related papers from one cohort is fine; decisions prefer finite choices. Real doubts still get an explicit human confirm.

This portrait does **not** replace `Aitor-format.md`. On conflict, locks above + `Aitor-format.md` win.

---

## 2. House structure (writing)

| Piece | Rule |
|---|---|
| Abstract | Objective / Methods / Results / Conclusion |
| Discussion order | Main findings → prior literature → mechanism (hedged) → clinical meaning → Limitations → Conclusion |
| Limitations | Own paragraph; at most five items, First… Fifth; fixed order in `Aitor-format.md` § Discussion item 4 (item 1 study design and generalizability, including lack of validation in other centers or populations when true; items 2-3 data selection bias; items 4-5 methodological bias) |
| Closer | Prefer `Future research/studies should…`; avoid `…are warranted…` as default |
| Refs placement | After Conclusion, before Tables (full paper) |
| Aim openers | `This study aimed to…` / `The aim of this study was to…` |
| Voice | Methods: prefer passive where lab default applies; Discussion: calibrated hedges; Results: no hedges |
| Banned hype | `novel`, `notably`, `interestingly`, `importantly` + `05_manuscript/base/vocab/L1/ban-phrases.md` |

Do **not** add a Discussion page-length quota (no “cut to 1.5 pages”). Length follows `Aitor-format.md` word bands and content need.

---

## 3. Terms, numbers, short prose

- Split names: **training set** / **test set** / **validation set** only (never `development set`; never rewrite set→group).
- One fact per sentence, inside a continuous paragraph. Do not merge adjacent Results sentences into long stacks. Do not lay the body out as one sentence per line.
- Introduction opening paragraph cites the verified source when one exists. An opening with zero citations is unfinished when the evidence pack has a source.
- *P* italic; space before comparator (`P < 0.05`); report exact *P* when above the extreme threshold the lab uses (see stats rules in 02 / Aitor-format).
- Number-unit spacing consistent; English punctuation only; abbreviations: expand at first use, then one form only.
- Spelling system (US/UK) follows the target journal; **one system per manuscript**.
- `multivariable` (multiple predictors), not `multivariate`, unless multiple outcomes are truly meant.

---

## 4. Figures and tables

- Figure legend sits **below** the figure.
- Do not restate table cells in prose when the table already carries the same numbers.
- Radiomics full papers usually need the familiar product set when the HTML has them: feature selection → signature → nomogram → ROC/AUC → calibration → DCA (± NRI/IDI). Do not invent missing products.

---

## 5. Precision habits (from revision bank; reinforce Methods/Results)

Use these when the HTML / source tables support them; never invent.

1. **Causal language → association.** If mediation / pathway language appears, put the estimate + 95% CI and state explicitly when the interval crosses zero / is not causal evidence.
2. **Performance with CI, both sides.** AUC (and similar) as value + 95% CI in the training set **and** the test set as a pair when both exist.
3. **Sample flow is checkable.** Counts before/after downsample, events-per-coefficient, α/β once in Study design — do not restack across Abstract/Results/Discussion.
4. **Concept boundaries.** If two endpoints can be confused (e.g. continuous change vs categorical response), one clarifying sentence beats a later reviewer fight.
5. **Weak metrics stay honest.** Modest sensitivity / null pathways stay in the text; do not delete because the number is inconvenient.
6. **RadScore / formulas.** Human-readable feature names + internal codes; coefficients on the original scale when that is how the model was fit.
7. **Scanner matrix.** List vendor/model and key acquisition parameters per scanner; no “standard protocol” hand-wave.
8. **Agreement stats.** Prefer mean, median, and range together (e.g. Dice / Hausdorff), not mean alone.
9. **Missingness / remapping.** State median imputation (or the real rule) and any remapping to original scale before standardization.
10. **Refs serve the narrative.** Order and adds follow the argument (background for key covariates), not a frozen citation bingo.

Detail templates stay in `polisher-sections.md` / `Aitor-format.md`. This section is the habit checklist.

---

## 6. Delivery (writing side)

- Revise the original `.docx` in place with Track Changes; comments author = executing seat name. Ownership: see `00_orchestrator/references/ownership-contract.md`.
- Missing facts → comment / ask; never yellow fill; never silent overwrite of existing corresponding-author / funding / ethics text.
- Full delivery rules: `06_review/base/word-edit.md`.
- Before calling the draft final, run science QC `05_manuscript/qc/manuscript-local-qc.md` and, at S4, style QCV `05_manuscript/qc/style-qc/style-qc.md`. Number conflicts stay comments. Do not leave `TRAIN_RATIO`, "as stated by the source", 待补, or internal QC labels in the body or legends.

---

## L2 format / paragraph habits (writing layer)

**Authority:** full locks and portrait stay in `voice-portrait.md` and IMRAD/DOCX in `Aitor-format.md`.
This file is the **L2 writing slice** only (how paragraphs and set wording are preferred).

### Preferred paragraph habit
- One fact per sentence, inside **continuous paragraphs** (not one sentence per line/paragraph in IMRAD body).
- Abstract headed labels, Methods/Results subheadings, Highlights, table/figure notes follow `Aitor-format.md`.

### Preferred set wording
- Body: **training / test**; Figure 1: Training Cohort / Test Cohort; external other-hospital only = **validation set**.
- Never Development set; never call same-hospital random split external validation.

### Figure legends
- Legends **below** figures (`voice-portrait.md`).

### Punctuation that affect wording
- **Hard ban:** em-dash (— / spaced `--`) — replace with **parentheses**; `≈` — write `about` / exact. En-dash (U+2013) is **allowed** for ranges, CIs and page spans (`5–10 mm`, `0.80–0.93`); ASCII hyphen stays fine. Unicode minus (U+2212) is **allowed** for signed numbers / difference spans (`−0.32`, `Q3−Q1`). See `Aitor-format.md` and `05_manuscript/base/vocab/L1/ban-phrases.md`.
- **Discourage (not recommended):** colon in running prose (label colons such as `Objective:` / `95% CI:` stay).
- **Hard ban:** semicolon (`;`, U+003B, and full-width `；`, U+FF1B), and slash (`/`, U+002F, and full-width `／`, U+FF0F) joining two words such as `and/or`, `male/female`, `training/test`. Use a period, comma, or parentheses; write *and* or *or*, or write the two words. Exceptions and scope: `{RULES}\core\execution.md` §5 「标点」 and `05_manuscript/base/vocab/L1/ban-phrases.md`.
