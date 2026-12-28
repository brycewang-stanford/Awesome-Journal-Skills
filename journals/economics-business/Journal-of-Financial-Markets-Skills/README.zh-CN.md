# Journal of Financial Markets Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Financial Markets Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，给准备投 **Journal of Financial Markets（JFM）** 的人用。JFM 是 Elsevier 的专业期刊，主要登市场微观结构的论文：证券怎样交易、怎样定价，流动性从哪里来，信息怎样进入价格，交易规则怎样改变市场质量。审稿人多半是这个领域的行家，会细看你怎样清洗逐笔数据、怎样算价差。公司金融或一般资产定价的论文，只在回归里加一个流动性变量，不算 JFM 的稿子。

**官方依据核验日期：2026-06**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 JFM 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 证券交易与定价：交易机制的设计、下单策略、信息在市场中的作用、流动性和价格发现，理论和实证并重。官方范围也包括与证券投资有关的中介（经纪、共同基金）以及长短期的价格行为 |
| 什么题目合适 | 不提价差、深度、订单流、交易规则和价格形成，还能把贡献讲完整，多半就不是 JFM 的题目。例如指数基金持股影响收益率是一般资产定价；调仓时的被动交易怎样改变价格冲击和报价深度，才是 JFM 的题目 |
| 流动性怎么量 | 这往往就是争论的焦点。要写清买卖方向怎样判断、成交与报价怎样匹配、剔除了哪些记录，再换一种指标（报价价差、有效价差、实现价差、Amihud）看结论还在不在。日频指标撑不起日内的结论 |
| 识别 | 流动性、成交量和波动率互相影响，加控制变量说服不了审稿人。最受欢迎的是交易制度的外生变化，例如最小报价单位试点、十进制报价、熔断、新交易场所开业；还要把规则改变带来的机械变化和交易者行为的变化分开 |
| 市场细节 | 写哪个市场就要懂哪个市场。股票的限价订单簿那一套不能直接搬到公司债（交易商做市）、外汇（没有合并报价）或加密货币的自动做市商上 |
| 理论稿 | 要给出能在市场上观察到的预测，例如价差、深度、价格冲击或价格发现的速度，只有漂亮的均衡不够 |
| 审稿 | 双向匿名，作者信息放在单独的标题页文件里，稿件和文件属性都不能露出作者。主页公布的时间（2026 年 10 月存档）：首次决定 3 天，送审后出决定 63 天 |
| 投稿费 | 新投稿 275 美元，交了才处理；编辑不送审直接退稿的，退一半。这个数字读自没有标日期的页面，付款时请再看一眼 |
| 格式 | 摘要不超过 250 词，关键词 1 到 7 个，Highlights 必须交，源文件不收 PDF。JEL 代码和参考文献格式的现行规定：待核实 |
| 数据 | 鼓励公开数据或说明不能公开的理由，不强制 |
| 和相近期刊的区别 | 结论对整个金融学都重要，投 Journal of Finance；看重公司或资产定价的广泛证据，投 Journal of Financial Economics；要的是一般性的模型或设计，投 Review of Financial Studies。JFM 愿意登把一个市场的运行细节讲深讲透的论文，综合类期刊则要求结论更有普遍意义 |
| 什么稿子会被退 | 机制其实是公司金融或宏观；结论只在一种流动性指标下成立；事件窗口挑在效应最大的地方；面板数据只报普通标准误，没有按股票和时间双向聚类 |

审稿方式、投稿费和格式是 2026-12-27 核对的，期刊范围读自 2026 年 10 月的主页存档，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。选题标准以及与其他期刊的比较是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Financial-Markets-Skills
/plugin install jfm-skills
```

手动使用：先打开 [`skills/jfm-workflow/SKILL.md`](skills/jfm-workflow/SKILL.md)。

## 默认工作流

```text
jfm-workflow → jfm-topic-selection → jfm-literature-positioning → jfm-identification → jfm-empirical-design → jfm-robustness → jfm-tables-figures → jfm-internet-appendix → jfm-writing-style → jfm-submission → jfm-referee-strategy → jfm-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`jfm-workflow`](skills/jfm-workflow/SKILL.md) | 看稿子是逐笔数据实证、交易制度变化、微观结构理论还是高频交易，眼下卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`jfm-topic-selection`](skills/jfm-topic-selection/SKILL.md) | 判断论文的机制是不是发生在交易过程里，该投 JFM 还是综合类金融期刊，也看一般金融题目能不能切出微观结构的角度 |
| 3 | [`jfm-literature-positioning`](skills/jfm-literature-positioning/SKILL.md) | 把论文放进 Kyle、Glosten-Milgrom、Amihud 等文献脉络，点名最接近的三到五篇，说清它们没做到什么 |
| 4 | [`jfm-identification`](skills/jfm-identification/SKILL.md) | 检查用交易制度变化做的 DID、RDD 和日内事件研究，说明 PIN、Kyle’s lambda 等参数靠数据里的什么来识别 |
| 5 | [`jfm-empirical-design`](skills/jfm-empirical-design/SKILL.md) | 定样本和清洗规则：成交与报价匹配、买卖方向判断、日内 U 形规律，以及价差、深度和价格冲击怎样计算 |
| 6 | [`jfm-robustness`](skills/jfm-robustness/SKILL.md) | 先换流动性指标，再查标准误、样本筛选和微观结构噪声，每项检验都写明针对哪种质疑 |
| 7 | [`jfm-tables-figures`](skills/jfm-tables-figures/SKILL.md) | 做价差、深度、价格冲击和事件研究的图表，标清单位和时间跨度，画出事件前的走势 |
| 8 | [`jfm-internet-appendix`](skills/jfm-internet-appendix/SKILL.md) | 决定哪些材料留在正文、哪些放进网络附录；写变量说明，交代 TAQ 等专有数据怎样取得 |
| 9 | [`jfm-writing-style`](skills/jfm-writing-style/SKILL.md) | 改引言和摘要，第一段就点出交易机制，场所、撮合规则和最小报价单位都写准确，结论用基点说话 |
| 10 | [`jfm-submission`](skills/jfm-submission/SKILL.md) | 投稿前逐项检查：匿名、投稿费、Highlights、各项声明和数据说明 |
| 11 | [`jfm-referee-strategy`](skills/jfm-referee-strategy/SKILL.md) | 投稿前预想微观结构审稿人的质疑，收到意见后再分出致命的、能改的和可以反驳的 |
| 12 | [`jfm-rebuttal`](skills/jfm-rebuttal/SKILL.md) | 写逐条回复：结论受指标影响就补别的指标，内生性问题就改设计，不靠多加控制变量 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 可用的数据库、方法和软件
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，包括 Amihud（2002）的非流动性指标和 Hasbrouck 与 Saar（2013）的低延迟交易；书目信息已按 DOI 记录核对，没有读原文，引用前请先读
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，有 DID、IV、RDD 和双向聚类等模板；不含逐笔数据清洗和价差计算

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
