# Word edit and delivery (base)

Ownership: see `00_orchestrator/references/ownership-contract.md`.

## Comment ledger preflight

If `{project}\ref\review\comment-ledger.xlsx` exists, read it before commenting or landing Track Changes. Follow `{RULES}\projects\project-ref-layout.md` 「审稿意见台账（comment-ledger）」 (idempotent; no second same-meaning comment; contradictions not decided by the agent; `不改` / `已改` handling as in that contract). Update the ledger when library edits land; record Word state in its `word_state` field; do not treat Word Resolve/clear as ledger close.

## Revisions

- Manuscript body revisions are landed by **Aitee (05)**. Lee (06) defaults to comments only and does not revise the body. Decidable issues become TC-fix comments for Aitee. Undecidable / missing facts: Chinese reason, then one English line starting with `Suggested ...` (or equivalent Suggested wording), and/or suggested literature (Victor supplies literature). Comment language for every Word comment, not only undecidable items, follows `peer-review/references/comment-delivery.md` §0.1. Lee does not land manuscript edits; after the user chooses, Aitee applies Track Changes to the body.
- The revision modes below are how **Aitee lands edits**, not Lee's default for rewriting the paper.
- Every change to a `.docx` uses **Track Changes**.
- When modifying, polishing, or revising the manuscript for a reviewer response, changes made from reviewer comments or annotation comments use **Track Changes**. The revision author is the executing seat display name. Apply what can be applied with Track Changes. If an item cannot be changed, do not alter the body: leave an unresolved Word comment at that locus and give the suggested revised wording. Items still waiting for the owner stay pending and are not changed unilaterally. QC-only stays detect-and-comment and does not edit the body.
- **Prove it before delivering.** `python {CODES}\tools\office\validate.py <edited.docx> --original <pre-edit.docx> --author <executing-seat-name>` must exit `0`. Exit `1` means a span was overwritten without a revision; redo it. For a pre-existing `comments.xml` paraId ID-constraint error, use the Known comment-ID issue in `06_review/base/track-changes/MODULE.md`; it is not a silent-overwrite finding. Mechanics → `06_review/base/track-changes/` (fine id `track-changes`).

## Revision grain

- Edit by **word** or **sentence**; **forbid** wholesale overwrite of whole paragraphs/sections.
- Existing `.docx` always lands text under **Track Changes**; forbid silent plain-text overwrite of a `-copy` shell.
- **User hand-edits win (Word only).** If the current sentence differs from what the agent last wrote, treat it as a user edit. To touch that span again, ask the user first; do not silently revert. This does **not** apply to HTML, PDF, or scripts.
- Unclear spots: **comment (author = executing seat name)** or ask the user first; no silent direct edits; no unilateral Accept/Reject of revisions.
- **Keep front-matter already in the file:** if corresponding author, funding, ethics (Date/NO), affiliations, etc. are already present, **forbid** overwriting with lab default/template sentences; change only when the user names them. Missing items -> ask via comment; do not fill defaults.

## Files

- **Prefer not creating new files**; revise the existing final the user named.
- **Avoid intermediate files**; if unavoidable, move them into `{DEL}` after the task.
- Do not make backup copies unless the user asks.
- After Aitee applies Track Changes, or after Lee comments-only review of Word, append a record to that project's **`ref/manuscript-revision.md`** (date, file, revised / review-only / untouched / open). Later rounds must not re-polish or re-review already recorded spans unless upstream numbers changed, the user named them, or open comments remain.

## Comments after revision

- After revisions that address **reviewer/annotation** comments are finished, mark each addressed comment with Word's **Resolve / 解决** mark. Do not delete the comment. **QC comments from the just-finished QC pass stay unresolved by default** (`{RULES}\core\execution.md` §4); only CC's explicit cleanup authorization may resolve them, recorded as `word_state` in the comment-ledger.
- Unaddressed or still-pending comments (`待裁断`) stay unresolved.
- This is about comments. It is not Accept/Reject of Track Changes.

## Language and layout

- Journal envelope: **English**. Owner-facing summary / internal notes / QC: **Chinese**.
- Word comment text is **Chinese**; suggested content inside the comment is **English** (`peer-review/references/comment-delivery.md` §0.1).
- **Forbid unilateral Word/PDF format changes.** Unless the owner names formatting this turn, revising an existing `.docx`/`.pdf` changes text only (Track Changes / comments). Do not change styles, font, size, alignment, indent, space before/after paragraph, space before/after text, line spacing, text direction, sections, margins, table geometry, or special format. Keep user hand-edited format too.
- **Unified body typography** (manuscript, review shell, response letter): Times New Roman, 12 pt, 1.5 line spacing, space before/after paragraph 0, space before/after text 0, justified, left-to-right, **special format: none**. Structure detail: `05_manuscript/advanced/Aitor-format.md`.
- New paragraphs that must carry format (user-named layout, or blank new draft): same unified typography; do not invent another style.

## Handoff

- Condensed review items → Word comments on the manuscript locus (the original text); see `peer-review/references/comment-delivery.md` §0.2.
- Localization rules: `peer-review/references/comment-delivery.md` section 0.1.
- Source tags and Chinese reasons: `peer-review/references/comment-delivery.md` section 0.1 (comment lead-in; this file does not copy the rule body).
- This-round new or changed citations: one `[cite-src]` comment on each affected major heading (`05_manuscript/base/write-paper/references/heading-source-comment.md`). Aitee lands those comments on the manuscript. If the review report itself newly cites literature, Lee comments that report's major heading. Do not mix with comments aimed at the manuscript.
