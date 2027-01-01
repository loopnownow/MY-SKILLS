# Action mapping

## Contents

- [Action labels](#action-labels)
- [Internal tracker fields](#internal-tracker-fields)
- [Work status](#work-status)
- [Task-control fields](#task-control-fields)
- [Readiness state](#readiness-state)
- [Risk level](#risk-level)
- [Mapping rules](#mapping-rules)


Use this file to map every reviewer concern to a concrete reply action. The point-by-point skeleton stays with `revise`.

Canonical action codes and the purpose → action mapping are SSOT in
`07_response/base/revise/references/comment-purpose.md` (Step 6, incl. its legacy-alias table).
This file keeps the operational action labels, tracker fields, work status, readiness, and risk.

## Action labels

| Action label | Meaning | Use when |
|---|---|---|
| `ACCEPT_TEXT` | Revised wording, structure, title, abstract, Methods detail, Discussion, or legend | The author supplied or can supply a text change |
| `ACCEPT_ANALYSIS` | Added or revised analysis | The reply depends on real analysis output |
| `ACCEPT_EXPERIMENT` | Added experimental data | The author performed a real experiment and supplied enough detail |
| `ACCEPT_FIGURE` | Added or modified figure, table, panel, legend, or supplement | A visual or tabular item addresses the concern |
| `CLARIFY_EXISTING` | Existing data already address the concern, but the manuscript presentation needed clarification | The evidence exists. Cite the location only when the clarification is confirmed |
| `ADD_CITATION` | Added verified citation | The citation is genuinely relevant and the metadata is supplied or flagged |
| `SOFTEN_CLAIM` | Reduced claim strength or added a boundary | The original claim was too broad, causal, novel, clinical, or mechanistic |
| `PARTIAL` | Partly addressed, with the remaining limitation stated | A valid concern cannot be fully resolved in the revision |
| `DISAGREE` | Respectful disagreement with evidence or a scope reason | The reviewer interpretation is not supported by the manuscript facts |
| `OUT_OF_SCOPE` | Valid suggestion, but outside the current manuscript scope | The request requires a new cohort, system, longitudinal design, or different study |
| `AUTHOR_INPUT_NEEDED` | Cannot draft the final answer without real details | The author note is vague, missing, or unsupported |
| `BLOCKING` | The revision cannot be credible until the author acts | Missing ethics, compliance, central evidence, integrity explanation, or required data |

## Internal tracker fields

Use this shape internally when organizing a reply:

```yaml
comment_id: R1.3
reviewer: Reviewer 1
severity: major
category: methodological
action: ACCEPT_ANALYSIS
work_status: TODO_ANALYSIS
required_input: Analysis specification and result output
expected_output: Updated Results text and Supplementary Table S2
verification_evidence: null
blocks_finalization: true
package_readiness: needs_author_input
risk_level: high
manuscript_location: Methods; Results; Supplementary Fig. S2
```

Keep these dimensions separate:

- `action`: the scientific or editorial reply approach;
- `work_status`: how far the concrete task has progressed, and whether completion is verified;
- `package_readiness`: whether the complete response package can be submitted safely.

The IDs in this tracker belong to the internal or editor master. In each reviewer-facing reply,
map only that reviewer's IDs to neutral local labels such as `Comment 1`. Never expose another
reviewer's IDs in the outward-facing file.

## Work status

| Status | Meaning | Minimum evidence |
|---|---|---|
| `VERIFIED_DONE` | The requested change or justified reply is complete and independently traceable | Supplied revised text, analysis output, figure/table, repository record, approval, or other inspectable artifact |
| `REPORTED_DONE_UNVERIFIED` | The author reports completion, but the revised artifact was not supplied or cannot be matched | Explicit author statement only |
| `TODO_TEXT` | Manuscript or reply wording still needs to be written or revised | Clear target section and requested change |
| `TODO_ANALYSIS` | A computational, statistical, or data-analysis task remains | Analysis specification and required inputs |
| `TODO_EXPERIMENT` | Experimental, clinical, field, or validation work remains | Study task and required design details |
| `TODO_AUTHOR_CONFIRM` | The proposed action needs an author decision or a missing factual confirmation | A concrete author question |
| `NOT_FEASIBLE` | The requested work cannot reasonably be completed within the study design or revision | Scientific, ethical, scope, or data-based rationale plus an alternative reply |
| `PROPOSED_DISAGREEMENT` | A disagreement is recommended but not yet approved and evidenced | Draft reasoning, supporting evidence, and author confirmation request |

Status rules:

- A drafted reply is not proof that the manuscript was changed.
- Use `VERIFIED_DONE` only after matching the claimed action to an inspectable artifact, and record it in `verification_evidence`.
- Use `REPORTED_DONE_UNVERIFIED` when the author explicitly says the work was completed but does not supply the revised artifact. The reply must not state that change as confirmed.
- `NOT_FEASIBLE` is not automatically submission-ready. The reply still needs a defensible rationale, an appropriate limitation or claim adjustment, and author approval.
- After the author approves an evidence-backed disagreement, record the reply action as `DISAGREE`. Use `VERIFIED_DONE` only when the final reply and any manuscript clarification are inspectable.

## Task-control fields

- `required_input`: the next concrete fact, file, decision, or result needed. Use `None` only when the item is genuinely complete.
- `expected_output`: the artifact that will show completion, such as revised Methods text, a robustness-analysis table, a new figure panel, or a finalized disagreement paragraph.
- `verification_evidence`: the supplied location or artifact used to justify `VERIFIED_DONE`.
- `blocks_finalization`: `true` when the unresolved item prevents a credible final reply or a submission-ready package.

## Readiness state

| State | Meaning |
|---|---|
| `ready_to_submit` | No item blocks finalization, every claimed completed change is verified, and no unresolved placeholder remains |
| `draft_with_placeholders` | Draft can proceed, but placeholders must remain visible |
| `needs_author_input` | Do not draft final wording until the author supplies the facts |
| `blocked` | The revision reply would be misleading or not credible without author action |

Derive package readiness conservatively:

- Use `ready_to_submit` only when no item blocks finalization, no unresolved placeholder remains, and every claimed completed change is `VERIFIED_DONE`.
- Use `draft_with_placeholders` when usable prose exists but one or more non-final artifacts or locations remain unresolved.
- Use `needs_author_input` when at least one item is `TODO_AUTHOR_CONFIRM`, `REPORTED_DONE_UNVERIFIED`, or otherwise depends on missing facts.
- Use `blocked` when a central-evidence, integrity, ethics, compliance, or essential revision task prevents credible finalization.

## Risk level

| Risk | Use when |
|---|---|
| `low` | Wording, format, or a straightforward clarification |
| `medium` | Citation, figure, method detail, or presentation issue that needs verification |
| `high` | Evidence, statistics, validation, claim strength, or an out-of-scope request |
| `blocking` | Ethics, compliance, data integrity, missing central evidence, or an unsupported reply |

## Mapping rules

- If the author says only "we revised it", use `AUTHOR_INPUT_NEEDED` until the location and the nature of the revision are known.
- If the author explicitly reports a completed change without providing the revised artifact, use `REPORTED_DONE_UNVERIFIED`, never `VERIFIED_DONE`.
- If the author says "we added an experiment", request the experiment name, condition, sample size or replicate unit, result summary, and figure or table location.
- If the author says "we added a citation", request verified bibliographic detail unless it is already supplied.
- If a reviewer asks for impossible or out-of-scope work, use `PARTIAL` or `OUT_OF_SCOPE`, plus claim softening or a limitation.
- If a reviewer missed information already present in the manuscript, use `CLARIFY_EXISTING` with a small presentation improvement only when the author supports it. Do not reply that the information was already stated, and do not imply that the reviewer failed to read carefully.
- If a central claim remains unsupported, use `SOFTEN_CLAIM` or `BLOCKING`, not confident compliance language.
