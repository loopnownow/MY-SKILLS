# 散表归并 SOP（merge-tables）

适用：家族根 / 叶根散落 xlsx / xls / csv → 一个可查询的合并工作簿。路径、留痕、门禁契约见
`{RULES}\database\db-library-layout.md`（「散表归并与表格入库」）；本文件只讲做法。

## 1 盘点（只读）

```bash
# 家族根 + 叶根（depth1-2）表格清单
find "/d/MyProjects/_DataBase/<FAMILY>" -maxdepth 2 -type f \
  \( -iname '*.xlsx' -o -iname '*.xls' -o -iname '*.csv' \) -printf '%p\t%s\n'
```

逐项目记录：文件数 / 字节 / 每 sheet 行列 / sha256 / 名称版本簇 / mtime。产出 `out/inventory.tsv`。

压缩档同轮盘点（`*.7z / *.zip / *.rar / *.tar.zst / *.tgz / *.gz / *.bz2 / *.xz`，叶内 + `__zip\`）：逐档列成员清单与成员类型，标出「档内表格」（供解档入库）与「非表格件」（随档留 `__zip`）。

## 2 去重三层（判据优先级从硬到软）

1. **文件级 sha256**：字节全等 = 同一文件（本轮全库仅 1 组：`PCOSdata.xlsx` ≡ `PCOSdata (2).xlsx`）。
2. **整表级**：表头集合相同 + 行哈希集合全等 = 重复表；真子集 = `subset`。重复表只保留一份 blob，其余记 `sheet_dup` 边（`reason=dup|subset`，`kept_bytes`）；行哈希用 blake2b 逐行。
3. **行级 / 实体级**：仅当自然键可识别（`_diseases` 无关；按表决定，如 医技号 / 检测项+批次+孔位 / 姓名缩写+文件夹名）且**整行全等**才去重；跨项目映射只人工建。

**mtime 不作判据**：迁移 / 复制会刷新 mtime——本轮 258 张里 239 张挤在 13 个分钟桶；只能当留痕字段写进「来源清单」。

**版本仲裁（文件层，不看 mtime）**：同归档 / 跨归档同名件按「文件内含最晚诊疗日期」→ 行数 → 字节 → sha256 依次取大；`sha256` 全同、仅容器不同 = 纯重复，不搬运。败者不删：移 `superseded\`，逐件记 `winner_src / date / lines / bytes / sha256 / losers` 到 `<档名>.files.txt`，可回滚。

**同名工作单三档**：行集全等 → 副本，留 1 份（实测 7 组 / 14 张完全同表）；真子集 → 留大者；否则视为不同批次，按拼接处理、不删。

**批量文件去重**：按内容 hash 建重复组，不按文件名 / mtime（一次 39,755 件的扫描中，完全重复 16,844 件 = 10,580 组 / 45.8 GB）。台账 `duplicates.tsv` 记组 id / 件数 / 字节；校验口径：计划数 = 磁盘数、缺失 0、随机抽 12 件复核 sha256。

## 3 三类型判定

| 类型 | 判据 | 处理 |
|---|---|---|
| 同构纵并 | 列名一致（或可映射），行可堆叠 | 表头驱动解析 → 纵向追加；加「来源文件 / 源表」列 |
| 一簿多 sheet / 异构 | 单件多 sheet；或列不同但同项目 | 主表可并则并；其余 `NN_源_<表名>` 原样保留 |
| 单件只改名 | 独立小表（阈值、位点、统计表） | 原样作 `NN_源_*`，不进主表 |

判不准就开表看 3–5 行 + 表头，不要凭文件名猜。

## 4 表头驱动解析（通用算法）

1. 读全部行（值即可，不需要公式）→ `norm()` 去掉 `\xa0`、首尾空白、全角空格。
2. 逐行判定「是否表头行」：命中列名词典（≥2 个已知列名）→ 建 `列名→列序` 映射。
3. 段内检测：若该段出现「年龄 / 性别」两列与映射互换（值域校验：年龄 ∈ 1–120 整数、性别 ∈ {男,女}），交换回来。
4. 数据行按映射取列 → 规范化（`age()` 去「岁」、`sex()` 归一到男/女、`tel()` 留 ≥7 位数字）。
5. 记录每行的 `列序布局`（表头序 / 表头序·年龄性别互换）+ `来源文件` + `源表`。

`COLS` 用固定列序（例：姓名 / 性别 / 年龄 / 组别 / 部位 / 病程 / 电话 / …），缺列留空，不新增同义列。

## 5 合并簿约定（入库中间件 / 点名交付）

- sheet 顺序：`00_说明`（口径 / 数据源 / 处理 / 校验数字 / 限制）→ `01_合并_<主题>` → `02..NN_源_<文件或表>`（原样保留）→ `99_来源清单`。
- `01_合并_*`：首行 note（唯一，写口径），第 2 行表头，第 3 行起数据；末三列 `列序布局` / `来源文件` / `源表`。
- `99_来源清单`：`文件 / 大小 / mtime / sha256_12 / 工作表 / 行数 / 列数 / 处理 / 目标sheet`。
- 原样保留 sheet 只保单元格值——**不保公式 / 样式 / 列宽 / 合并单元格**（说明段必须写明；原貌靠 `.Del` 原件）。
- 文件名 `<项目名>_merged_YYYYMMDD.xlsx`；项目名 = 叶 slug（无叶例外用家族名）。
- 合并簿默认是**入库中间件**：入 `Family\<family>\_PHI\<family>db`，入库后不留可读副本（Q5 默认）；只有用户点名交付才把现行工作簿留在叶内五件套中，并在 `目录说明.md` 写明交付口径。中间簿与源表同批落批次 staging，不落 `_DataBase`。

## 6 落盘 + 留痕

1. 合并簿默认入 `Family\<family>\_PHI\<family>db`；点名交付的现行工作簿留在叶内五件套中，其余散表不留。原件移 `{DEL}\_by-function\<batch>\originals\<code>\<family>\<leaf>\`（保留相对路径）。
2. `*-MOVED-YYYYMMDD.tsv` 列：`from / to / bytes / sha256 / status`；移动后逐件复核 sha256（100% 通过才报完成）。
3. 叶 / 家族 `目录说明.md` 末尾追加「## 散表归并（YYYY-MM-DD）」段：口径、重算文件数 / 大小、合并簿名 / 入库去向、台账指针；叶内收口为五件套，未入库例外写明原因。
4. `_index.csv` note：`YYYY-MM-DD 散表归并 → Family\<family>\_PHI\<family>db`（有点名交付副本时另注 `<叶>/<项目>_merged_YYYYMMDD.xlsx`）。
5. `structure_check.py` 全门 PASS。

**台账三种格式（都 TSV、无表头，勿混用列名）**：

| 台账 | 列 / 约定 |
|---|---|
| 移动台账 | `src dst kind bytes sha256 moved_at`；dir 行 sha256 空、文件行 64 hex，时间 ISO+0800 |
| ref-pack 台账 | `kind=ref-packed`；dst = `<family>\__zip\<leaf>\<FAM>__<slug>__ref.zip` |
| 出库内账 | 记在库内 `meta.external`，每行 `doc|name|rows|cols|fact|archive|sha256|moved_at` |

既有「搬库台账」列是 `kind rel_path dst size sha256 archive member`，与上表三种不是同一张表，别混用。

**归档删除纪律**：逐件 copy → SHA-256 校验一致 → 才删源，状态 `copied_verified_source_deleted`；副本与正本同哈希只删副本、保留正本（`verified_match_source_deleted_canonical_kept`）；dest 已有不同 sha → 冲突跳过、不覆盖。

**叶内压档**：zip 留叶内 + `<名>.files.txt`（size / md5 / 档内相对路径）；校验 zip 条目名 / 大小与清单完全一致且 `ZipFile.testzip()` 全通过。

## 7 已完成实例（可对照）

| 项目 | 源 | 结果 | 关键发现 |
|---|---|---|---|
| HZ 根 | 10 表 | 30 sheets；主表 92 行 × 17 列 | 主表 3 段拼接、表头行 1/25/41、段 2/3 年龄性别互换；`Sheet1` 与主表同人重复 |
| SCH/ly_SCH | 12 表（8 年 2004–2011） | 13 sheets；影像报告 50,329 行 | 各年『头』sheet 是同年主表子集；`2011汇总.XLS` GBK；`sch-oho-data` ⊂ `sch-olhos` |
| OC 根 | 13 表（10 酶标 + 2 金属 + 1 临床） | 6 sheets；818 孔 | 5 检测项 × 2 批次；`metal ion` 主表 ⊃ `Manganese, iron, calcium`；`Sheet2` 与主表数值有差（未并） |
| PCOS/zar_PCOS3D | 5 表 | 8 sheets；主表 119 行 | 两表行序一致（Age 118/118 相等；BMI 差异仅四舍五入） |

`MHE/ly_THESIS` 77 表已随 `MHE_AN` 家族库入库（`Family/MHE_AN/_PHI/MHE_ANdb`：23 表入库 / 12 件跳过，压缩档原档现行盘面仍可能在 `MHE_AN/_thesis/ly_THESIS/`，目标落点 `__zip/thesis/<slug>/`，实体未搬）；整篇论文散件（色谱图 / 积分 / 行为学 / 免疫组化混放）后续按实验类型分桶再谈合并。
