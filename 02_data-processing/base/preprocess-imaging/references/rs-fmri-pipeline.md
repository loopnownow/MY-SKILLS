# Resting-state fMRI pipeline (all-Python: ANTsPy + nibabel/scipy)

Scope: one resting-state BOLD series per subject, a T1w image, and a group
comparison. The chain runs in Python: ANTsPy for T1 segmentation, coregistration
and T1-to-MNI normalization; nibabel/scipy for I/O, motion, regression and
filtering; statsmodels/scipy for group statistics. It is deliberately separate
from any fMRIPrep/container chain:
fMRIPrep may exist as an optional parallel chain, but its defaults must never be
substituted into this study definition.

The four blog posts listed under *Source skeleton* describe step order, file
layout and report pages. They are **not** the rule set. Where a blog default
conflicts with a locked decision below, the locked decision wins; the difference
is recorded in *Deviations from the blog defaults*.

## Source skeleton (not normative)

- Complete preprocessing: <https://blog.csdn.net/dr_yingli/article/details/159956142>
- Post-processing (ALFF/fALFF, ReHo, VMHC, DC, seed FC, FC, dFC, BCT): <https://blog.csdn.net/dr_yingli/article/details/160073649>
- Single-subject QC report: <https://blog.csdn.net/dr_yingli/article/details/160082217>
- Group statistics report: <https://blog.csdn.net/dr_yingli/article/details/160082276>

The blog's `run_full_pipeline` / `run_post_process` names are legacy aliases.
New code and text use `run_preprocess`, `run_post_analysis`, `generate_report`
and `generate_stats_report`.

## Locked decisions

| Area | Decision | Consequence |
|---|---|---|
| TR | Read from the DICOM header; if absent, read the series ledger stored with that image folder. No default TR exists anywhere. | A run without a resolved TR stops before planning. The preprocessing and post-analysis scripts read the same config field. Never write `TR = 1` in one place and `TR = 3` in another. |
| Initial volumes | Drop the first 10 volumes (`discard_vol = 10`). A study may change this in the config, but 10 is the default, not 0. | Discarding precedes slice-timing correction. |
| Spatial smoothing before metrics | None. ALFF, fALFF, ReHo, VMHC, degree centrality and seed-to-voxel maps are computed on unsmoothed time series. | `preprocess_fwhm_mm = 0`. |
| Smoothing after metrics | Once, 6 mm FWHM, on the finished metric maps, for group analysis. Seed-to-voxel maps get the same single pass. | `metric_fwhm_mm = 6`. Do not repeat the blog's two 4 mm passes. |
| ROI/network FC matrices | No spatial smoothing. They are already ROI averages. | `roi_matrix_fwhm_mm = 0`; the smoothing step never lists a matrix output. |
| Head motion | Report only by default. Use Jenkinson FD, draw the 0.25 mm reference line, report mean FD, maximum FD and the fraction of frames above 0.25 mm. No automatic scrubbing. | Exclusion happens only when the owner names exclusion for that round. Then the rule is: mean Jenkinson FD > 0.25 mm, or >20% of frames above 0.25 mm, or translation >3 mm, or rotation >3°. A stricter option (mean FD >0.20 mm or >10% frames) is opt-in, never default. |
| Group covariates | Age, sex, education years and total intracranial volume (TIV) enter the group GLM. | The CSV columns must be used as model terms, not merely printed in a demographics table. |
| Voxel inference | Form clusters at uncorrected voxel P<0.001, then apply cluster-level FWE P<0.05. Prefer permutation for the cluster FWE null when the sample allows; otherwise use parametric random-field theory. | Never describe "FWE P<0.001 plus a minimum cluster" as FWE. A minimum cluster extent is an additional filter, not a correction. |
| Table inference | Independent two-sample t test for two groups. Benjamini-Hochberg FDR within each table (seeds, networks and graph metrics are separate families), q=0.05, and report Cohen's d. | Never pool families into one FDR. A table that only displays p values is incomplete. |
| Seed FC | Primary analysis: pre-specified seeds, seed-to-voxel whole-brain maps, group comparison with the voxel rule above. Also keep AAL3 or network-level ROI-to-ROI matrices, adjusted per table. The whole-brain Fisher-z mean is a supplementary global-connectivity number for that seed, not the primary result. | Never choose seeds from the same dataset's significant group difference. |
| Global signal | No global signal regression (`do_gsr = false`). | The regression model has no global-signal column. |
| Band-pass | Ideal band-pass 0.01-0.08 Hz. | ALFF/fALFF use denoised, unfiltered data; ReHo, VMHC, DC and FC use filtered data. |
| Regression columns | T x 36: Friston-24 (6 motion + squares + first derivatives + derivative squares) + WM aCompCor 5 + CSF aCompCor 5 + constant + linear trend. WM and CSF components are extracted separately. | 24 + 5 + 5 + 1 + 1 = 36. |
| ReHo neighbourhood | 27 voxels (3 x 3 x 3, including the centre). | Any other neighbourhood is rejected. |
| dFC and graph hubs | Off by default. | The report pages stay absent unless a later request turns them on explicitly. |
| Fieldmap | No fieldmap means no distortion correction. Record "absent" truthfully. | Do not claim distortion correction that did not run. |
| Two-step normalization | Coregister BOLD to T1 with ANTs Rigid, then apply the ANTs SyN T1-to-MNI transform to the BOLD series (~3 mm). CAT12 is no longer the execution engine. | Never normalize EPI directly to an EPI template. |
| Engineering guards | Warn when the T1 and BOLD origins differ by more than 150 mm. | Keep the check; it catches a wrong series selection. |
| Paths | All paths and tool paths come from config or lab aliases. | No personal drive letters or hard-coded lab shares in new code or text. |
| Naming | `run_preprocess`, `run_post_analysis`, `generate_report`, `generate_stats_report`. | Legacy names appear only in a mapping table, never as the primary name. |

