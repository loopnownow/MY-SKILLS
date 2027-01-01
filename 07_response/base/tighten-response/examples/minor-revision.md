# Example: minor revision response package

This synthetic example shows the expected output shape for a minor revision. It is not based on
real reviewer comments.

## Input

```text
Editor decision: Minor revision.

Reviewer 1:
1. Please define cross-domain calibration in the Introduction.
2. Figure 2 legend does not explain the colour scale.

Author notes:
- Cross-domain calibration means adjusting the model output across datasets with different feature distributions.
- We added a definition in the Introduction.
- We revised the Figure 2 legend to define the colour scale.
- No line numbers are available.
```

## Expected response strategy summary

```text
Response strategy summary
- Decision type: Minor revision
- Task mode: draft
- Package readiness: draft_with_placeholders
- Overall posture: Cooperative and concise
- Major risks: line numbers are not available
- Suggested ordering: Reviewer 1 comments in order
```

## Expected tracker

```markdown
| ID | Reviewer concern | Type | Severity | Proposed action | Work status | Required input | Expected output | Blocks finalization? |
|---|---|---|---|---|---|---|---|---|
| R1.1 | Define cross-domain calibration | Editorial / presentation | Minor | ACCEPT_TEXT | REPORTED_DONE_UNVERIFIED | Revised passage and location | Verified Introduction definition | Yes |
| R1.2 | Explain Figure 2 colour scale | Editorial / figure | Minor | ACCEPT_FIGURE | REPORTED_DONE_UNVERIFIED | Revised legend and location | Verified Figure 2 legend | Yes |
```

## Response style

```text
Thank you for the suggestion. Cross-domain calibration means adjustment of model output
across datasets with different feature distributions. The author notes report a definition
in the Introduction, but the revised sentence and its location are not supplied. Keep the
location as [location], and do not write the definition as a confirmed manuscript change
until the revised passage is available.
```

Do not invent line numbers. Do not open a resolved item with `We agree that`.
