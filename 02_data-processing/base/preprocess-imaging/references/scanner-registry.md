# 扫描参数登记

本席与 `{lib_root}\lab-ref-ranges` 分立：实验室参考区间不进扫描登记。写 methods 时先查稿件摘录工作簿，再用 DICOM 头汇总核对，不要把 csv 当作唯一 SSOT 覆盖稿件摘录。

## 两个互补件

- `scanner-parameter-registry.xlsx`：稿件摘录的扫描参数登记（methods 引用 SSOT）。现役业务表包括查询、设备、对比剂时相、来源、缺口与词典（Excel 筛选缓存名不是业务表）。
- `protocol-registry.csv`：DICOM 头汇总清单。列契约包括模态、家族、规范名、序列与病例目录计数、来源与层级、厂商与型号、场强与软件、检查部位、层厚与间距、矩阵与像素间距、重建直径、核与螺距、管电压 / 管电流 / 曝光、剂量相关字段，以及 MR 常用的 TR / TE / TI / 翻转角等。本表含机构或站点字段，属于机读数据行，不要把单元格值写入技能正文。

生成器指针：`{code_stats}\tools\lab-reference\scanner_registry_build.py`。本夹尚无独立 `schema.yaml`；补列契约时不要把 csv 整表贴进技能。

## 过程

1. methods 写扫描参数时先查 xlsx 登记，再用 csv 对 DICOM 头汇总。
2. 已合并同一采集的派生参数图和 MIP 重建，避免重复行。
3. 不同层厚 / 矩阵 / 螺距的重建仍应分行。
4. 新机型或新 DICOM 清单入库即追加；复查节奏见 `{lib_root}\INDEX.md` Harvest watch。

工作簿数值行是数据体，本技能只保留 sheet 名、列名与用法。
