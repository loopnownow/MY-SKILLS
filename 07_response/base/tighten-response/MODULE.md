---
name: "tighten-response"
domain: "07_response"
trigger: ["tighten-response", "回复精简", "anti-accretion", "nature-response", "语气软化", "tone polish", "礼貌回复", "response tone"]
outputs: ["skill_output"]
owner: "07_response/base/tighten-response/MODULE.md"
---


Reviewer-blind response drafting + anti-accretion tightening.
Source: Nature `skills/nature-response/` (Apache-2.0).
Sibling of `revise`; principles also in `07_response/base/revise/references/external-principles.md`.

Contract only: this pack routes. Letter voice, opener templates, and resolution status are `07_response/advanced/response.md`; scores are `07_response/qc/`.

> **Source**: [https://github.com/Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills)


# Nature Reviewer Response — Router

## Routing protocol

For a new task, load the core and matching resources below. Reuse already loaded guidance on follow-ups; load more only when the task needs it.

### 1. Load the manifest and the core layer

Read [manifest.yaml](manifest.yaml). Then read every file listed under `always_load`:

- `static/core/stance.md` — the editor-facing purpose, the default stance, the red lines, and the source hierarchy that apply to every response job.
- `static/core/workflow.md` — accepted inputs, the revision correspondence workflow, and the output package format.

Editing an existing response letter, including `tone-polish`, uses Track Changes; see `07_response/advanced/response.md` Hard rules and `{RULES}\projects\manuscript-docx.md` (after §M1).

### 2. No content axis — identify mode and language inline

Unlike nature-writing or nature-figure, nature-response has no fragment axis. Its variation is identified at runtime, not by loading different content bodies:

- **task mode** — `draft` / `audit` / `revise` / `triage-only` / `cover-letter` / `revision-package` / `latex-template` / `appeal-like` / `tone-polish`.
- **decision type** — minor revision, major revision, revise-and-resubmit, transfer after review, or unclear.
- **user language** — if the user writes Chinese, also produce the 中文核对 (Chinese check) block.

Decision type is required for a new package-level revision strategy or complete response package.
First extract it from the editor letter or task context. If it remains unclear, ask whether this
is a `Major Revision` or `Minor Revision` and pause only decision-dependent work. A local wording
edit, audit of an existing reply, or comment-level triage may proceed with decision type marked
unknown. Do not infer the decision from the number, tone, or difficulty of reviewer comments.

Use `references/intake-and-routing.md` to fix the task mode, minimum inputs, and readiness state before drafting. Route appeal-like cases separately; do not draft an appeal as the default path.

For a local edit or bounded audit, return the revised passage or findings and relevant missing
facts. Do not expand it into a master tracker, cover letter, or complete revision package unless
requested. Apply the package workflow below only to the parts needed for the requested output.

`tone-polish` is tone-only. Use it when the draft is already structured and the job is to soften defensive, confrontational, dismissive, or harsh phrasing while keeping the author's scientific position. Do not rebuild point-by-point structure (that stays `revise`) and do not expand a local polish into a full package. Decision type may stay unknown. Load `references/tone_patterns.md` and `references/polite_expressions.json`. Optional mechanical pass: `{CODES}\tools\response-qc\tone_polish_main.py` (polish level `light` / `moderate` / `heavy`; response type `accept` / `partial` / `decline`). If a catalog phrase conflicts with `references/tone-and-stance.md`, follow tone-and-stance. The pass does not check scientific accuracy and can over-soften; the author confirms the position is still clear and that specific changes are still named. Best for English. See `LICENSE_NOTE.txt` for upstream license attribution.

### 3. Run the workflow

Follow the workflow in `07_response/base/tighten-response/static/core/workflow.md`: if the user pasted a journal email, first parse manuscript metadata, decision type, editor instructions, reviewer reports, required files, deadlines, and reviewer-visibility rules from the email; identify mode and pass the decision-type gate; apply the Major- or Minor-Revision strategy without downgrading the severity of individual comments; extract editor instructions (IDs `E.1`) then reviewer comments (`R1.1`, `R2.1`) when present; classify each item by response action and independently verified work status; build an internal/editor master strategy and tracker; draft a standalone privacy-filtered response for each mutually blind reviewer; when a reviewer missed material already present in the manuscript, treat that as a clarity signal and revise the presentation instead of replying that the point was already stated; draft a revision cover letter when required; map every claimed change to a manuscript location or explicit placeholder; mark changed manuscript text in red on a backed-up copy when editing; format quoted revised manuscript text in the response letter in italics; flag missing author input; run QA; and derive package readiness from the per-item statuses and blocking state.

Whenever a response proposes or performs a manuscript main-text edit, also load
`06_review/qc/forensic-consistency.md` (Layers 1 and 3) / `05_manuscript/qc/manuscript-local-qc.md` (upstream the upstream nature-skills main-text-discipline note (not vendored), not vendored here). Answer the reviewer completely
in the letter, but keep the manuscript change to the shortest text needed for
the reader. Prefer replacement or compression over appending, and route
non-central robustness or reconciliation detail to SI unless it changes the
central interpretation.

Never invent experiments, citations, line numbers, figure panels, supplementary items, editor instructions, or manuscript changes. Mark anything the author must supply as `AUTHOR_INPUT_NEEDED`.

### 4. Reach for references only when needed

The files under `references/` and `templates/` are deep resources, not defaults. Open them on demand per the `references.on_demand` table in the manifest — for example `references/comment-taxonomy.md` to classify comments, `references/action-mapping.md` for tracker fields, `references/tone-and-stance.md` for disagreement wording, `references/tone_patterns.md` plus `references/polite_expressions.json` for tone-only polish of an existing draft, `references/difficult-cases.md` for impossible experiments / conflicting reviewers / appeal-like cases, `references/chinese-author-alignment.md` for Chinese author notes, `references/latex-templates.md` for `.tex` cover/response/redline outputs, `06_review/qc/forensic-consistency.md` (Layers 1 and 3) / `05_manuscript/qc/manuscript-local-qc.md` (upstream the upstream nature-skills main-text-discipline note (not vendored), not vendored here) for reviewer-driven manuscript additions and evidence relocation, `references/package-consistency-audit.md` whenever the manuscript is edited alongside the letter or the package is about to be compiled and delivered, and `references/07-qa-checklist.md` before finalizing.

`07-qa-checklist.md` and `package-consistency-audit.md` are complementary and both apply to a final package: the first asks whether the response is complete, honest, and well-toned; the second asks whether the marked manuscript, any clean copy the owner named, and the letter actually agree with each other after editing. For a LaTeX package, run `{CODES}\tools\response-qc\check_package_consistency.py` after the first complete draft, after every manuscript edit, and immediately before delivery. Any manuscript edit invalidates the letter's verbatim quotes and page references, so re-run the audit rather than treating it as a one-time final check.

Both scripts live in `{CODES}\tools\response-qc\` (with their `LICENSE_NOTE.txt`). Offline, stdlib only.

## Worked examples

`examples/` holds three synthetic cases. Read the matching one on demand; none of them override `references/tone-and-stance.md` or the no-invention rule.

- `examples/conflicting-reviewers.md` — reviewers ask for incompatible claim strength; shows editor-instruction priority, comment ids (`E.1` / `R1.1` / `R2.1`), and `SOFTEN_CLAIM` / `PARTIAL` per comment.
- `examples/major-revision-with-missing-evidence.md` — author notes are incomplete; shows `needs_author_input` readiness and how to decline an independent-cohort request without fabricating compliance.
- `examples/minor-revision.md` — small definition/legend fixes; shows the expected package shape when line numbers are unavailable (`draft_with_placeholders`).
