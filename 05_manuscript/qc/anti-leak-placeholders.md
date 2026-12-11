# Anti-leak / placeholders (05 qc · standards only)

**Owner:** `00_orchestrator` at G-05 / Integrity · pre-06. Capability bodies stay in advanced/base.
Inspired by ARS topology/checklists (short original text; no ARS copy).

## Standard

Missing material → **Word comments only**. Never invent filler in body prose. Never add "not tested" / "we did not examine…" **negation lists** (owner de-AI ban).

**Process-negation / disclaimer / CYA / incompleteness (owner 2026-10-21; reinforce 2026-10-23 / 2026-12-03):** Language that flags work not done, tells the reader how **not** to interpret the paper, or stacks legal/CYA hedges **must not appear in the body**. It may appear **only** in Word comments, and every such comment **must** include **suggested replacement text**—not a bare flag. Empirical negative findings that are study results are allowed in the body.

This is a **pattern rule**, not a closed phrase list. Do not maintain a separate disclaimer lexicon. Recognize these classes (examples are illustrative, not exhaustive):

- Process-negation / 未做: 「未做」/「没有执行」/「未进行…」; *we did not* / *not performed* / *was not done* / *not examined*
- Interpretation hedges / 不能解释为: 「不能解释为」/「不应视为」; *should not be interpreted as* / *should not be read as* / *cannot be taken as* / *is not a replacement for*
- CYA / legal stacks: *for research use only* / *not medical advice* / *the authors disclaim* / *A high score should not…*

05 (writing / polish), 06 (review), and 07 (response / revision) **actively scan** the body for this class. On a hit: Word comment with suggested replacement text, and report the suggestion to CC. Do not silently delete or rewrite the body.

**03 must not write this class of language** into a protocol, research brief, evidence pack, journal note, or any manuscript-adjacent prose, and must not plant it for 05 to copy. Scanning and commenting is 05/06/07, not 03.

## Must-check

| id | Check | Fail → |
|---|---|---|
| AL-1 | No placeholder tokens in body (`TODO`, `TBD`, `??`, `XX`, lorem) | 05 Aitee — comment + remove |
| AL-2 | Gaps flagged as Word comments with owner, not invented sentences | 05 |
| AL-3 | No negation-list padding for unrun analyses | 05 — delete / comment |
| AL-4 | No leaked prompt/instruction text in manuscript | 05 |
| AL-5 | Body has no process-negation / disclaimer / CYA / 不能解释为-class hedges (pattern, not a closed list; e.g. 「没有执行」「不能解释为」; *not performed* / *should not be interpreted as* / *is not a replacement for*). Empirical negative findings that are study results are OK. 05/06/07 scan and mark **Word comments only**, and the comment **must** include suggested replacement text; report to CC; do not silently delete or rewrite. Bare flags fail. 03 must not write this class. | 05 — comment with rewrite; 03 does not draft these sentences |

**PASS:** AL-1…5 clean.
**FAIL:** body leak, negation-list, or disclaimer/未做/不能解释为-class in body (or a bare disclaimer comment without suggested rewrite) → rollback **05** (comment + suggested replacement text, report to CC; do not silently rewrite; do not auto-fill).

Shared compose pointer for 06/07: `disclaimer-comment-only.md` under those domains' `qc/`.
