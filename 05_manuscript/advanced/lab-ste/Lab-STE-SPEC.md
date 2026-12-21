# Lab-STE controlled-language spec

**Version:** 0.2.1
**Status:** internal lab spec (written for people; thresholds and word lists live in the config file)
**This is not:** a translation or an excerpt of ASD-STE100. The rules are rewritten for this lab. The examples are our own, not copied from the official standard.

| File | Role |
|---|---|
| This file | rules, format, conflicts, profiles, verification |
| `config.yaml` | all thresholds, profile switches, conflict order |
| `approved-en.tsv` | approved English dictionary (948 lemmas, general words) |
| `term-lock-default.tsv` | default lock template for domain-general words (patient, feature, slice, reader, and others) |
| `lexicons/` | de-AI, nominalization, hedges, four-character idioms |
| Project `term_lock` | specialty term mapping (does not go into the approved dictionary) |

---

## 0. Scope and non-goals

Lab-STE governs **how to write so the text is detectable, fixable, and factually unchanged**. It does not govern whether the statistics are correct, whether the references exist, or whether the ethics number is real. Those still go through 03/04/05/06 and the Gate.

This version implements two profiles first:

1. `manuscript-methods-en`: English Methods
2. `review-comment-zh`: Chinese review and writing comments

`llm-reply-zh` and `manuscript-id-en` are already reserved in the config and are off by default.

**The approved dictionary does not take specialty English.** Imaging, disease, anatomy, statistic, device name, software name, and guideline name all go into the project term lock table, never into `approved-en.tsv`.

**Domain-general words use the default lock template.** Nouns such as `patient`, `feature`, `slice`, `reader`, `image`, `scan`, `cohort`, and `dataset` are needed in every project and are not general operation words, so they are registered in `term-lock-default.tsv`. Checks count them as locked; each project does not have to register them again.

---

## 1. Core design principles

1. **One word, one sense.** One concept uses one word throughout the text. A synonym swap that is not registered counts as inconsistency. A registered term must be repeated; do not vary it to "avoid repetition".
2. **One sentence, one thing.** A sentence carries only one action or one judgment.
3. **Actions use verbs.** "进行/开展 + verbal noun" and nominalizations such as `perform an analysis of` are banned.
4. **Clear reference.** `it / this / these / 其 / 该 / 这 / 此` must point back uniquely; if it cannot, repeat the noun.
5. **Detectable.** Every rule must be expressible as a program condition (threshold, regular expression, word list, or structural count). An entry that cannot be detected does not go into the spec.
6. **There are exceptions.** Terms, quotations, numbers and units, and code blocks are not checked by default. See the exemptions in §3.

---

## 2. Uniform format for rule entries

Every rule uses the same fields, which makes the spec configurable and countable.

| Field | Meaning |
|---|---|
| ID | stable identifier, such as `EN-S01`, `ZH-NOM01`, `CM-01` |
| Language | `en` / `zh` / `both` |
| Profile | a profile name from the config; empty = every enabled profile |
| Check | sentence length / word list / regular expression / structure |
| Severity | `must_fix` / `should_fix` / `hint` (the tier names live in the config; this file never hard-codes numbers) |
| Positive example | our own, one |
| Counter-example | our own, one |
| Exemption | exceptions to this rule beyond the defaults |

How severity maps to must-fix, should-fix, and hint: see `config.yaml` → `severity`.

---

## 3. Default exemptions (all rules)

Not checked:

- Fenced code and inline code
- Quotations inside quotation marks
- Reference list entries and in-text citation number spans
- Equations
- Purely numeric cells
- Canonical forms and listed aliases in the term lock tables
- Number + unit (the unit format is still bound by `ZH-PUN01` / number style, but approved-dictionary coverage does not count these words)

---

## 4. English rules (EN)

Applies to manuscript Methods (high); for Introduction/Discussion only a readability subset (low). Email may reuse the Methods sentence-length and reference rules, but the word list is not enforced.

