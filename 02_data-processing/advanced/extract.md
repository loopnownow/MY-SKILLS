# Clinical data extraction

## Purpose

Extract clinical data from txt/docx/pdf, labs, and pathology text already exported off the hospital machine. Use for lab extraction, pathology full text, clinical data extraction, discharge-summary extract. Extraction rules are **label-anchored regex rules stored in the global dictionary** `{RAW}\Family\dict.db`, not in project files; project `meta` records only the run id, snapshot sha, conversions, and overrides applied. Dash / 阴性 = `Negative`, not missing; 未查 / 未做 / blank = `Missing`. Do not invent labs. HIS login clients stay on the hospital machine, never in git.

Advanced layer: `02_data-processing/advanced/extract.md`. Scripts stay under `{code_clean_data}\clinical-data-extraction\`, not in this repo.

## When it applies
- Extract patient info from .txt / .docx / .pdf (name, sex, age, outpatient ID)
- Extract lab markers (CBC, liver/renal panels, glucose/lipids, tumor markers, etc.)
- Discharge summary / admission-note content extract
- Clinical merge, dedupe, formatting

HIS / PACS login and query clients run only on the hospital machine and **must not enter this repo**. This skill only handles text/docs already exported locally.

## Global regex rule tables

The rule tables live in the global dictionary `{RAW}\Family\dict.db`. CJK is allowed **only** in extract-related tables (alias, pattern, enum source values, fixture text); business-table values stay ASCII (gate D105).

| Table | Role |
|---|---|
| `canonical_item` | standard v1 canonical definition: `canonical_id`, standard name, `unit_si`, `decimals`, `enum_id`, cluster, status, version, source; extraction meta aggregates project `dict` rows first and falls back here |
| `item_alias` | canonical item id, standard name, aliases / surface variants (CJK allowed) |
| `enum_set` | named enum domains: `sex = Male|Female|Missing`, `split = train|test`, `binary = Positive|Negative|Missing`, `smoking = Never|Former|Current|Missing` |
| `enum_map` | source token → enum value |
| `unit_conversion` | unit old → SI factor / offset / source; assay-dependent conversions are not applied silently |
| `extract_rule` | rule id, `canonical_id`, label anchor, regex with named groups `value` / `unit` / `op` / `qualifier`, priority, status, snapshot version |
| `extract_fixture` | mandatory ≥1 positive and ≥1 negative fixture per rule, with expected output |
| `extract_override` | explicit per-project overrides (for example `allow_censored`) |
| `ref_range` | reference intervals used to exclude reference-range text from extraction |

The global `dict` also gains `cluster`, `decimals`, `full_name_en`, `unit_old`, `conversion`, `conversion_source`, and `status`; `canonical_id` is backfilled. The global dictionary is the authority for full names, units, decimals, and conversions. Project `meta` records only run id, snapshot sha, conversions, and overrides applied — not the regex.

Ambiguous surface aliases are not auto-filled: renal `eGFR` is `lab.egfr` and pathology / molecular `EGFR` is `pth.egfr`; `NLR` / `PLR` are only the derived items `lab.nlr` / `lab.plr` (`role=derived`, `unit=ratio`, decimals 2), never the numerator / denominator cell counts. Decisions are recorded in `dict.status` / `description`.

## Extraction pipeline

```text
docx/txt/pdf
  -> normalize (superscripts first, NFKC, µ/μ/u, full/half width, whitespace)
  -> label-anchored regex match (named groups: value / unit / op / qualifier)
  -> numeric parse (thousands separators, comparators, ranges, ±)
  -> SI unit conversion
  -> round to dict.decimals
  -> enum mapping
  -> plausibility check (dict `plausible_low` / `plausible_high`, ref_range exclusion)
  -> staging: extract_run / extract_hit / extract_review
  -> manual review
  -> promote to `cln` with extract_apply
