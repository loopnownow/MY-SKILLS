# Journal pool library shape (`{lib_root}\_journals`)

The journal-selection workflow and the list bodies still follow this skill's `rules\` and `data\<year>\`. This page only adds the central journal pool's column contract and yearly-refresh convention. Do not extract full journal rows or source-workbook bodies into the skill.

## Column contract

- `journals\index.csv` is the single-table journal pool SSOT, UTF-8 without BOM. Key columns include: `journal, iso, issn, eissn, jcr_year, metric_year, layer, quartile_jif, quartile_jci, jif_2025, jif5, jci, jif_percentile, articles, citations, discipline, publisher, publisher_group, oa_mode, apc_note, l1, l2, l1_source, whitelist, gate, queried_at, source`.
- `jcr_year` = the JCR edition year; `metric_year` = the metric year (the two need not be equal).
- `layer` current values: `1-Q1且IF大于10` / `2-Q1且IF小于5` / `2补-Q1且IF5到10` / `3-Q2` / `4-Q3`.
- `whitelist` multi-values are separated by a semicolon `;` (commas are forbidden): `submitted` / `reviewed` / `bmc` / `mdpi`.
- `gate`: `blacklist` / `graylist` / empty. The list bodies are not in this library; they stay in the skill `data\<year>\`.
- `l1` / `l2` follow `{RULES}\library\library-taxonomy.md`; `l2` may be empty when the discipline can only be fixed to L1, and must then be fixed per project.
- `l1-l2-map.csv` columns: `discipline, journals_in_category, l1, l2, source, note`. Rows with `source=default_other` await the owner's refinement.

Selection-side private tables are flattened under `journals\` with no year folders: `whitelist-submitted.csv` and `submission-prior.jsonl` (cumulative appends, not split by year). Do not write impact factor, quartile or volume/issue fields into `submission-prior`. This library stores no `submission-urls.csv` and no literature PDF, and does not restore a derived `index.xlsx`. Official journal-catalogue PDFs and the JCR source workbook may be kept (gitignore the mutable source tables); neither replaces `index.csv`.

## Procedure

1. After the year rolls, in **July** (after the new JCR release) rebuild `index.csv` as a whole table from that year's edition, updating `jcr_year` / `metric_year` / `queried_at` at the same time; do not hand-edit row by row.
2. Before the rebuild, move the current `index.csv` (and any layer CSVs) to `{DEL}` and record one line in `{lib_root}\_library\MOVED-FROM.md`. Leave no `archive\` in the library.
3. The `reviewed` tag is written into `index.csv` at the July annual refresh; daily appends change the whitelist table only.
4. For journal selection, read this library's `index.csv` plus the skill-side list gates / submission URLs; do not write quartiles back into the URL table.
5. A subproject's candidate journals use tables plus notes only; a superseded manuscript goes to `ref\tmp\`.
