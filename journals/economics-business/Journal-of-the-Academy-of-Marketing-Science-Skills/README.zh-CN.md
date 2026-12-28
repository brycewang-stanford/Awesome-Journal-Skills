# Journal of the Academy of Marketing Science Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of the Academy of Marketing Science Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你给 **Journal of the Academy of Marketing Science（JAMS）** 投稿。JAMS 是 Academy of Marketing Science（AMS）的期刊，由 Springer 出版，题目面很宽：营销战略、B2B、服务、零售与渠道、销售队伍、品牌、创新、营销与金融的交叉、消费者行为都收。它的典型论文先搭一个概念框架，讲清中介和边界条件，再用扎实的测量或识别去检验，最后告诉管理者该怎么做。

**官方依据复核日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 JAMS 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 评审标准 | 投稿须知说，看论文对营销“科学和/或实践”有多大贡献。最低要求有五条：讨论营销领域的实质问题，有全新的见解，立足文献，概念严谨，实证论文还要方法严谨。可见期刊并不要求理论贡献和管理贡献兼备；本包建议两样都写，论文更站得住 |
| 理论要做到哪一步 | 画得出概念模型：X 通过什么影响 Y，什么条件下变强、变弱或反转。只有主效应，或者“前人发现 X 影响 Y，故提出 H1”，都太薄 |
| 问卷论文 | 先证明测量可靠：信度、收敛效度、区分效度（最好报 HTMT），再谈路径系数。共同方法偏差要在设计上防，只做 Harman 单因子检验不够。模型拟合得好不等于有因果关系 |
| 二手数据论文 | 价格、广告、进入市场都是企业自己选的，要说清靠什么识别；用滞后一期的变量不算解决内生性 |
| 实验论文 | 除了效应还要有机制，样本量按交互效应来算，不按主效应 |
| 结果怎么写 | 把系数换成管理者看得懂的量：销售额、份额、客户终身价值、利润率、留存率。只写“管理者应重视 X”等于没写 |
| 审稿 | 双盲，至少两位审稿人。正文和附带文件都要去掉作者信息，自引也不能露出身份；作者、单位、致谢、资助和各项声明放在单独的标题页。稿件若在别处审过，须知要求在 “Author Comments” 里说明经过 |
| 格式 | 摘要不超过 150 词，关键词 4 到 6 个，参考文献用 APA 格式。没有页数或字数上限，只要求篇幅与贡献相称。12 号字、双倍行距，用脚注，不用尾注 |
| 声明 | 必须有数据可得性声明；没有利益冲突的，还要在参考文献之前写一句，并且不能露出作者身份。缺声明的稿件会退回 |
| 费用 | 投稿须知没有提投稿费，订阅出版不收费。选开放获取要付 3,090 英镑、4,990 美元或 3,990 欧元，另加税 |
| 和相近期刊的区别 | 以战略和管理影响取胜的大题目，投 Journal of Marketing；贡献在测量方法或识别本身，投 Journal of Marketing Research；以解析模型、均衡或估计方法为主，投 Marketing Science；只谈消费者心理或消费文化，不落到营销决策，投 Journal of Consumer Research |
| 什么稿子会被退 | 把已知关系搬到另一个国家、行业或平台再验证一遍；只对一家企业有意义的小题目；先有方法再找应用；数据清楚、但没有任何营销决策会因此改变 |

以上规定于 2026-12-27 核对，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。当天出版社网页打不开，格式规定取自能找到的最新一版投稿须知（2023 年版），开放获取价格来自搜索结果，投稿前请对照现行网页。论文写法上的要求、期刊之间的比较和退稿原因是本包的归纳，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-the-Academy-of-Marketing-Science-Skills
/plugin install jams-skills
```

手动使用：先打开 [`skills/jams-workflow/SKILL.md`](skills/jams-workflow/SKILL.md)。

## 默认工作流

```text
jams-workflow → jams-topic-selection → jams-theory-development → jams-literature-positioning → jams-methods → jams-data-analysis → jams-contribution-framing → jams-tables-figures → jams-writing-style → jams-submission → jams-review-process → jams-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|------|------|
| 1 | [`jams-workflow`](skills/jams-workflow/SKILL.md) | 先看论文是问卷、二手数据、实验、元分析还是概念论文，再判断卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`jams-topic-selection`](skills/jams-topic-selection/SKILL.md) | 判断题目够不够宽、有没有理论、会不会改变某个营销决策，并同四本相近的营销期刊划清界限 |
| 3 | [`jams-theory-development`](skills/jams-theory-development/SKILL.md) | 搭概念框架：定义每个构念，写出中介机制和边界条件，让每条假设都有理由 |
| 4 | [`jams-literature-positioning`](skills/jams-literature-positioning/SKILL.md) | 找准论文属于哪一支营销文献，说清理论、实证和管理上各缺什么，并预先回答“这只是换了个情境” |
| 5 | [`jams-methods`](skills/jams-methods/SKILL.md) | 检查研究设计撑不撑得起论点：问卷的构念效度和共同方法偏差、二手数据的识别、实验的操纵检验、元分析的编码信度 |
| 6 | [`jams-data-analysis`](skills/jams-data-analysis/SKILL.md) | 选对估计方法（结构方程、PLS、多层模型、计量或元分析），报告效应大小，再换算成管理上的量级 |
| 7 | [`jams-contribution-framing`](skills/jams-contribution-framing/SKILL.md) | 把理论贡献和管理贡献各写成一句话：改变了哪种认识，哪位管理者该改变哪个决定，适用到什么条件为止 |
| 8 | [`jams-tables-figures`](skills/jams-tables-figures/SKILL.md) | 做概念模型图、测量表、结构模型表和简单斜率图，再加一张把估计换成销售或利润的管理图表 |
| 9 | [`jams-writing-style`](skills/jams-writing-style/SKILL.md) | 改摘要、引言和讨论，开头先讲营销上的难题，再写明理论和管理上各有什么贡献；管理启示要落到具体决策，不写空话 |
| 10 | [`jams-submission`](skills/jams-submission/SKILL.md) | 投稿前逐项检查：匿名稿和标题页、150 词摘要、APA 格式、数据可得性声明、利益冲突声明的两处位置 |
| 11 | [`jams-review-process`](skills/jams-review-process/SKILL.md) | 讲明 JAMS 怎样审稿、领域编辑起什么作用，帮你读懂决定信，分清哪些意见决定去留 |
| 12 | [`jams-rebuttal`](skills/jams-rebuttal/SKILL.md) | 排出修改次序，先解决编辑认定的关键问题，同时加强理论贡献和管理贡献，再逐条写回复，保持匿名 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 复现、数据说明和图表核对用的工具清单
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，适合二手数据的因果推断；没有结构方程、PLS 和元分析的模板

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
