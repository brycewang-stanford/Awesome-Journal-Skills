# Journal of Management Studies Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Management Studies Skills 封面"></p>

[English](README.md) | 简体中文

面向 **Journal of Management Studies（JMS）** 投稿的 12 个 agent skills。JMS 是管理研究促进会（Society for the Advancement of Management Studies）的会刊，由 Wiley 出版，编辑部设在杜伦大学，带有明显的欧洲传统。战略、组织理论、创业、创新和组织行为都收。它最大的特点是不偏向哪一种方法：扎实的案例、民族志和过程研究，与大样本回归一样受重视。这套技能给质性和定量稿件各备了一条路，帮你从一个真实的管理现象里写出理论贡献。

**官方依据核验日期：2026-06**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么要为 JMS 单独做一套技能？

投 JMS，初筛时最要防的是编辑看不出理论贡献。故事讲得再生动，系数再显著，都要回答：这改变了哪场管理学讨论里的哪个看法？

| 看哪一点 | JMS 的情况 |
|----------|------------|
| 题目 | 从一个管理者也认得出的现象写起，同时指明要推进哪场理论讨论，如制度逻辑、动态能力、悖论理论。各国制度和情境的差异在这里是长处 |
| 质性稿 | 审稿人一般不会要你补假设。他们要看案例为什么这样选、访谈和文档各有多少、原话怎样一步步变成构念，最后有没有提炼出模型 |
| 定量稿 | 审稿人会查同源偏差、内生性和稳健性，还会要求把机制讲深。只报一个显著的调节效应不够 |
| 文章类型 | 原创论文可以是实证的，也可以是纯概念的；另收综述。Point–Counterpoint 让两方就一个问题正面辩论，先把提纲发邮件给编辑部。JMS Says 是个人随笔，先交 300 词提案，受邀后写到 3,000 词以内 |
| 与 Journal of Management、AMJ 的区别 | 那两本更习惯先立假设、再用大样本检验；这里归纳式研究与假设检验地位相同 |
| 与 Organization Studies 的区别 | 那边更偏过程哲学和组织理论本身；这里希望理论落到管理或战略上的问题 |
| 与 AMR、Strategic Management Journal 的区别 | AMR 只收理论文章；这里的概念文章要扣住一个现象，并接上 JMS 的讨论。Strategic Management Journal 更看重战略与经济学式的识别 |
| 容易被退的稿子 | “没人在某国研究过 X”；描述很丰富、却没有提炼出理论的案例；先选好时髦方法再找问题的文章；自称“首次”却经不起查的文章 |
| 篇幅 | 通常 10,000–13,000 词，图表和参考文献算在内；超过 15,000 词可能被退回压缩 |
| 投稿信 | 必交。写明对 JMS 哪场讨论有贡献，并点出具体的 JMS 论文；写 AI 使用情况，没用也要声明；还要写数据以前用过没有、哪些人已经看过这篇稿子。用了 AI 的，稿件里也要写明，润色也算 |
| 体例 | 摘要不超过 200 词，关键词 4–6 个，按字母排序。英式或美式英语都可以，全文统一。只用尾注，表用罗马数字编号 |
| 审稿 | 双向匿名，作者信息只放在单独的标题页。初筛通过后送三位审稿人，编辑部力争三个月内给出决定。返修要按不止一轮来准备 |

篇幅、投稿信、体例和审稿规则都在 2026-12-28 重新核对过。官网的投稿页面没有提到投稿费。对证据的要求、与邻刊的区别、哪些稿子容易被退，是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Management-Studies-Skills
/plugin install jms-skills
```

手动使用：先打开 [`skills/jms-workflow/SKILL.md`](skills/jms-workflow/SKILL.md)。

## 默认工作流

```text
jms-workflow → jms-topic-selection → jms-theory-development → jms-literature-positioning → jms-methods → jms-data-analysis → jms-contribution-framing → jms-tables-figures → jms-writing-style → jms-submission → jms-review-process → jms-rebuttal
```

## 技能列表

| # | Skill | 作用 |
|---|-------|------|
| 1 | [`jms-workflow`](skills/jms-workflow/SKILL.md) | 看稿子卡在哪一步，按质性、过程、定量或辩论文章指给你下一个技能 |
| 2 | [`jms-topic-selection`](skills/jms-topic-selection/SKILL.md) | 检查题目背后有没有真实现象、接不接得上一场理论讨论，再定用质性还是定量、该不该投 JMS |
| 3 | [`jms-theory-development`](skills/jms-theory-development/SKILL.md) | 定量稿推导机制和假设；质性稿从材料里提炼构念、命题和过程模型 |
| 4 | [`jms-literature-positioning`](skills/jms-literature-positioning/SKILL.md) | 指明要进入哪场理论讨论，用一个矛盾引出文章，并与最接近的研究划清界线 |
| 5 | [`jms-methods`](skills/jms-methods/SKILL.md) | 按问题选案例、民族志、纵向过程、问卷、档案或实验，并把选样理由写足 |
| 6 | [`jms-data-analysis`](skills/jms-data-analysis/SKILL.md) | 定量稿做回归、SEM 和稳健性；质性稿做编码、溯因推理和可信度说明 |
| 7 | [`jms-contribution-framing`](skills/jms-contribution-framing/SKILL.md) | 把贡献收成一句话，既不夸大也不埋没，并写出具体的实践启示 |
| 8 | [`jms-tables-figures`](skills/jms-tables-figures/SKILL.md) | 做回归表和交互图，或质性研究的数据结构图、引语表和过程模型图 |
| 9 | [`jms-writing-style`](skills/jms-writing-style/SKILL.md) | 改摘要、引言和全文的论证线索，核对引文格式、尾注，以及英式或美式拼写是否统一 |
| 10 | [`jms-submission`](skills/jms-submission/SKILL.md) | 上传 ScholarOne 前核对匿名、词数、标题页、文章类型和投稿信 |
| 11 | [`jms-review-process`](skills/jms-review-process/SKILL.md) | 讲清初筛和多轮返修怎样进行，帮你读懂编辑的决定信 |
| 12 | [`jms-rebuttal`](skills/jms-rebuttal/SKILL.md) | 写返修回复，先向责任编辑说明理论贡献怎样变清楚了，再逐条答复 |

## 资源

- [`resources/README.md`](resources/README.md) — 资源目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 投稿规则的官方出处、核验日期和尚未查实的事项
- [`resources/external_tools.md`](resources/external_tools.md) — 写作和复现时用得上的工具清单
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 引言改写前后对照（虚构例子）
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 本刊真实论文，如 Weick（1988）谈危机中的意义建构，书目信息已核对
- [`resources/code/`](resources/code/) — Stata 与 Python 实证代码模板，只适合定量稿；质性研究用不上

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
