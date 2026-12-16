# IHC ingest mapping (entry layer)

Companion to [`main-workbook-format.md`](main-workbook-format.md) section 4 "IHC": this table lists only merges and exceptions and sets no standard of its own. Analysis cells take the English binary `Positive` / `Negative` / `Missing` only. Raw text stays in the source table or an extra column. Manual / human-read values record `reader = doctor` in `meta`.

## 1 Write the number when one exists

| Source-cell situation | Analysis cell |
|---|---|
| A concrete number (e.g. Ki67 `0.30` or a percentage) | keep the number only; the unit goes in the header |
| One cell holds both a number and a positive/negative call | take the number |
| English `Positive` / `Negative` already present | do not overwrite |
| A positive/negative call only, no number | apply the section 2 binary rule; do not code a positive as a fake number |
| Tumor-marker detection limit (e.g. `<2.00`) | still take the number as the threshold value; do not apply the IHC rules |

## 2 Merging when there is no number

| Source value (including common spellings) | Analysis cell |
|---|---|
| Any `+` (`1+` / `2+` / `3+`, or 「+」), 阳性, `Positive`, 弱阳, 局灶阳, patchy, `Focal_positive`, `±` | `Positive` |
| `-` / `－` / `—`, 阴性, 未见, `Negative` | `Negative` |
| 未查, 未做, blank / empty | `Missing` |
| ARID1A-type 「缺失 / 保留」: 缺失, 失表达, `Focal_loss`, 局部缺失 | `Negative` |
| ARID1A-type 「缺失 / 保留」: 保留, `Retained`, 正常表达 | `Positive` |
| Two results in one cell fall on the same side (e.g. `Patchy_positive；Positive`) | merge to that side |
| Two results in one cell conflict (e.g. `Patchy_positive；Negative`) | leave the analysis cell empty; raw text goes to an extra column or the log; do not pick one on your own, and do not fill `Negative` as if blank |

Any `+` (1+ / 2+ / 3+) is `Positive`; the old rule that a blank binary IHC cell meant `Negative` is retired.

## 3 Missing is missing (not Negative)

`未查` / `未做` / blank in binary IHC (not done or not recorded) is recorded as `Missing`, not `Negative`. The source-layer original is not changed. Record `reader = doctor` in `meta` for manual interpretation; when a source cell records both a number and a call, section 1 wins.

| Situation | Missing value |
|---|---|
| Binary IHC not done / not recorded (未查, 未做, blank) | `Missing` (do not fill `Negative`) |
| Numeric markers (e.g. Ki67) | do not fill `Negative`, `Missing`, or `0`; leave blank as numeric missing |
| Markers that are not a positive/negative binary (e.g. p53 `Wild_type` / `Mutant`) | do not fill `Negative`; leave as missing |
| Non-IHC columns such as lymph-node status | this rule does not apply |
| Analysis cells left empty because two results conflict | do not fill `Negative` as if blank |

This file is a tidying target; for historical projects that already run end to end, migrate to it only when the owner names the tidying.
