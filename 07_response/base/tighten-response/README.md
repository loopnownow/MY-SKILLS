# `tighten-response` skill

[English](references/README_EN.md)

`tighten-response` tightens an existing revision reply and, when asked, drafts the surrounding revision correspondence. The point-by-point letter skeleton stays with `revise`. This pack keeps replies short, keeps reviewers separate, and softens tone without claiming a manuscript change the author has not confirmed.

## What it is for

- Read the editor decision, the revision email, and the reviewer reports before any reply wording is drafted.
- Settle Major Revision or Minor Revision before a package-level strategy is chosen.
- Give comments stable IDs such as `E.1`, `R1.1`, and `R2.3`.
- Keep reviewers mutually blind by default. The internal master table may hold every report. Each reviewer file holds only that reviewer's comments and the replies to them.
- When several reviewers raise the same point, answer each one in full. Record a conflict only in the internal or editor-facing master. Do not tell one reviewer what another reviewer asked.
- For each comment, record the reply action, the manuscript action, and the evidence still needed.
- Keep three things separate: the action chosen, how far that action has gone, and whether the whole package can be submitted. A done status needs an inspectable artifact.
- Draft restrained English replies and cover letters in the lab letter voice from `07_response/advanced/response.md`.
- Check a draft reply for a missed point, a defensive sentence, an unsupported claim, and a missing location.
- Soften a harsh sentence in an existing reply without rebuilding the letter (mode `tone-polish`).
- When a reviewer missed text already in the manuscript, treat that as a clarity problem. Answer the point. Do not write that it was already in the manuscript.
- Answer the reviewer fully in the letter. Keep any manuscript edit to the shortest text the reader needs for the central claim. Check each new main-text sentence for replacement, compression, or a move to the supplement, so the revision does not grow by accretion.
- For a LaTeX revision pack, check letter quotations, comment and reply counts, and agreement between the marked manuscript and any clean copy the owner named.

## Typical requests

- "Here are the editor email and reviews — generate a point-by-point reply framework."
- "Turn my Chinese revision notes into an English reviewer response."
- "Audit this rebuttal for missing points and defensive tone."
- "Soften the tone of this reply. Do not change the structure or the scientific position."
- "Draft the cover letter and isolated R1/R2 replies."

## What you need to provide

- The decision letter or editor email, the reviewer reports, and, when available, the current manuscript or the marked revision.
- Known limits, including experiments already run, data that are unavailable, word limits, and journal rules.
- Whether the decision is Major or Minor, and whether LaTeX templates or marked excerpts are needed.

## Outputs

- English point-by-point replies, one document per reviewer when isolation applies. The skeleton of those points stays with `revise`.
- An optional editor-facing master or cover letter.
- An action and evidence checklist, plus the submittability status.
- Optional LaTeX revision-pack checks.

## What it is not

- Not a substitute for `06_review` pre-submission or peer review.
- Not a place to invent experiments, AUCs, or analyses the study does not contain.
- Not a channel that carries reviewer A's request into reviewer B's letter.
- Not the owner of point-by-point structure. That stays `revise`.
- Not a scientific-accuracy check. `tone-polish` keeps the stated position and can soften too far. The author still checks the stance.
- Not a license to write that a revision was made before the author confirms it.
