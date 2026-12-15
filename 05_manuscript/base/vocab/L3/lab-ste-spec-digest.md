# lab-ste-spec-digest

**Absorbed:** 2026-10-23 thin index from former `_library\lab-ste\` (SPEC + config + CHANGELOG) — the `lab-ste` park copy is **not found** under `{DEL}\_keep-do-not-purge\_by-function\harvest-park-retired-20261114\harvest-sources-park\`; the full tree was restored to `{doc_lab_ste}` on 2026-11-14.
**Full narrative/examples:** advanced layer only — do not re-vendor `Lab-STE-SPEC.md` / `spec.html` / `tools/` into base.
**Version on absorb:** 0.2.1
**Everyday rules:** `lab-ste.md` (same folder). **Lexicons / approved EN / term-lock-default:** `{doc_lab_ste}\lexicons\*.tsv`, `{doc_lab_ste}\approved-en.tsv`, and `{doc_lab_ste}\term-lock-default.tsv` (advanced lab-ste is canonical).

## Live pointers (after move)

| Role | Path |
|---|---|
| Durable full tree | `{doc_lab_ste}\` (restored from park on 2026-11-14) |
| HISTORIC park (cleared; do not resolve) | ~~`{DEL}\_by-project\library-methods-20261023\lab-ste\`~~ |
| Tools | `{CODES}\tools\lab-ste\` (set `SKILLS_ROOT`) |
| HTML | `{doc_lab_ste}\spec.html` |

## Rule ID index

| Family | IDs |
|---|---|
| EN | EN-S01 sentence length · EN-V01 voice · EN-L01 one word one POS/sense · EN-VB01 verbs · EN-R01 reference · EN-N01 noun strings · EN-T01 tense · EN-C01 clauses/which |
| ZH | ZH-S01 · ZH-SUB01 · ZH-R01 · ZH-NOM01 · ZH-DE01 · ZH-BEI01 · ZH-Q01 · ZH-ID01 · ZH-TERM01 · ZH-PUN01 |
| AI | AI-L01 lexicon · AI-S01 sentence patterns · AI-D01 discourse · AI-F01 format |
| Comment | CM-01 five slots |

## Conflict order (SPEC §8)

1. Term lock / numerics / stats / citations
2. Factual accuracy (no meaning/negation flip)
3. STE readability
4. de-AI frequency

## Profiles (`config.yaml`)

| Profile | Use |
|---|---|
| `manuscript-methods-en` | Methods EN (with house **conventional_passive** override) |
| `review-comment-zh` | manuscript-face comment five slots |
| `llm-reply-zh` | Chinese LLM reply hygiene |
| `manuscript-id-en` | I/D readability + de-AI (no approved-lexicon coverage force) |

Numeric thresholds stay in `{doc_lab_ste}\config.yaml` — do not hard-code a second copy in skills (see `lab-ste.md`).

## Standing overrides (unchanged)

05/06 house rules win over Lab-STE defaults — listed in `lab-ste.md` (Methods passive, Compared/set/attenuation bans, Track Changes ownership, L1 ban table SSOT).

## Not absorbed into base vocab

- `tools/*.py` (now in `{CODES}\tools\lab-ste\`), `spec.html` (in `{doc_lab_ste}\`), full SPEC example bodies
- Per-project term-lock tables (stay with studies)
