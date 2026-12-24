---
name: "peer-review"
domain: "06_review"
trigger: ["评阅", "审稿", "peer review", "审他人稿"]
inputs: ["manuscript_docx"]
outputs: ["peer_review_letter"]
tools: ["dealbreakers"]
quality_control: "flag leakage first; do not invent rescue experiments"
owner: "06_review/base/peer-review/MODULE.md"
---

Checklist (AI + public-data/imaging): [references/ai-public-data-imaging-checklist.md](references/ai-public-data-imaging-checklist.md).

trigger is documentation only; not independently discoverable.

- Punctuation of review text we write, including manuscript comments: semicolon (`;` and `；`) and slash (`/` and `／`) joining two words are a hard ban; colon stays discouraged. Rule home `{RULES}\core\execution.md` §5 「标点」; phrase detail `05_manuscript/base/vocab/L1/ban-phrases.md`.

# Other-paper peer review

Write an English review of **someone else's** manuscript. This pack is **other-paper only**.
Contract only: the generic letter envelope and per-chapter templates are `references/review-envelope.md`; opener voice, house hard rules and comment habits are `06_review/advanced/review.md`; scores are `06_review/qc/`.

- Self-audit / pre-submission of the user's own draft → `self-review`
- Point-by-point response letter → `revise` (this MODULE does **not** own mode-3)
- Sentence rewrite → `write-paper` / advanced De-AI
- Advanced review voice stays in `06_review/advanced/`

## When to use

The user is a reviewer of **another** group's paper and needs a submittable English review.

## Optional exhibit audit (PDF/HTML other-paper inputs)

When the other paper is supplied as a PDF or HTML page, inventory its figures and tables before
writing comments with [`03_research/advanced/exhibit-audit.md`](../../../03_research/advanced/exhibit-audit.md).
Check that every body-cited exhibit has an entry, inspect suspect or failed items, and do not reuse
published images. Missing exhibits can be silent; see the audit's cautions. This is an optional
reading/QA aid, not a new input contract.

## Workflow

1. Identify study type (DTA / prediction / radiomics / other).
2. Scan [dealbreakers.md](references/dealbreakers.md) before cosmetic comments.
3. Structure the letter with [review-report-format.md](references/review-report-format.md) and
   [mode-2-prereview.md](references/mode-2-prereview.md) (other-paper path only). If the journal
   supplies a review form, tick every field `Yes` / `No` / `NOT_APPLICABLE` and grade comments with
   [journal-review-form.md](references/journal-review-form.md); never leave a field blank.
4. Each comment: fact → why it is a problem → what the authors should do.
5. Do not invent experiments, AUC, or ethics numbers. Do not rewrite the paper.

## Letter shape

```text
[Opening 2-4 sentences: design + clinical question + value + methodological catch]

Major Comments
Abstract / Introduction / Methods / Results / Discussion / Limitations
…

Other / Minor
…
```

Recommendation (Accept / Minor / Major / Reject) stays in an **internal note**, not in the
submitted letter unless the journal form requires it.

## Frequent methodological catches

Leakage, non-patient-level split, ROI/reader opacity, no external validation while claiming
generalisability, overclaim, missing calibration/DCA when clinical utility is claimed.

## Envelope

```text
Skill: peer-review
Path: peer-review-others

[Letter]

Internal note: dealbreakers — [list or none]
```

Principles extracted from cross-package research (not a fine id; rule reference only): [external-principles.md](references/external-principles.md)

## On-demand references

| File | Open when |
|---|---|
| [`references/comment-delivery.md`](references/comment-delivery.md) | Writing or handing off Word comments: author field, source prefix / dual tag, conflict escalation, localization, condensed findings → comments (§0–§0.2) |
| `references/manuscript-quality.md` | What "quality" means in an other-paper review report |
| `references/journal-review-form.md` | The journal supplies a review form, severity tiers are expected, or a contested claim needs the Claim / Challenge / Recommendation schema |
| `references/object-criteria.md` | The object is a grant, a thesis, or another peer manuscript, and the criterion set or the anonymity red line is needed |

Reviewer comments for claimed reference intervals and units: [lab-ref-review-hooks.md](references/lab-ref-review-hooks.md).
