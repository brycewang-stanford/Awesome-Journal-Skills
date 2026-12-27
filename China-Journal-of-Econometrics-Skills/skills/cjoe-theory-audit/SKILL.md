---
name: cjoe-theory-audit
description: "Use when an author targeting 《计量经济学报》 (China Journal of Econometrics, CJoE) wants a self-audit of an existing limit theorem, efficiency comparison or proof dependency. Test whether the stated assumptions and asymptotic regime support that exact claim without generating a proof or model."
---

# 《计量经济学报》理论稿：追踪一句渐近主张

本刊的理论研究可以同时有模拟和应用。比如[抽样论文的公开记录](../../resources/exemplars/library.md)同时涉及波动率估计和预测；二者不共享同一个“更优”标准。以下是给作者离线使用的依赖表，不是编辑部的证明模板。遵守[S3](../../resources/official-source-map.md)；不索取证明、不生成假说、定理、模型或推导。

## 把结论拆成可查的限定词

从作者已写的定理编号出发，每个结论单列一行，不把一致性、极限分布和可行推断压成一项。建议字段如下：

`对象 θ(P)｜允许的 P｜观测单位与信息集｜样本序列｜归一化｜极限对象｜用到的引理｜可计算的替代量`。

- 若总体参数依赖窗口长度、阈值或选择规则，先确认不同估计量是否仍以同一对象为目标。一个估计条件均值，另一个估计截尾均值，不能单按样本方差排序。
- 对面板，明确个体数 N、时期数 T、簇数 G 中哪些在增长，是否限定 N/T。对高频抽样，固定交易日内加密与拉长历史窗口是两种不同的极限；把“观测数趋于无穷”拆出真正增加的信息。
- 逐条标注正则条件首次被使用的位置。若正文只写有限二阶矩，附录却用四阶矩控制方差项，记录具体使用处和欠缺的论证。不要未经作者核实就改写条件，因为这会改变定理的适用范围。

## 最容易丢失的三次转换

**不可行到可行。** 理论基准若使用已知分组、真波动率或总体最优带宽，实际代码却要先估计它，核对替代误差相对于主项的阶以及调参数据的来源。检查方差估计量和中心化项是否也已替换，而非只核对点估计。

**逐点到一致。** 对每个固定参数成立的极限，不自动允许沿样本量变化的参数序列，更不推出统一覆盖。若模拟里某个识别强度趋向零，单列为边界或范围外压力测试，回到 `cjoe-simulation-audit`，不要拿一个失效格子直接宣判定理错误。

**方差到决策。** 当作者声称“最有效”，先查比较集合、相同的样本成本、估计目标和偏差项。若仅证明某个给定集合内渐近方差较小，不能进一步背书有限样本均方误差、预测损失或所有可行估计量的最优性。

## 合成反例及交付

方法甲每小时记录 120 次，乙记录 60 次。甲的标准误较低，并不能单独证明同成本效率更高。留给作者的核查项为“成本约束是否相同、是否有同预算基准、是否用同一归一化”，不是替作者写出新的效率定理。提交一张 `定理号 → 断点 → 缺失条件或凭据 → 影响到的图表 → 核实负责人` 表。没有足够材料时保留“未判定”，不得把机械核对说成证明已通过。

## A scope audit for two statements that look identical

A fictional methods note says a confidence interval has nominal coverage as sample size grows. Its illustration reports the same interval with a different parameter value at each sample size. The author can use the following ledger without sharing the note or asking for a new proof.

```text
Record            T4
Quantifier        For each fixed, nonzero signal
Illustration      Signal decreases with n
Evidence needed   Existing bound uniform over those signal values
Disposition       If absent, label the illustration a stress case
Unaffected        The fixed-signal proposition, pending its own proof check
```

Check whether the neighborhood in which an expansion holds depends on signal strength. A constant that is harmless at each fixed value may grow along the illustrated sequence. If the proof uses a lower bound independent of sample size, inspect whether the simulation actually respects that bound. This distinction matters even when the plotted coverage appears stable.

Record separately whether the estimator, its normalization or only its feasible standard error changes across the cases. The location of the mismatch determines which table notes need review. Do not use this ledger to claim that a stronger theorem must exist.
