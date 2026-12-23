# Citation audit gate (05 qc · Layer 4 · extends G-LIT)

**Owner:** `00_orchestrator` at G-LIT / G-LIT / Integrity · pre-06.
**Seat:** Victor (03) runs verify; Aitee (05) wording; Lee (06) may require G-LIT inside review.
**Compose existing:** `refs-verified.md` (RV-*), `03_research/advanced/verify-refs.md` (G-LIT/2). Do not replace them — this gate adds three-axis + six-state emit.
**Distill of:** ARIS `citation-audit`.

## Purpose

Every citation: **exists**, **metadata correct**, **context-appropriate** (supports the surrounding claim).

Citation **coverage/quota** — how many references the Introduction and Discussion contain, and how many new references the Discussion adds — is not this gate. Use `05_manuscript/qc/citation-coverage.md` (G-05); a G-LIT PASS does not satisfy it.

## When

- After bibliography/claim→ref table stable (not on half-draft placeholders).
- G-LIT before G-05 done; G-LIT inside 06 (G-LIT does not waive G-LIT).
- Mandatory emit at `assurance: submission` / `conference-ready`.

## Inputs

- Bib / reference list + citing manuscript sentences
- DOI/Crossref / PubMed lookups (real web — not memory)
- Optional soft-only: freeze bib; rewrite body sentences only (resubmit-style) — P1 note if full whitelist absorb later

## Three axes

| Axis | PASS | FAIL / action |
|---|---|---|
| **Existence** | DOI/PMID/arXiv resolves | REMOVE / hallucinated |
| **Metadata** | author / year / title / venue match canonical; severity via `refs-verified.md` Crossref Critical/Warning/Info axes | FIX |
| **Context** | cited work actually supports the sentence | REPLACE or soften sentence |

Per-entry ledger: `KEEP` | `FIX` | `REPLACE` | `REMOVE`.


Field-verify severity (Critical/Warning/Info) and DOI-first Crossref steps: `refs-verified.md` + `03_research/base/verify-refs/references/doi-crossref-field-audit.md`. This gate adds claim-**context** (KEEP/FIX/REPLACE/REMOVE); do not fork the field matrix.

## Pass / fail (overall six-state)

| State | When |
|---|---|
| `PASS` | All KEEP (or FIX already applied) |
| `WARN` | FIX-only metadata drift remaining |
| `FAIL` | Any REPLACE/REMOVE (wrong-context or hallucinated) open |
| `BLOCKED` | Bib/refs unreadable but cites present |
| `NOT_APPLICABLE` | No citations in packet |
| `ERROR` | Lookup/reviewer failure |

Uncited bib entries (optional detect) are **advisory only** — never upgrade overall verdict alone. RV-* Critical unresolved still FAIL via `refs-verified.md`.

## Heading source comments (this round only)

If this round newly created or changed citations and the matching IMRAD heading comments (`[cite-src]`) are missing, emit **WARN** only. Do not FAIL this gate for missing heading source comments. Do not check or require backfill on old manuscripts. Procedure: `05_manuscript/base/write-paper/references/heading-source-comment.md`. Missing heading comments alone must not upgrade a `PASS` into `FAIL`.

## Fail → rollback

- FAIL → 03 Victor (verify/substitute) + 05 Aitee (wording); G-LIT recovery.
- BLOCKED → fix bib path / encoding; re-run.
- 05/06 must **not** self-certify lit.

## Verdict artifact

- `ref/citation/CITATION_AUDIT.json` (+ optional `.md` sibling); see `{RULES}\projects\project-ref-layout.md`
- `details.per_entry[]` with axis_failures
- Cross-link RV-1…4 and G-LIT claim→ref table in summary

*Attribution: ARIS citation-audit (wanshuiyin/Auto-claude-code-research-in-sleep); lab G-LIT / refs-verified remain authoritative for radiology workflow.*
