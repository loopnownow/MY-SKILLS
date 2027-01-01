---
name: "simulate-reviewers"
domain: "06_review"
trigger: ["simulate-reviewers", "多审稿人", "blind review", "nature-reviewer"]
outputs: ["skill_output"]
owner: "06_review/base/simulate-reviewers/MODULE.md"
---

# Nature Reviewer Assessment Skill

Thin contract for a multi-reviewer blind simulation. It holds the stance, the isolation rules, the bans, and the pointers. The generic review envelope is `06_review/base/peer-review/references/review-envelope.md`. Opener voice and comment habits are in `06_review/advanced/review.md`. Scores live in `06_review/qc/`. This pack sits beside `peer-review`. Isolation principles are also in `06_review/base/peer-review/references/external-principles.md`.

## Mission

Build a referee-style package from the reviewer side for a Nature-style pre-submission check. The package is 3 mutually blind reviewer reports plus 1 synthesis. Each report uses only the supplied packet and evidence that can be verified. This pack does not draft an author rebuttal. That routes to `07_response`. It also does not write an editorial decision letter.

## Scope / Out of scope

In scope: reviewer-style assessment of a full draft, abstract or summary text, section excerpts, figure legends or notes, or author positioning notes. When the material is partial, the review stays bounded and states the assessment boundary. Out of scope: rebuttal writing, editorial decisions, certainty about journal fit, and any shared concern ledger before the reports are frozen.

## Input

Minimum input is the manuscript material, the journal criteria, and the requested reviewer count. The default is 3 reviewers plus a synthesis. If the packet is partial, state what is missing and what can no longer be assessed. Do not fill the gap with invented context.

## Workflow (decision nodes)

1. **Scope**: confirm the task is reviewer-style assessment, not a rebuttal. Record the assessment boundary.
2. **Build one immutable packet**: supplied manuscript, verified source anchors, boundary, and common journal criteria. Do not put analytical conclusions or suspected concerns into that packet.
3. **Define emphasis briefs** and the reviewer count before anyone starts. A brief is a working lens, not an identity or a specialty.
4. **Run each reviewer in an isolated context** (subagent, process, or invocation). Pass only the packet, that reviewer's brief, the common skeleton, and the grounding rules. If isolation is impossible, state that mutual blindness cannot be guaranteed.
5. **Freeze** each report. Never show a partial or complete report to another reviewer. Never redistribute concerns to control overlap.
6. **Forensic audit** is a separate pass after freezing, via `references/forensic-consistency-audit.md`. Findings do not flow back into reviewer contexts.
7. **Synthesize** in a separate pass. Reconcile concerns to shared keys. Label consensus only when at least two frozen reports independently raise the same underlying concern. Keep consensus and audit findings separate.
8. **QA** isolation, severity and blocking calibration, evidence anchoring, groundedness, coverage, role boundaries, and non-invention.

## Constraints (never)

- Never invent reviewer identities, specialty roles, or selection history.
- Never let one reviewer read, cite, anticipate, or respond to another review.
- Never build or distribute a shared concern ledger before reports are frozen.
- Never rewrite independent reports after comparison to reduce duplication or to manufacture disagreement.
- Never call reports mutually blind when they were generated in a shared context, unless the limitation is stated.
- Never invent experiments, validations, controls, citations, figure details, line numbers, or prior-work distinctions that the input does not contain.
- Never silently turn assessment into rebuttal drafting, and never present the output as an editorial decision letter.
- Never state journal fit (`Nature`) as settled fact.
- Never omit technical failings that the supplied evidence cannot establish, and never create concerns to fill a quota.
- Never downgrade a core evidence, validity, ethics, or integrity problem to Minor, and never upgrade a local presentation issue so that it sounds severe.
- Never label a numerical anomaly a confirmed error without arithmetic proof or source data. Never hide a confirmed internal contradiction that no reviewer raised.
- Punctuation: avoid em dashes, and avoid colons as routine clause connectors. An en dash is allowed in numeric ranges such as `95% CI: X–X`. Unicode minus U+2212 is allowed for signed numbers. An ASCII hyphen is fine. Rule home `05_manuscript/base/vocab/L1/ban-phrases.md`. A semicolon (`;` and full-width `；`) or a slash (`/` and `／`) joining two words is a **hard ban** in review text we write, including simulate-reviewers, peer-review, self-review, and manuscript comments. Use a period, comma, or parentheses, and write *and* or *or*, or write the two words. Rule home `{RULES}\core\execution.md` §5 「标点」. Preserve punctuation in titles, quotations, formulas, identifiers, URLs, times, and required machine-readable syntax.

## Output and handoff

Unless another format is requested, return the review setup first: scope, boundary, shared claim summary, visible evidence, and missing materials. Then give each reviewer an overall assessment, interested readership, strengths, Major Concerns with ID, severity, blocking, axis, claim pointer, evidence pointer, and resolution test, Minor Comments, technical failings, criteria assessment, and recommendation posture. Then give a cross-review synthesis covering consensus, differences in emphasis, forensic findings, and a minor-revision checklist, plus a risk and unsupported section. Section anatomy is in `references/report-structure.md`.

Handoff: to `06_review` base/`peer-review` for single-reviewer work; to `07_response` when the author wants a reply; to `00` at G-06.

## Calibration and sources

- Real rounds keep one file per reviewer, and the editor stays a separate seat. Keep that separation. Preserve a legitimate disagreement on form items. Never average or reassign comments to look consistent.
- Isolation input is the blinded manuscript plus the review form only. Exclude prior rounds, other reports, and the response.
- Compare concern types and coverage (recall), never wording.

Source order: `references/editorial criteria and processes.md` → user-supplied manuscript facts → `references/06-source-basis.md` → `references/domain-specific-review-gates.md`. Beyond this local source, state the limit instead of improvising journal policy.

## Related files

| File | Open when |
|---|---|
| [references/06-source-basis.md](references/06-source-basis.md) | provenance and source-vs-implementation boundaries |
| [references/reviewer-workflow.md](references/reviewer-workflow.md) | invocation order, fact-base extraction, synthesis rules |
| [references/review-axes.md](references/review-axes.md) | evaluation axes and weighting |
| [references/technical-concern-taxonomy.md](references/technical-concern-taxonomy.md) | 12-axis coverage, concern ledger, pointer rules |
| [references/domain-specific-review-gates.md](references/domain-specific-review-gates.md) | chemistry/engineering/materials/atmospheric/climate-ecology/hydrology/remote-sensing chains |
| [references/report-structure.md](references/report-structure.md) | default output contract |
| [references/role-boundaries.md](references/role-boundaries.md) | reviewer differences and editor-versus-reviewer boundary |
| [references/06-qa-checklist.md](references/06-qa-checklist.md) | groundedness and non-invention checks |
| [references/forensic-consistency-audit.md](references/forensic-consistency-audit.md) | mandatory post-review arithmetic/provenance audit |
| [references/editorial criteria and processes.md](<references/editorial criteria and processes.md>) | local editorial criteria used by this pack |
