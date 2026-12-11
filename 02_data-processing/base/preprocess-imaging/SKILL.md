---
name: "preprocess-imaging"
domain: "02_data-processing"
description: Imaging I/O and ROI/reader QC; longitudinal delta-habitat (registration gates, baseline habitats, propagation, Δ).
owner: "02_data-processing/base/preprocess-imaging/MODULE.md"
---

# preprocess-imaging

Capability body: [MODULE.md](MODULE.md). Do not duplicate it here.

Recipes:

- [references/imaging-library.md](references/imaging-library.md): imaging-library source definition, batch keys, the four source-cell buckets, directory name is PHI, fixed radiomics parameters, five-step stage
- [references/scanner-registry.md](references/scanner-registry.md): the `{lib_root}\scanner-registry` workbook and how to use the DICOM header summary
- [references/acquisition-and-parametric-maps.md](references/acquisition-and-parametric-maps.md): acquisition and parametric maps
- [references/data.md](references/data.md): image formats, labels, and accessibility wording
- [references/rs-fmri-pipeline.md](references/rs-fmri-pipeline.md): the all-Python (ANTsPy) resting-state main chain, settled conventions, differences from the blog defaults, checklist
- [references/delta-habitat-radiomics.md](references/delta-habitat-radiomics.md): longitudinal delta-habitat
- [references/lesion-selection.md](references/lesion-selection.md): lesion selection
- [references/mask-geometry.md](references/mask-geometry.md): mask geometry
- [references/reader-protocol.md](references/reader-protocol.md): reader protocol
- [references/reproducibility-qc.md](references/reproducibility-qc.md): reproducibility QC

Retired id `imaging-io` is not a runtime id; do not recreate that tree.
