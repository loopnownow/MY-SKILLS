# Repeated-text QC (05 qc · standards only)

**Owner:** `00_orchestrator` at G-05 / QC-only. File seat: `05_manuscript`.
This standard covers repeated words, phrases, sentences, and paragraphs anywhere in the manuscript: Abstract, main body, figure legends, and table notes. It is a detect-only check (Word comments only), not a style score; a hit is a QC defect, not an optional polish item.

## Must-check

| id | Check | Hit condition | Evidence | Fail → |
|---|---|---|---|---|
| RT-1 | doubled word | the same word or term immediately repeated (for example `the the`, `and and`, `of of`), case-insensitive | the repeated span | 05 Aitee |
| RT-2 | repeated phrase | the same multiword phrase or clause (three or more words) repeated in one paragraph or across the manuscript beyond required technical repeats | all occurrences + counts | 05 |
| RT-3 | repeated sentence | an identical or near-identical complete sentence appears more than once anywhere in the manuscript, including one copy in the Abstract and one copy in the body, a legend, or a table note | both loci + the sentence | 05 |
| RT-4 | repeated paragraph | an identical or near-identical paragraph appears more than once, or a paragraph is copied between sections | both loci | 05 |
| RT-5 | redundant restatement | the same content is restated in adjacent sentences or paragraphs without new information, or near-duplicate wording repeats a statement | loci + the shared content | 05 |

Near-identical means identical after normalizing case, punctuation, whitespace, and minor function words. Two sentences that only share a technical term are not near-identical.

## Not hits

- Required technical repeats: endpoint names, group labels, anatomical and sequence names, abbreviations, units, standard formulae, table/figure citations, and reference citations.
- Fixed section headings, statement labels, and venue-required statements (ethics, funding, data availability) in their required places.
- Short fixed collocations, parallel sentence openings, and stock transitions covered by QCV-LEN-2 / QCV-REP-1; those stay style WARN, not QC-DUP.
- A paraphrased key-result summary in the Abstract or Conclusion. The check targets verbatim or near-verbatim duplicated text, not expected summary content.

## Procedure

1. Map the manuscript by section and paragraph (Abstract, each body section, legends, table notes). Normalize case, whitespace, punctuation, and tracked-change markup; then compare exact and near-exact matches and count occurrences.
2. For each hit, open a Word comment at each locus with prefix `QC-DUP`, author = executing seat name. Comment text is Chinese; suggested replacement or deletion text is English, and the comment names what to keep. Do not edit the body, do not Accept All, do not delete comments, and do not create files.
3. Where the repeated text is also a disclaimer / CYA / process-negation hit, AL-5 (`05_manuscript/qc/anti-leak-placeholders.md`) governs the comment and must carry suggested replacement text.
4. Where the repeated text restates a number already in a table or in Results, the number-restatement rules (QCV-NUM-3, QCV-NUM-4, QC-RULE) also apply; this standard flags the duplicated text itself.
5. If a rewrite cannot be named, report the loci and the duplicated unit without inventing replacement text.

**PASS:** every repeated unit is either fixed by the owner or carries a QC-DUP comment.
**FAIL:** repeated text found and left without a comment, or silently rewritten in the body → rollback **05**.