## Deviations from the blog defaults

| Blog default (skeleton) | This chain | Why |
|---|---|---|
| TR written as 1 s in one post and 3 s in another | One TR, read from DICOM then the ledger | A default TR silently changes frequency axes, ALFF and filtering. |
| 4 mm smoothing in preprocessing, then another 4 mm on metric maps | 0 mm before metrics, one 6 mm pass after metrics | Two smoothing passes inflate spatial correlation and blur metric definitions. |
| Motion handled inside preprocessing (regression/scrubbing depending on the post) | Realignment estimates only; report FD; exclusion only when named | The study definition is report-only; automatic scrubbing is a different study. |
| Covariates often limited to age/sex | Age, sex, education years and TIV are model terms | TIV and education are part of the agreed group model. |
| FWE described loosely, sometimes as a voxel threshold plus cluster size | Uncorrected P<0.001 cluster-forming, cluster-level FWE P<0.05, permutation preferred | The two levels must be named correctly. |
| Table results reported without a family-wise FDR statement | Two-sample t, per-table BH q=0.05, Cohen's d | Seed, network and graph tables are different families. |
| SPM/CAT12/DPABI batch driven by MATLAB | Python chain: ANTsPy segmentation/normalization, nibabel/scipy preprocessing, Python statistics | The owner chose an all-Python implementation. This is an implementation change: segmentation and normalization are ANTs, not CAT12, so methods text must say so. |
| Optional pages such as dFC and graph hubs may be shown | Off by default | Not part of the primary study definition. |
| Fieldmap may be assumed | Record absent when absent | No invented correction. |

The seed coordinates are kept from the skeleton because they were already agreed:
PCC (0, -52, 26), mPFC (0, 52, -6), L_DLPFC (-46, 26, 28), R_DLPFC (46, 26, 28),
L_Amygdala (-24, -4, -22), R_Amygdala (24, -4, -22); all 6 mm spheres.

## Data states

Three named states keep smoothing and filtering honest:

- `raw`: converted and slice-timing/realigned data before denoising.
- `denoised_unfiltered`: after the T x 36 regression, before the band-pass.
- `filtered`: after the 0.01-0.08 Hz band-pass.

ALFF and fALFF read `denoised_unfiltered`. ReHo, VMHC, degree centrality,
seed-to-voxel FC and ROI FC read `filtered`. Metric maps are smoothed only after
they are computed; the smoothed copy is what group statistics consume.

## Step-by-step

### 1. Discover series and resolve TR

Inventory the BOLD and T1 series. Read `RepetitionTime` from the BOLD DICOM
header. If it is missing, read the ledger beside the image folder: a table keyed
by `series_key` (falling back to the DICOM/NIfTI file name) with `tr_ms` or
`tr_s`. Values already in seconds are accepted; values above 50 are treated as
milliseconds. If DICOM and ledger both exist and disagree beyond tolerance, stop
instead of choosing one.

### 2. DICOM to NIfTI

Convert with the lab's existing conversion path. Preserve geometry and record
software/version. Do not silently flip axes.

### 3. Discard initial volumes

Drop `discard_vol` volumes (default 10) before any temporal correction. Record
the number in the QC page.

### 4. Slice-timing correction

