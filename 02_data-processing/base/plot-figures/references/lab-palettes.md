# Lab palettes — 20 console sets (`FIG_PALETTE`)

**Numeric SSOT:** `{code_modules}\config\style.py` → `FIG_PALETTES`. Console twin:
`modules\console\console_schema.js` → `PALETTES`. If a hex here and `style.py`
disagree, `style.py` wins — regenerate this table, do not hand-edit hexes.

`tests/test_lab_paths.py` (`LabPalettesDrift`) fails when this table stops matching
`style.py`; it skips only when the MY-CODES checkout is absent.

Every set is 5 main + 5 aux colours. One palette per manuscript; main roles in
order **Combined, RadScore, Clinical, Reader, Age**; aux covers the remaining ROC
curves, KM strata and unnamed models. Config keys: `FIG_PALETTE`,
`FIG_COLORS_MAIN`, `FIG_COLORS_AUX` — hand-edited swatches become custom, write-back
goes to `ref/settings.ini`. Semantic colour choice and the colour-blind rules live in
`color-systems.md`; the 10 non-console publication sets live in
`02_data-processing/advanced/analysis/figures.md`.

Palettes: **20**

| key | label | tag | main (5) | aux (5) |
|---|---|---|---|---|
| `npg` | NPG 现行 | 与现图一致（默认） | `#D55E00` `#B2182B` `#2166AC` `#762A83` `#117733` | `#44AA99` `#DDCC77` `#EE8866` `#AA4499` `#332288` |
| `okabe` | Okabe–Ito | 新稿推荐 / 色盲安全 | `#D55E00` `#0072B2` `#009E73` `#CC79A7` `#E69F00` | `#56B4E9` `#332288` `#882255` `#44AA99` `#999999` |
| `tol` | Paul Tol | 印刷 / Radiology | `#CC6677` `#332288` `#117733` `#88CCEE` `#DDCC77` | `#AA4499` `#44AA99` `#882255` `#6699CC` `#999933` |
| `radiology` | 青橙 | 本组控制台同色 | `#0F4C5C` `#C44E52` `#3B6EA5` `#E07A3D` `#2F6F4E` | `#7EB6A4` `#88B4D8` `#D4A373` `#6B5B95` `#8A8A8A` |
| `ibm` | IBM | 投影 / 幻灯 | `#DA1E28` `#0F62FE` `#198038` `#8A3FFC` `#B28600` | `#1192E8` `#009D9A` `#FA4D56` `#A56EFF` `#6F6F6F` |
| `aaas` | AAAS / Science | Science 风 | `#3B4992` `#EE0000` `#008B45` `#631879` `#008280` | `#BB0021` `#5F559B` `#A20056` `#808180` `#1B1919` |
| `nejm` | NEJM | 新英格兰 | `#BC3C29` `#0072B5` `#E18727` `#20854E` `#7876B1` | `#6F99AD` `#FFDC91` `#EE4C97` `#7E6148` `#3C5488` |
| `lancet` | Lancet | 柳叶刀 | `#00468B` `#ED0000` `#42B540` `#0099B4` `#925E9F` | `#ADA638` `#ADB6B6` `#1B1919` `#FDAF91` `#6A6599` |
| `jama` | JAMA | JAMA 风 | `#374E55` `#DF8F44` `#00A1D5` `#B24745` `#79AF97` | `#6A6599` `#80796B` `#024B7A` `#EFC000` `#868686` |
| `jco` | JCO | 临床肿瘤 | `#0073C2` `#EFC000` `#868686` `#CD534C` `#7AA6DC` | `#003C67` `#8F7700` `#3B3B3B` `#A73030` `#4A6990` |
| `d3` | D3 Category10 | 通用 / 多模型 | `#1F77B4` `#FF7F0E` `#2CA02C` `#D62728` `#9467BD` | `#8C564B` `#E377C2` `#7F7F7F` `#BCBD22` `#17BECF` |
| `tableau` | Tableau 10 | 柔和 / 幻灯 | `#4E79A7` `#F28E2B` `#E15759` `#76B7B2` `#59A14F` | `#EDC948` `#B07AA1` `#FF9DA7` `#9C755F` `#BAB0AC` |
| `set1` | Brewer Set1 | 高对比 | `#E41A1C` `#377EB8` `#4DAF4A` `#984EA3` `#FF7F00` | `#A65628` `#F781BF` `#999999` `#1B9E77` `#E6AB02` |
| `dark2` | Brewer Dark2 | 深色 / 印刷 | `#1B9E77` `#D95F02` `#7570B3` `#E7298A` `#66A61E` | `#E6AB02` `#A6761D` `#666666` `#1F78B4` `#B15928` |
| `paired` | Brewer Paired | 主辅成对 | `#1F78B4` `#E31A1C` `#33A02C` `#FF7F00` `#6A3D9A` | `#A6CEE3` `#FB9A99` `#B2DF8A` `#FDBF6F` `#CAB2D6` |
| `tolbright` | Tol Bright | 色盲安全 / 明亮 | `#4477AA` `#EE6677` `#228833` `#CCBB44` `#66CCEE` | `#AA3377` `#BBBBBB` `#222255` `#225555` `#663333` |
| `frontiers` | Frontiers | Frontiers 风 | `#D51317` `#F39200` `#95C11F` `#0094CD` `#6F286A` | `#007B3D` `#31B7BC` `#164194` `#EFD500` `#706F6F` |
| `bmj` | BMJ | BMJ 风 | `#2A6EBB` `#F0AB00` `#C50084` `#7D5CC6` `#E37222` | `#69BE28` `#00B2A9` `#CD202C` `#747678` `#1B1919` |
| `uchicago` | UChicago | 沉稳 / 学术 | `#800000` `#155F83` `#FFA319` `#8A9045` `#767676` | `#C16622` `#8F3931` `#58593F` `#350E20` `#D6D6CE` |
| `gray` | 灰度 | 黑白印刷 | `#000000` `#4D4D4D` `#7F7F7F` `#262626` `#A6A6A6` | `#595959` `#8C8C8C` `#333333` `#BFBFBF` `#1A1A1A` |

