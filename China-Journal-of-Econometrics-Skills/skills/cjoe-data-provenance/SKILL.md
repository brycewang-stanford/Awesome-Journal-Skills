---
name: cjoe-data-provenance
description: "Use when a China Journal of Econometrics (《计量经济学报》, CJoE) author asks how to audit administrative-code changes, release vintages, sample losses or reproducibility records. Follow a table cell back to its unit and source without exporting private files or claiming data must be public."
---

# CJoE 数据来源：从表中一个数倒查统计单位

中国经济数据中的行政区划、企业代码、公告时点和会计口径可能同时改变。面对《计量经济学报》的一张结果表，先让作者在本地选一个有争议的单元格。下面是帮助区分样本变化与方法变化的自查程序，不是刊物规定的数据开放条件。依[S3](../../resources/official-source-map.md)保护投审稿材料，不索取原始明细、账号、许可合同和真实运行日志。

## 反向追踪一条链

`表号和列号 → 输出记录 → 程序版本与参数 → 最终分析样本 → 合并键和筛选顺序 → 原始来源与版本`。每一箭头回答“从下一层能否不靠记忆得到上一层？”若最终表格由两次运行拼贴，分别记录来源，不能用最后一次运行时间覆盖旧列。

1. **观察单位。** 城市、企业、子公司、证券或交易日不能只靠同名字段识别。核对唯一键在时间内是否复用，母子公司是否合并报表，代码变更时是主体延续、拆分还是新进入。用候选映射前后重复键数找一对多的错误膨胀。
2. **时间与版本。** 同时保留经济归属期、发布日期、抓取日、修订批次。按生效日期匹配地区代码，按当时可得日期匹配预测特征，不把数据文件修改时间当成公开时间。若版本不可得，记下受影响的历史区间。
3. **口径。** 价格平减要对上基年、地区和频率；跨地区汇总时，先确认是否已按规模加权。把缺报、真实零、未覆盖和不适用分开，尤其不能用零填补企业尚未成立的年份。

## 数清每一次变化

虚构核对：某年度 100 家企业，去除 5 家重复主体后应有 95 家；跨表合并后却出现 103 行。先查是否变成企业与多条项目的配对，再决定行数增加是否合理。记录唯一企业数和行数两条序列；若指标只在有项目者可得，完整样本和原总体的差异还需交 `cjoe-identification` 复查。

把缩尾、异常值处理和标准化的执行顺序写成有版本号的操作记录。分年缩尾与全时期缩尾使用不同参照分布，训练期外信息还可能泄漏到历史预测。只记录实际运行过的操作，不补造校验值或执行成功的说法。

## 复核边界

可按[复现包清单](../../resources/shared/empirical-methods/replication-package.md)准备数据字典、受限变量的取得条件和合成样例；[执行手册](../../resources/shared/empirical-methods/execution-with-mcp.md)仅供获准的本地非核心数据处理。数据许可不能转授时，给读者获取步骤和访问前提，不附原文件。交付 `单元格｜最早不可追溯处｜受影响的比较｜作者可核对的最小记录`；复现路径齐全不表示识别正确或可以公开原始数据。

## Duplicate-key drill: a successful merge can still change the question

This fictional ledger illustrates a many-to-one change in reporting units. No names or real identifiers are needed.

```text
Year    Firm IDs    Establishment IDs    Recorded payroll
2024    F1          A, B                 60, 40
2025    F1          C                    100
Event   A and B consolidated into C at the start of 2025
```

A count of establishments falls from two to one while the firm's total payroll remains unchanged. An inner join on establishment identifiers may remove every observation. A join on the firm identifier alone can instead duplicate C's payroll when matched back to A and B. Neither operation is valid solely because the software reported a successful match.

Ask the author to verify the intended unit in each table, whether the original records are components or consolidated totals and whether a reconciliation is possible at constant boundaries. Check both row counts and a conserved quantity appropriate to the source. Payroll is additive here; an average wage would need its own denominator. If a crosswalk is licensed, keep it private and expose only permitted diagnostics. The evidence needed for reproducibility is the transformation rule and its limits, not a copy of a restricted database.
