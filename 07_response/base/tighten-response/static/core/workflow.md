# Workflow and output format

## Accepted inputs

This pack may receive a pasted editorial decision or revision invitation, an editor decision letter, reviewer comments, a previous reply draft, manuscript change notes, a tracked-change summary, line or page numbers, a figure, table, and supplement list, author notes in Chinese or English, the journal name and article type, the manuscript title, the author list, the manuscript ID, the original manuscript text or LaTeX source, a requested cover-letter or LaTeX output format, and journal or portal instructions about who can see each reply file.

If reviewer boundaries or comment splits are ambiguous, flag the ambiguity. Do not invent a reviewer structure.

## Decision-type gate and revision strategy

Settle the editorial decision before choosing a new package-level revision strategy or
drafting a complete response package. Local wording edits, audits of existing replies,
comment-level triage, and tone-only polish (`tone-polish`) can proceed with the decision type
marked unknown. They do not choose a Major or Minor package strategy, and they do not establish submission
readiness. `tone-polish` softens defensive wording in the supplied draft and does not
rebuild point-by-point structure (`revise` owns that). Load `07_response/base/tighten-response/references/tone_patterns.md`
and `references/polite_expressions.json`. If a suggested phrase conflicts with
`07_response/base/tighten-response/references/tone-and-stance.md`, keep the stance file.

1. Use an explicit label in the editor decision letter or revision invitation when one is supplied.
2. Normalize informal author wording such as `major review` and `minor review` to `Major Revision`
   and `Minor Revision` when the meaning is unambiguous.
3. If the requested work depends on the decision and it remains unclear, ask one concise question
   in the user's language and pause only that work. Continue inspection that does not depend on it:
   `这是 Major Revision（大修）还是 Minor Revision（小修）？如果决定信没有明确写，请把决定信发给我，我帮你判断。`
   English default: `Is this a Major Revision or a Minor Revision? If the decision letter does
   not state it clearly, please send it and I can help classify the decision.`
4. Do not infer the decision type from comment count, reviewer tone, requested workload, or the
   apparent severity of individual comments.

After the gate is resolved, use the matching default strategy:

| Decision type | Default revision strategy |
|---|---|
| `Major Revision` | Plan the work from the evidence. Put support for the central claim first, then experiments or analyses, methods and statistics, validation, figures, limitations, and any structural rewrite. Unresolved central evidence, or an integrity or compliance item, blocks finalization. Each reply explains the action and the evidence, and states a manuscript change only when the author has confirmed it. |
| `Minor Revision` | Use a bounded correction plan. Put precise wording, definitions, citations, reporting details, figure or table presentation, and local clarifications first. Keep replies short. Do not redesign the study or widen a claim unless an editor or reviewer request actually requires it. |

The decision label sets the package posture. It does not set the severity of every comment. A substantive
evidence, statistics, ethics, or data-integrity concern stays major or blocking even inside a
Minor Revision. Journal instructions and explicit editor directions override these defaults.

## Workflow

For a local edit or a bounded audit, apply only the item-level steps that matter, and return the
requested passage or findings with factual gaps flagged. The complete tracker, cover letter,
reviewer file set, and package readiness assessment apply when a package is requested.

