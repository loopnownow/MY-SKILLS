# Figure QA minima (05 qc · standards only)

**Owner:** `00_orchestrator` at G-05 / Integrity · pre-06.
Short pass/fail only; no gallery/scripts.

## Pre-submission (pass/fail)

| id | Check | Fail → |
|---|---|---|
| FQ-1 | Every panel maps to a one-sentence core claim (or marked supplementary) | 05 |
| FQ-2 | Final width/height within target venue limits; text readable at print size | 05 |
| FQ-3 | Panel labels present and consistent; color not red/green-only; grayscale still interpretable | 05 |
| FQ-4 | Quantitative panels meet `figure-stats-legend.md` minima | 05 / 02 |
| FQ-5 | Source data or script path traceable for quantitative panels | 02 / 05 |
| FQ-6 | Microscopy/blot: calibrated scale bar (not magnification alone) when applicable | 05 |

## Image-integrity minima

| id | Check | Fail → |
|---|---|---|
| II-1 | Crop / contrast / gamma / pseudo-color / stitching recorded when applied | 05 |
| II-2 | No unexplained panel reuse across figures; reuse disclosed if intentional | 05 / ethics |
| II-3 | Global adjustments preferred; selective local edits that hide background/bands → FAIL | 05 |
| II-4 | Raw ↔ processed link available or Word-commented as author input needed | 05 / user |

**Final page size:** Check each figure at the final page size for font size, overlap, and consistency between the caption and the data. This stays in this figure QC and in the existing 02 and 05 figure checks. QC comments only and does not redraw the figure. Do not open a new fine id.

**House rule (abbreviations / notes, once per manuscript):** Do not FAIL or comment a later figure or table solely because its legend or note omits an abbreviation expansion or the same explanatory note already given once in this manuscript. A unique abbreviation or note that has not yet appeared still belongs on that display. This is a lab house rule; it does not waive unique symbols, *n*, or tests, and it does not override a named journal's caption rule.

**PASS:** FQ-* + applicable II-* clean or commented.
**FAIL:** missing integrity disclosure on image panels, or claim panels without legend minima → rollback **05**.
