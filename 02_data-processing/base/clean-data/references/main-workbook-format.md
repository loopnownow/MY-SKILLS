# 子工程根目录主数据填写标准（统计前）

与 `02_data-processing/base/clean-data/MODULE.md` 配套：本文件约定**统计前**标准主数据的分层结构（源层 / 入口层 / 分析单位 / 标签层 / 配置层），以及它们如何与该题 `ref\settings.ini` 对齐。表头清洗、22 列字典 → `column-dictionary.md`；列角色（跳过 / 强制纳入）→ `02_data-processing/base/stats-analysis/references/clin-column-roles.md`；分析门闸与 ID 政策 SSOT → `02_data-processing/advanced/analysis/pipeline.md` 与 `02_data-processing/qc/pre-stats-table-hygiene.md`。家族库「主表」合并口径不在这里。

事实权威：该题已执行的 results HTML，以及该题 `ref\settings.ini` 的 I/O 键（`INPUT`、表名、ID 列、`LABEL_COL`、结局 / 分组键）。本文件是新题默认与整理目标，不是把已能跑通的历史例外强行抹平。

先把标准主数据当成**统计入口**，而不是所有原始材料的合订本。源表只读归档；根目录 `{短码}.xlsx` 才是控制台与 `MY-CODES` 读的那一本；正式数字只认按该题 `settings.ini`、根目录数据与 `MY-CODES` modules 跑出的 results HTML。

## 1 源层

