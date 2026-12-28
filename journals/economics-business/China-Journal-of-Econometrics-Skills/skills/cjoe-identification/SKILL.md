---
name: cjoe-identification
description: "Use when an author of an applied 《计量经济学报》 (China Journal of Econometrics, CJoE) study needs to distinguish a causal estimand from a descriptive contrast or to audit staggered exposure, comparison support and sensitivity checks without generating a model, result or paper text."
---

# 《计量经济学报》应用稿：哪一组在何时提供了反事实？

以[ETS 试点研究的公开题录](../../resources/exemplars/library.md)为方向参照。这里用虚构批次解释如何检查作者既有设计，并非复核该文或指定本刊必用方法。遵循[使用边界 S3](../../resources/official-source-map.md)，真实材料留在作者一侧，输出核对问题而非生成识别策略、实证结果或核心结论。

## 从目标量倒查

让作者在本地勾选：描述差异、预测、测量还是因果效应。若只是预测，转 `cjoe-forecast-validation`，不把显著性当成因果门槛。若是测算，先列价格基期、纳入边界、分母及观察单位，再判断换指标后还在测量什么。只有明确的因果主张才进入下面的对照检查。

用 `首次暴露组 g｜日历期 t｜处理后时距 t−g｜基期｜可比单位｜权重｜推断层级` 追到作者原有表格。记录谁拥有资格、谁实际采用、何时公告、何时可能提前反应、何时兑现。政策资格的效应不能未经补充论证就读成实际采用的效应。

**虚构批次。** 甲地 2021 年启用，乙地 2023 年启用，丙地始终未启用。作者将乙地作为甲地的未处理参照，报告持续到 2024 年。先标出 2023 年以后的乙地已不属于该参照组；若 2022 年公告足以引发提前反应，连前一年的可用性也要问清。丙地一直未加入，不等于其潜在走势可比。缺乏可比对照的远期格子应标明，不要用总样本量掩盖。

## 用反例读稳健性表

- **平行趋势。** 处理前不显著不等于证明成立。记下可排除的差异范围、有效前期数，以及估计精度是否足以区分作者关心的偏差。事件时间曲线中的群组构成会不会随横轴变化？
- **同时冲击。** 如果环境规制与信贷试点同年落地，列出错开的时间和地区。同步到没有独立变化时，多加一个变量并不能凭空带来支持。
- **更换样本。** 剔除大型城市后权重和目标总体都可能改变。分开标“同一目标的敏感性”和“另一总体的外推”，不得按显著星数投票。
- **机制与推断。** 处理后变量作为控制是否改变目标？处理在省级、结果在企业级时，列明独立变化来源、有效簇数与误差相关结构，而非只报企业数。

## 交付

按受影响主张返回 `对照来源 → 威胁 → 已有证据位置 → 尚不能排除什么`。用[执行手册](../../resources/shared/empirical-methods/execution-with-mcp.md)核对获准环境内的非核心数据加工日志；不向外部服务发送真实投审稿信息。若争议来自行政区划或单位接续，优先通过 `cjoe-data-provenance` 查样本构成，不替作者补造识别假设。

## Event-time composition drill

Consider an invented pilot observed through 2025. The outcome is available for all units; some have already adopted and some do not adopt. The author reports a stronger estimate at longer horizons and interprets that as growth within a typical location. Ask the author to prepare this support table before assessing the interpretation.

```text
Adoption year      Horizon +1       Horizon +3
2021               2022 observed    2024 observed
2023               2024 observed    2026 outside window
Never              check support    check support
```

The longer horizon has lost an entire adoption cohort, even before checking for missing outcomes or unreliable controls. Look for a comparison holding the set of contributing cohorts fixed and a record of the aggregation weights. An estimate for early adopters may be meaningful, but it does not answer the same question as an estimate for both cohorts. Reweighting cannot recover a cohort with no observations at that horizon.

Check one more detail before suggesting a sensitivity label. If the pilot geographically displaces activity, an otherwise untreated neighbor may receive indirect exposure. A distance exclusion changes who is available as a control; it does not prove that spillovers disappear. Mark both the missing support and the interference concern in the author's ledger, without fabricating a remedial estimate.
