# World Development Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="World Development Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你为 **World Development** 写稿。World Development 是 Elsevier 出版的发展研究月刊，读者里有经济学者，也有政治学、社会学、地理学和公共卫生的学者，还有做实务的人。它不是计量期刊：回归和随机试验收，案例研究、过程追踪、民族志和混合方法也收，只要写明白怎样从证据走到结论。按本包的判断，稿子先要过的一关不是识别干不干净，而是这项研究能不能帮人看懂或改善中低收入国家的发展。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 World Development 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 贫困、不平等、生计、制度与治理、援助、农业与粮食、健康、教育、冲突、性别、环境与发展，还有政策怎样落地 |
| 怎样算对口 | 用一句话说出结论，不提用了什么方法，发展经济学者和发展社会学者仍然都想往下读。还要说到谁得益、谁被漏掉，别处能学到什么 |
| 定量稿的标准 | 因果结论要有设计支撑。只有 OLS 加控制变量，就老实写成相关关系。单一地点的随机试验，要说明为什么结论不只在当地成立 |
| 定性稿的标准 | 不看样本多少，看推理是否公开：用的是哪种逻辑、为什么选这几个案例、怎样排除别的解释、有没有交代反例 |
| 混合方法稿的标准 | 定量和定性要合起来说明一个问题，各自完成对方做不到的部分。两块各写各的，或者定性部分只作点缀，都会被批评 |
| 审稿 | 双向匿名，题名页和匿名稿分开交。通常至少两位审稿人。学科背景往往不同，要准备好一位盯方法、一位盯当地情境 |
| 篇幅 | 普通论文 4,500 到约 10,000 词，不含摘要、参考文献、尾注和图表；综述（Development Review）到约 15,000 词，选题申请是一份 500 词的摘要，每年 2、5、8、11 月的 15 日截止。Insights 只约稿 |
| 摘要和要点 | 摘要按最多 250 词准备，关键词 3 到 6 个，另交 3 到 5 条要点（highlights） |
| 数据 | 实证、模拟和实验论文交修改稿时，要附上能重做结果的数据和程序，录用后一起发表。数据不能给的，初次投稿就要告诉编辑，事后再提不受理 |
| 和相近期刊的区别 | Journal of Development Economics 看重识别和方法本身；World Bank Economic Review 更偏经济学，政策评估更多；Journal of Development Studies 更偏政治学和社会学；Economic Development and Cultural Change 偏长期增长、文化和人口；World Development Perspectives 是同一出版社的姊妹刊 |
| 什么稿子会被退 | 贡献只在估计方法；估计很干净，却说不出对发展有什么意义；普通的应用微观论文，只是换上了发展研究的说法；贡献只是“某国首次”；定性材料只挑有利的引文 |

审稿、篇幅和数据规定于 2026-12-27 核对；要点（highlights）一项读于 2026-06-28。指南里另有一处写摘要可到 300 词，本包按较严的 250 词准备。读到的官方页面没有提投稿费，有没有 待核实；开放获取可选，2026 年 10 月标价 4,910 美元，不含税。两位主编是 Jampel Dell'Angelo（VU Amsterdam）和 Angelika Rettberg（University of the Andes）。各类稿件的标准、什么稿子会被退、与其他期刊的比较，都是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/World-Development-Skills
/plugin install world-development-skills
```

手动使用：先打开 [`skills/worlddev-workflow/SKILL.md`](skills/worlddev-workflow/SKILL.md)。

## 默认工作流

```text
worlddev-workflow → worlddev-topic-selection → worlddev-literature-positioning → worlddev-identification → worlddev-theory-model → worlddev-robustness → worlddev-tables-figures → worlddev-writing-style → worlddev-replication-package → worlddev-referee-strategy → worlddev-submission → worlddev-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`worlddev-workflow`](skills/worlddev-workflow/SKILL.md) | 先分清是定量、定性、混合方法还是政策实务稿，再判断卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`worlddev-topic-selection`](skills/worlddev-topic-selection/SKILL.md) | 用五个问题检查题目：离开方法还有没有意思、别的学科看不看、讲没讲公平、能否推及别处、能否指导行动 |
| 3 | [`worlddev-literature-positioning`](skills/worlddev-literature-positioning/SKILL.md) | 把贡献放进发展问题的争论，而不是方法文献；同时对话相邻学科，也参考世行、联合国机构的报告 |
| 4 | [`worlddev-identification`](skills/worlddev-identification/SKILL.md) | 定量稿查因果设计，定性稿查推理逻辑和案例选择，混合稿查两部分怎样合起来支持结论 |
| 5 | [`worlddev-theory-model`](skills/worlddev-theory-model/SKILL.md) | 搭一个真正管用的分析框架，不一定要数学模型；框架删掉也不影响论文的，就重做或拿掉 |
| 6 | [`worlddev-robustness`](skills/worlddev-robustness/SKILL.md) | 按质疑安排检验：定量稿查口径、样本和测量误差，定性稿查多方印证和反例 |
| 7 | [`worlddev-tables-figures`](skills/worlddev-tables-figures/SKILL.md) | 把系数换成外行看得懂的单位，用好地图，用主题矩阵、时间线和引文表展示定性材料 |
| 8 | [`worlddev-writing-style`](skills/worlddev-writing-style/SKILL.md) | 引言从现实的发展问题写起，去掉单一学科的行话，结尾讲清对政策和实务的意义 |
| 9 | [`worlddev-replication-package`](skills/worlddev-replication-package/SKILL.md) | 准备数据和程序，或定性研究的方法附录；保护受访者，并另备一份不暴露作者身份的送审版 |
| 10 | [`worlddev-referee-strategy`](skills/worlddev-referee-strategy/SKILL.md) | 投稿前模拟两种审稿人，一位查方法，一位问当地情境，决定哪些先改、哪些准备答辩 |
| 11 | [`worlddev-submission`](skills/worlddev-submission/SKILL.md) | 上传 Editorial Manager 前逐项检查：匿名稿、字数、关键词、利益冲突、数据和 AI 使用声明 |
| 12 | [`worlddev-rebuttal`](skills/worlddev-rebuttal/SKILL.md) | 收到意见后逐条回复；两位不同学科的审稿人要求相反时，说明怎样取舍 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 备稿清单：复现说明、稳健性记录、数据字典、编码规则，以及要翻查的本刊往期论文
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — 定量稿可用的 Stata 和 Python 代码：DID、IV、RDD、DML、稳健性检验和制表

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
