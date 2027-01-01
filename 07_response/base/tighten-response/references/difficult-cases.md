# Difficult cases

## Contents

- [Impossible or out-of-scope experiment](#impossible-or-out-of-scope-experiment)
- [Reviewer factual error](#reviewer-factual-error)
- [Conflicting reviewer requests](#conflicting-reviewer-requests)
- [Repeated concerns across reviewers](#repeated-concerns-across-reviewers)
- [Reviewer-requested citation](#reviewer-requested-citation)
- [Major statistical critique](#major-statistical-critique)
- [Ethics, compliance, or data-integrity critique](#ethics-compliance-or-data-integrity-critique)
- [Transfer after review](#transfer-after-review)
- [Appeal-like case](#appeal-like-case)


Use this file when a comment cannot be handled by straightforward acceptance and revision.

## Impossible or out-of-scope experiment

Use when the requested work needs a new cohort, long follow-up, a new animal model, a new clinical
trial, a new platform, or a different study design.

Strategy:

1. Acknowledge the scientific value.
2. Explain the study-design or scope boundary.
3. Offer alternative evidence if it was supplied.
4. Soften the claim or add a limitation only when the author confirms that manuscript change.
5. Do not use time, budget, convenience, or ability as the reason.

Wording: `07_response/advanced/references/decline-templates.md` (3-constraint templates) and
`07_response/advanced/references/reply-patterns.md` (generic out-of-scope template).

## Reviewer factual error

Use when the reviewer appears to have missed existing data or made a factually incorrect statement.

Strategy:

1. Do not accuse the reviewer.
2. Do not say that the answer was already stated, or that the reviewer should have found it.
3. Treat the missed point as evidence that the original presentation was not clear or visible enough.
4. Answer the scientific concern directly.
5. Make or propose a small wording, placement, signpost, legend, or cross-reference improvement only when the author supports it.
6. Cite the revised manuscript location only when the author has confirmed it. Otherwise use a visible placeholder.

Wording: `07_response/advanced/references/reply-patterns.md` (misunderstanding / factual-error pattern).

## Conflicting reviewer requests

Use when two reviewers ask for incompatible changes.

Strategy:

1. Surface the conflict internally in the strategy summary.
2. Prioritize explicit editor instructions if they were supplied.
3. Find the smallest revision that can satisfy both concerns without promising both.
4. Do not make incompatible promises.
5. Draft each reviewer-facing reply independently, using only that reviewer's concern and the manuscript evidence.
6. Do not tell either reviewer what another reviewer requested, recommended, or received in reply.

The internal or editor master may explain the conflict. A reviewer-facing reply must not. For
example, do not write "Reviewer 2 requested the opposite" or "as noted in our response to Reviewer
1". Explain the same scientifically coherent manuscript decision separately to each reviewer.

## Repeated concerns across reviewers

Use when two or more reviewers independently raise the same issue.

Strategy:

1. Link the duplicate concerns only in the internal or editor master.
2. Keep one scientifically consistent manuscript action.
3. Give each reviewer a complete standalone explanation of that action.
4. Do not save space by referring one reviewer to another reviewer's reply.

## Reviewer-requested citation

Use when a reviewer asks for a specific citation or broader literature coverage.

Strategy:

1. Evaluate relevance.
2. Add only genuinely relevant and verified citations, and only when the author confirms the addition.
3. Do not imply coercion or reviewer self-citation.
4. Use neutral positioning language.
5. If citation metadata is missing, use `AUTHOR_INPUT_NEEDED`.

## Major statistical critique

Treat as high risk or blocking until the details are supplied.

Request:

- statistical test name
- replicate unit
- sample size or replicate count
- effect size or estimate when relevant
- confidence interval when relevant
- p-value only when supplied and appropriate
- multiple-testing correction
- software and version if relevant
- Methods and Results locations

Do not invent statistical output. Check the comment against the official results. Formal statistics stay in `02_data-processing`.

## Ethics, compliance, or data-integrity critique

Usually `BLOCKING` until the author provides exact facts.

Request:

- ethics approval body and approval number
- consent statement
- animal or human-subject reporting details
- competing-interest correction
- image-processing or data-integrity explanation
- data, code, materials, or accession information

Do not write around missing required compliance.

## Transfer after review

Use when a manuscript is transferred with reviewer reports.

Strategy:

1. Identify whether the receiving journal expects a reply to the transferred reports.
2. Preserve reviewer IDs from the transferred review package when possible.
3. Address the comments as normal revision concerns unless the new editor gives different instructions.
4. Flag journal-specific formatting or scope differences.

## Appeal-like case

An appeal is not an ordinary revision reply.

Route separately when:

- the user wants to challenge a rejection rather than revise;
- the decision letter invites an appeal path;
- the author alleges a major factual error, bias, or process failure;
- no revised manuscript is being prepared.

Default action:

```text
This appears to be an appeal-like case rather than a revision response. `tighten-response`
can identify the disputed points, but a full appeal letter should be handled as a separate task
with journal-specific appeal rules.
```