1. Identify the task mode and whether the input is ready: `draft`, `audit`, `revise`, `triage-only`, `cover-letter`, `revision-package`, `latex-template`, `appeal-like`, or `tone-polish`.
2. If the input is a pasted journal email, extract the manuscript title, manuscript ID, journal, decision type, editor instructions, reviewer-report boundaries, required revision files, deadline, reviewer-visibility rules, and portal constraints before drafting.
3. Apply the decision-type gate to package-level work. If that work depends on an unknown decision, pause and ask the user. Do not draft a generic reply that treats Major and Minor Revision as the same. Continue local edits, audits of a visible draft, and comment-level triage that do not depend on the label.
4. When a package strategy is needed and the decision is known, select it and keep the severity of each item.
5. Extract editor instructions first and assign IDs such as `E.1`, then split reviewer comments with IDs such as `R1.1`, `R1.2`, and `R2.1`.
6. Classify each item by category, severity, action label, work status, required input, expected output, whether it blocks finalization, package readiness, and risk.
7. Create the internal or editor master strategy and tracker before drafting prose. It may record duplicates and conflicts across reviewers, but label it clearly as not reviewer-facing. If a comment ledger exists, map reply points to that ledger rather than inventing a parallel tracker.
8. Treat reviewer reports as mutually blind by default. For each reviewer, draft a standalone reply that contains only that reviewer's comments and the author replies to them. Use neutral local labels such as `Comment 1` in outward-facing files. Do not expose another reviewer's IDs, comments, recommendation, identity, reply wording, or conflicting request.
9. When reviewers repeat the same concern, answer it fully in every relevant reviewer file. When their requests conflict, reconcile the scientific and manuscript action in the master strategy, then explain the chosen revision independently to each reviewer, using only that reviewer's concern and the manuscript evidence.
10. When a reviewer asks about material that already existed in the submitted manuscript, use `CLARIFY_EXISTING` and treat the missed point as a presentation problem. Answer directly, and say that the original wording or placement did not make the point clear enough. Make or propose a small clarification only with author support, and cite the revised location only when that clarification is confirmed. Do not say that the reviewer should have seen it, or that it was already stated.
11. If explicit current journal or portal instructions require one combined response document, follow that submission requirement and flag who can then see it. Otherwise default to an editor or internal master plus separate reviewer files. Never treat the master tracker as reviewer-facing without saying so.
12. For `cover-letter` or `revision-package`, draft a short editor-facing cover letter that summarizes the confirmed revision scope and points to the point-by-point replies without repeating them.
13. Map each claimed change to a manuscript location, figure, table, supplement, citation, or explicit placeholder. Do not map a change the author has not confirmed as done. For every main-text edit, load `06_review/qc/forensic-consistency.md` (Layers 1 and 3) and `05_manuscript/qc/manuscript-local-qc.md`. Classify the result or explanation, and decide whether it belongs in the main text, caption, Methods or source data, supplement, or reply. Answer the reviewer fully in the letter, and keep the manuscript change to the shortest reader-facing text that preserves the central inference. Every addition triggers a deletion check across the affected paragraph. Prefer replacement or compression before appending.
14. If manuscript text is edited, create or instruct use of a backed-up manuscript copy and mark changed text in red. For LaTeX, use `\revised{...}` from `templates/revised-manuscript-redline.tex`. An existing `.docx` reply is edited with Track Changes.
15. If revised manuscript text is pasted after a reply, format it in italics, and only when that text is confirmed. For LaTeX reply files, use `\RevisedExcerpt{...}` from `templates/response-to-reviewers.tex`.
16. If the user requests LaTeX, create one filled copy of `templates/response-to-reviewers.tex` per reviewer, and use `templates/cover-letter.tex` and/or `templates/revised-manuscript-redline.tex` as needed. Keep visible placeholders for missing facts.
17. Mark a claimed change `VERIFIED_DONE` only after matching it to supplied revised manuscript text, analysis output, figure or table content, or another inspectable artifact. Treat an unsupported author report as `REPORTED_DONE_UNVERIFIED`.
18. Flag missing author input rather than filling in details.
19. Run QA for completeness, decision-strategy consistency, reviewer isolation, per-item status, blocking state, traceability, factuality, tone, unresolved risk, red-marked changes, italic revised excerpts, and visible LaTeX placeholders.
20. Derive package readiness from the item statuses and return one of: `ready_to_submit`, `draft_with_placeholders`, `needs_author_input`, or `blocked`.

## Output format

Unless the user asks for another format, return:

```text
Response strategy summary
- Decision type:
- Task mode:
- Overall posture:
- Major risks:
- Parsed email metadata:
- Suggested ordering:
- Package readiness:

Internal/editor master tracker (not reviewer-facing)
| ID | Reviewer concern | Type | Severity | Proposed action | Work status | Required input | Expected output | Blocks finalization? |
|---|---|---|---|---|---|---|---|---|

Reviewer-specific response files
- Reviewer 1: [standalone response containing Reviewer 1 comments only]
- Reviewer 2: [standalone response containing Reviewer 2 comments only]

Draft revision cover letter
[only when requested or when returning a revision package]

Marked manuscript changes
- [red-marked changed passages or path to marked backup copy]

LaTeX files
- cover letter: [path or template-filled text when requested]
- response to Reviewer 1: [path or template-filled text when requested]
- response to Reviewer 2: [path or template-filled text when requested]
- red-marked manuscript: [path or template-filled text when requested]

Manuscript change checklist
- [specific manuscript changes or placeholders]
- Main-text discipline audit: [result/explanation class; destination; appended,
  replaced, compressed, relocated, or deleted; before/after paragraph word count]

Missing information / risk flags
- [specific unresolved items or "None"]

中文核对 (Chinese check block)
- [when the user writes in Chinese; otherwise omit unless useful]
```
