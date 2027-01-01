# Comment taxonomy

Use this file to classify reviewer comments before drafting replies.

Purpose-first classification and the canonical action codes are SSOT in
`07_response/base/revise/references/comment-purpose.md`. This file keeps the severity + 8-category
domain axis for routing; action codes named in the category strategies below are legacy aliases.

## Severity

| Severity | Meaning | Default handling |
|---|---|---|
| `minor` | Presentation, clarity, formatting, citation, or a small method-detail issue that does not alter the main evidence chain | Usually draftable with a text change or a citation placeholder |
| `major` | Evidence, validation, method, statistics, interpretation, or scope issue that may affect claims or editorial confidence | Requires an explicit action, evidence, or author input |
| `blocking` | Ethics, compliance, data integrity, missing required approval, unsupported central claim, or an unresolved fatal methodological issue | Do not draft a confident reply without author action |
| `unclear` | Not enough information to judge severity | Flag for author confirmation |

## Categories

### Editorial / presentation

Includes unclear writing, structure problems, missing definitions, figure readability, a title and abstract mismatch, or confusing terminology.

Default strategy:

- Usually `ACCEPT_TEXT` or `ACCEPT_FIGURE`.
- Revise wording, structure, legend, definition, or abstract-title alignment only as a proposed or confirmed change.
- Give a section, page, line, figure, or placeholder. Do not invent the location.

### Evidence / interpretation

Includes unsupported claims, overinterpretation, a missing control, a causal claim that is not justified, clinical relevance that is not shown, or an alternative explanation.

Default strategy:

- Use `ACCEPT_EXPERIMENT`, `ACCEPT_ANALYSIS`, `SOFTEN_CLAIM`, `CLARIFY_EXISTING`, `PARTIAL`, or `DISAGREE`.
- Do not invent results.
- If evidence is absent, soften the claim and add a limitation only when the author confirms that manuscript change. Otherwise mark it `AUTHOR_INPUT_NEEDED`.

### Methodological

Includes missing method detail, a reproducibility issue, a missing baseline, missing validation, unclear sample size, or software, model, or version not stated.

Default strategy:

- Use `ACCEPT_TEXT`, `ACCEPT_ANALYSIS`, or `AUTHOR_INPUT_NEEDED`.
- Request exact method details when author notes are vague.
- Map to Methods, Supplementary Methods, protocol, code, or a figure or table.

### Statistical

Includes an inappropriate test, a missing effect size, a multiple-testing issue, insufficient power, a missing confidence interval, or an unclear replicate definition.

Default strategy:

- Treat a major statistical critique as high risk until the details are supplied.
- Ask for the test name, replicate unit, sample size, correction method, effect size, confidence interval, and exact results where relevant.
- Check the comment against the official results. Formal statistics stay in `02_data-processing`.
- Do not invent p-values, confidence intervals, sample sizes, or effect sizes.

### Data / code / materials

Includes a missing accession number, source data unavailable, code not provided, restricted data not justified, incomplete FAIR metadata, or materials availability.

Default strategy:

- Use `ACCEPT_TEXT`, `CLARIFY_EXISTING`, `AUTHOR_INPUT_NEEDED`, or `BLOCKING`.
- Request the repository, accession, DOI, license, access route, or restriction reason.
- If the user asks for full data-availability wording, use the lab data and code availability check in `05_manuscript/qc/data-code-availability.md`.

### Citation / positioning

Includes missing prior work, an inaccurate novelty claim, a wrong comparison, incomplete field context, or a reviewer-requested citation.

Default strategy:

- Use `ADD_CITATION`, `SOFTEN_CLAIM`, `CLARIFY_EXISTING`, or `DISAGREE`.
- Add citations only when they are genuinely relevant and verified.
- Do not fabricate a DOI, publication year, title, journal, or authors.

### Scope / feasibility

Includes requested experiments beyond scope, future-work suggestions, journal-fit concerns, or transfer-related concerns.

Default strategy:

- Use `PARTIAL`, `OUT_OF_SCOPE`, `SOFTEN_CLAIM`, or `DISAGREE`.
- Acknowledge the scientific value.
- Give a study-design or scope reason, offer alternative evidence if it is supplied, and add a limitation only if the author confirms it.
- Do not use time, funding, or convenience as the primary reason.

### Ethics / compliance

Includes missing ethics approval, missing consent, animal or human-subject reporting, competing interests, image or data integrity, or permissions.

Default strategy:

- Usually `BLOCKING` or `AUTHOR_INPUT_NEEDED`.
- Request the exact approval number, institution, consent statement, reporting checklist, image-processing details, or data-integrity explanation.
- Do not draft around missing required compliance.
