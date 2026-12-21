# House layout defaults and journal-override comparison

The layout baseline for this group's manuscripts, used as the left column of the two-column "期刊值 vs house 默认" comparison. When applying a journal, what the journal states explicitly overrides house, what it does not state keeps house, and conflicts go to the author for a decision.

The hard-gate SSOT is `{RULES}\projects\manuscript-docx.md` §1 版式 (do not change the source manuscript layout + new-draft body defaults). Applying a journal must be named in that turn, and the result is saved as a separate 「目标刊格式版」; never change the master copy in place. This page supplies the house comparison defaults only; it does not create hard-gate clauses of its own.

## Page and paragraph defaults

- Page: A4 `21.00×29.70cm`, `2.54cm` on all four sides.
- Every paragraph (not just body text): `style='Normal'`, `align=JUSTIFY (3)`, `before=0 after=0 line=360 rule=auto jc=both`, `12.0pt Times New Roman #000000`. line=360 means 1.5 line spacing.
- Page number: centered in the footer on every page, in the same 12 pt Times New Roman.
- No other formatting: character spacing before/after 0, left-to-right direction, no background fills, borders, or custom styles unless a named target journal requires them.

## Style table (bold / italic)

| Position | Form |
|---|---|
| Title | Bold + italic |
| Authors / Affiliation | Italic |
| `Corresponding author:`, `Funding:`, `Ethics:`, `Acknowledgments:`, `Author contributions:`, `Data availability:` | Bold label + italic placeholder (e.g. `[name, email, address]`, `[IRB Date/NO / empty]`) |
| `Highlights`, `Abbreviations`, `Abstract` | Bold label, italic content below it |
| Labels such as `Objective:` inside the Abstract | Bold label run, italic body text, bold only up to the colon |
| `Table 1.`, `Figure 1.` | Bold label + italic caption/legend |

## Structural defaults

| Item | house default |
|---|---|
| Running title | ≤50 characters, no abbreviation, no colon |
| Title | No colon, no abbreviation |
| Keywords | 5–8, lowercase unless a proper noun |
| Abbreviations | Alphabetical, only terms used ≥2 times in the body |
| Highlights | 3 items, one sentence each; main finding, incremental value, and a further endpoint respectively; endpoint names allowed, numbers banned |
| Abstract | Six labels; its Methods sentence must mirror the body Methods subsection names (traceable in one direction) |
| Methods | Fixed order of 14 sections, no citations |
| Results | Subsection names and order match Methods, one to one |
| References | Vancouver, numbered by first appearance, every entry with a DOI; flush left with no hanging indent, no clustered citations (no ranges) |

## Conflict resolution choices

Choose one of three; never change content silently:

1. Replace with the journal value (when the instructions state it explicitly).
2. Keep the house default and mark the item as not overridden.
3. Hand to the author for a decision (when content trade-offs are involved; do not delete sentences or change conclusion numbers on your own).

## Acceptance evidence for a layout change

- Revision counts: record the `w:ins` / `w:del` counts together with the paragraph and table counts (measured example: `w:ins=11`, `w:del=12`, 194 paragraphs, 2 tables).
- Read the `accepted` full text back paragraph by paragraph as a spot-check, confirming no placeholder remains.
- Render once more and compare the layout; how the plain text looks is not evidence.

## Procedure

1. Take the target journal's author instructions and build a two-column "期刊值 vs house 默认" difference table: word count, abstract structure, keyword count, figure and table counts, reference style, font and line spacing, blinding requirements.
2. Decide item by item (replace / keep / hand to the author).
3. Apply the layout: change paragraph style, font, line spacing, and label bold/italic per the table above; do not change conclusions or numbers.
4. Put every change through Word Track Changes, so each one is locatable in the revision layer.
5. Acceptance: read paragraph and table counts back + revision counts + a per-paragraph `accepted` spot-check + one more render-and-compare.
6. Deliver the tracked version and a change list (which item changed, and which instruction it follows); add the clean version only when the owner names it this turn (`{RULES}\projects\manuscript-docx.md` §M5).

## Cautions

- A house default is not a journal value: this group's Keywords default is 5–8, while existing records show Acta Radiologica requiring ≤6; when applying that journal, the journal value overrides, and the house value must not be treated as the compliance standard.
- `[PLACEHOLDER]` and bracketed writing instructions are typesetting-stage scaffolding and must be fully removed before submission.
- Layout can be verified only at the docx paragraph / section level: only a paired before/after dump lets you recompute line=360 and the 2.54cm margins.
- Change format and content separately: a format revision batch must not carry number or conclusion changes.
- Chinese versus English figure titles, keyword separators, and abstract word counts are journal special cases and cannot be extrapolated from the house default.

## Known limits

- The house default was distilled from this group's 5 manuscripts and is not mapped item by item to any specific journal's instructions.
- Whether the 「Methods 14 节顺序」 is accepted by a target journal is not yet verified; when applying a journal, its requirements govern, and reorder if needed and record it in the change list.
