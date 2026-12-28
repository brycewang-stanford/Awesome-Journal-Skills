# Academy of Management Annals Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Academy of Management Annals Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你为 **Academy of Management Annals（Annals）** 写综述。Annals 是 Academy of Management 的综述期刊，只登管理与组织研究的综述，不登新数据，也不登单独成篇的新理论。它不约稿，也不收直接投来的全文：作者先交一份不超过 5 页的提案，提案通过了才受邀写全文。编辑最看重综述有没有给出看待这个领域的新框架，文献收得再全，写成逐篇介绍也不行。

**官方依据核验日期：2026-06**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

**FT50：**《金融时报》2026 年 4 月修订名单时新增（见 [USC 图书馆](https://libguides.usc.edu/blogs/marshall/financial-times-50)、[McMaster 大学图书馆](https://libguides.mcmaster.ca/ft-top50)，2026-12-27 查阅）。

## 为什么 Annals 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 只登综述，而且要有立场，本刊的说法是 “reviews with an attitude”：指出这个领域哪里看错了、哪里做得太多、哪里没人做，再提出接下来的研究议程 |
| 什么题目合适 | 文献已经成熟，管理学各方向的人都关心，但说法零散或互相矛盾，能用一个新框架重新组织，一篇文章也装得下。领域刚起步的，过两三年再说；大到整个学科的，先切出一块 |
| 最看重什么 | 框架。类型划分、过程模型、统合性的构念都可以，但要能解释已有研究为什么互相矛盾，并看得出空白在哪里。按“前因、结果、调节变量”排一遍不算框架 |
| 怎么对待证据 | 综述自己没有数据，任务是评判别人的研究。结论冲突时，看研究设计、测量和情境，不数正负结果各有几篇；对立的学派先按最有力的说法讲清楚；自己的论文按它在领域里的分量引，不能借机多引 |
| 提案 | 每年两个截止日：4 月 1 日和 10 月 1 日，投稿页说截止后约六周出结果（旧的 FAQ 页面写约 75 天）。参考文献和图表不算在 5 页之内，也不要附简历。必须用四个规定标题：Focus of the review、Related reviews、Review scope and process、New insights。内容要建立在已经做完的检索和分析上，不能只写打算做什么 |
| 全文 | 提案通过后一般 3 个月内交初稿，正文通常 50 页左右，没有固定上限；摘要不超过 200 词。用过 AI 的，要在投稿信和致谢里说明。提案通过不等于录用 |
| 谁来审 | 提案先由主编筛一遍，再由两位副主编双盲评审。受邀写的全文不再匿名，只由副主编和主编审，不送外审。现任主编是 Gary A. Ballinger（University of Virginia）和 Cristina Gibson（Pepperdine University），任期到 2027 年 |
| 费用 | 不收投稿费；也没有作者付费的开放获取，所以没有 APC。Retraction Watch 的名单把 `aomannals.com` 列为冒牌网站，投稿只认 `https://mc.manuscriptcentral.com/aomannals` |
| 和相近期刊的区别 | 有自己的新理论，投 Academy of Management Review；有新数据、要检验假设，投 Academy of Management Journal；文献成熟但只有小圈子关心，投专业期刊的综述栏目或 Journal of Management |
| 什么稿子会被退 | 没有提案就投来的全文；只承诺“全面覆盖”、在 New insights 里拿不出框架的提案；理由只有“还没有人综述过”的题目；借综述替自己的研究做宣传的稿子 |

投稿流程、主编、篇幅和费用是 2026 年 11 月至 12 月核对的，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。与其他期刊的比较是本包根据各刊范围作的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Academy-of-Management-Annals-Skills
/plugin install academy-of-management-annals-skills
```

手动使用：先打开 [`skills/amann-workflow/SKILL.md`](skills/amann-workflow/SKILL.md)。

## 默认工作流

```text
amann-workflow → amann-topic-selection → amann-proposal-framing → amann-literature-synthesis → amann-organizing-framework → amann-evidence-standards → amann-tables-figures → amann-writing-style → amann-editor-strategy → amann-submission → amann-review-process → amann-revision
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`amann-workflow`](skills/amann-workflow/SKILL.md) | 判断综述写到哪一步、卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`amann-topic-selection`](skills/amann-topic-selection/SKILL.md) | 用成熟、重要、零散、能整合、范围可控五条标准，判断一批文献值不值得写成 Annals 综述，并写出要解决的问题 |
| 3 | [`amann-proposal-framing`](skills/amann-proposal-framing/SKILL.md) | 写 5 页以内的提案，按四个规定标题逐节说明该写什么 |
| 4 | [`amann-literature-synthesis`](skills/amann-literature-synthesis/SKILL.md) | 写提案之前就要开始：定检索词、数据库和纳入标准，前后追引文直到没有新的重要文献，再把文献编成对照表 |
| 5 | [`amann-organizing-framework`](skills/amann-organizing-framework/SKILL.md) | 搭综述的主框架，用几篇最难归类的论文检验它是否站得住 |
| 6 | [`amann-evidence-standards`](skills/amann-evidence-standards/SKILL.md) | 评估各项研究的可信度，处理互相冲突的发现，检查有没有偏向某一派或自己 |
| 7 | [`amann-tables-figures`](skills/amann-tables-figures/SKILL.md) | 画框架图，做“谁研究了什么”的汇总表和文献检索流程图；不做回归表 |
| 8 | [`amann-writing-style`](skills/amann-writing-style/SKILL.md) | 改文字：开头先讲领域的问题，早早亮出框架和立场，摘要写综述的贡献 |
| 9 | [`amann-editor-strategy`](skills/amann-editor-strategy/SKILL.md) | 提案通过后怎样与副主编、主编商定范围，预先想好他们会问什么 |
| 10 | [`amann-submission`](skills/amann-submission/SKILL.md) | 投稿前逐项检查提案或全文：截止日、页数、匿名、AI 使用说明、投稿系统 |
| 11 | [`amann-review-process`](skills/amann-review-process/SKILL.md) | 讲清提案和全文两轮评审各由谁审、是否匿名、要等多久，帮你倒排时间 |
| 12 | [`amann-revision`](skills/amann-revision/SKILL.md) | 收到提案决定或全文修改信后，给意见分类，拟修改计划和回复信 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 备稿清单：编码规则、纳入标准和图表核对，以及要对照的 AMR、Journal of Management 等刊物
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码；综述本身不做估计，只有要重算某篇论文的关键数字时才用得上

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
