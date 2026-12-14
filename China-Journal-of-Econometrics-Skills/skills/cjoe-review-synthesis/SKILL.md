---
name: cjoe-review-synthesis
description: "Use when an author preparing a survey for 《计量经济学报》 (China Journal of Econometrics, CJoE) needs to audit definitions, estimands, inclusion boundaries and comparable evidence. Distinguish disagreement from a change of object without drafting the review or inventing citations."
---

# 《计量经济学报》综述型文章：哪些差异真的需要解释？

[期刊介绍 S1](../../resources/official-source-map.md)列有综述型文章。按[S3](../../resources/official-source-map.md)仅协助检索公开题录、核对定义或提供自查框架，不生成稿件结构、综述正文或结论。不要把文章的引用次数当作证据的可比性，也不要因某刊例采用一种分组就替作者定下分类体系。

## 建立一对一的可比性卡片

以[数字经济增加值测算综述](../../resources/exemplars/library.md)为入门参照：同样是“数字经济”，界定范围不同会改变统计对象。以下为本包自拟检查，不是原文结论。

| 核对轴 | 作者在原文中定位什么 | 不能直接合并的例子 |
|---|---|---|
| 对象与单位 | 行业、企业还是交易；是否含传统行业的数字化投入 | 核心产业增加值与全部数字化带动的产出 |
| 分母与口径 | 现价或不变价、币种、年份、基期、覆盖地区 | 当年占比与跨期实际增速 |
| 计量目标 | 总量、边际效应、局部效应还是预测损失 | 试点参与者效应与整个经济体的平均效应 |
| 数据版本 | 修订时点、抽样框、估算与实测比例 | 首次发布序列和最终回填序列 |
| 识别条件 | 关键独立性、支持域与误差假设 | 需要外生分配的设计与仅描述相关性的估计 |

先选两篇作者认为矛盾的文献，逐列核对。若目标不同，保留并列而不做方向性裁决。若目标相同但样本不同，先定位具有共同支持的区间。若对象、设计与数据均接近而结果仍冲突，留下待作者追溯的估计步骤和不确定区间。不要把“不显著”和“反向显著”混为一类。

## 追踪文献进入与退出

给作者空白检索记录：`数据库｜检索日期｜中英文术语及其历史名称｜纳入理由｜版本关系｜原文定位`。同一工作论文和正式刊本若样本窗口或结果变化，用共同研究编号连接两版，不重复计数。题录能证明题名和出处，摘要只能支持其明示内容；如果研究设计必须看附录，保留“缺原文”，不要猜测。

对于方法比较，检查基准条件是否一致：相同名义样本量下，是否一项使用已知分组而另一项需要估计？某方法只在特定分布或成本约束下表现好，不能把范围外情形归为反证。需要核对定理边界时转 `cjoe-theory-audit`。

## 交付尺度

返回每对文献的 `可直接比 / 需统一口径 / 仅可并列 / 证据不足` 和一句可复查的理由，附原文页码或公开链接。不要把系统综述流程、特定数据库数量或最小样本数当作本刊硬性门槛。最后转 `cjoe-references` 核对著者、年份和版本，避免作者在正文说的是修订稿、文末却指向早期记录。

## Source-pair drill: the numerator is not enough

The following are fictional indexing records, not bibliographic citations. An author has grouped both studies under a chapter heading about digital activity. Whether the studies can support a numerical comparison depends on distinctions the shared heading hides.

```text
Study A    Domestic value added in core digital sectors / domestic GDP
Study B    Digital services turnover / total business turnover
Observed   The percentage reported by B exceeds the percentage reported by A
Decision   Parallel descriptions only; levels have different meanings
```

Ask whether the two denominators represent the same population, whether turnover includes intermediate transactions and whether the reported periods use comparable prices. Even an exact match on dates and geography would not turn gross transactions into value added. A unit conversion cannot fix this discrepancy.

For a second pass, imagine the two papers both measure value added. Compare inclusion boundaries and treatment of internal digital services before marking them comparable. If a revised national classification maps several old categories to one new category, retain the crosswalk and identify whether historical observations were backcast. A missing crosswalk is a reason to suspend comparison, not to discard a paper silently. Store that decision beside the search record so a later update can reproduce it.
