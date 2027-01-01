# Venue currency rule (05 qc · standards only)

**Owner:** `00_orchestrator` at G-05 / find-journal runs.

## Rule

Before trusting any venue template, page limit, anonymity rule, or required section:

1. Identify exact venue + year/cycle + track + article type + stage.
2. Open the **official** author instructions / CFP / Guide for Authors.
3. Record **URL + date checked** (Asia/Shanghai or local lab date).
4. Distinguish initial submission vs revision vs camera-ready.
5. Treat bundled/generic scaffolds as **not** official unless provenance says so.

Never invent a style-file name by bumping a year in an old filename.

## Local journal format record

Journal format requirements are kept locally in `{lib_root}\_journals\format-records\`, so they are not looked up every time. Use the local record in ordinary runs.

- A journal that was selected records only the journal name, ISSN, official author-instructions URL, check date, and article type.
- A journal that was submitted also records the layout itself: font, font size, line spacing, margins, abstract structure, reference format, figure and table placement, and the line numbers and word counts the journal requires. It also keeps an excerpt or page copy of the instructions as checked at that time, for later comparison. When article types of the same journal have different formats, record them separately by article type.
- The records are not written into `journals\index.csv`. `whitelist-submitted.csv` mixes selected and submitted journals in its notes, so not every row there is a submitted journal. Do not invent a journal name, ISSN, URL, date, or layout requirement.
- Recheck the official author instructions when a submission is being prepared, at pre-submit quick QC, or when 城城 names the recheck. If the requirements match the local record, keep using it. If they changed, report the differences to 城城 first and do not overwrite the local record directly. If the official page cannot be opened, keep using the local record and state that this run did not recheck.
- When the journal prescribes no format, the submission version uses 城城's standard format. When the journal states some items and not others, the stated items follow the journal, and the unstated items keep the standard format.
- No new fine id. Rule: `{RULES}\projects\manuscript-docx.md`, 「期刊版式的本地记录」 and 「本地记录的使用与复核」.
Never present a generic scaffold as an official venue template.

**PASS:** currency note present for the locked venue.
**FAIL:** stale or unsourced template claim → rollback **03 find-journal / 05 write-paper**.

Pairs with `venue-compliance-minima.md` VC-2.
