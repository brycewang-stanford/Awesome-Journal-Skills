---
name: cjoe-revision
description: "Use when a 《计量经济学报》 (China Journal of Econometrics, CJoE) author needs a private revision ledger after receiving comments. Track how a changed estimand, theorem condition or data vintage affects existing evidence; never solicit referee text, write a review or generate the manuscript."
---

# CJoE 作者修订：一次改动会让哪些原有证据失效？

只供《计量经济学报》作者离线追踪自己的修改。按[官方界限 S3](../../resources/official-source-map.md)，不把编辑信、审稿意见、修订稿或回复信交给公共生成式 AI，不代外审专家评稿，也不生成作者的实质答复。提供空白工作表和虚构练习即可。若请求来自外审或编辑，解释角色限制并停止。

## 按依赖关系而非意见长短排序

让作者在自己的环境里用无内容编号代替意见原文。每行只追一项可验证的变更：

`问题编号｜原有主张编号｜作者选择的处理｜受影响的对象｜旧证据｜新证据位置｜仍未解决｜复核人`。

先处理改变研究对象、比较群体和理论假设的事项，再核对由此派生的模拟、实证表和文字。只因正文页码变了不必重新计算；若变量定义或样本变了，页码更新不能替代证据更新。按来源记录作者实际做过的动作，不把计划中的补充检验标成已完成。

## 三种需要回溯的修订

1. **定理收窄了条件。** 原结果覆盖一组弱相关序列，修订后限于独立观测。请作者对照 `cjoe-theory-audit` 重查受影响的引理、推论和比较范围。模拟表含相关数据时，确认是否改列为范围外压力测试；不能只改定理中的一个词，让摘要仍声称适用更广。
2. **政策生效日向前移动。** 首次暴露组、基期、可用对照及提前反应窗口可能一起改变。用 `cjoe-identification` 逐格重核，保留新旧估计对象的差异。若变更使原长期比较失去支持，删除孤立表格并不自动修复依赖它的文字。
3. **替换了历史数据版本。** 修订序列可能提高样本完整性，却改变预测当时的信息集。对照 `cjoe-forecast-validation` 核实训练截止点和发布日，不把事后回测读成实时表现。若核查的是综述更新，则记录新旧文献的版本关系，防止把同一研究算两次。

## 小型验收

虚构记录 R04：作者把行政区划口径从逐年口径改成固定边界，只更新了结果主表。请作者继续检查样本筛选图、地图分母、分组分析、附录与摘要中的样本数。若原始代码映射丢失，归类为“无法验证”，不填写虚构表号或页码。

最后分别保留 `已核实调整 / 有理由保留原处理 / 仍待作者决定`。返回只包含检查类别的清单，详细定位留给作者本人。重新用 `cjoe-submission` 查摘要、关键词、基金和引文，核对新近使用的非核心工具是否进入书面说明。实际期限以本次通知为准，不能从一般审稿周期倒推返修日期。

## Change-control drill: reconcile two valid but incompatible outputs

An author has two local builds of the same fictional policy evaluation. The revised build updates implementation dates, while the appendix still reports results from the announcement-date version.

```text
Build   Exposure clock    First eligible cohort   Outputs inspected
v1      Announcement      2019                    Appendix A, figure 2
v2      Implementation    2020                    Main table, abstract counts
Flag    The two dates may represent different research targets.
```

The author should first decide whether the two clocks are intentional comparisons. If so, retain both versions and label the difference in the local evidence ledger. If the change was meant to replace the earlier definition everywhere, identify each downstream output still depending on the retired input. Matching row counts would not settle the issue: exactly the same observations can move between exposure categories.

A second person checking the revision should be able to identify the data vintage, code revision and target definition behind each revised cell without access to the referee correspondence. For an unchanged cell, distinguish an actual rerun that produced the same value from an output copied forward. Do not close the issue merely because the visible number is unchanged. The author remains responsible for the substantive response and for deciding which interpretation the evidence supports.
