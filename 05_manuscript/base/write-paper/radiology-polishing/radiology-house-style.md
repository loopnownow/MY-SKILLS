# Radiology house style

> Confirm specifics against the current _Radiology_ author instructions; conventions below
> are durable.

## Voice & tense
- **Active voice is acceptable and encouraged** for clarity (_Radiology_ does not mandate
  passive); use whichever is clearer. "We trained the model" is fine.
- **Tense**: Methods and Results in **past** tense ("314 patients were included," "AUC was
  0.88"); established knowledge in present; what figures show in present ("Figure 2 shows").

## Spelling & terminology (American English)
- color, tumor, fetal, esophagus, catheterization, analyze, hematoma, edema, gray (US).
- "radiologist," "reader"; specify experience ("with 8 years' experience").
- Use SI/clinical units consistently; space between number and unit (5 mm, 3 T, 1.5 T;
  exception: 90° and %). Use "T" for tesla.
- **No underscore character `_` in body text.** Replace `_` with a space (e.g. `T1_weighted` → `T1 weighted`). This concerns the `_` character, not Word underline formatting. Do not paste pipeline key names (`SEED`, `TRAIN_RATIO`, `settings.ini` keys) into the body; write the procedure in words. Related QC: `../../../qc/manuscript-local-qc.md` (`pipeline_tokens_banned`).

## Abbreviations
- Define at **first use** in abstract and again in main text; avoid in the Title and in **Key
  Results**; don't over-abbreviate (a rarely-repeated term stays spelled out).
- Standard ones (MRI, CT, AUC, ROC) still defined per journal rule.
- **Figure legends and table notes (lab house rule):** expand an abbreviation, or give the same explanatory note, **once** in the manuscript; later figures and tables need not repeat an expansion or note already given. A unique abbreviation or note that has not yet appeared still belongs on that display. This is not a licence to leave a display without its unique symbols, *n*, or tests, and it does not override a named journal's caption rule.

## Numbers
- Generally spell out numbers beginning a sentence (or recast); use numerals with units and
  for measurements/stats. Be consistent.
- Add the **n** behind percentages: "65% (204 of 314)."

## Concision (cut these)
- Keep prose concise; cut padding.
- "here" (referring to the present work): write "this study".
- "It is worth noting that," "It should be emphasized," "In order to" (→ "to"), "a total
  of," "very/quite," "novel/cutting-edge," "robust" as filler.
- Nominalizations → verbs ("performed an evaluation of" → "evaluated").
- "described below" / "criterion described below" / "as follows": name the criterion or the Methods subsection.
- "No uniformly accepted definition of X exists" (and kin): state the definition this study used; do not open with the negative.

## Structure-level
- One idea per sentence; one message per paragraph (first sentence states it).
- Keep each claim next to its evidence; don't separate a number from its CI.

## Nature-family house-style deltas (apply instead of the rows below when the venue is Nature-portfolio)

Everything above except this section is _Radiology_-specific. When polishing for a Nature-family
venue, keep the clarity/concision/structure-level rules (they're not journal-specific) but swap:

| Element | _Radiology_ (above) | Nature-family |
|---|---|---|
| P-value leading zero | Omitted (`.03`) | Commonly retained (`0.03`) — confirm live, see `stat-reporting.md` |
| Reference style | AMA/numbered per _Radiology_ convention | Numbered, strictly in order of first citation (Vancouver-style superscript) → `../radiology-citation/export-formats.md` |
| Abbreviations | Defined at first use; avoided in Key Results | Defined at first use; avoided almost entirely in the abstract (no Key Results box exists — see `../../../advanced/venue/nature-family-shape.md`) |
| "Summary statement" / "Key Results" labels | Required section labels | **Do not use these labels** — they signal the wrong house style; fold the equivalent single-sentence claim into the abstract's last sentence |
| Section labels in Methods | Continuous prose under "Materials and Methods" | Short labelled subheadings are typical; Methods often runs online-only after References |

Spelling (American English), unit spacing, and number/percentage formatting conventions in this
file are reasonable defaults for either venue unless the specific journal's style guide says
otherwise — these differ far less across venues than the items in the table above.
