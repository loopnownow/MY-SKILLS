# Tone and stance

## Contents

- [Core posture](#core-posture)
- [Disagreement](#disagreement)
- [Reviewer misunderstanding](#reviewer-misunderstanding)
- [Out-of-scope](#out-of-scope)
- [Weak or forbidden patterns](#weak-or-forbidden-patterns)
- [Claim-strength verbs](#claim-strength-verbs)
- [Tone-polish catalog](#tone-polish-catalog)
- [Reply-pattern templates](#reply-pattern-templates)

Use this file when drafting reply prose, rewriting defensive author notes, or deciding how to
disagree. English sentence and template prose lives in `07_response/advanced/references/reply-patterns.md`.
This file keeps the stance rules and remains the stance source of truth. If a tone-polish phrase conflicts with this file, this file wins. Point-by-point structure stays `revise`.

## Core posture

- Cooperative, without giving up a limit the evidence supports.
- Put the evidence first, not a personal judgment of the reviewer.
- Short enough for an editor to check quickly.
- Respectful to reviewers, without hiding a scientific limit.
- Clear about missing information and unresolved risks.
- Do not state a manuscript change the author has not confirmed.

## Disagreement

Use this order (template → `reply-patterns.md`):

1. Acknowledge the concern.
2. State the disagreement narrowly.
3. Give manuscript evidence, external evidence, or a scope reason.
4. Make a small clarification only if the manuscript may have invited the confusion and the author confirms that clarification.
5. Do not personalize the disagreement.

## Reviewer misunderstanding

Do not write that the reviewer misunderstood, or that the reviewer should have noticed existing text. Treat the
missed point as a presentation signal. Answer the question directly, acknowledge that the original
presentation was not clear enough, revise the wording or placement only when the author supports it, and give
the final manuscript location only when that location is confirmed. (Template → `reply-patterns.md`.)

If the author has not supplied a revised passage or approved a change, keep the proposed
clarification visible as `AUTHOR_INPUT_NEEDED`. Do not turn existing text into a claim that the manuscript has already been revised.

## Out-of-scope

When declining a requested experiment or analysis (template → `reply-patterns.md`; the three common
无法补实验 constraints → `decline-templates.md`):

Use the study design, the available evidence, and the claim boundary. Do not lead with time, money, or convenience. Acknowledge the value of the request, state the boundary, then give confirmed partial evidence or a confirmed limitation sentence.

## Weak or forbidden patterns

Do not present these as acceptable final responses:

```text
The reviewer misunderstood...
The reviewer is wrong...
Due to lack of funding, we cannot...
This is beyond our ability...
As everyone knows...
We believe this is sufficient.
We have revised accordingly.
Thank you for the comment.
As Reviewer 2 also noted...
Please see our response to Reviewer 1...
The other reviewer requested the opposite...
We already stated this in the manuscript...
This was already explained in the original submission...
As clearly described in the original manuscript...
```

Thanks may open a point, but thanks is not the answer. Each reply still needs a
direct answer, a confirmed action, a location, or an unresolved flag. "Thank you for the comment." alone is not a reply. Choose the opener by comment type, and still answer the point.

Cross-reviewer phrasing is forbidden in reviewer-facing files. If reviewers repeat or conflict on
an issue, coordinate the shared manuscript action in the internal or editor master and explain it
independently to each reviewer.

## Claim-strength verbs

Prefer calibrated verbs:

- Strong evidence: `demonstrate`, `show`, `establish`
- Moderate evidence: `indicate`, `suggest`, `support`
- Limited or associative evidence: `are consistent with`, `may reflect`, `raise the possibility`

If the reviewer challenges causality and the evidence is associative, soften causal verbs before drafting the reply.

## Tone-polish catalog

Task mode `tone-polish` loads [tone_patterns.md](tone_patterns.md) and [polite_expressions.json](polite_expressions.json), with optional `{CODES}\tools\response-qc\tone_polish_main.py`. Those files are a phrase catalog for a draft that is already split into points. This file remains the stance source of truth. If a catalog sentence conflicts with a rule above, keep the rule here. Point-by-point structure stays `revise`. A polished sentence must not claim a manuscript change the author has not confirmed.

## Reply-pattern templates

English sentence and template prose lives in `07_response/advanced/references/reply-patterns.md`:
recommended sentence patterns, and templates for disagreement, misunderstanding, and out-of-scope replies.
Decline-specific wording for the three constraints: `07_response/advanced/references/decline-templates.md`.
