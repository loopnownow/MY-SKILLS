---
name: "preprocess-imaging"
domain: "02_data-processing"
description: Imaging I/O and ROI/reader QC; longitudinal delta-habitat (registration gates, baseline habitats, propagation, Δ).
owner: "02_data-processing/base/preprocess-imaging/MODULE.md"
---

# preprocess-imaging

Capability body: [MODULE.md](MODULE.md). Do not duplicate it here.

Recipes:

- [references/imaging-library.md](references/imaging-library.md) — 影像库源定义、批次键、源格数四桶、目录名即 PHI、固定组学参数、五步 stage
- [references/scanner-registry.md](references/scanner-registry.md) — `{lib_root}\scanner-registry` 工作簿与 DICOM 头汇总的取用
- [references/acquisition-and-parametric-maps.md](references/acquisition-and-parametric-maps.md) — 采集与参数图
- [references/data.md](references/data.md) — 影像格式、标签与可及性措辞
- [references/rs-fmri-pipeline.md](references/rs-fmri-pipeline.md) — 全 Python（ANTsPy）静息态主链：已定口径、与博文默认的差异、检查清单
- [references/delta-habitat-radiomics.md](references/delta-habitat-radiomics.md) — 纵向 delta-habitat
- [references/lesion-selection.md](references/lesion-selection.md) — 病灶选择
- [references/mask-geometry.md](references/mask-geometry.md) — 掩膜几何
- [references/reader-protocol.md](references/reader-protocol.md) — 读片协议
- [references/reproducibility-qc.md](references/reproducibility-qc.md) — 可重复性 QC

Retired id `imaging-io` is not a runtime id; do not recreate that tree.