**Where the example vocabulary comes from.** English examples use only words from the approved dictionary, plus the domain-general words in `term-lock-default.tsv`. The project lock table is also assumed to contain `logistic regression`, `nomogram`, `AUC`, `calibrate`, `covariate`, and `radiomics`. `{CODES}\tools\lab-ste\check_spec_examples.py` checks every positive example; on failure, change the example, never pad the dictionary to make it pass.

### EN-S01 Sentence length

- **语言 / 场景：** en; Methods step sentences use `sentence_words_step_max`, description sentences use `sentence_words_desc_max`.
- **检测：** split on whitespace and count words. Step-sentence heuristic: the sentence starts with a verb, or it contains `then` / an ordinal.
- **严重度：** over the step limit `must_fix`; over the description limit `should_fix`.
- **正例：** `We drew a region on the largest slice.`
- **反例：** `We then carefully and subsequently performed the drawing of a region of interest on the slice that was considered to be the largest after a visual comparison of adjacent slices.`
- **豁免：** a semicolon list of inclusion/exclusion criteria may use the description limit instead, per the config.

### EN-V01 Voice

- **语言 / 场景：** en. Active by default; keep the passive when the agent is unimportant or unknown.
- **检测：** structure: `be` + past participle. The Methods passive ratio takes its key from the profile's `methods_voice`: `ste_active` uses `passive_ratio_methods_max_ste_active`, `conventional_passive` uses `passive_ratio_methods_max_conventional_passive` (the mapping is in `passive_ratio_key_by_voice`). Other profiles use `passive_ratio_other_max`.
- **严重度：** the passive is still used although the agent is explicit → `should_fix`.
- **正例：** `Two readers drew the region.` / `Patients were randomized.`
- **反例：** `The region was drawn by two readers.` (the agent is known and important)
- **豁免：** when the config sets `methods_voice: conventional_passive`, a Methods passive is not a mandatory fix under this rule. That switch aligns the spec with the current 05 style and differs from this rule's default; see §8 for the conflict.

### EN-L01 One word, one part of speech; one word, one sense

- **语言 / 场景：** en; `manuscript-methods-en` runs the coverage check against the approved dictionary. `manuscript-id-en` has coverage off by default and only checks concept aliases.
- **检测：** word list; for a word with several parts of speech the dictionary row's `pos` is authoritative, and the same form in different classes must be on separate rows. A word that is not registered and is not in a term lock, a number, or a proper noun → hit.
- **严重度：** unregistered word `should_fix`; one concept written two unlocked ways `must_fix`.
- **正例：** the whole text uses only `use`, never `utilize`.
- **反例：** `use the tool` in the previous paragraph, `utilize the tool` in the next.
- **豁免：** term locks; software interface strings.

### EN-VB01 Verbs: few phrasal verbs, few polysemes, few nominalizations

- **语言 / 场景：** en.
- **检测：** count of the phrasal verb list / per 1000 words; nominalization regular expressions; `perform/conduct/make/take + a/an + noun`. The target verbs for the rewrite (such as `analyze`, `evaluate`, `extract`) are already in the approved dictionary. The noun `analysis` is allowed, but it must not take `perform`, `conduct`, or `carry out`.
- **严重度：** nominalization `must_fix`; phrasal verbs over the threshold `should_fix`.
- **正例：** `We extracted features.`
- **反例：** `We performed an extraction of features.` / `We carried out the analysis.`
- **豁免：** fixed method names (if they are already locked).

### EN-R01 Reference

- **语言 / 场景：** en.
- **检测：** `It/This/These` standing alone as the subject. The preceding sentence must contain a unique noun antecedent.
- **严重度：** `must_fix`.
- **正例：** `The nomogram had a higher AUC. The nomogram did not calibrate in the test set.`
- **反例：** `The nomogram had a higher AUC. This was not adequate.`
- **豁免：** `This study` in the first sentence of an abstract if the profile allows it; Methods does not allow it by default.

### EN-N01 Noun stacks

- **语言 / 场景：** en.
- **检测：** number of consecutive nouns (excluding `of` structures) > `noun_stack_max`.
- **严重度：** `should_fix`.
- **正例：** `score of radiomics features`
- **反例：** `radiomics feature selection model performance score`
- **豁免：** a locked multi-word term counts as one word.

