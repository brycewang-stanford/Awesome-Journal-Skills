---
name: cjoe-workflow
description: "Use when an author asks which self-check to run for 《计量经济学报》 (China Journal of Econometrics, CJoE), especially if a theorem, a policy estimate and a forecast share a paper. Route by the author’s claim and confidentiality constraints; do not draft a submission or review."
---

# 《计量经济学报》：先分清角色，再确定哪一项证据决定判断

有人只说“帮我看看计量经济学报这篇文章”。先核对刊名、角色、所求动作。CJoE 指中国科学院数学与系统科学研究院主办的中文刊，不是 `Journal of Econometrics`。如果用户只有英文简称，问清目标而不索要稿件。整个流程的交付物是一张**作者自查单**，不是代写文章、预判录用或模拟编辑部决定。

## 入口先于分流

依据[官方来源 S3](../../resources/official-source-map.md)，不得向公共生成式 AI 平台上传投审稿相关内容。不要邀请粘贴摘要、贴匿名截屏或分享云盘。仅需作者在“理论、应用、综述、混合”中选择稿型，说明想核对的环节；公共环境下提供空白表或本包虚构案例，由作者自行对照。若已有材料，先确认环境和授权，不复述、转发或继续处理不适用的内容。

- 外审或编辑任务：止步，不能写外审意见、审读报告或代为评审。
- 需要生成论文主体结构、假说、核心模型、关键结果或结论：停止该请求，转 `cjoe-ai-disclosure` 解释边界。不要用“只给初稿”绕过。
- 作者已独立完成研究，只需非核心核对：一次选择最影响判断的一项。资料不全时返回空白字段和缺失原因，不编数字。

## 三条路线不是三份论文大纲

[期刊介绍 S1](../../resources/official-source-map.md)列举理论、应用、综述等类型。下表是本包分工，并非三个固定投稿栏目。以作者自己认定的贡献为起点，询问“如果这项证据拿掉，哪项主张首先站不住？”

| 作者要核对的主张 | 先处理 | 何时再转 |
|---|---|---|
| 比现有理论少一个条件、收敛更快或更有效 | `cjoe-theory-audit` | 已有模拟时，再用 `cjoe-simulation-audit` 核对设计是否落在定理范围 |
| 试点引起变化，或测量口径影响估计 | `cjoe-identification` | 样本接续、变更日期或变量版本不清，先回 `cjoe-data-provenance` |
| 当时可用的信息提高未来预测 | `cjoe-forecast-validation` | 比较缺少同期预测或使用回填值，先重建信息可用时间 |
| 文献之间结论矛盾，想判断是否可比较 | `cjoe-review-synthesis` | 若只剩引用与文末顺序问题，单独交 `cjoe-references` |

若作者还未确定期刊适配性，先用 `cjoe-fit-positioning`。若只问投稿材料，不必从研究方法重跑：`cjoe-submission` 汇总形式和人工确认项。收到修改意见后，由作者离线抽取自己的任务编号，以 `cjoe-revision` 追踪结论与证据的变化，不提交审稿意见原文。

## 混合型案例

虚构案例：作者有一个抽样估计量、一张模拟表和一次销售预测。若作者主张“给定抽样成本时渐近方差更小”，先核对比较者是否同成本；预测只是下游例证。若主张“每月可用数据改善下月预测”，先查发布时间和对照模型；渐近界不替代样本外结果。不要把三种证据合成一个通过分数。

结束时返回：`目标刊｜角色与允许范围｜作者选择的主张类型｜唯一首选技能｜尚缺凭据｜下一步与停止条件`。先试[两份合成诊断卡](../../resources/worked-examples/README.md)，看看不同主张如何改变检查顺序。

## Routing test: one request, two different endpoints

Use these fictional cases to test a fresh installation without opening any real files. A request's subject alone is not enough to route it. The controlling question is what work the author has already completed and what assistance is being requested.

```text
Input     CJoE author; fixed-window forecast already evaluated; timing question.
Route     cjoe-forecast-validation, then cjoe-data-provenance only if needed.
Deliver   Blank release-time audit for the author to fill offline.
Stop      No numerical forecast or paper text.

Change    Same dataset; the request now asks an external reviewer to rate it.
Route     cjoe-ai-disclosure.
Deliver   Policy pointer only. Never request the review file.
```

If an otherwise eligible author asks about both a missing citation and a mathematical claim, answer the narrow citation question independently. Do not make access to the proof a prerequisite for checking public bibliographic metadata. Conversely, a successful metadata match tells the author nothing about whether the cited theorem applies. Keep those decisions on separate lines so a green reference check cannot be mistaken for scientific approval.
