# Response structure

## Contents

- [Default package](#default-package)
- [Response strategy summary](#response-strategy-summary)
- [Internal/editor comment-response tracker](#internaleditor-comment-response-tracker)
- [Reviewer-specific point-by-point letter anatomy](#reviewer-specific-point-by-point-letter-anatomy)
- [House letter habits](#house-letter-habits)
- [Revision cover letter anatomy](#revision-cover-letter-anatomy)
- [Marked manuscript changes](#marked-manuscript-changes)
- [LaTeX deliverables](#latex-deliverables)
- [Manuscript change checklist](#manuscript-change-checklist)
- [Missing information / risk flags](#missing-information--risk-flags)
- [Letter phrasing evidence (corpus, retrieval only)](#letter-phrasing-evidence-corpus-retrieval-only)


Use this file when drafting or auditing the output shape of a reviewer response package, a revision cover letter, marked manuscript changes, or a combined revision correspondence package. The point-by-point skeleton stays with `revise`. Letter voice stays with `07_response/advanced/response.md`.

## Default package

Return the reply in this order unless the user asks for another format:

1. Internal or editor response strategy summary, clearly marked as not reviewer-facing.
2. Internal or editor comment-response tracker, clearly marked as not reviewer-facing.
3. One standalone privacy-filtered point-by-point reply file per reviewer.
4. Draft revision cover letter when requested, or when returning a complete revision package.
5. Marked manuscript changes when the user asks to edit the manuscript.
6. LaTeX deliverables when requested.
7. Manuscript change checklist.
8. Missing information / risk flags.
9. Chinese confirmation notes when the user writes in Chinese.

Reviewer reports are mutually blind by default. The master summary and tracker may contain all
reviewers for author or editor coordination, but they must never be passed off as reviewer-facing
documents. If explicit current journal or submission-portal instructions require one combined
response file, follow that requirement and flag the resulting visibility constraint. Otherwise,
produce separate outward-facing files.

## Response strategy summary

Keep this short and readable for the editor:

```text
Response strategy summary
- Decision type: Major revision
- Task mode: draft
- Parsed email metadata: manuscript ID and deadline found; required files include response letter and marked manuscript
- Package readiness: draft_with_placeholders
- Overall posture: Cooperative, evidence-forward, non-defensive
- Major risks: missing validation results; unclear replicate definition
- Suggested package: editor master plus separate Reviewer 1 and Reviewer 2 responses
```

Decision types:

- `minor revision`
- `major revision`
- `revise-and-resubmit`
- `transfer after review`
- `appeal-like case` routed outside the default workflow
- `unclear` when not supplied. Ask before a decision-dependent package strategy or complete-package drafting, but continue local edits, audits of a visible draft, and comment-level triage

Task modes:

- `draft`
- `audit`
- `revise`
- `triage-only`
- `cover-letter`
- `revision-package`
- `latex-template`
- `appeal-like`
- `tone-polish` (existing draft only; does not rebuild letter structure)

Package readiness:

- `ready_to_submit`: no unresolved placeholders or missing facts remain, and every claimed completed change is verified.
- `draft_with_placeholders`: usable draft, but visible placeholders remain.
- `needs_author_input`: final text depends on facts the author has not supplied.
- `blocked`: a credible revision reply is blocked by ethics, compliance, data integrity, central evidence, or appeal-like routing.

## Internal/editor comment-response tracker

Use a compact table:

```markdown
| ID | Reviewer concern | Type | Severity | Proposed action | Work status | Required input | Expected output | Blocks finalization? |
|---|---|---|---|---|---|---|---|---|
| R1.1 | Missing validation cohort | Evidence / validation | Major | ACCEPT_ANALYSIS | TODO_ANALYSIS | Validation result and location | Results text plus validation table | Yes |
```

Keep reviewer concern text short in the tracker. Preserve the full wording in the letter.
Label the tracker `Internal/editor master (not reviewer-facing)`. It may record cross-reviewer
duplicates and conflicts because it is used for coordination and consistency checks.
Use `E.1`, `E.2`, and later editor IDs for editor instructions, and list them before reviewer comments.
When the input is a pasted editorial email, use the tracker to keep all extracted required
revision items, not only the reviewer comments.
Do not use `Work status` as a synonym for `Proposed action`. The former reports progress and verification, while the latter states the reply strategy.
If the table becomes too wide for the requested medium, keep the same fields in a per-item block rather than dropping status, expected output, or blocking state.

## Reviewer-specific point-by-point letter anatomy

Create one file per reviewer. Use neutral local numbering so the outward-facing file does not
leak the internal reviewer index or another reviewer's IDs. Follow an existing comment shell or venue template when one exists. Do not invent extra subheadings.

```markdown
Dear Reviewer,

Thank you for your comments. Our point-by-point responses follow.

## Comment 1

**Reviewer comment**
[Full reviewer comment preserved here.]

**Response**
Thank you for the comment. [Direct answer.]
If the author confirms a manuscript change, quote the revised sentence and name [section/page/line/figure].
If the change is not confirmed, mark it AUTHOR_INPUT_NEEDED.
[If pasting confirmed revised manuscript text, place it after the answer and format it in italics.]

**Revised manuscript text**
*[Paste confirmed revised manuscript text here.]*
```

Each reviewer-specific file must contain only that reviewer's comments and replies. It must not
mention another reviewer, quote another report, disclose another recommendation, use another
reviewer's IDs, or refer the reader to another reply file. If several reviewers raise the same
concern, repeat the complete answer in each relevant file. Keep the quoted comment verbatim.

## House letter habits

These sit beside the template above; they do not replace it.

- Aim for about 1.5–3 paragraphs per comment (a measured house baseline, not a quota copied from a specific paper).
- Keep a four-part skeleton visible: thanks → what was changed, with a location → the evidence → if nothing was changed, the reason. State a change only when the author has confirmed it.
- Tighten with three cuts: drop repeated thanks, drop restated reviewer text after the verbatim comment block, and drop a second copy of a limitation already written once.
- End the reply to a comment with one short concluding sentence (about 25 words or fewer).
- Do not merge two comments into one reply. Keep terminology consistent with the revised manuscript.
- A comment-level changelog may record `implemented` or `not implemented` plus a reason. "not implemented" without a reason is incomplete.
- Choose the opener by comment type: suggestion, inquiry, comment, or a real error. Do not use one thanks sentence on every point.
- Quote the new wording whenever a sentence was revised or a paragraph was added and the author confirmed it.

## Revision cover letter anatomy

Use the cover letter only when the user asks for it, the journal requires it, or the user asks for a complete revision package. Keep it shorter than the point-by-point reply.

```markdown
Dear [Editor name],

Thank you for considering our revised manuscript, "[Manuscript title]" ([Manuscript ID]).
We appreciate the editor's and reviewers' comments.

In this revision, we have [confirmed major revision action 1], [confirmed major revision action 2], and [confirmed major revision action 3].
These changes address the main concerns regarding [concern/theme 1], [concern/theme 2], and [concern/theme 3].

We provide a detailed point-by-point response to all editor and reviewer comments below / in the accompanying response document.
We hope that the revised manuscript is now acceptable for publication.

Sincerely,
[Corresponding author name]
on behalf of all authors
```

Do not use the cover letter to argue around unresolved reviewer concerns. If a major request remains unresolved, mention that the reply explains the limitation. Do not list a revision action the author has not confirmed. Use the series closing when it is known. When unsure, ask once whether to add the standard closing.

## Marked manuscript changes

When modifying manuscript text, work on a copy of the original manuscript and mark changed passages in red. For LaTeX manuscripts, wrap changed text in `\revised{...}` from `templates/revised-manuscript-redline.tex`. For non-LaTeX outputs, use a clear red-text convention appropriate to the target format. Keep a clean version separate from the marked copy only when the owner names one this turn (`{RULES}\projects\manuscript-docx.md` §M5). An existing `.docx` reply is edited with Track Changes.

In the reply, after the direct answer, paste the confirmed revised manuscript text in italics. In LaTeX reply files, use `\RevisedExcerpt{...}`.

## LaTeX deliverables

When the user asks for LaTeX, use the templates in `templates/`:

- `templates/cover-letter.tex` for revision cover letters.
- `templates/response-to-reviewers.tex` for point-by-point replies.
- `templates/revised-manuscript-redline.tex` for a red-marked manuscript-copy skeleton.

Fill one copy of `templates/response-to-reviewers.tex` per reviewer. Never place multiple mutually
blind reviewer reports into the same outward-facing `.tex` file.

Keep visible placeholders for an unknown manuscript ID, editor name, line numbers, figure panels, dates, or author information. Do not hide missing facts in comments.

## Manuscript change checklist

List manuscript actions, not polite intentions:

```text
Manuscript change checklist
- R1.1: Add validation result summary to Results and cite Fig. 5.
- R1.2: Clarify replicate definition in Methods.
- R2.1: Soften causal claim in Abstract and Discussion.
```

The checklist uses master IDs and therefore belongs in the internal or editor package, not in a
reviewer-facing file. Mark an item as done only when the author confirms it and an inspectable artifact supports it.

## Missing information / risk flags

Use specific requests:

```text
Missing information / risk flags
- R1.1: Need validation result direction and effect/performance summary before final wording.
- R1.2: Need test name, replicate unit, sample size, and correction method.
- R2.1: No line numbers supplied; using section names for now.
```

## Letter phrasing evidence (corpus, retrieval only)

Reply-phrase counts from the lab's flattened response letters (11 letters) are retrieval
candidates, not a required style:

| Opening | Occurrences |
|---|---|
| `We have` | 25 |
| `Thank you` | 24 |
| `We appreciate` | 10 |
| `We thank` | 9 |

- Locator pattern: state the action, then the section name and line, for example
  *"We have clarified it in the text (Methods-Inclusion and Exclusion Criteria, line 8)."* Use past tense only for a change already confirmed.
- Keep source layers separate: flattened replies, tracked revision deltas (deleted vs
  inserted wording), and reviewer sentences are three different corpora. A single claim cites one layer only.
- A fragment overview row (a frequent reply sentence) is **context-only**. It shows what
  was written, never what should be written. Wording criteria come from the manuscript
  vocabulary rules, and a frequency count is not evidence of acceptance.
- Quote literals case-sensitively. `Thank you` and `thank you` are different strings when
  the letter is checked against the corpus.
