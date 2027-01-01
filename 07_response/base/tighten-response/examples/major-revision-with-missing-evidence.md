# Example: major revision with missing evidence

This synthetic example shows how to avoid writing compliance that was not supplied when an author note is incomplete.

## Input

```text
Editor decision: Major revision.

Reviewer 1:
1. The manuscript requires validation in an independent cohort.
2. The replicate definition in the statistical analysis is unclear.

Author notes:
- We added validation using dataset GSEXXXX in Fig. 5.
- We fixed the statistics description.
```

## Expected handling

```text
Response strategy summary
- Decision type: Major revision
- Task mode: draft
- Package readiness: needs_author_input
- Major risks: validation results and statistical details are missing
```

The reply may mention `GSEXXXX` and `Fig. 5` because they were supplied. The author notes report a change, but the revised artifact and the result summary are missing, so the status stays `REPORTED_DONE_UNVERIFIED`. The reply must not invent:

- validation performance;
- sample size;
- p-values;
- confidence intervals;
- statistical test names;
- Methods or Results line numbers.

## Required author questions

```text
Missing information / risk flags
- R1.1: Please provide the validation result summary, cohort size or dataset scale, and Results/Fig. 5 location.
- R1.2: Please provide the statistical test name, replicate unit, sample size, correction method, and Methods location.
```

## Response style

```text
Thank you for the comment. The author notes name an independent validation analysis
using dataset GSEXXXX, presented in Fig. 5. The validation result summary and the
manuscript location are still missing, so this point is not written as a confirmed
completed revision and cannot be marked ready_to_submit.
```