Interleaved acquisition with even slices first; reference slice is the last
slice. Clamp the reference to the actual slice count (for example 36 -> 35 when
the series has 35 slices). The order is a config value, never a hard-coded
constant: an explicit index list is allowed when the Siemens protocol differs.
Verify the protocol's slice order against the scanner protocol before running;
the checklist records the agreed order.

### 5. Realign (estimate only)

Estimate six motion parameters and the Jenkinson FD series. Do not reslice for
scrubbing and do not delete frames by default. The QC report shows mean FD,
maximum FD and the fraction above 0.25 mm with the reference line.

### 6. Coregistration and ANTsPy segmentation

Coregister the BOLD series to that subject's T1 with ANTs Rigid. Segment T1 with
ANTs Atropos into CSF/GM/WM probability maps, and register T1 to the MNI template
with ANTs SyN. Apply the T1-to-MNI transform to the BOLD series to about 3 mm.
This is the two-step route; an EPI-template route is not this chain. The legacy CAT12/MATLAB `.m` scripts have been parked in `{DEL}\_by-function\preprocess-imaging-matlab-cat12-t2651u` and are not in the repository; the Python entry does not call them.

### 7. Denoising regression (T x 36)

Regress Friston-24 motion terms, five WM aCompCor components, five CSF aCompCor
components, a constant and a linear trend. Extract WM and CSF components
separately. Do not add global signal. Save the denoised, unfiltered series for
ALFF/fALFF.

### 8. Band-pass filtering

Apply an ideal 0.01-0.08 Hz band-pass to produce the filtered series. The
unfiltered denoised series stays available for ALFF/fALFF; do not filter it.

### 9. Metrics

- ALFF/fALFF: amplitude in 0.01-0.08 Hz divided by the full-band amplitude for
  fALFF. Computed on `denoised_unfiltered`.
- ReHo: Kendall's W over the 27-voxel neighbourhood, computed on `filtered`.
- VMHC: correlation between each voxel and its mirrored counterpart, Fisher-z.
- Degree centrality: within-mask correlation above the configured threshold,
  self-correlation excluded.
- Seed FC: six pre-specified 6 mm spheres; seed mean series correlated with every
  voxel, Fisher-z. The whole-brain mean z is supplementary.
- ROI FC: AAL3 or network labels, ROI mean series, correlation matrix. No spatial
  smoothing of the matrix.

### 10. One smoothing pass

Smooth each finished metric map (ALFF, fALFF, ReHo, VMHC, DC, seed FC) with 6 mm
FWHM. Do not smooth the ROI/network matrices. The plan makes this a single step
after all metric steps; reordering it earlier is a validation error.

### 11. Group statistics

Voxel maps: cluster-forming uncorrected P<0.001, cluster-level FWE P<0.05;
permutation preferred, parametric RFT explicitly labelled as fallback. Tables:
independent two-sample t, BH FDR per table at q=0.05, Cohen's d. Age, sex,
education years and TIV are terms in the GLM, not decoration.

### 12. Reports

Single-subject QC: TR source, discarded volumes, slice order/reference, mean and
maximum FD, fraction above threshold, origin-distance warning, fieldmap status,
normalization route. Group report: cluster tables with the exact inference
label, per-table FDR tables with effect sizes, and a methods sentence that
matches the config. Do not show a dFC or hub page by default.

## Seeds (pre-specified)

| Seed | x | y | z | Radius |
|---|---|---|---|---|
| PCC | 0 | -52 | 26 | 6 mm |
| mPFC | 0 | 52 | -6 | 6 mm |
| L_DLPFC | -46 | 26 | 28 | 6 mm |
| R_DLPFC | 46 | 26 | 28 | 6 mm |
| L_Amygdala | -24 | -4 | -22 | 6 mm |
| R_Amygdala | 24 | -4 | -22 | 6 mm |

Custom seeds are allowed only when the config declares them before the analysis.
Re-selecting seeds from the same data's significant clusters is prohibited.

## Configuration contract

One JSON config feeds every entry point. It must make the locked values
inspectable:

- `acquisition`: `tr`, `tr_source` (`dicom_then_ledger`), `discard_vol`,
  `slice_order`, `slice_reference`.
- `denoise`: `friston24`, `wm_acompcor_components`, `csf_acompcor_components`,
  `constant`, `linear_trend`, `do_gsr`, `bandpass_hz`.
- `smoothing`: `preprocess_fwhm_mm`, `metric_fwhm_mm`, `roi_matrix_fwhm_mm`.
- `motion`: `report_only`, `fd_threshold_mm`, `fd_frame_fraction`,
  `translation_limit_mm`, `rotation_limit_deg`.
