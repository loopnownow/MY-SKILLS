# `tighten-response` Skill

[Chinese notes / README](../README.md)

`tighten-response` tightens, audits, and revises revision correspondence, including mutually isolated point-by-point reviewer replies, revision cover letters, red-marked manuscript excerpts, and editable LaTeX templates. The point-by-point skeleton stays with `revise`.

## What To Use It For

- Read editor decision letters, revision emails, and reviewer reports.
- Confirm whether the decision is Major Revision or Minor Revision before applying the matching revision strategy.
- Split comments into stable IDs such as `E.1`, `R1.1`, and `R2.3`.
- Treat different reviewers as mutually blind by default. Keep a master tracker internally, and give each reviewer a standalone reply that reveals no other reviewer's comments, IDs, recommendation, or reply text.
- Answer a repeated concern fully for each reviewer. Reconcile conflicting requests only in the internal or editor master, without telling one reviewer what another requested.
- For each comment, record the reply strategy, the manuscript-change action, and the evidence still needed.
- Track the reply action, the task progress, and the package readiness separately, and require inspectable evidence before work is marked done.
- Draft restrained English point-by-point replies and cover letters in the lab letter voice. Do not state a manuscript change the author has not confirmed.
- Audit a draft reply for a missed point, a defensive tone, an unsupported claim, and a missing location.
- When a reviewer misses material already in the manuscript, treat it as a clarity problem and improve the presentation. Do not reply that it was already stated.
- Answer the reviewer fully in the letter, and keep manuscript changes to what readers need for the central inference. Every new main-text sentence is checked for replacement, compression, deletion, or a move to the supplement, so the revision does not grow by accretion.
- Check a LaTeX revision package for quotation drift, a mismatch between comment and reply counts, and drift between a clean copy the owner named and the marked manuscript.

## Typical Requests

- "Here is the editor email and reviewer comments; generate a point-by-point response framework."
- "Turn my Chinese revision notes into English reviewer responses."
- "Check whether this rebuttal misses anything, sounds too strong, or lacks evidence."

## What You Need To Provide

- The editor decision letter, reviewer comments, revision requirements, or an existing reply draft.
- If the decision letter does not state it, whether this is a Major Revision or a Minor Revision.
- Completed or planned experiments, analyses, figures, line numbers, and manuscript-change locations.
- The target journal, manuscript ID, title, and required submission files.

## Outputs

- A response strategy summary.
- Separate point-by-point replies for each reviewer, a revision cover letter, or a LaTeX response package.
- An author or editor master tracker clearly labelled as not reviewer-facing.
- A manuscript-change checklist, a missing-information checklist, and risk notes.
- A per-item tracker with work status, required input, expected output, and whether the item blocks finalization.
- Optional red-marked manuscript excerpts. Manuscript text must come from the author.
- A mechanical package-consistency report. Compiled page locations, colors, citations, and references still need a final PDF check.

## Boundaries

- This pack does not invent experiments, analyses, line numbers, figures, statistical results, or editor requirements.
- It does not use cross-reviewer phrases such as "another reviewer also noted" or "see our response to Reviewer 2" in a reviewer-facing reply.
- It does not rebuke reviewers with "we already stated this". It answers directly, clarifies the presentation, and names the revised location only when that clarification is confirmed.
- It does not turn the main text into a pre-emptive reviewer reply, or keep appending non-central robustness and reconciliation prose to Results.
- Tone-only softening of an existing draft is mode `tone-polish` in this pack. It does not rebuild point-by-point structure (`revise` owns that) and does not verify scientific accuracy. If a tone phrase conflicts with `tone-and-stance.md`, tone-and-stance wins.
- Information that needs author confirmation is marked in Chinese rather than written as fact.
- For pre-submission simulated review, use `simulate-reviewers`.

## Related Skills

- `simulate-reviewers`: simulate reviewer comments before submission.
- `07_response/advanced/response.md`: letter voice for the response and the cover letter. Manuscript prose stays in `05_manuscript`.
- Statistical reviewer comments are checked against the official results. Formal statistics stay in `02_data-processing`.
- `verify-refs`: verify reference-error comments.
