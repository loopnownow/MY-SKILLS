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

Use this file when drafting response prose, rewriting defensive author notes, or deciding how to
disagree. English sentence/template prose lives in `07_response/advanced/references/reply-patterns.md`;
this file keeps the stance rules and remains the stance SSOT.

## Core posture

- Cooperative but not submissive.
- Evidence-forward rather than personality-forward.
- Concise enough for editors to audit quickly.
- Respectful to reviewers without hiding scientific limits.
- Transparent about missing information and unresolved risks.

## Disagreement

Use this order (template → `reply-patterns.md`):

1. Acknowledge the concern.
2. State the point of disagreement narrowly.
3. Give manuscript evidence, external evidence, or scope logic.
4. Make a small clarification if the manuscript may have invited confusion.
5. Avoid personalizing the disagreement.

## Reviewer misunderstanding

Do not write that the reviewer misunderstood or should have noticed existing text. Treat the
missed point as a presentation signal. Answer the question directly, acknowledge that the original
presentation was not sufficiently clear, revise the wording or placement when supported, and give
the final manuscript location. (Template → `reply-patterns.md`.)

If the author has not supplied a revised passage or approved a change, keep the proposed
clarification visible as `AUTHOR_INPUT_NEEDED`. Do not convert existing text into an invented
claim that the manuscript has already been revised.

## Out-of-scope

When declining a requested experiment or analysis (template → `reply-patterns.md`; the three common
无法补实验 constraints → `decline-templates.md`):

Use study design, available evidence, and claim boundaries. Do not lead with time, money, or convenience.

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

It is acceptable to thank reviewers, but thanks cannot be the response. Each reply still needs a
direct answer, action, location, or unresolved flag.

Cross-reviewer phrasing is forbidden in reviewer-facing files. If reviewers repeat or conflict on
an issue, coordinate the shared manuscript action in the internal/editor master and explain it
independently to each reviewer.

## Claim-strength verbs

Prefer calibrated verbs:

- Strong evidence: `demonstrate`, `show`, `establish`
- Moderate evidence: `indicate`, `suggest`, `support`
- Limited or associative evidence: `are consistent with`, `may reflect`, `raise the possibility`

If the reviewer challenges causality and the evidence is associative, soften causal verbs before drafting the response.

## Tone-polish catalog

Task mode `tone-polish` loads [tone_patterns.md](tone_patterns.md) and [polite_expressions.json](polite_expressions.json), with optional `{code_stats}\tools\response-qc\tone_polish_main.py`. Those files are a phrase catalog for an already structured draft. This file remains the stance SSOT: if a catalog sentence conflicts with a rule above, keep the rule here. Point-by-point structure stays `revise`.

## Reply-pattern templates

English sentence/template prose lives in `07_response/advanced/references/reply-patterns.md`:
recommended sentence patterns, disagreement / misunderstanding / out-of-scope templates.
Decline-specific 3-constraint wording: `07_response/advanced/references/decline-templates.md`.