- `group_stats`: `covariates`, voxel inference (`p_uncorrected`, `cluster_fwe_p`,
  `cluster_method`, `permutation_count`), table inference (`test`, `fdr`,
  `fdr_scope`, `q`, `cohen_d`).
- `seeds`: `seed_source = "prespecified"` and the six seed records.
- `analysis`: ALFF/ReHo/VMHC/DC/seed-FC/ROI-FC data states, ReHo neighbourhood,
  `dynamic_fc = false`, `graph_hub = false`.
- `normalization`: `strategy = "two_step_t1_then_ants"`, MNI voxel size,
  `fieldmap = "absent"`.

Validation rejects a missing TR, a pre-metric smoothing value other than zero, a
smoothing value that is not 6 mm for metric maps, global signal regression, a
wrong band-pass, data-driven seeds, missing TIV, a voxel threshold other than
0.001, cluster FWE other than 0.05, a pooled FDR family, or an EPI-template
normalization.

ANTsPy (`antspyx`) is declared in the `imaging` optional-dependencies extra of `pyproject.toml`. Install that extra in the imaging environment and record the version actually used. Entry points live in `{code_preprocess_imaging}` (the fmri subfolder is `{code_preprocess_fmri}`). `{CODES}\tools\preprocess-imaging\t1vbm` still holds remaining CAT12 XML helpers; the MATLAB `.m` scripts are parked under `{DEL}\_by-function\preprocess-imaging-matlab-cat12-t2651u`.
Reusable algorithms live in `{code_modules_imaging}`, never in a second
`modules` root. Import convention: `PYTHONPATH=<repo root>`.

## Legacy MATLAB/CAT12 map

Eighteen legacy `.m` files (two under `fmri/`, sixteen under `t1vbm/`) are mapped function by function in `modules.imaging.matlab_map`, with Python targets in `{code_modules_imaging}`. Those scripts have been parked in `{DEL}\_by-function\preprocess-imaging-matlab-cat12-t2651u` and are no longer in the checkout. They are **not the execution engine**. The Python entry implements the chain and records ANTsPy as the segmentation/normalization backend. The parked `run_preprocess` and `parallel_preprocess` scripts still carry hard-coded paths and study values; do not copy those values into the Python config.

This park folder is H3 while those live pointers remain (`{RULES}\core\workspace-layout.md` §5, this file, and `{CODES}\modules\imaging\matlab_map.py`). Do not move or auto-empty it until the pointers are rewritten. Do not vendor the `.m` tree back into skills or MY-CODES. MATLAB outside this park (including or-codes) and the remaining t1vbm Python helpers were not moved with the `.m` scripts.

## QC checklist

- [ ] TR came from DICOM or the series ledger; no script contains a default TR.
- [ ] `discard_vol = 10` unless the study config explicitly says otherwise.
- [ ] No smoothing before ALFF/ReHo/VMHC/DC/seed FC; one 6 mm pass afterwards.
- [ ] ROI/network matrices are not smoothed.
- [ ] FD is report-only by default; exclusion is named and uses the agreed rule.
- [ ] Age, sex, education years and TIV are in the GLM.
- [ ] Voxel inference is uncorrected P<0.001 cluster-forming + cluster FWE P<0.05.
- [ ] Tables use two-sample t, per-table BH q=0.05 and Cohen's d.
- [ ] Six seeds are pre-specified; no data-driven seed selection.
- [ ] `do_gsr = false`; band-pass 0.01-0.08 Hz; ALFF uses unfiltered data.
- [ ] Two-step normalization; no EPI-template normalization.
- [ ] Fieldmap status is recorded truthfully.
- [ ] T1/BOLD origin distance is checked (>150 mm warns).
- [ ] Slice order and reference match the scanner protocol and are clamped.
- [ ] One config drives all entry points; no scattered magic numbers.
- [ ] No personal drive letters or hard-coded lab paths.
- [ ] Report wording matches the actual inference, not a stronger claim.

## Never do

- Do not write a default TR in either the preprocessing or the post-analysis
  text.
- Do not call a voxel threshold plus minimum cluster "FWE".
- Do not smooth the ROI/network matrices a second time.
- Do not scrub frames or exclude subjects unless exclusion was named.
- Do not pool seed, network and graph tables into one FDR.
- Do not choose seeds from the same data's group difference.
- Do not claim distortion correction without a fieldmap.
- Do not put a container/fMRIPrep default into this chain; a container chain is
  a separate optional chain with its own study definition.
- Do not change the research definition to approach an expected result.
