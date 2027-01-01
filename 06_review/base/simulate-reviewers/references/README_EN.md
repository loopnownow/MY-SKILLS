# `simulate-reviewers` Skill

[Chinese notes / README](../README.md)

`simulate-reviewers` runs a pre-submission review from the reviewer side. It helps authors see risks in novelty, significance, technical soundness, and reader value before submission. The lab default is three mutually blind reports plus one later synthesis.

## What To Use It For

- Put a manuscript, abstract, figure set, or result storyline under reviewer pressure before submission.
- Judge originality, scientific importance, readers outside the immediate field, technical soundness, and readability with the lab review axes in this pack.
- Write three reviewer reports in separate contexts that cannot see each other, then write a separate cross-review synthesis only after every report is frozen.
- Mark unsupported claims, technical defects, breaks in the evidence chain, and barriers for non-specialist readers.
- Split comments into `Major Concerns` and `Minor Comments`. Mark a Major that blocks the central case as `Blocking Yes`.
- Keep severe criticism direct, professional, and grounded in evidence. Keep minor comments specific and actionable. Do not invent issues to fill a quota.
- Avoid em dashes, and avoid colons as routine clause connectors. An en dash is allowed in numeric ranges. Unicode minus U+2212 is allowed for signed numbers. An ASCII hyphen is fine. Prefer a sentence boundary, comma, parentheses, or a short label on a new line when that is clearer. Keep necessary source punctuation and hyphens in stable IDs and compound terms. A semicolon (`;` and full-width `；`) or a slash (`/` and `／`) joining two words is a **hard ban** in review text we write, including simulate-reviewers, peer-review, self-review, and manuscript comments. Use a period, comma, or parentheses, and write *and* or *or*, or write the two words. Rule home `{RULES}\core\execution.md` §5 「标点」.
- Use the internal 12-axis technical checklist, and bind each substantive concern to a claim pointer and to an evidence location that can be verified.
- Cross-check terminology, units, numeric precision, Methods counts, and table support within the manuscript. Separate language issues from substantive contradictions that weaken credibility.
- After all reviewer reports are frozen, run a separate forensic consistency audit of arithmetic identities, metric bounds, aggregation levels, prose-table contradictions, duplicate rows, dispersion anomalies, provenance, and reproduction gates. Audit findings are not fed back to reviewers, and frozen reports are not edited.
- Do not coordinate or rewrite reviews to reduce duplication. Treat an issue as consensus only when at least two reviewers raise it independently, and only in the post-review synthesis.
- Identify which readers would care about the work, and why.

## Typical Requests

- "Review this introduction and Figure 1 as a simulated reviewer before submission."
- "Before submission, find the technical issues reviewers are most likely to attack."
- "Give me three reviewer reports and one synthesis, not a rebuttal."

## What You Need To Provide

- Manuscript, abstract, key sections, figures, legends, or author notes.
- Target journal, field, and the review risks you are most worried about.
- Existing supplementary experiments, or constraints on adding new experiments.

## Outputs

- Three peer-review style reports.
- Cross-review synthesis covering consensus problems, divergent emphases, and editor-level risks.
- Traceable concerns with stable IDs, claim pointers, evidence pointers, and resolution tests.
- Tiered Major and Minor comments, blocking risks, and a deduplicated minor-revision checklist.
- A list of experiments, analyses, narrative changes, or figure evidence that must be strengthened.
- Explicit labels for judgments that cannot be made from the supplied evidence.

## Boundaries

- This pack does not invent specific reviewer identities, expert personas, or editorial decisions.
- Reviewers cannot read, cite, agree with, or respond to one another. Synthesis begins only after all independent reports are locked.
- It stays conservative and uses only the provided material and the lab review rules in this pack.
- For writing responses to real reviewer comments, use `tighten-response`.

## Related Skills

- `tighten-response`: tighten an existing reply to real reviewer comments. The point-by-point letter skeleton stays with `revise`.
- `write-paper`: rebuild manuscript narrative when review risks call for a writing change.
- `stats-analysis`: audit statistical design and reporting in depth.
