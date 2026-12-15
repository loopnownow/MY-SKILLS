---
name: "vocab"
domain: "05_manuscript"
owner: "05_manuscript/base/vocab/MODULE.md"
---

# vocab

Thin contract: layer names, load order, and pointers. The word lists are pack data; the advanced overrides live in `05_manuscript/advanced/vocab/`.

Lab vocabulary capability body. Load layers in order before drafting:

| Layer | Path | Role |
|---|---|---|
| L1 | `L1/` | Ban phrases / terms / patterns (+ SCI overrides pointer) |
| L2 | `L2/` | Preferred (pointer); approved English in `05_manuscript/advanced/lab-ste/approved-en.tsv` |
| L3 | `L3/` | Specialty nouns (project term-lock) |

See [README.md](README.md) for the live file list. Thin entry: [SKILL.md](SKILL.md).
Glossary evidence seat (four layers + `index.csv`) maintenance and gates:
[references/glossary-maintenance.md](references/glossary-maintenance.md).

`05_manuscript/advanced/vocab/` holds the owner's personal corpus: `05_manuscript/advanced/vocab/L2/preferred-bank.md` (frequency bank), `05_manuscript/advanced/vocab/L2/preferred-advanced.md` (recurring usage), `05_manuscript/advanced/vocab/L3/voice-habits.md` (house overrides and Chinese comment slots), and `05_manuscript/advanced/vocab/L1/sci-overrides.md`. Base keeps the canonical bans and the L1 machine lists; the approved dictionary and de-AI lexicons live in `05_manuscript/advanced/lab-ste/`. Where an advanced row conflicts with a base ban, base wins. Do not duplicate lists here.
