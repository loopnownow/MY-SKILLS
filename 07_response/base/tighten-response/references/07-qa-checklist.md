# QA checklist

## Contents

- [Completeness](#completeness)
- [Status calibration](#status-calibration)
- [Traceability](#traceability)
- [Revision formatting](#revision-formatting)
- [Reviewer isolation](#reviewer-isolation)
- [Factuality](#factuality)
- [Tone](#tone)
- [Actionability](#actionability)
- [Final output gate](#final-output-gate)
- [Readiness gate](#readiness-gate)


Use this checklist before finalizing a response package, or when auditing an existing draft.

## Completeness

- Every reviewer comment has a stable ID.
- Every ID has a reply or an explicit unresolved flag.
- Every reviewer or editor comment of the round appears in the reply set with its full original text. A summary or a "see other Response file" pointer does not replace that text.
- No reviewer comment is paraphrased, rewritten, translated, or silently fixed.
- Author reply text under each reply to an editor or reviewer comment is **blue** (standard Word blue, RGB 0,0,255 or theme `Blue`). Quoted comments stay black.
- A repeated concern is answered fully in every relevant reviewer-specific reply rather than cross-referenced across reviewers.
- No major concern is answered only with thanks.
- Editor-specific instructions are addressed before reviewer comments when they are supplied.
- Every editor or reviewer item has an action, work status, required input, expected output, and finalization-blocking state.

## Status calibration

- `VERIFIED_DONE` is supported by an inspectable revised manuscript passage, result, figure or table, repository record, approval, or equivalent supplied artifact.
- An author statement without the corresponding artifact is `REPORTED_DONE_UNVERIFIED`.
- A drafted reply paragraph alone never proves that a manuscript change, analysis, or experiment was completed.
- `NOT_FEASIBLE` includes a scientific, ethical, scope, or data-based rationale and an appropriate alternative such as claim moderation or a limitation.
- `PROPOSED_DISAGREEMENT` includes evidence and awaits author confirmation. It is not silently treated as an approved final reply.
- Required inputs and expected outputs are concrete enough for the author to act on and verify.
- `Blocks finalization?` agrees with severity, missing evidence, and package readiness.
- The reply does not claim a manuscript change the author has not confirmed.

## Traceability

- Every claimed revision has a manuscript location or a visible placeholder.
- Every new figure, table, panel, supplement, or citation is named only if it was supplied.
- Every new experiment or analysis has enough supplied description to be credible.
- Line numbers are not invented. Use section names if line numbers are unavailable.
- Reviewer comments and reply IDs match throughout the tracker, the letter, and the checklist.
- A confirmed revised sentence is quoted in the reply, and its location is named.

## Revision formatting

- If manuscript text is edited, the changed text is marked in red on a backed-up copy of the original manuscript. A clean copy is kept separate only when the owner names one this turn.
- In a LaTeX marked manuscript, changed text uses `\revised{...}` or an equivalent visible red-text macro.
- If revised manuscript text is pasted into the reply after the answer, that pasted text is italic.
- In a LaTeX reply, a pasted revised manuscript excerpt uses `\RevisedExcerpt{...}` or another visible italic excerpt style.
- One LaTeX or print-oriented reply file is created per mutually blind reviewer unless explicit journal instructions require a combined file.
- A cover letter summarizes the revision for the editor and does not replace the point-by-point reply. That point skeleton stays with `revise`.
- An existing `.docx` reply is edited with Track Changes.

## Reviewer isolation

- The internal or editor master is clearly labelled as not reviewer-facing.
- Each reviewer-facing file contains only one reviewer's comments and the author replies to those comments.
- Reviewer-facing files use neutral local numbering such as `Comment 1` and contain no IDs belonging to another reviewer.
- No reviewer-facing text says "as another reviewer noted", "see our response to Reviewer 2", "the other reviewer requested", or equivalent wording.
- A repeated concern receives a complete standalone answer in each relevant reviewer-specific file.
- Conflicting requests are reconciled in the internal or editor strategy, then explained independently to each reviewer without revealing the conflict or the other request.
- Reviewer recommendations, identities, and confidential remarks are never copied into another reviewer's reply.
- All reviewer-specific replies describe manuscript changes consistently.
- Explicit journal or portal visibility instructions are followed, and any forced combined-file constraint is flagged.

## Factuality

- No invented data.
- No invented p-values, confidence intervals, effect sizes, sample sizes, or replicate counts.
- No invented DOI, citation metadata, accession number, repository record, or figure panel.
- No invented reviewer identity or editor instruction.
- No unsupported claim that an experiment, analysis, or manuscript revision was performed.
- An unsupported claim is softened or flagged.

## Tone

- No em dash, and no avoidable colon, is used as a routine sentence connector (en dash allowed in numeric ranges, Unicode minus U+2212 also allowed for signed numbers, ASCII hyphen also fine). Source-faithful
  reviewer quotations and required identifiers or syntax are unchanged. The reply body does not use a semicolon (`;` or `；`) or a slash (`/` or `／`) joining two words (hard ban); a reviewer or editor comment quoted verbatim is excepted, and its original semicolons and slashes stay unchanged. Rule home `{RULES}\core\execution.md` §5 「标点」.
- No accusation of reviewer incompetence, bias, or misunderstanding, unless the user is explicitly preparing an appeal and supplies evidence.
- No excessive apology.
- No repetitive empty thanks.
- Disagreement is evidence-based and narrow.
- Study limitations are acknowledged cleanly.
- Time, money, convenience, or ability is not the primary stated reason for not doing requested work.
- A missed existing passage is treated as a clarity or visibility problem, not as a reviewer failure.
- No reply says "we already stated this", "this was already explained", "as clearly described", or an equivalent rebuke.
- When existing material answers the concern, the reply gives a direct answer, a supported clarification, and the final manuscript location or a visible placeholder. Name the revised location only when the clarification is confirmed.
- A tone-only pass (`tone-polish`) keeps the scientific position and the existing point structure. Phrase catalog: `tone_patterns.md` / `polite_expressions.json`. Stance conflicts defer to `tone-and-stance.md`. The pass does not prove the science is right.
- Do not open a resolved item with `We agree that…`.

## Actionability

- Missing author inputs are concrete.
- High-risk and blocking items appear before the final letter or in a visible risk section.
- The manuscript change checklist tells the author which section, figure, table, supplement, or claim needs attention.
- A partial reply states what was addressed and what remains unresolved.

## Final output gate

Before returning final text, ask:

- Can an editor verify every reply against a manuscript change, supplied evidence, or an explicit limitation?
- Would the reply remain professional if it were included in a transparent peer-review file?
- Are all placeholders visible enough that the author cannot accidentally submit fabricated compliance?
- Is the package readiness honestly labelled as `ready_to_submit`, `draft_with_placeholders`, `needs_author_input`, or `blocked`?
- If any item is `draft_with_placeholders`, `needs_author_input`, or `blocked`, the package must not be labelled `ready_to_submit`.
- Does every `VERIFIED_DONE` item cite its verification evidence?
- Has each reviewer-facing deliverable passed the isolation checks without relying on another reviewer's reply?
- Does `ready_to_submit` have no blocking item, no unresolved placeholder, and no claimed change left at `REPORTED_DONE_UNVERIFIED` or `TODO_*`?

## Readiness gate

Use these labels consistently:

- `ready_to_submit`: all comments are answered, no item blocks finalization, every claimed completed change is verified against supplied evidence, and no placeholder remains.
- `draft_with_placeholders`: draft text exists, but visible placeholders or missing locations remain.
- `needs_author_input`: the author must provide facts before final reply wording is credible.
- `blocked`: a compliance, integrity, central-evidence, or appeal-like issue prevents normal final reply drafting.