### EN-T01 Tense

- **语言 / 场景：** en.
- **检测：** Methods/Results are mainly past tense; general facts take the present tense. When `tense_mix_same_subsection` is true, a past-tense finite verb and a present-tense finite verb in the same subsection is `should_fix`.
- **严重度：** `should_fix`.
- **正例：** `We fitted the model. A byte has eight bits.`
- **反例：** `We fit the model and report that patients are being scanned tomorrow.` (a step and an event that has not happened are in one sentence)
- **豁免：** when `figure_present_tense_ok` is true, `Figure N shows` may take the present tense.

### EN-C01 Clauses and which

- **语言 / 场景：** en.
- **检测：** clause count > `subordinate_clauses_max`; count of non-restrictive `which`.
- **严重度：** several clauses `must_fix`; a supplementary which `should_fix`.
- **正例：** `We used logistic regression. Age was a covariate.`
- **反例：** `We used logistic regression, which was selected after a comparison that included age, which was coded as a continuous variable.`
- **豁免：** at most one restrictive that-clause.

---

## 5. Chinese rules (ZH)

Chinese has no inflection, so the risk lies in ambiguity and verbosity.

### ZH-S01 Sentence length and comma clauses

- **检测：** split on the full stop / question mark / exclamation mark; Chinese character count > `sentence_chars_max` (`review-comment-zh` uses `sentence_chars_comment_max`, named by the profile's `sentence_chars_key`); comma-separated clause count > `comma_clauses_max`.
- **严重度：** `must_fix`.
- **正例：** `在 Methods 第二段写明连续入组。`
- **反例：** `在仔细阅读全文并对照结果页之后，建议作者在方法、结果与讨论三处同时补充连续入组、排除标准与流程图，从而使读者能够理解队列是如何形成的。`
- **豁免：** a whole quoted sentence; the added text inside quotation marks in a suggested-revision line of a comment (skipped as a quotation).

### ZH-SUB01 Complete subjects

- **检测：** length of a run of subjectless clauses (no noun or pronoun subject after a comma or a full stop) > `dropped_subject_run_max`.
- **严重度：** `must_fix`.
- **正例：** `作者未报告扫描参数。作者也未报告重建核。`
- **反例：** `未报告扫描参数，未写重建核，未给 b 值，未说明方向数。`
- **豁免：** the suggested-revision line of an imperative comment (see CM-01) may contain subjectless clauses.

### ZH-R01 Reference

- **检测：** `该/其/此/这` + noun, or `其` alone. The preceding sentence must align to a unique referent.
- **严重度：** `must_fix`.
- **正例：** `列线图的 AUC 为 0.84。列线图在测试集未校准。`
- **反例：** `列线图和临床模型都报告了 AUC。其并未校准。`
- **豁免：** `该研究` as the first sentence after a heading, if the referent is unique.

### ZH-NOM01 Nominalization

- **检测：** word list `进行/开展/实施/做出 + verbal noun`.
- **严重度：** `must_fix`.
- **正例：** `提取特征。`
- **反例：** `进行特征提取。`
- **豁免：** a fixed regulatory or guideline collocation (it must be written into a term lock).

### ZH-DE01 Long modifiers

- **检测：** number of consecutive nested `的` layers inside one noun phrase > `de_nest_max`.
- **严重度：** `should_fix`.
- **正例：** `测试集上的 AUC。该 AUC 来自联合模型。`
- **反例：** `来自联合模型的测试集上的未经校准的预测概率的均值的差异。`
- **豁免：** a formal institution name.

### ZH-BEI01 Passive

- **检测：** `被` sentences. When the agent is explicit and important → rewrite to the active.
- **严重度：** `should_fix`.
- **正例：** `两名医师勾画病灶。` / `患者被随机分组。`
- **反例：** `病灶被两名医师进行了勾画。`
- **豁免：** the agent is unknown.

### ZH-Q01 Quantification

- **检测：** hedge list (较大、明显、一定程度 and others).
- **严重度：** `must_fix`.
- **正例：** `测试集 AUC 比临床模型高 0.07。`
- **反例：** `测试集表现有较大提升。`
- **豁免：** the `exempt_if` column of the list.

### ZH-ID01 Formulaic phrases and four-character idioms

- **检测：** density of the idiom and formulaic-phrase list / per 1000 characters.
- **严重度：** over the threshold `should_fix`.
- **正例：** `这项研究是单中心回顾。`
- **反例：** `本研究应运而生，具有至关重要的临床意义。`
- **豁免：** verbatim quotes from patients.

### ZH-TERM01 Term mapping

- **检测：** project term list. First use: full form + abbreviation; after that only the abbreviation. More than 1 mixed Chinese/English alias → inconsistent.
- **严重度：** `must_fix`.
- **正例：** `intravoxel incoherent motion (IVIM)` first, then `IVIM`.
- **反例：** `IVIM` / `体素内不相干运动` / `IVIM 成像` alternating in the same paragraph.
- **豁免：** the title may keep the full form.

### ZH-PUN01 Punctuation and number units

- **检测：** ASCII `,` `.` `:` used as sentence punctuation in Chinese context; the space policy between a number and a unit is inconsistent across the text.
- **严重度：** `should_fix`.
- **正例：** `间隔 2 mm。`
- **反例：** `间隔2mm,然后重建.`
- **豁免：** English proper nouns, DOI, code.

---

## 6. De-AI rules (four layers)

Do not build an absolute blacklist only. Most entries use a **frequency threshold**. The fields are fixed: replacement suggestion, exemptible contexts, trigger threshold (hits per 1000 words or per 1000 characters). The word lists are in `lexicons/de-ai-*.tsv`.

### AI-L01 Vocabulary layer

- **检测：** word-list hits / per 1000 words (English) or / per 1000 characters (Chinese).
- **严重度：** an entry with a threshold of 0 is `must_fix`; the rest are `should_fix` over the threshold.
- **正例：** `We used logistic regression.`
- **反例：** `We leveraged a pivotal framework to delve into the tapestry of the data.`
- **豁免：** the inline `exempt_if`.

### AI-S01 Sentence-pattern layer

- **检测：** three-part lists; `不是……而是……` / `not X, but Y`; an empty overview at the start of a paragraph; a vague uplifting ending.
- **严重度：** `should_fix`.
- **正例：** `测试集未做外部验证。`
- **反例：** `这不仅是方法问题，而是关乎未来诊疗格局的深刻命题。`
- **豁免：** three genuine inclusion/exclusion items (the counter does not count such a prescribed list).

### AI-D01 Discourse layer

- **检测：** the same paragraph-opening pattern for more than `para_openers_same_pattern_run_max` paragraphs in a row; paragraph-length coefficient of variation below `para_length_cv_min`; too high a proportion of paragraphs that end with a summary sentence.
- **严重度：** `hint` (many false positives, so flag first).
- **正例：** long and short paragraphs alternate, and the paragraph-opening verbs vary.
- **反例：** every paragraph ends with "综上所述，本研究表明……".
- **豁免：** Methods step-by-step operations may be isomorphic (a profile can turn this rule off).

### AI-F01 Format layer

- **检测：** em dash density, bold density, extra subheadings, list share.
- **严重度：** in the profiles listed in `emdash_must_fix_profiles` (the two manuscript profiles by default) an em dash is `must_fix`; in other profiles and for the other sub-items it is `should_fix`.
- **正例：** Chinese comments run as continuous paragraphs, one problem per comment.
- **反例：** one comment split into five bold subheadings plus bullet points.
- **豁免：** prescribed IMRAD headings; a genuine enumeration.

---

## 7. Comment style (dedicated section)

Profile `review-comment-zh`. One comment states only one problem. The Word author field is the display name of the executing seat (`Aitor` / `Bai` / `Loopnow` / `Aitee` / `Victor` / `Lee`); `A` only denotes the owner. This spec does not change the author field.

Five fixed slots, and the order cannot change:

1. **Location**: line number, or `section, paragraph, sentence` / figure / table.
2. **Problem**: what is wrong, one sentence.
3. **Basis**: the rule ID or the data source (results page, term list).
4. **Suggested revision**: starts with an English action verb (from `action_verbs`) and can be pasted or executed directly. The location, problem, and basis stay in Chinese; the suggested content is English (`06_review/base/peer-review/references/comment-delivery.md` §0.1).
5. **Severity**: `must_fix` / `should_fix` / `hint`.

### CM-01 Five comment slots

- **语言 / 场景：** zh; `review-comment-zh`.
- **检测：** first strip the leading source tag with `source_tag_strip`, then split the slots on the Chinese full stop 「。」 with `comment_schema.slots`; an English period "." inside the English suggested content does not split a slot, so slot 4 ends with 「。」 like the other slots. Slot 1 matches `location_patterns`; matching only `location_coarse_patterns` is too coarse. Slot 3 starts with `basis_prefix` and must match `basis_source_patterns` (a rule ID or a data source). The first word of slot 4 is an English action verb in `action_verbs`; a colon right after that verb, as in `Add:`, is not part of the word, and slot 4 does not contain `vague_phrases`. Slot 5 is one of the three severity tiers. Slot 2: more full stops than `multi_problem.max_sentences`, or a `conjunction_re` hit, counts as one comment asking several questions.
- **严重度：** a missing slot, wrong order, a location that matches neither table, a revision that cannot be executed, or one comment asking several questions is `must_fix`; too coarse a location is `should_fix`.
- **正例 / 反例：** 见下。
- **豁免：** added text inside quotation marks does not count toward sentence length. The Word author field is fixed by `word_author_field` and is not part of this rule's check. After the source tag is stripped, it does not take part in slot splitting.

**Positive example (the comment explanation, that is the location, problem, and basis, is in Chinese; the suggested content is in English):**

**正例：**

> Methods 第 2 段第 1 句。未写连续入组。依据 ZH-TERM01 与结果页队列句。Add: Consecutive cases enrolled from January 2019 to December 2022。must_fix。

**反例：**

> 方法部分整体不够清晰，建议完善并提升规范性，同时注意语言润色。

Banned: piling several unrelated problems into one comment; a revision that cannot be executed ("酌情修改", "适当补充"); writing comments in de-AI formulaic phrases.

Relation to the 06 review envelope: envelope entries use English `Lines n–m: + defect + Please…`. The Chinese five slots are for comments on the manuscript. Both obey one sentence, one thing.

---

## 8. Conflict priority

The program decides in this order (config key `conflict_order`):

1. **Term locks, numerics, statistics, quotations**: do not touch.
2. **Factual accuracy**: a rewrite must not change the meaning and must not add or delete a negation.
3. **STE readability rules**
4. **De-AI rules**

A typical conflict: STE requires a fixed noun to be repeated, while de-AI requires repetition to be avoided.
**Ruling:** the noun-repetition exemption applies only to **registered terms**. Unregistered nouns may still vary, but do not pad the text with unregistered polysemes.

Known divergence from the 05 de-AI spec: 05 requires Methods to stay passive. This spec makes `EN-V01` active by default. If a manuscript follows the Ying Li style, set that profile's `methods_voice` to `conventional_passive` and the passive-ratio threshold switches key automatically. Do not change numbers to "even out" the two rules.

---

## 9. Profiles

One rule set; the strength changes with the profile. Thresholds live only in `config.yaml`.

| Profile | Language | STE | De-AI | Notes |
|---|---|---|---|---|
| `llm-reply-zh` | Chinese | mid | high | Format layer and formulaic phrases |
| `review-comment-zh` | Chinese | high | mid | Five-slot comments |
| `manuscript-methods-en` | English | high | low | Step sentences are strictest |
| `manuscript-id-en` | English | low (readability subset) | high | Does not force the approved word list |

Implementation order for this version: Methods and Chinese comments first, then extend to the other two.

---

## 10. Approved dictionary (English, 948 lemmas)

- Path: `approved-en.tsv` (`lemma / pos / sense / note`).
- Lemma list: `approved-en.lemmas.txt`.
- **Included:** function words, general operation verbs, general adjectives/adverbs, document and measurement nouns, numerals, general units.
- **Not included:** specialty English (disease names, anatomy, sequence names, named metrics, devices, software, guidelines).
- **File rules:** UTF-8, LF line endings; 4 columns per row; one row per `lemma + pos`; `sense` states one meaning only, and usage reminders go into `note`.
- **Lemma count and entry count are recorded separately:** 948 lemmas, 1089 entries (separate rows for multiple parts of speech).
- **One row per part of speech.** Two parts of speech need two rows, each locking one meaning.
- **Coverage:** computed by default only for `manuscript-methods-en`. Other profiles can turn it off.
- Handling an unregistered word: change it to a registered word, or register it in a term lock; padding coverage with specialty synonyms is banned.

### Three vocabulary layers

| Layer | File | What it takes | Who maintains it |
|---|---|---|---|
| Approved dictionary | `approved-en.tsv` | function words, general operation words, review words | the lab; changes are recorded in CHANGELOG |
| Default lock template | `term-lock-default.tsv` | domain-general nouns; general descriptive statistics (mean, median) | the lab |
| Project lock table | project `term_lock` | disease names, sequences, named metrics (AUC, HR, OR), software, devices | each project |

**Admission of a new word.** Ask only one thing: is this word an operation word or a review word that every domain would use? If yes, it goes into the approved dictionary; if no, it goes into one layer of the lock tables. Adding a word to the approved dictionary must record the source context in one sentence in the CHANGELOG.

The dictionary is not a copy of the ASD-STE100 word list, and it does not take specialty words straight out of a lab manuscript frequency table. Lab manuscripts are used only to confirm which **general** operations the writing needs (such as `report`, `compare`, `add`).

---

## 11. Verification metrics

Without metrics, thresholds cannot be changed. Every sampling check reports at least:

| Metric | Key points of the algorithm |
|---|---|
| Mean sentence length | words or characters, by language |
| Share of over-long sentences | relative to the matching limit |
| Term consistency rate | 1 − (number of ways one concept is written − 1) / number of occurrences |
| Passive share | be+V-ed or `被` sentences / sentence count |
| Nominalization hits | word list |
| De-AI hits / per 1000 words or characters | by layer: vocabulary/sentence pattern/discourse/format |
| Semantic preservation | the set of numbers, locked terms, and negations is unchanged before and after the rewrite |
| Dictionary coverage | (approved dictionary + default lock + project lock hits) / total words, computed only for `manuscript-methods-en` |
| Example self-check | every positive example in the spec passes the dictionary and the lock tables (`{CODES}\tools\lab-ste\check_spec_examples.py`) |
| False-positive rate | manual sampling; change the config back, not the facts |

A semantic-preservation failure counts as a failure of conflict layers 1–2 and may not be excused by an STE or de-AI score.

---

## 12. Relation to the rest of the skill package

- De-AI words and the em dash ban live in `05_manuscript/base/vocab/`; this spec externalizes the thresholds so versions can be compared.
- The medical coverage clauses take precedence over general blog rules.
- A detection report runs only when the user asks for one. The AI-* rules in this spec are configurable checks, not a detector score.
- De-AI entries with a threshold of 0 should point the same way as hard-banned lab words; on conflict the hard-banned words win.
- CM-01 adds the Chinese five slots and does not replace the English review envelope. The Word author field is the display name of the executing seat (§7).

The version number is synchronized with `version` in `config.yaml`. Changes are recorded in `CHANGELOG.md`.

---

## 13. Implementation advice (spec appendix, not rules)

1. Wire in the checkers for two profiles first: English Methods and Chinese comments.
2. Change thresholds and word lists only in the config and the TSV files, never the rule IDs.
3. Keep writing the examples for this lab's own contexts, to avoid copyright problems and detachment from the domain.
4. Grow specialty words only in the term locks, never in the approved dictionary.
5. For false positives, lower the severity or add an exemption first, and delete a rule only afterwards.
6. After changing a TSV, run `{CODES}\tools\lab-ste\check_spec_examples.py` first, then change the version number.