- 导出 / 收集原件只读，不在原件上直接覆盖清洗。
- 按日期名归档到 `ref\` 根或 `ref\data\`（例如 `wj2-20261205.xlsx`）。
- 中文原文或其他原语种可留在源表；需要进分析时，在入口层另加编码列或英文列，不要覆盖源表单元格。
- 排除原因和例数要能对上样本流；衍生变量、重编码、单位转换和缺失处理要留记录。数据版本变了，受影响的分析须标记重跑。不要另建 `raw/processed` 脚手架或独立 YAML 清单（`02_data-processing/base/stats-analysis/references/analysis-workflow.md` §2）。

## 2 入口层

- 主数据放在子工程根：`{lab_root}\<stage>\<project>\<project>.xlsx`，文件名与夹名短码一致。根上这本才是给控制台和统计读的分析入口；未经主人点名，不要把根上 xlsx 挪走。
- `INPUT` 写相对工程根的该文件名（例如 `wlz_MCI.xlsx`），不要写已退役的盘符或旧 Git 根。一般不要把 `INPUT` 指到 `ref\tmp` 或未整理的中文文件名；若本轮分析必须用派生子集（例如 `ref\tmp\` 或 `*_mean.xlsx`），`INPUT` 必须指向**本轮实际使用**的那一本，两本关系写在 `ref\README.md` 或台账，不要 silently 混用。
- 空 `INPUT` 视为未开跑（规则：`{RULES}\zones\zone-projects.md`）。不要把尚未整理的草稿路径填进去冒充已开跑。
- 统计输出、结果 HTML、中间汇总表、单因素表、相关矩阵不是主数据，不要提升到子工程根充当 `INPUT`，也不要塞进入口表或覆盖根上母本。
- 新题默认表名如下，**大小写按此书写**，并与 ini 逐字相同：

| 表名 | 用途 | 何时需要 |
|---|---|---|
| `cln` | 临床表 | 几乎总要 |
| `rad` | 影像组学或影像参数表 | 有组学 / 定量影像特征时 |
| `qc` | 提取 / 预处理质控 | 有重复性或提取质控时 |
| `icc` | ICC 结果 | 有组内 / 组间 ICC 时 |

- 无组学、临床与定量参数已在同一张表时（例如仅 `RawData`），以该题 ini 已写的表名为准，不必为了对齐默认而空建 `rad` / `cln`。
- 不用 `qc` / `icc` 时，把 ini 里对应键留空；不要写字符串 `null` 冒充表名。
- 允许附加工作表（对照台账、合并说明、codebook、内外划分子集、补录说明、填补日志、第二模态等）。统计读写只认 ini 里点名的那些表；附加表不得改名去抢 `cln` / `rad`。
- 新题不要把 `Sheet1`（或中文说明页）当作统计入口。收集阶段可以暂留，但开跑统计前应整理成上表（或该题约定表名），并改好 ini。
- 每个统计入口表的**第一行就是表头**。表头上方不要留标题行或空行。
- **第一列是身份键**，列名与该题 `CLIN_ID_COL` / `RAD_ID_COL` 完全相同。`cln` 与 `rad` 用同一套 ID、同一写法（含大小写与下划线）；不要一边 `Patient_ID`、一边 `patient_id`。
- 新题推荐 `Patient_ID`。已从 DICOM 导出、全表已是 `PatientId` 的可以保持。两套都合法，同一题内不要混用。发现 `Pateint_ID` 只改正该题拼写（改成该表已有的 `Patient_ID` 或 `PatientId`）；技能改文案时不要批量改其他题。
- ID 按文本读写，保留前导零。姓名不能代替 ID。`LABEL_COL` 默认等于该题 ID 列，不要默认成 `Name`。姓名列用 `Name` / `PatientName`，不是预测变量（细则：`02_data-processing/base/stats-analysis/references/clin-column-roles.md`）。
- 表头可以带单位；数值单元格只留数字，不要把单位写进单元格（清洗细则：`column-dictionary.md`）。
- 不要把密钥、HIS 口令或可直接识别的多余身份页当作统计入口表。收集底表若含姓名，统计入口仍以 ID 列为键。
- 表名与 ini 不一致时，先整理主数据，或请主人当轮点名改 ini。不要在分析脚本里猜表名，也不要改共享模块默认来迁就一张乱表。已能跑通的历史题，不点名不批量改结构。

## 3 分析单位

- 一行只代表一种分析单位，并在台账 / `merge_notes` / codebook 写清楚（例如一行一患者、一行一图、一行一病灶）。
- 若一行是图或病灶，另留患者水平键（门诊号、病理号等）做划分与聚类；不要拿与行一对一的图编号或行级 `Patient_ID` 当患者水平 `split`。
- `n` 必须与分析单位一致：图水平与患者水平不得混报为同一个 `n`。

## 4 标签层

- 金标准、分组、终点、医生诊断、模型诊断，须先编成**同一套英文类别**再写进 ini 的结局 / 分组键。
- 自由文本金标准：保留原文列，另加编码列；不要覆盖原文。
- 还在收集的列留在表里，但不按完整队列开跑、不据此报正式数字。
- 标准主数据的**单元格内容用英文书写**（分类取值、诊断标签、以及进入根目录主数据的自由文本，须译成或编码为英文）。表头可沿用该题已有列名（中英均可），但不要把未翻译的中文值写入分析用单元格。收集底表和 `ref\data\`（或 `ref\` 根）源表可以保留原语种；中文原文留在源表或附加列。已有英文值不得用未核对的译文覆盖。本文件是整理目标；已能跑通、单元格仍含中文的历史题，只有主人点名整理时才迁到英文。
- 姓名等身份列不是预测变量。

### 免疫组化

免疫组化写入入口层（标准主数据）时，源格有具体数值（如 Ki67 `0.30` 或百分数）则分析单元格只留数字，单位放表头；没有数值则用英文二分类 `Positive` / `Negative`。同一格既有数字又有阴阳性时，分析格取数字。原文留在源表或附加列。已有英文 `Positive` / `Negative` 不覆盖。不要把阳性编成假数字。肿瘤标志物检出限（如 `<2.00`）仍按阈值收成数字，不套本条。

无数值时的归并：弱阳、局灶阳、patchy、`Focal_positive`、`±` 记为 `Positive`。ARID1A 这类「缺失 / 保留」标记：缺失、失表达、`Focal_loss` / 局部缺失记为 `Negative`；保留、`Retained`、正常表达记为 `Positive`。同一格两个结果（分号等）能归到同一侧则归并；互相冲突则分析格留空，原文进附加列或日志，不擅自二选一，也不按空白填 `Negative`。对照表见 [`ihc-coding.md`](ihc-coding.md)。

二分类免疫组化的空白（未做或未记）按 `Negative` 填入分析格，但必须保留「原为缺失」的记录：源层原件不改；入口层用附加表或日志逐格记下 `Patient_ID`、列、原文（空）、写入值 `Negative`、规则。不得把这类填充记录写成正式临床结果。下列空值不适用「空白即阴性」：数值类标记（如 Ki67）不得填 `Negative` 或 `0`；不是阴阳性两分的标记（如 p53 的 `Wild_type` / `Mutant`）不得填 `Negative`；淋巴结状态等非免疫组化列不套本条。本文件是整理目标；已能跑通的历史题，只有主人点名整理时才按此迁。

## 5 配置层

- 只填模块已有键，不要擅自新造 ini 键名。常用 I/O 键：`INPUT`、`RAD_SHEET` / `CLIN_SHEET` / `QC_SHEET` / `ICC_SHEET`、`RAD_ID_COL` / `CLIN_ID_COL`、`LABEL_COL`、`GROUP_COL_KEYWORD`、`OUTCOME_COLS`、`EXCLUDE_FILE`（及排除相关键）。
- `LABEL_COL` 等于 ID 列；`OUTCOME_COLS` / `GROUP_COL_KEYWORD` 必须能对上入口表列名与阳性标签。
- 有内部划分再写 `SPLIT_COL`（通常为 `split`），取值 `training` / `test`；`validation` 只表示外中心、外时点或外设备，不要把同一池随机切出一份叫验证集。无划分时把 `SPLIT_COL` 留空，不要擅自加 `split` 列。
- `EXCLUDE_FILE` 不要写成主表本身；若与主数据同文件，必须确认排除用的是指定表 / 列。
- **ini 没配齐、金标准没编码前，不跑正式统计、不改稿。**
- 正式数字只认该题 `settings.ini`、根目录数据与 `MY-CODES` modules 跑出的结果；不手算、不手拼、不以残留旧图或日志替代正式落盘结果。

## 6 统计前对齐（必做）

开跑 `stats-analysis` 或控制台统计前，按该题 ini 核对，而不是按记忆套默认：

1. 读 `ref\settings.ini` 的 I/O 键：`INPUT`、表名、ID 列、`LABEL_COL`、结局与分组键、`SPLIT_COL`（如有）、`EXCLUDE_FILE`（如有）。
2. 确认 `INPUT` 指向的文件存在，表名、表头、ID 列与 ini **逐字**一致，且 `cln` / `rad` 能按 ID 对齐。
3. 确认金标准 / 分组 / 终点已按标签层编码，分析单位已写清。
4. 不一致则先整理主数据，或请主人点名改 ini。不要改共享代码默认来迁就单题，也不要静默改已能跑通的历史表名 / 列名。
5. 通过后再进入 `pre-stats-table-hygiene` 与正式统计。

已能跑通、但表名或 ID 写法与第 2–3 节默认不同的题（例如 `CTA` / `RawData` / `analysis`、`subject_id`、`LABEL_COL=Name`），维持 ini 与表一致即可。只有主人点名改结构时才迁到默认。
