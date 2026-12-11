# IHC ingest mapping (entry layer)

Companion to [`main-workbook-format.md`](main-workbook-format.md) section 4 "IHC": this table lists only merges and exceptions and sets no standard of its own. Analysis cells take the English binary `Positive` / `Negative` only. Raw text stays in the source table or an extra column.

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
| 阳性、`Positive`、弱阳、局灶阳、patchy、`Focal_positive`、`±` | `Positive` |
| 阴性、`Negative` | `Negative` |
| ARID1A-type 「缺失 / 保留」: 缺失, 失表达, `Focal_loss`, 局部缺失 | `Negative` |
| ARID1A-type 「缺失 / 保留」: 保留, `Retained`, 正常表达 | `Positive` |
| Two results in one cell fall on the same side (e.g. `Patchy_positive；Positive`) | merge to that side |
| Two results in one cell conflict (e.g. `Patchy_positive；Negative`) | leave the analysis cell empty; raw text goes to an extra column or the log; do not pick one on your own, and do not fill `Negative` as if blank |

## 3 Blank means negative (keep a record)

A blank in binary IHC (not done or not recorded) is filled into the analysis cell as `Negative`. The source-layer original is not changed. The entry layer records every such cell in an extra table or log: `Patient_ID`, column, raw text (empty), written value `Negative`, rule. Do not write these fills as formal clinical results.

| Situation | Blank value |
|---|---|
| Binary IHC blank (not done or not recorded) | fill the analysis cell `Negative` and keep a 「原为缺失」 record |
| Numeric markers (e.g. Ki67) | do not fill `Negative` or `0`; leave blank as missing |
| Markers that are not a positive/negative binary (e.g. p53 `Wild_type` / `Mutant`) | do not fill `Negative`; leave blank as missing |
| Non-IHC columns such as lymph-node status | this rule does not apply |
| Analysis cells left empty because two results conflict | do not fill `Negative` as if blank |

This file is a tidying target; for historical projects that already run end to end, migrate to it only when the owner names the tidying.
