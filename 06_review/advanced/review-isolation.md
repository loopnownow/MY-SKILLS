# Review isolation workflow (06 advanced)

Contract 2026-10-17. Bodies of engines stay in `06_review/base/`. This file is the orchestration pointer.

## Pattern

```text
B: simulate-reviewers (isolation)
 -> B: self-review || B: peer-review (parallel; finding sets MUST stay isolated)
 -> 00 QC gate (gates.md check (a): isolated dual-review artifacts)
 -> 06: post-QC re-review only (merge / grade / English envelope)
 -> (optional) 07 response
```

## Isolation rules

1. Do **not** let reviewer personas or engine outputs cross-contaminate before 00 QC.
2. Each finding set keeps its source prefix (`[self-review]`, `[peer-review]`, `[simulate-reviewers]`,...).
3. 06 merges only **after** 00 confirms isolated artifacts exist.
4. 06 does **not** re-run first-pass base engines; it re-reviews and adjudicates.

## Post-draft independent audit (prefer fresh session)

After a first full draft (or a major claim/number rewrite), open a **new** review session. Do **not** paste the writing chat. Inputs are only:

- the current manuscript (docx / accepted track-changes view)
- library full-text PDFs or project `ref/refer/` pointers to those PDFs
- the verified Evidence Pack (and `ref/refer/contradictions.md` when present)
- this study's primary results tables / `*-results.html` for number checks

Walk the draft paragraph by paragraph and check all four:

1. Does each citation actually support the sentence?
2. Are the numbers accurate against primary outputs / Evidence Pack loci?
3. Is association written as causation without design support?
4. Are important counterexamples or contradictions missing (compare the contradictions ledger and negative / contrary studies)?

Keep the existing zero-context number audit (`06_review/base/self-review/references/paper-claim-audit.md`) and citation-audit context axis. No new fine id.

## Pointers

- A route: `route.md` (re-review only)
- A envelope: `review.md`
- 00 checks: `00_orchestrator/gates.md` section top-layer QC checks
- Body engines: `06_review/base/simulate-reviewers/`, `self-review/` (self-review), `peer-review/` (peer-review)
- Optional base README: `06_review/base/review-isolation.md`

## R&R re-review

Post-QC 06 re-review is **verification only**. Use `00_orchestrator/templates/rr-traceability.md`. See `runtime-flow.mmd` `P06r` / `handoff.md`.
