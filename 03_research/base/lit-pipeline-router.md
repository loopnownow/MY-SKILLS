# Lit pipeline router (03 capability · thin)

**Owner:** Victor / `03_research`. Not a cron product; thin pointer only.
**Inspired by:** Yuan1z `nature-literature-pipeline` / `nature-academic-search` / `nature-paper-card` (Apache-2.0 / MIT frontmatter where noted). Short original router; no Feishu/Telegram delivery layer.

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
- AutoResearchClaw pipeline orchestration
- PRISMA-trAIce full engine (systematic review only as a **router row** via reporting-guideline router)

*Attribution: pattern distilled from Yuan1z0825/nature-skills literature skills (Apache-2.0; lit-pipeline MIT in upstream frontmatter).*
