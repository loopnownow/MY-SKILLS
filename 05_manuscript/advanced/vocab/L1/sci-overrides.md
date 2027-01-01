# L1 SCI overrides

**Load after L1 ban words/patterns.**

## Academic override (mandatory for SCI manuscripts)

A general de-AI pass is aimed at ordinary prose. For Aitor imaging SCI manuscripts, apply these overrides:

1. **Do not** insert colloquial "you" / room-narrator voice into Methods/Results/Discussion.
2. **Methods** may stay predominantly **passive** (lab house style) — do not force active voice in Methods.
3. **Never** change numbers, P, CI, HR/OR, units, citations, or ethics IDs.
4. Prefer structural burstiness (sentence length mix) over informal register.
5. **Hard ban** em-dash (replace with parentheses) and `≈` (write about/exact); **en dash allowed** for ranges, CIs and page spans (`5–10 mm`, `95% CI: X–X`), ASCII hyphen also fine; **Unicode minus allowed** (U+2212) for signed numbers / difference spans (`−0.32`, `Q3−Q1`); **discourage** colon in running prose (label colons stay); **hard ban** semicolon (`;` and `；`) and slash (`/` and `／`) joining two words. Exceptions and scope: `{RULES}\core\execution.md` §5 「标点」 and `05_manuscript/base/vocab/L1/ban-phrases.md`. See Aitor-format.md + ban-phrases.md.
6. Forbidden academic fluff is owned in manuscript-core hard rules + `05_manuscript/base/vocab/L1/ban-phrases.md`.

## Structure-level tells (Introduction first) — mandatory for SCI manuscripts

AI-writing detectors read structure before vocabulary. Repeated frames and enumerations are the strongest signal in an Introduction. Apply these bans to the **Introduction** now; extend to Discussion only when the user explicitly asks. The fix is structural, not lexical.

Forbidden:

1. **Study lists.** Consecutive sentences that each report one study ("In N patients, … A later study of N … In a multicenter study of N …"). Fold two or three results into one comparative sentence, then judge them.
2. **Parallel frames.** Three or more sentences in a paragraph with the same opening words or the same syntax. Two items may be parallel; three may not.
3. **Triplets as rhythm.** More than one "X, Y, and Z" series per paragraph. Prefer two items, or name the one that matters.
4. **Number-and-cite chains.** A run of three sentences that each carry a number and a citation.
5. **Balanced contrasts as filler.** "not only … but also", "on the one hand … on the other".
6. **Connector chains.** Consecutive sentences opened by *However*, *Moreover*, *Therefore*, *In addition*. One connector per paragraph, only where the logic turns.
7. **Uniform sentence length.** Three consecutive sentences within ±3 words of each other.

Rewrite moves: put the number inside a comparison; change the grammatical subject (study, method, question, gap); end the paragraph on the judgement, not on a citation; cut the weakest of three.
