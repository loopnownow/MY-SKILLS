---
name: "tighten-response"
domain: "07_response"
trigger: ["tighten-response", "回复精简", "anti-accretion", "nature-response", "语气软化", "tone polish", "礼貌回复", "response tone"]
outputs: ["skill_output"]
owner: "07_response/base/tighten-response/MODULE.md"
---


Tighten a revision reply, keep reviewers separate, and stop reviewer-driven growth of the main text.
Sibling of `revise`; principles also in `07_response/base/revise/references/external-principles.md`.

Contract only: this pack routes. Letter voice, opener templates, and resolution status are `07_response/advanced/response.md`; scores are `07_response/qc/`. Point-by-point structure stays `revise`.


# tighten-response — Router

## Routing protocol

For a new task, load the core and the matching resources below. On a follow-up, reuse guidance already loaded, and open another file only when the task needs it.

### 1. Load the manifest and the core layer

Read [manifest.yaml](manifest.yaml). Then read every file listed under `always_load`:

- `static/core/stance.md` — the purpose of the reply, the default stance, the red lines, and the order of publication sources used for every response job.
- `static/core/workflow.md` — accepted inputs, the revision-correspondence steps, and the output package format.

Editing an existing response letter, including `tone-polish`, uses Track Changes; see `07_response/advanced/response.md` Hard rules and `{RULES}\projects\manuscript-docx.md` (after §M1).

### 2. No content axis — identify mode and language inline

This pack does not switch among separate content bodies. Identify the variation when the task arrives:

- **task mode** — `draft` / `audit` / `revise` / `triage-only` / `cover-letter` / `revision-package` / `latex-template` / `appeal-like` / `tone-polish`.
- **decision type** — minor revision, major revision, revise-and-resubmit, transfer after review, or unclear.
- **user language** — if the user writes Chinese, also produce the 中文核对 (Chinese check) block.

A new package-level revision strategy, or a complete response package, needs the decision type.
Take it from the editor letter or the task context first. If it is still unclear, ask whether this
is a `Major Revision` or `Minor Revision`, and pause only the work that depends on that answer. A local wording
edit, an audit of an existing reply, or comment-level triage may proceed with the decision type marked
unknown. Do not infer the decision from how many comments there are, how sharp they sound, or how hard they are.

Use `references/intake-and-routing.md` to fix the task mode, the minimum inputs, and the readiness state before drafting. Route an appeal-like case separately. Do not draft an appeal as the default path.

For a local edit or a bounded audit, return the revised passage or the findings, plus the missing
facts that matter. Do not expand that job into a master tracker, a cover letter, or a complete revision package unless
it was requested. Use only the package steps needed for the requested output.

`tone-polish` changes tone only. Use it when the draft is already split into points and the job is to soften defensive, confrontational, dismissive, or harsh wording while keeping the author's scientific position. Do not rebuild point-by-point structure (that stays `revise`), and do not expand a local polish into a full package. The decision type may stay unknown. Load `references/tone_patterns.md` and `references/polite_expressions.json`. Optional mechanical pass: `{CODES}\tools\response-qc\tone_polish_main.py` (polish level `light` / `moderate` / `heavy`; response type `accept` / `partial` / `decline`). If a catalog phrase conflicts with `references/tone-and-stance.md`, follow tone-and-stance. The pass does not check scientific accuracy and can soften too far. The author confirms that the position is still clear, that specific changes are still named, and that no unconfirmed manuscript change is stated as done. Best for English.

### 3. Run the workflow

Follow `07_response/base/tighten-response/static/core/workflow.md`. If the user pasted a journal email, first take from it the manuscript metadata, decision type, editor instructions, reviewer reports, required files, deadline, and reviewer-visibility rules. Identify the mode and pass the decision-type gate. Apply the Major or Minor strategy without lowering the severity of an individual comment. Extract editor instructions (`E.1`), then reviewer comments (`R1.1`, `R2.1`) when they are present. Classify each item by the reply action and by a work status that is checked separately. Build the internal or editor master strategy and tracker. Draft a standalone reply for each mutually blind reviewer, containing only that reviewer's comments. When a reviewer missed material already in the manuscript, treat that as a clarity signal and clarify the presentation. Do not reply that the point was already stated. Draft a revision cover letter when one is required. Map every claimed change to a manuscript location or to an explicit placeholder, and only after the author has confirmed the change. When manuscript text is edited, mark the changed text in red on a backed-up copy. When revised manuscript text is quoted in the reply, put that quotation in italics. Flag missing author input. Run QA. Set package readiness from the per-item statuses and the blocking state.

Whenever a reply proposes or performs a main-text edit, also load
`06_review/qc/forensic-consistency.md` (Layers 1 and 3) / `05_manuscript/qc/manuscript-local-qc.md`. Answer the reviewer completely
in the letter, but keep the manuscript change to the shortest text the reader needs.
Prefer replacement or compression over appending, and move
non-central robustness or reconciliation detail to the supplement unless it changes the
central interpretation.

Never invent experiments, citations, line numbers, figure panels, supplementary items, editor instructions, or manuscript changes. Mark anything the author must supply as `AUTHOR_INPUT_NEEDED`. Do not write an internal source name into the reply.

### 4. Reach for references only when needed

Files under `references/` and `templates/` are opened when needed, not by default. Follow the `references.on_demand` table in the manifest. Use `references/comment-taxonomy.md` to classify comments, `references/action-mapping.md` for tracker fields, `references/tone-and-stance.md` for disagreement wording, `references/tone_patterns.md` plus `references/polite_expressions.json` for tone-only polish of an existing draft, `references/difficult-cases.md` for impossible experiments, conflicting reviewers, or appeal-like cases, `references/chinese-author-alignment.md` for Chinese author notes, `references/latex-templates.md` for `.tex` cover, response, or redline outputs, `06_review/qc/forensic-consistency.md` (Layers 1 and 3) / `05_manuscript/qc/manuscript-local-qc.md` for reviewer-driven manuscript additions and evidence relocation, `references/package-consistency-audit.md` whenever the manuscript is edited beside the letter or the package is about to be compiled and delivered, and `references/07-qa-checklist.md` before finalizing.

`07-qa-checklist.md` and `package-consistency-audit.md` both apply to a final package. The first asks whether the reply is complete, honest, and well toned. The second asks whether the marked manuscript, any clean copy the owner named, and the letter still agree after editing. For a LaTeX package, run `{CODES}\tools\response-qc\check_package_consistency.py` after the first complete draft, after every manuscript edit, and immediately before delivery. A manuscript edit can invalidate a quotation or a page reference in the letter, so run the audit again instead of treating it as a single final check.

Both scripts live in `{CODES}\tools\response-qc\` (with their `LICENSE_NOTE.txt`). Offline, stdlib only.

## Worked examples

`examples/` holds three synthetic cases. Read the matching one when needed. None of them override `references/tone-and-stance.md` or the rule against invention.

- `examples/conflicting-reviewers.md` — reviewers ask for incompatible claim strength. Shows editor-instruction priority, comment ids (`E.1` / `R1.1` / `R2.1`), and `SOFTEN_CLAIM` / `PARTIAL` per comment.
- `examples/major-revision-with-missing-evidence.md` — author notes are incomplete. Shows `needs_author_input` readiness, and how to decline an independent-cohort request without writing compliance that was not supplied.
- `examples/minor-revision.md` — small definition and legend fixes. Shows the package shape when line numbers are unavailable (`draft_with_placeholders`).