## Notes (from `style.py`)

- **npg** (NPG 现行): keeps the current Combined / RadScore / Clinical. Use it for revisions, resubmissions, and added figures; the colours will not jump.
- **okabe** (Okabe–Ito): common in Nature Methods. Red-green colour-blind separable, stable on screen and in print. Preferred for a new project.
- **tol** (Paul Tol): Paul Tol muted. Low saturation, so CMYK print rarely muddies. Suits large Radiology / Eur Radiol figures.
- **radiology** (青橙): deep teal + brick red + terracotta orange, the same set as the console. Use it for group-meeting slides and one consistent look across a paper series.
- **ibm** (IBM): IBM colour-blind safe. Strong contrast, clear on a large screen. Also easy to read in the results HTML.
- **aaas** (AAAS / Science): the discrete colours common in Science / AAAS. The main colours lean blue, red, and green; suits many-curve comparison.
- **nejm** (NEJM): the NEJM family colours. Clear contrast; suits clinical-outcome curves.
- **lancet** (Lancet): Lancet style. Red, orange, teal, and green; clear in print and on screen.
- **jama** (JAMA): colours common in JAMA network journals. Leans deep blue and warm orange.
- **jco** (JCO): the Journal of Clinical Oncology family colours. Blue, purple, and green contrast reliably.
- **d3** (D3 Category10): the D3 / matplotlib default 10 colours. High recognisability; models do not collide when there are many.
- **tableau** (Tableau 10): the newer Tableau 10. Moderate saturation; holds up on screen and on a projector.
- **set1** (Brewer Set1): ColorBrewer Set1. Strong red-blue-green-purple-orange contrast; suits 3–5 main curves.
- **dark2** (Brewer Dark2): ColorBrewer Dark2. Deep tones; crisp on a white printed page, clear even in thin lines.
- **paired** (Brewer Paired): ColorBrewer Paired. Deep main colours with lighter aux shades of the same hue; suits paired training/validation curves.
- **tolbright** (Tol Bright): Paul Tol bright + dark. Colour-blind separable and brighter than muted; suits on-screen reading.
- **frontiers** (Frontiers): colours common in Frontiers journals. A wide red-orange-green-blue-purple span.
- **bmj** (BMJ): the BMJ family colours. Blue, gold, and magenta contrast clearly; suits clinical comparison curves.
- **uchicago** (UChicago): the UChicago academic palette. Mostly maroon, grey, and gold; low saturation, for formal settings.
- **gray** (灰度): pure grayscale. No information lost in black-and-white print or photocopy; pair it with line styles to separate curves.

## Choice by target count (Agent or bot using MY-CODES)

When an Agent or bot draws figures with MY-CODES, choose one palette at random, and let the target count decide the candidate pool. The target count is the number of groups, curves, or models that need different colours in the same figure. If the figures of one manuscript differ in this count, use the largest count.

1. **Already settled: do not draw again.** If the project `ref\settings.ini` already names `FIG_PALETTE`, or the manuscript already has figures, or this is a revision or an added figure, keep the existing set. `npg` stays the set for revisions and for keeping colours from jumping.
2. **Not yet settled: narrow the pool by the target count, then draw one set at random from that pool.**
   - 1 to 5 targets: the 19 colour sets, that is the 20 sets without `gray`. `set1` is in this pool. Use main colours only.
   - 6 to 10 targets: only `aaas` and `d3`. When the main colours are not enough, use the aux colours as well.
   - More than 10 targets: do not invent colours, and do not give two targets the same colour. Separate them by line style or marker, and tell 城城.
3. `gray` is not in the random pool. Use it only when 城城 asks for black-and-white print. Continuous and diverging colour ramps, for example viridis and RdBu, are not part of this random categorical choice.
4. **Draw once per manuscript.** After the draw, write the chosen set to `FIG_PALETTE` in that project's `ref\settings.ini`, and record the target count and the chosen set name. Later figures, redraws, and QC of the same manuscript use this same set. Do not draw again for each figure.
5. **Scope.** This replaces only the case where an Agent or bot draws with MY-CODES and the palette is not yet locked. If 城城 names a set, use the named set. The MY-CODES default `npg` stays unchanged. The side that draws the figure passes the chosen set name to `FIG_PALETTE`.
