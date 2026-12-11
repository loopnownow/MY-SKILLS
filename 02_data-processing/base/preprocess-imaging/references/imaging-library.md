# Imaging-library source definition and stage

This page is the source definition and five-step stage for the institutional general imaging library; families are not built by disease. Indication filtering stays with `ref_study` and outside the identity boundary. Clinical / phenotype-side sub-libraries still follow the `db-library` self-check contract (see [precheck.md](../../db-library/references/precheck.md)); it is not repeated here. Table names use the current `_modules_<mod>` + `<mod>_value`; do not use the retired old prefix or the old long-table suffix.

## Source and inclusion

- The source is raw DICOM series (the 4 bytes starting at header offset 128 read `DICM`). Conversion products such as `nii` / `nrrd` / `gzip` are not accepted (a derivative is not a source); single files that cannot be grouped are not accepted; batches marked duplicate are not accepted.
- Inclusion: parseable; has `StudyDate` (if missing, still accepted but recorded as `DICOM_NO_DATE`); has a patient identifier or can be judged pseudonymous.
- The survey scans the source recursively by rule (grouping by `SeriesInstanceUID`); do not use 「点名某一个含姓名或病历号的目录」 as the scope.

## Batch keys

`batch_id` is split by scanner vendor and model; for the same model, append the reconstruction kernel and slice thickness when the kernel / kVp / slice thickness differ; open a new batch when one scanner gets a major software upgrade. **Time does not cut batches** (time is written only as `ref_batch` start and end dates; a crossed mix records the matching QC code). A batch is a technical source of variation; treating time as a batch mixes follow-up drift into the scanner effect.

## Four buckets of source cell counts

The imaging library must define source cell counts explicitly: included series row count times the sum of whitelist header-field columns. The four buckets classify by cell and add up to the same total:

- `mapped`: falls into a table column
- `phi`: hits the family-library PHI value set; **counted only, value never stored**
- `constant`: every series in that column shares one value
- `unmapped`: not on the whitelist and not PHI

Fields outside the whitelist go into `unmapped`; do not add columns on the fly. Ledger columns take the shape `series_uid`, file count, bytes, modality, study date, scanner hint, `dir_sha256`. **The directory name does not enter the ledger**.

## Radiomics parameters

An existing results table is loaded first (modality wide table + long table; one row per study or lesion, `entity` is the ROI name, an axis with no ROI is filled `global`; feature names normalized: all lowercase, trailing dot removed, `Shape.` changed to `shape_`). Re-extract only when no results exist: `pyradiomics 3.0.1`, fixed `binWidth=25`, `resampledPixelSpacing=[1,1,1]`, `interpolator=sitkBSpline`, `normalize=False`, feature classes `original + wavelet + log-sigma(1,3,5mm)`. The parameter file and its sha256 go into the batch extraction fields. Different batches must not mix different Params, and must not be pooled.

Build an imaging modality table only when its DICOM exists; do not build empty tables. The family-level and sub-library table list used by the structural gate follows the current `{RULES}\database\db-schema.md` and the build-database contract; on promote apply the delta, and do not overwrite the live rules with the whole old DDL from the rules pack.

## Five-step stage

| Step | Content | Write |
|---|---|---|
| 1 | Read-only survey: series list, scanner list, duplicate series, PHI hits (counted only, no values), cases per batch (too-small pre-check) | stage |
| 2 | Stage database build (DDL read from the rules-pack SCHEMA) + sha256 per database | stage |
| 3 | Gate + reconciliation table + batch profile + sample description | stage |
| 4 | Radiomics (load results when they exist, else re-extract with the fixed parameters) | stage |
| 5 | Land into the real family directory and update the index | **the owner must name it in that round** |

If a leaf name takes a `_` prefix to skip the generic statistics gate, it must build an equivalent check of its own (leaf readme + `<slug>db` + complete tables) and state the substitute convention in the report. When the rules pack lacks an upstream QC file, record the gap; do not silently invent a standard or a validation script to fill it.

## Cautions

- **The directory name is PHI**. Source directories are not renamed; but reports and ledgers are outgoing artifacts, and writing a real directory name into them saves a second PHI copy outside the gate. Outputs use only `dir_sha256` / `series_uid` / counts; examples use placeholders, never real paths.
- PHI enters only the family-library identity tables; business outputs count PHI cells only and never store their values.
- A pseudonymous identifier must not be taken as a real name, and must not be used to merge identities.
