# 叶内现行文件与化验对齐

## 叶内现行五件套

活叶收口后，叶根均且仅有这五件（0 个子夹），不得另留散表或压缩档：

- `<slug>db` — 子库
- `<slug>.xlsx` — 现行工作簿（长表与宽表同簿；无内容的一侧省略，空席不垫）
- `<slug>-库预览.html` — 可重建预览，改库后重生成
- `map.csv` — 源列到目标列，收口后随库到叶
- `目录说明.md` — 由 `gen_readme.py` 生成

`python -B gen_readme.py <family>` 刷该家族库说明及 `ref_project` 各叶；`python -B gen_readme.py <family>:<slug>` 只刷一叶。内容现读现算。家族根与 `__zip` 桶根的说明文件（文件名 `目录说明.md`）不在该脚本白名单内，需人工与实盘同步。`__zip` 说明默认只在桶根，不要把「每个 zip 叶夹都必须有说明」写成现行通则。

## 官方模态空桩与自定义对

叶库预置官方模态 7 对空桩（`_modules_<mod>` + `<mod>_value`）。现行工作簿按「空席不垫」省略无内容的官方模态：不要把「库里已有某模态宽表」读成「这份工作簿有该模态数据」。

白名单之外的特征域可以追加，但仍须成对：一张 `_modules_<mod>` 配一张 `<mod>_value`，禁止多模态共用一张长表（不同模态的 `entity` / `feature` 语义不同，混用会污染统计）。新特征域须在全局 `dict` 按 `proj:<slug>` 登记。现行长表名用 `_value`，不用 `_val`。写门禁或回填时注意全局 `dict` 里可能同时出现历史表名别名，不要把别名当成另一张活表。

改数据或 `dict` 之后的收尾顺序见 [load-pipeline.md](load-pipeline.md) 与契 11：新 `qc.code` 先登记 → `wal_checkpoint` → `fix_sha.py` → `gates.py` → 预览。

## 化验列对齐（只读）

可运行脚本在代码仓 `tools/db-library/lab-align/`（`align_build.py`、`unit_mix_scan.py`、`range_soft_check.py`、`make_deliverables.py`）。只读：不写库、不写 `dict`、不改 `qc`、不并入 gates。在工作目录复跑，差异走环境变量或 CLI，不要平行复制变体。入口见该组 README。

- 单位回填以目标单位 + 可接受标签表为准。禁止自动换算的两类写死：D-dimer 的 DDU/FEU（随试剂约 1:2）、HE4（随试剂盒）。列名上的单位与值的量级冲突时，以值的量级和参考区间核对，不按列名自动换算。
- 值超出健康参考区间不等于单位错，也不等于脏数据（疾病队列的合法偏离只报数）。不要用「p50 对参考区间」或过宽的双峰阈值制造假的单位混装。
- 按名字对齐必须先看值形态：名字命中但值是文本、分期或截尾为主时，不得写入化验 canonical。
- 命名缺口至少分清：`kb_gap`、`alias_only`、`non_lab_numeric`（走影像类字段，不参与化验对齐）、`needs_definition`（未定语义的比值类，禁止误映射成已有检验项）、`non_lab_text`。
- 参考区间知识库若同一指标仍有两套边界，先裁决再开软门，不要两套一起用。向 `{lib_root}\lab-ref-ranges` 补缺口须另写授权。

## Related

- Early-stage leaf readme YAML skeleton (before `gen_readme.py`): [leaf-dir-readme-skeleton.md](leaf-dir-readme-skeleton.md) (t2922u)
