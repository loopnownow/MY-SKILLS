# Scanner parameter registry

This seat stays separate from `{lib_root}\_lab-ref-ranges`: laboratory reference ranges do not enter the scanner registry. When writing Methods, check the manuscript-excerpt workbook first, then cross-check against the DICOM header summary; do not treat the csv as the only SSOT and overwrite the manuscript excerpt.

## Two complementary pieces

- `scanner-parameter-registry.xlsx`: the scanner-parameter registry excerpted from the manuscript (the SSOT cited in Methods). Current business tables cover query, scanner, contrast phase, source, gaps and dictionary (an Excel filter cache name is not a business table).
- `protocol-registry.csv`: the DICOM header summary list. The column contract covers modality, family, canonical name, series and case-directory counts, source and level, vendor and model, field strength and software, body part, slice thickness and spacing, matrix and pixel spacing, reconstruction diameter, kernel and pitch, tube voltage / tube current / exposure, dose-related fields, and the MR-common TR / TE / TI / flip angle. This table carries institution or site fields; it is a machine-readable data row, so do not write cell values into skill prose.

Generator pointer: `{CODES}\tools\lab-reference\scanner_registry_build.py`. This folder has no standalone `schema.yaml` yet; when extending the column contract, do not paste the whole csv table into the skill.

## Procedure

1. When writing scanner parameters in Methods, check the xlsx registry first, then use the csv against the DICOM header summary.
2. Derived parametric maps and MIP reconstructions from the same acquisition are already merged; avoid duplicate rows.
3. Reconstructions with a different slice thickness / matrix / pitch should still be separate rows.
4. Append a new scanner model or a new DICOM list as soon as it registers; for the review cadence see `{lib_root}\_library\INDEX.md` Harvest watch.

The workbook's numeric rows are the data body; this skill keeps only sheet names, column names, and usage.
