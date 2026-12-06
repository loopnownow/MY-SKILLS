# Audit log (copy to project as `ref/audit_log.md`)

Thin run ledger for AI-assisted research and writing. **00 appends** rows. Use it when a venue asks for an AI-use statement that goes beyond grammar polish (see venue Pattern 21 / journal disclosure location). Do **not** invent an underlying model-vendor string; name the product actually used (e.g. Grok Bot). Do **not** write secrets, emails, ethics approval IDs, or PHI.

## Fields

| Field | Content |
|---|---|
| `date` | Asia/Shanghai `YYYY-MM-DD` (add time if useful) |
| `seat` | Executing seat (00 / 02 / 03 / 05 / 06 / 07 / owner) |
| `what` | Skill or task in one line (e.g. `lit-search`, `write-paper` Intro, `self-review`) |
| `owner_edits` | What the owner changed after the agent pass (or `none`) |
| `fact_check` | Gate or audit result; may link `CITATION_AUDIT` / `PAPER_CLAIM_AUDIT` / G-LIT / G-FACT |
| `minutes` | Wall time for that pass (approximate is fine) |

## Example rows

```text
date | seat | what | owner_edits | fact_check | minutes
2026-12-06 | 03 | lit-search + Evidence Pack | tightened literature I/E | search_log.csv + contradictions.md updated | 40
2026-12-06 | 05 | write-paper Discussion | rewrote overclaim sentence | Evidence Request → Weaken | 25
2026-12-06 | 06 | paper-claim-audit (fresh) | none | PAPER_CLAIM_AUDIT FAIL×0 WARN×2 | 30
```

## Boundaries

- Product-level tool names only (Grok Bot, Word, PubMed). No API keys, vault paths, or model-provider speculation.
- Optional on small pure-grammar passes; required when the pass changes claims, numbers, citations, or design.
- Pointers: `03_research/qc/research-stage-artifacts.md`; disclosure placement stays in venue / `ai_patterns.md` Pattern 21.
