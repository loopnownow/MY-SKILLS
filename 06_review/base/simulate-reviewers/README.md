# `simulate-reviewers` skill

`simulate-reviewers` runs a pre-submission review from the reviewer side. It is the lab pack for three mutually blind reviewer reports. Use it to find risks in novelty, significance, technical soundness, and reader value before a manuscript goes out.

## What it is for

- Put a manuscript, abstract, figure set, or results storyline under reviewer pressure before submission.
- Judge originality, scientific importance, readers outside the immediate field, technical soundness, and readability, using the lab review axes in this pack.
- Write three reviewer reports in separate contexts that cannot see each other, then write one cross-review synthesis only after all three reports are frozen.
- Mark claims that lack support, technical defects, breaks in the evidence chain, and places a non-specialist reader cannot follow.
- Sort comments into `Major Concerns` and `Minor Comments`. Mark a Major that blocks the core argument as `Blocking Yes`.
- Keep a sharp opinion direct, professional, and tied to evidence. Keep a minor issue concrete and actionable. Do not add issues just to fill a count.
- Prefer short clauses, commas, parentheses, or a short label on its own line, rather than dashes or colons used to glue a sentence. Do not use a semicolon (`;` or `；`) or a slash (`/` or `／`) to join two words. That ban is hard. Its rule home is `{RULES}\core\execution.md` §5 「标点」. Stable numbering, required hyphens, and source formatting that must stay unchanged are left alone.
- Use the internal 12-axis technical checklist, and tie every substantive comment to a claim pointer and to an evidence locus that can be checked.
- Compare terminology, units, numeric precision, Methods counts, and table support inside the same manuscript. Keep a language issue separate from a contradiction that weakens credibility.
- After the three reviewer reports are frozen, run a separate forensic consistency audit. The audit covers arithmetic identities, metric bounds, aggregation level, body-versus-table contradictions, duplicate rows, dispersion anomalies, data provenance, and the reproducibility bar. Audit results do not go back to the reviewers and do not rewrite frozen reports.
- Do not coordinate or rewrite opinions early just to reduce duplication. List a consensus only when at least two reviewers independently raised the same issue.
- Say which readers will care about this work, and why.

## Typical requests

- “Review this introduction and Figure 1 as a simulated reviewer before submission.”
- “Before submission, find the technical issues reviewers are most likely to attack.”
- “Give me three reviewer reports and a synthesis judgment — no rebuttal.”

## What you need to provide

- The full manuscript, abstract, key sections, figures, legends, or author notes.
- The target journal, the field, and the review risks that worry the author most.
- Limits on new experiments that are already available or that cannot be added.

## Outputs

- Three peer-review style reports.

- Three peer-review style reports.
- One cross-review synthesis, written only after the three reports are frozen.
- Blocking Yes or No on each Major that threatens the core argument.
- An optional forensic consistency audit appendix, which does not rewrite frozen reports.

## What it is not

- Not a rebuttal or response-letter writer. That work belongs to `07_response`.
- Not a substitute for journal selection, which stays in `03_research`.
- Not a place to invent experiments or AUCs that the manuscript does not contain.
