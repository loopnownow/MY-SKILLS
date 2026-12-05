# 子工程根目录主数据填写标准（统计前）

与 `02_data-processing/base/clean-data/MODULE.md` 配套：本文件只约定**统计前**主数据落点、表名、身份列，以及它们如何与该题 `ref\settings.ini` 对齐。表头清洗、22 列字典 → `column-dictionary.md`；列角色（跳过 / 强制纳入）→ `02_data-processing/base/stats-analysis/references/clin-column-roles.md`；分析门闸与 ID 政策 SSOT → `02_data-processing/advanced/analysis/pipeline.md` 与 `02_data-processing/qc/pre-stats-table-hygiene.md`。家族库「主表」合并口径不在这里。

事实权威：该题已执行的 results HTML，以及该题 `ref\settings.ini` 的 I/O 键（`INPUT`、表名、ID 列、`LABEL_COL`、结局 / 分组键）。本文件是新题默认与整理目标，不是把已能跑通的历史例外强行抹平。

## 1 落点与文件名

- 主数据放在子工程根：`{lab_root}\<stage>\<project>\<project>.xlsx`，文件名与夹名短码一致。
- `INPUT` 写相对工程根的该文件名（例如 `wlz_MCI.xlsx`），不要写已退役的盘符或旧 Git 根。
- 空 `INPUT` 视为未开跑（规则：`{RULES}\zones\zone-projects.md`）。不要把尚未整理的草稿路径填进去冒充已开跑。
- 原始 / 预清洗底表可放 `ref\` 根或 `ref\data\`。根上这本是给控制台和统计读的主数据；未经主人点名，不要把根上 xlsx 挪走。
- 若本轮分析必须用派生子集（例如放在 `ref\tmp\` 或 `*_mean.xlsx`），`INPUT` 必须指向**本轮实际使用**的那一本；根上若仍保留规范母本，两本关系写在 `ref\README.md` 或台账，不要 silently 混用。
- 统计输出、结果 HTML、中间汇总表不是主数据，不要提升到子工程根充当 `INPUT`，也不要用它们覆盖根上母本。
- 收集底表或原始导出只读，不要在原文件上直接覆盖清洗。排除原因和例数要能对上样本流；衍生变量、重编码、单位转换和缺失处理要留记录。数据版本变了，受影响的分析须标记重跑。不要另建 `raw/processed` 脚手架或独立 YAML 清单（`02_data-processing/base/stats-analysis/references/analysis-workflow.md` §2）。

## 2 工作表（新题默认）

新题默认表名如下，**大小写按此书写**，并与 ini 逐字相同：

| 表名 | 用途 | 何时需要 |
|---|---|---|
| `cln` | 临床表 | 几乎总要 |
| `rad` | 影像组学或影像参数表 | 有组学 / 定量影像特征时 |
| `qc` | 提取 / 预处理质控 | 有重复性或提取质控时 |
| `icc` | ICC 结果 | 有组内 / 组间 ICC 时 |

- 无组学、临床与定量参数已在同一张表时（例如仅 `RawData`），以该题 ini 已写的表名为准，不必为了对齐默认而空建 `rad` / `cln`。
- 不用 `qc` / `icc` 时，把 ini 里对应键留空；不要写 `null` 冒充表名。
- 允许附加工作表（内外划分子集、补录说明、填补日志、第二模态等）。统计读写只认 ini 里点名的那些表，附加表不得改名去抢 `cln` / `rad`。
- 新题不要把 `Sheet1`（或中文说明页）当作统计入口。收集阶段可以暂留，但开跑统计前应整理成上表（或该题约定表名），并改好 ini。
- 表名与 ini 不一致时，先整理主数据，或请主人当轮点名改 ini。不要在分析脚本里猜表名，也不要改共享模块默认来迁就一张乱表。

## 3 列与填写

- 每个统计入口表的**第一行就是表头**。表头上方不要留标题行或空行。
- **第一列是身份键**，列名与该题 `CLIN_ID_COL` / `RAD_ID_COL` 完全相同。`cln` 与 `rad` 用同一套 ID、同一写法（含大小写与下划线）；不要一边 `Patient_ID`、一边 `patient_id`。
- 新题推荐 `Patient_ID`。已从 DICOM 导出、全表已是 `PatientId` 的可以保持。两套都合法，同一题内不要混用。
- 发现 `Pateint_ID` 只改正该题拼写（改成该表已有的 `Patient_ID` 或 `PatientId`）。技能改文案时不要批量改其他题。
- ID 按文本读写，保留前导零。姓名不能代替 ID。`LABEL_COL` 默认等于该题 ID 列，不要默认成 `Name`。姓名列用 `Name` / `PatientName`，不是预测变量（细则：`02_data-processing/base/stats-analysis/references/clin-column-roles.md`）。
- 分组列、终点列的名字必须能对上 ini 的 `GROUP_COL_KEYWORD` / `OUTCOME_COLS` 以及阳性标签。内部划分用 `split`（或该题已有列），取值 `training` / `test`；`validation` 只表示外中心、外时点或外设备，不要把同一池随机切出一份叫验证集。
- 表头可以带单位；数值单元格只留数字，不要把单位写进单元格（清洗细则：`column-dictionary.md`）。
- 不要把密钥、HIS 口令或可直接识别的多余身份页当作统计入口表。收集底表若含姓名，统计入口仍以 ID 列为键。
- 标准主数据的**单元格内容用英文书写**（分类取值、诊断标签、以及进入根目录主数据的自由文本，须译成或编码为英文）。表头可沿用该题已有列名（中英均可），但不要把未翻译的中文值写入分析用单元格。收集底表和 `ref\data\`（或 `ref\` 根）源表可以保留原语种；中文原文留在源表或附加列。已有英文值不得用未核对的译文覆盖。本文件是整理目标；已能跑通、单元格仍含中文的历史题，只有主人点名整理时才迁到英文。

## 4 统计前对齐（必做）

开跑 `stats-analysis` 或控制台统计前，按该题 ini 核对，而不是按记忆套默认：

1. 读 `ref\settings.ini` 的 I/O 键：`INPUT`、`RAD_SHEET` / `CLIN_SHEET` / `QC_SHEET` / `ICC_SHEET`、`RAD_ID_COL` / `CLIN_ID_COL`、`LABEL_COL`、结局与分组键、`EXCLUDE_FILE`（如有）。
2. 确认 `INPUT` 指向的文件存在，表名、表头、ID 列与 ini **逐字**一致，且 `cln` / `rad` 能按 ID 对齐。
3. 不一致则先整理主数据，或请主人点名改 ini。不要改共享代码默认来迁就单题，也不要静默改已能跑通的历史表名 / 列名。
4. 若 `EXCLUDE_FILE` 与主数据是同一文件，必须确认排除用的是指定表 / 列，避免把主表整本当排除名单。
5. 通过后再进入 `pre-stats-table-hygiene` 与正式统计。

已能跑通、但表名或 ID 写法与第 2–3 节默认不同的题（例如 `CTA` / `RawData` / `analysis`、`subject_id`、`LABEL_COL=Name`），维持 ini 与表一致即可。只有主人点名改结构时才迁到默认。
