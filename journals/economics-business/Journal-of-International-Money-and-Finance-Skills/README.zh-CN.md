# Journal of International Money and Finance Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of International Money and Finance Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，给准备投 **Journal of International Money and Finance（JIMF）** 的人用。JIMF 是 Elsevier 的国际货币与金融专业期刊，登汇率、资本流动、跨境银行、主权风险和货币政策外溢方面的论文，读者既有学者，也有央行和国际组织的经济学家。跨境因素必须是论文的核心：把汇率、资本流动或外国冲击拿掉，论文只少一节而不是立不住，就该投国内货币或金融类的期刊。

**官方依据核验日期：2026-06**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 JIMF 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 汇率及其传导、资本流动与全球金融周期、跨境银行与货币政策的国际传导、主权债务与风险、货币危机、外汇干预与资本管制、国际资产定价（UIP、套息交易、期限溢价） |
| 什么题目合适 | 美联储的政策意外怎样影响新兴市场的汇率和资本流动，合适。国内宏观审慎政策压低国内信贷，不合适，除非研究的正是跨境转移。用一国数据看企业杠杆与股票收益，不在范围内 |
| 国内结果怎样变成 JIMF 论文 | 要把国际的一面变成论文的问题，例如：冲击会不会经银行、贸易或组合投资传到国外；效应会不会因汇率制度、资本账户开放程度或外币债务而不同；国内变量对外国冲击有没有反应。只在稳健性里加一列不算 |
| 最常见的质疑 | “你估到的是全球金融周期，不是你的变量。”要用时间固定效应吸收共同冲击，或拿全球冲击与各国事先的敞口交互，把全球推动和本国拉动分开 |
| 识别的其他难点 | 资本管制和外汇干预往往是对资本流动和汇率的反应，要说明时点为什么外生。用央行公告的高频意外时，要把货币政策冲击和公告透露的经济信息分开 |
| 跨国数据要可比 | 汇率用双边美元还是有效汇率，资本流动用总额还是净额、国际收支还是 EPFR 基金数据，都要说明理由。发达国家和新兴市场要分开看，盯住和浮动汇率不能混在一起 |
| 稳健性 | 去掉 2008 年危机、去掉美国、换汇率制度分组后结果还在不在；国家数不多又有截面相关时，用双向聚类、Driscoll–Kraay 或 wild cluster bootstrap |
| 审稿 | 单向匿名，稿件不必隐去姓名；送审的一般至少有两位审稿人。官网公布的时间：首次决定 12 天，外审后出决定 123 天，录用 258 天。主页 2025 年 8 月的存档写明，大修最多给六个月、小修三个月，过期按新稿处理 |
| 投稿费 | 每篇 250 美元，交了才处理，直接退稿也不退；走 Elsevier 转投服务过来的稿子不再收 |
| 格式与数据 | 摘要不超过 250 词，关键词 1 到 7 个；Highlights 必须交，3 到 5 条，每条不超过 85 个字符。数据鼓励公开，不强制。读到的条文没有正文字数上限；JEL 代码是否要求没有查到，建议备好 |
| 和相近期刊的区别 | 讲实体贸易，没有货币或金融渠道，投 Journal of International Economics；讲国内货币政策，投 Journal of Monetary Economics 或 JMCB；讲公司金融或封闭经济的资产定价，投 Journal of Financial Economics |
| 什么稿子会被退 | 给国内题目贴一层国际包装；“首次用某国数据研究某问题”，或把有名的跨国回归样本拉长几年；因果结论其实是和全球因素的相关；去掉危机那几年结果就没了 |

投稿费、格式和审稿时间是 2026-12-27 核对的，审稿方式是 2026-11-24 核对的；官网的投稿须知没能直接打开，这些内容读自搜索引擎显示的页面。出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。现任编辑名单：待核实，投稿信里先不要写编辑姓名。选题标准以及与其他期刊的比较是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-International-Money-and-Finance-Skills
/plugin install jimf-skills
```

手动使用：先打开 [`skills/jimf-workflow/SKILL.md`](skills/jimf-workflow/SKILL.md)。

## 默认工作流

```text
jimf-workflow → jimf-topic-selection → jimf-literature-positioning → jimf-identification → jimf-empirical-design → jimf-robustness → jimf-tables-figures → jimf-internet-appendix → jimf-writing-style → jimf-submission → jimf-referee-strategy → jimf-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`jimf-workflow`](skills/jimf-workflow/SKILL.md) | 看稿子是高频冲击、跨国面板、政策实验还是开放经济模型，眼下卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`jimf-topic-selection`](skills/jimf-topic-selection/SKILL.md) | 判断跨境因素是不是论文的核心，国内题目能不能真正改成国际题目，该投 JIMF 还是相近的期刊 |
| 3 | [`jimf-literature-positioning`](skills/jimf-literature-positioning/SKILL.md) | 在全球金融周期、汇率传导、资本流动、主权风险等文献里找到最接近的两三篇，说清往前走了哪一步 |
| 4 | [`jimf-identification`](skills/jimf-identification/SKILL.md) | 检查高频政策意外、资本管制和外汇干预的自然实验、跨国面板和模型参数的识别，重点排除全球共同因素 |
| 5 | [`jimf-empirical-design`](skills/jimf-empirical-design/SKILL.md) | 搭跨国数据：选国家和时段，对齐日度、月度、季度数据，说明汇率、资本流动和主权利差用哪种口径 |
| 6 | [`jimf-robustness`](skills/jimf-robustness/SKILL.md) | 去掉危机时段、去掉美国、按汇率制度分组、换指标、换标准误，逐项回应审稿人的怀疑 |
| 7 | [`jimf-tables-figures`](skills/jimf-tables-figures/SKILL.md) | 做跨国面板回归表、事件研究图、脉冲响应图和分国家系数图，写清固定效应和聚类层级 |
| 8 | [`jimf-internet-appendix`](skills/jimf-internet-appendix/SKILL.md) | 编排网络附录，每张附表都对应正文的一句话；整理代码，写清 Bloomberg、EPFR 等受限数据怎样取得 |
| 9 | [`jimf-writing-style`](skills/jimf-writing-style/SKILL.md) | 改引言、摘要和 Highlights，先提国际问题，早早给出带数字的结论，让学者和政策部门的读者都看得懂 |
| 10 | [`jimf-submission`](skills/jimf-submission/SKILL.md) | 投稿前逐项检查：250 美元投稿费、摘要、Highlights、关键词、作者贡献和利益冲突声明、数据说明 |
| 11 | [`jimf-referee-strategy`](skills/jimf-referee-strategy/SKILL.md) | 投稿前预想审稿人的质疑：只是全球金融周期、只是美元、国际内容太薄，决定哪些先补、哪些留到修改时 |
| 12 | [`jimf-rebuttal`](skills/jimf-rebuttal/SKILL.md) | 收到决定信后先看编辑强调什么，给意见分类，补做检验并写逐条回复，同时不让论文改成国内题目 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 可用的数据库、方法和软件
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，涉及汇率传导、资本流动风险、全球金融周期、主权利差和跨境银行；书目信息已按 DOI 记录核对，没有读原文，引用前请先读
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，有面板清洗、DID、IV 和双向聚类等模板；不含高频事件窗口和 Driscoll–Kraay 标准误

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
