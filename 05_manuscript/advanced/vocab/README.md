# 05_manuscript advanced vocab (personal corpus + overrides)

Canonical L1/L2/L3 **bans and base lists** live in `05_manuscript/base/vocab/` (`SKILL.md` + `MODULE.md` + `05_manuscript/base/vocab/L1/ban-phrases.md` + `05_manuscript/base/vocab/L1/ban-terms.yaml` + `05_manuscript/base/vocab/L3/lab-ste.md`). The approved dictionary and de-AI lexicons are canonical in `05_manuscript/advanced/lab-ste/`.

This folder carries the owner's **personality / voice / habits** that base must not hold:

| File | Role |
|---|---|
| `L1/sci-overrides.md` | lab-specific SCI overrides on top of the base ban lists |
| `L2/preferred-bank.md` | the frequency bank: what the owner actually writes, with counts (QCV source) |
| `L2/preferred-advanced.md` | the owner's recurring writing phrases, with bank counts |
| `L3/voice-habits.md` | house overrides that beat generic STE defaults + Chinese comment five-slot habit |

**Conflict rule:** base stays canonical for bans and base lists — where an advanced row and a base row disagree, base wins; counts never lift a ban. The only ban authority is `05_manuscript/base/vocab/L1/ban-terms.yaml`. Advanced files are a QCV/voice source (S3-S4), not a first-pass rule set.

The counters live in `{CODES}\tools\vocab-harvest\`. They read `<GLOSSARY_ROOT>\banks\paras.jsonl` and need `SKILLS_ROOT` for the
ban list — both env vars, no lab default; a missing env exits 1.