```

- **Never direct-write to `cln`.** A value reaches the entry layer only through the staging / review / promote path. Gate D103 covers extraction staging, the no-direct-`cln`-write rule, and fixture presence.
- `extract_run` records the run id and snapshot sha; `extract_hit` records provenance (below); `extract_review` holds conflicts, unmapped enums, implausible values, and assay-dependent conversions.
- `extract_apply` promotes only reviewed rows; the project `meta` records the run id, snapshot sha, conversions applied, and overrides.
- The four staging tables are the optional schema-v1 module: `newdb.py --with-staging` creates them and writes `meta.staging_version`; existing libraries use the explicit migration / read-only check (`migrate_staging_v1.py`), not silent on-demand table creation.
- `dict.decimals` controls rounding (0–2 per item; integer analytes / scales 0); do not force 1–2 decimals everywhere.

## Provenance

Every promoted value records: extract_run id, rule id, source document, source sha256, locator (page / line / character offsets), raw matched text, unit and conversion applied, override id, and reviewer. A value with no provenance is not promoted. `meta` keeps the run ids / shas so a later audit can replay the extraction.

## Fixtures and exclusions

- Every rule must carry **≥1 positive and ≥1 negative fixture** (`extract_fixture`). A rule without both does not run (gate D103).
- Exclude reference ranges, mean±SD / CI, Table 1 aggregates, and 未查 / 未做 / not reported from extraction.
- `<` / censored values are **not** written by default; only `allow_censored` (opt-in via `extract_override`) permits them. A tumor-marker detection limit is otherwise handled under the IHC / threshold rule, not as a fabricated numeric value.
- **Fixtures cover current HIS layouts** (label / project code / value, HBsAg value + `(-)` + unit, template fields) and stay provisional for new report layouts until those reports are available.
- **Rule v2** supports the HIS three-line layout for numeric rules; the admission front-sheet template fields (death patient autopsy, rescue `: times`, front-sheet options) have context guards. Unit conversion is explicit for kPa/mmHg, while assay-dependent insulin and HBsAg COI / S-CO units are staged for review.

## Value rules

- **Missing:** `未查` / `未做` / blank / not reported → `Missing` for categorical columns; numeric missing stays blank / NULL. One column, one domain.
- **Negative:** explicit 阴性, 未见, `-` → `Negative`. IHC: any `+` (`1+` / `2+` / `3+`) = `Positive`; `-` / 阴性 / 未见 = `Negative`; 未查 / 未做 / blank = `Missing`. The old rule that a blank binary IHC cell meant `Negative` is retired.
- **Reader:** manual / human-read values record `reader = doctor` in `meta`; instrument read = `instrument`; unknown = blank.
- **Full marker-name match:** `ER` must not hit `HER2`; require a non-letter (or word boundary) before the marker name. For `P16`, mottled / patchy → `Mosaic` alone; do not fold into `Positive`.
- **Category labels in English** (`Positive` / `Negative` / `Missing`); rules in `{RULES}\core\workspace-layout.md` — do not write a second set here.

## Core workflow

### 1. Text/document extract
```
[Step 1] Walk all .txt / .docx / .pdf under the directory
[Step 2] Normalize the text, then match markers with the label-anchored regex rules
         from the global dict (`extract_rule` / `item_alias`), not a per-script keyword list
[Step 3] Extract patient basics and lab results into staging (extract_run / hit / review)
[Step 4] Convert units to SI, round to dict.decimals, map enums; record conversions in `meta`;
         output columns use standard names (headers may carry the unit, cells keep the number only)
