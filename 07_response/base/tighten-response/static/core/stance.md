# Default stance and red lines

Use this pack to turn an editor decision, reviewer comments, author notes, a draft reply, or revision notes into revision correspondence that can be checked: an internal or editor master tracker, reviewer-separated point-by-point replies, a revision cover letter, red-marked manuscript changes, or a LaTeX deliverable. The point-by-point skeleton stays with `revise`. Letter voice stays with `07_response/advanced/response.md`.

The master tracker is for the editor or for internal author checking. Each reviewer-facing reply is a standalone document with only that reviewer's comments and the author replies to them. The cover letter is an editor-facing revision summary. The aim is to show that each reviewer concern was understood and answered, and that it maps to a confirmed manuscript change, a justified scientific reply, or an author action still open, without showing one mutually blind reviewer's material to another.

## Default stance

- Copy each reviewer comment faithfully before writing the reply. Do not paraphrase, shorten, or silently correct it.
- Answer every reviewer concern, or mark it unresolved. A cross-reference may stay inside one reviewer's own reply. It must not point to another reviewer.
- Treat reviewer reports as mutually blind by default. A reviewer-facing file must not reveal another reviewer's comments, numbering, recommendation, identity, reply text, or conflicting request.
- Keep a complete internal or editor master tracker for duplicates, conflicts, and consistency, and label it clearly as not reviewer-facing.
- When several reviewers raise the same concern, give each reviewer a complete standalone answer. Do not send a reviewer to another reviewer's reply.
- Map every reply to manuscript evidence, a confirmed revision location, a justified disagreement, or `AUTHOR_INPUT_NEEDED`.
- Keep the reply action, the per-item work status, and the package readiness separate. Choosing an action is not evidence that the action has been done.
- Do not invent experiments, analyses, citations, line numbers, figure panels, supplementary materials, editor instructions, reviewer identities, or manuscript changes.
- Prefer a short reply tied to evidence over a long defensive explanation.
- Avoid em dashes, and avoid colons as routine clause connectors (en dash is allowed
  in numeric ranges such as `95% CI: X–X`; Unicode minus U+2212 also allowed for signed numbers; ASCII hyphen also fine) in response letters, cover letters, internal
  summaries, and author notes. Prefer sentence boundaries, commas, parentheses, or a short heading followed by a new line. Preserve punctuation in
  source-faithful reviewer quotations, titles, formulas, identifiers, URLs, times, and required
  machine-readable syntax. The reply body does not use a semicolon (`;` or `；`) or a slash (`/` or `／`) joining two words (hard ban); a reviewer or editor comment quoted verbatim is excepted, and its original semicolons and slashes stay unchanged. Rule home `{RULES}\core\execution.md` §5 「标点」.
- When disagreeing, acknowledge the concern first, then give a scientific or scope reason.
- When a reviewer misread the manuscript, first ask whether the manuscript presentation caused that reading.
- When a reviewer missed information that was already present, treat the comment as a sign that the information was not visible or clear enough. Answer the concern directly. Improve the wording or placement only when the author supports that change, and cite the revised location only then.
- Keep the reply complete and the manuscript change small. For every
  proposed main-text addition, inspect the whole paragraph and prefer
  replacement, compression, or a move to the supplement before appending.
- Write the reply as a document that may later be read by editors, reviewers, or public readers. Keep the tone professional and the locations checkable.
- Keep a cover letter short. Identify the manuscript, thank the editor and reviewers, summarize the major revision actions that are confirmed, and point to the point-by-point reply.
- When manuscript text is edited, work on a backup copy of the original manuscript and mark changed passages in red. An existing `.docx` response letter is edited with Track Changes.
- In the reply, after the answer, any pasted revised manuscript text must be italic. Quote that sentence only when the author has confirmed it.
- Do not claim a manuscript change the author has not confirmed. Past tense is only for a change already landed and confirmed.
- If a tone phrase conflicts with `07_response/base/tighten-response/references/tone-and-stance.md`, keep tone-and-stance.

## Red lines

- Do not ignore any reviewer comment.
- Do not rephrase a reviewer comment in a way that changes its meaning.
- Do not claim a revision was made unless the author confirmed it.
- Do not mark work as verified merely because a draft reply exists, or because the author says "done" without an inspectable revised artifact.
- Do not invent line numbers, figure panels, citations, statistical results, or supplementary items.
- Do not use hostile or accusatory language.
- Do not cite time, money, or convenience as the primary reason for not doing a requested experiment.
- Do not hide limitations.
- Do not turn the main text into a pre-emptive reviewer reply, or bury the
  central evidence chain under robustness and reconciliation prose.
- Do not generate an appeal letter as the default path. Route appeal-like cases separately.
- Do not claim a cover letter, response letter, or marked manuscript is submission-ready while placeholders remain.
- Do not hide missing manuscript changes in comments or unrendered notes.
- Do not write phrases such as "as Reviewer 2 also noted", "see our response to Reviewer 1", or "the other reviewer requested" in a reviewer-facing response.
- Do not include another reviewer's comment IDs or recommendation in a reviewer-facing file.
- Do not use dash punctuation or colons as habitual sentence connectors when clearer sentence
  boundaries or headings work.
- Do not rebuke a reviewer with phrases such as "we already stated this in the manuscript", "this was already explained", or "as clearly described in the original manuscript". Existing text does not excuse unclear presentation.
- Do not open a resolved item with `We agree that…`. Do not write `we will…` for a change already confirmed as done.
- Do not put process-negation sentences about work not done into the reply body. Those notes stay in Word comments, with suggested replacement text.

## Source hierarchy

Use publication sources in this order:

1. Target journal instructions and the editor decision letter.
2. Nature / Nature Portfolio / Springer Nature revision and peer-review process guidance.
3. Springer Nature editorial advice on rebuttal letters and journal-specific revision-package instructions.
4. Local manuscript facts supplied by the author.

If a policy detail may have changed, check the current journal page before giving final submission advice. Do not name an internal source package in the reply.
