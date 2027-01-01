# Example: conflicting reviewers

This synthetic example shows how the editor instruction and the evidence limit control the reply when
reviewers ask for incompatible claim strength. The point-by-point skeleton stays with `revise`.

## Input

```text
Editor:
Please avoid expanding the manuscript substantially and focus on clarifying the central claim.

Reviewer 1:
1. The abstract should make a stronger causal claim that X drives Y.

Reviewer 2:
1. The causal language is not supported by the observational design and should be softened.

Author notes:
- The study is observational.
- We can soften the abstract and discussion.
- We can state that the findings support an association, not causality.
```

## Expected handling

- Assign the editor instruction `E.1`.
- Assign reviewer comments `R1.1` and `R2.1`.
- Surface the conflict only in the internal or editor strategy summary.
- Prioritize the editor instruction and the observational design.
- Use `SOFTEN_CLAIM` for `R2.1`.
- Use `PARTIAL` or `DISAGREE` for `R1.1`, with a respectful reason.
- Do not write that the abstract or Discussion was revised unless the author confirms that revision.

## Reviewer 1 response style

```text
Thank you for the suggestion to sharpen the abstract. Because the study is
observational, stronger causal wording would go beyond the evidence in the present
study. If the author confirms the wording change, quote the revised abstract and
Discussion sentences that state an association between X and Y rather than a causal
relationship, and name those locations. If the change is not confirmed, mark it
AUTHOR_INPUT_NEEDED.
```

## Reviewer 2 response style

```text
Thank you for the comment. The observational design does not support a causal
interpretation. If the author confirms the wording change, quote the revised abstract
and Discussion sentences that state an association between X and Y rather than a
causal relationship, and name those locations. If the change is not confirmed, mark
it AUTHOR_INPUT_NEEDED.
```

The reply must not promise both stronger causal language and softened causal language. The
Reviewer 1 file must not mention Reviewer 2 or the conflicting request, and the Reviewer 2 file
must not mention Reviewer 1.
