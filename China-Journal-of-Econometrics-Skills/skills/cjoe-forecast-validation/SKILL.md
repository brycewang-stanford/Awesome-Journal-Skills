---
name: cjoe-forecast-validation
description: "Use when a forecast comparison for 《计量经济学报》 (China Journal of Econometrics, CJoE) hinges on what could be known at prediction time. Inspect data vintages, rolling splits, baselines, losses and overlapping horizons; never turn forecast gains into a causal claim."
---

# CJoE 预测验证：当时能拿到这一列数吗？

《计量经济学报》刊载过把估计方法和预测用途同时展示的研究，见[公开刊例](../../resources/exemplars/library.md)。本检查只针对作者已有的样本外比较。预测有用、参数估计更准、变量有因果影响是三类主张，不能互相代替。按[S3](../../resources/official-source-map.md)提供空白时间轴或虚构算例，实际输入和关键结果均由作者自行保管和核实。

## 先拆开四个时间

1. **经济归属期**：指标描述哪个月、季度或交易日？
2. **截至可用时点**：对应版本何时首次公开，作者实际获取是否更晚？历史库中后来的回填、修订与首次发布不是同一观测。
3. **预测原点**：决策是在开盘前、收盘后还是月末？写明时区。同日只有日期没有时刻，不据此断言盘前可用。
4. **评价时点**：被预测对象用初值还是终值评分？评价时使用终值有时合理，但若用它训练历史模型，要逐期检查当时能否看到。

虚构例：3 月工业指标在 4 月 15 日首发，5 月 8 日修订。4 月 30 日的预测不能使用 5 月修订值。若初值已归档，可由作者对照首发版本；只有最终值时，标注回顾性而非实时可行性。[案例 B](../../resources/worked-examples/README.md)演示一行记录如何改变判定。

## 再检查回测协议

逐个预测原点记录最后一个已知训练标签的发布时间，尤其注意多步目标。把标准化、缺失值填补、特征筛选、参数调优和早停的拟合范围列出来。按时间切分预测与测试数据，却先用全样本挑变量，仍然可能泄漏。随机交叉验证的折间隔离能否反映上线时的时间顺序，要由作者解释。

对照表至少分出“算法差异”和“信息差异”。新模型同时加入文本和更长的历史，比较结果不能单独归功于算法。核对相同预测日期、资产池、步长、可用变量和缺失日处理。某个模型只在低波动日成功预测，应并报共同可比日数及失败分布，不可拿不同难度的日期平均。

## 读损失而非只看名次

请作者确认损失函数对应的决策代价，解释改善是相对于哪个基准、按什么分母计算。多步预测共用未来区间时，相邻损失差可能相关；逐日独立的标准误未必合适。检查模型选择是否偷看最终测试期，探索比较是否与预定基准分开报告。

只输出 `原点｜最晚可用版本｜冲突字段｜影响的比较｜需要人工确认的证据`。可用[本地日期核验](../../resources/code/README.md)检查已知时间先后；它不能证明整个管道无泄漏。[执行手册](../../resources/shared/empirical-methods/execution-with-mcp.md)只适用于许可范围内的非核心检查，不把发布日表或稿件送往公共平台。

## Timing drill: a label can leak even if every predictor is clean

Run this synthetic row from the pack root. A predictor was public before market open. The final outcome used to train the model is released at the same instant as the prediction, expressed in a different time zone.

```bash
python -B resources/code/audit.py vintage --origin 2025-04-30T09:30:00+08:00 --first-release 2025-04-15T09:00:00+08:00 --used-release 2025-04-15T09:00:00+08:00 --last-label 2025-04-30T01:30:00Z
```

Expect `verify_order` with `last_label` flagged. A time stamp tied at the displayed precision does not establish whether the value arrived before the model was fitted. A feed timestamp, the ingestion log and the training cutoff can differ. Resolve the order from records already held by the author. If those records do not exist, report an unresolved real-time claim rather than treating equality as an automatic pass.

The executable is intentionally narrow. Even a clean row cannot tell whether the forecast target was selected after examining the holdout, or whether a competitor was evaluated on fewer dates. Keep one separate comparison card for model selection and another for data accessibility.
