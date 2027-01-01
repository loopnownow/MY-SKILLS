# Lit pipeline router (03 capability · thin)

**Owner:** Victor / `03_research`. Not a cron product; thin pointer only.
This is a short lab router. It does not add a messaging or delivery layer.

## Pattern

```text
multi-source search  →  score / filter  →  card / deep-read  →  archive note
```

| Stage | Lab home | Notes |
|---|---|---|
| Search | `lit-search/` (+ optional live academic-search) | Prefer ≥2 sources; OpenAlex/PubMed before Scholar scrape |
| Score / filter | advanced intake / intro-evidence-pack; `lit-search/references/literature.md` appraisal | Evidence level, keyword/PICO relevance, diagnostic criteria, guidelines, and year — qualitative, not a fixed numeric score |
| Card / deep-read | advanced / project notes | One-paper card: claim, methods, n, limits — not full 01-16 dump |
| Verify | `verify-refs/` + `03_research/advanced/verify-refs.md` | DOI-first field audit + claim→ref |
| Retraction | `verify-refs/` integrity stage | After ref set changes |

## Explicit skip

- Full cron / messaging delivery product
- A full external literature-pipeline product
- PRISMA-trAIce full engine (systematic review only as a **router row** via reporting-guideline router)