[Step 5] Review, promote to `cln`, and write the extract QC / run record
```

### 2. HIS client (not in A)

HIS login automation must not live in A. Hospital-system clients stay on the hospital machine and are never committed to git. Do not add Selenium/HIS URLs, usernames, or passwords here. Feed this skill exported txt/docx/CSV only.

## Key rules
1. **Rules in the global dict**: all marker aliases, enums, unit conversions, and regex rules live in `{RAW}\Family\dict.db` rule tables for easy add / remove; project files hold no regex.
2. **Soft-coding**: paths, keywords, and output files as top-level config.
3. **Units**: convert values to SI; record old → new conversion in `meta` (`unit_old`, `conversion_factor`, `conversion_offset`, `conversion_source`); do not silently convert assay-dependent units (D-dimer FEU/DDU, troponin, and similar) — send them to review.
4. **Checkpoint resume**: after a query/extract interrupt, continue from the last position.
5. **Maximize extraction**: prefer complete extract; report omissions to the user for decision.
6. **Dedupe merge**: merge same-patient rows; record repeated content once.
7. **IHC**: pull from pathology **full text** (`marker (result)`). A structured column is kept in the library / source; if it is dropped at the analysis-entry layer for strictly >50% missing (see `02_data-processing/base/clean-data/references/main-workbook-format.md`), parse the value from full text through staging and promote it — do not fabricate a structured column.
8. **Negative is not missing**: parenthetical `-` / `－` / `—` / `阴性` encode as `Negative`; `未查` / `未做` / blank encode as `Missing`; never drop a negative as empty.
9. **Full marker-name match**: `ER` must not hit `HER2`; require a non-letter (or word boundary) before the marker name. For `P16`, mottled/patchy → `Mosaic` alone; do not fold into `Positive`.
10. **Any `+` is Positive**: in IHC, any `+` (`1+` / `2+` / `3+`) = `Positive`; `-` / 阴性 / 未见 = `Negative`; 未查 / 未做 / blank = `Missing`; record `reader = doctor` for manual interpretation.
11. **Censored values**: `<` / censored values are not written by default; only an explicit `allow_censored` override permits them.
12. **Exclusions**: exclude reference ranges, mean±SD / CI, Table 1 aggregates, and 未查 / 未做 / not reported.
13. Category labels in English (`Positive` / `Negative` / `Missing`); rules in `{RULES}\core\workspace-layout.md` — do not write a second set here.

## Initial coverage

Initial coverage is taken from `360ID.py` (found as `.../360ID.py`, not `360.py`; read this round at `D:\MyProjects\reviewing\lxf_RC\ref\code-gates\scripts\360ID.py`). Its field list and label-anchored patterns are the reference; improve the regexes rather than copying them as-is:

- **Demographics:** id, name, gender, age, ID card; admission date.
- **Clinical text:** diagnosis, pathology diagnosis, past history, personal history, death / automatic discharge.
- **Comorbidity keyword flags:** COPD, pulmonary hypertension, atherosclerosis, CKD, splenomegaly, hepatic encephalopathy / anxiety and related neuropsychiatric terms, GI bleeding, ascites, hypertension / hyperlipidemia / diabetes, cirrhosis, polyps / obstruction, colorectal cancer / adenocarcinoma, cholecystitis / cholangitis, anemia, appendicitis, ulcer, urinary infection.
- **Measurement / lab fields:** blood pressure; ALT, AST, ALB, TBIL, TBA, RBC, WBC, PT, INR, ammonia, CRP, PLT, lactate, insulin, glucose, HbA1c, urea, creatinine, UA, TG, TC, LDL-C, HDL-C, AFP, CEA, CA125, CA199, ferritin, fecal routine, HBsAg, oxygen partial pressure, CO2 partial pressure.
- Also include the current skill's lab list.

Improve the regexes: use named groups, word / label boundaries (so `ER` does not hit `HER2`), escaped units, multi-line label anchors, and a positive + negative fixture per rule. Do **not** copy the reference script literally: ad-hoc per-marker regex duplicates, hard-coded drive paths, fixed `ANSI` encoding, and `list(set(...))` that loses order are not rule-table material.

## Bundled scripts
- `{code_clean_data}\clinical-data-extraction\extract_pipeline.py` — rule-driven extract / review / promote CLI; reads the global rule tables, writes staging only, dry-run by default
- `{code_clean_data}\clinical-data-extraction\extract_rules_seed.py` — rule + fixture seed (rule v2 HIS layouts, canonical item-backed metadata)
- `{code_clean_data}\clinical-data-extraction\seed_extract_rules.py` — INSERT-only seeding script with backup/fixture gates
- `{code_clean_data}\clinical-data-extraction\extract_patient_data.py` — legacy single-document txt template
- `{code_clean_data}\clinical-data-extraction\extract_docx.py` — legacy batch docx template

The pipeline CLI reads the rule tables from the global dict and stages results; it does not write `cln` directly. The two legacy templates do not read the rule tables or stage.
