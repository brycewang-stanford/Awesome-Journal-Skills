# Journal of Management Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Management Skills 封面"></p>

[English](README.md) | 简体中文

面向 **Journal of Management（JOMgmt）** 投稿的 12 个 agent skills。这本刊通常简称 JOM，由美国南方管理学会（Southern Management Association）主办、SAGE 出版，一年八期。组织行为、人力资源、战略、创业和研究方法都收，要求有理论贡献，也要求方法过硬。与同类刊物相比，它更看重综述和元分析，两者都可以独立成文。这套技能帮你先定下写实证、元分析还是综述，再把理论、测量和 50 页的篇幅逐项做好。

**官方依据核验日期：2026-06**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么要为 Journal of Management 单独做一套技能？

判断合不合适，可以问一句：做战略的人和做组织行为的人，会不会都在意这个机制？只有自己那个小领域关心的，在这里很难通过初筛。

| 看哪一点 | Journal of Management 的情况 |
|----------|------------------------------|
| 范围 | 组织行为、人力资源、战略、创业、研究方法。机制要能说给本领域以外的管理学者听 |
| 理论 | 每条假设都要先讲清为什么会发生、在什么条件下变强或反转。只写一句“依据社会交换理论”不算理论。新构念要说明与已有构念有什么不同 |
| 测量与设计 | 审稿人里懂方法的多。单一来源、一次收集的自陈问卷最容易挨批。因果论断要有实验、时间间隔或识别策略；团队层面的理论不能用个体数据直接跑 OLS |
| 元分析 | 作为普通研究论文随时可投。要校正抽样误差和测量误差，再用汇总证据判断哪种理论对；只报平均相关系数不够 |
| 综述 | 走 Review Issue，每年 1 月和 7 月出刊，先交提案（2026 年的窗口是 6 月 1 日至 30 日）。要有整合框架和研究议程，不能写成文献清单。提案通过后仍要审稿，也可能被拒 |
| 与 Academy of Management Journal 的区别 | 门槛相近，但那边以实证研究为主，没有这里专门的综述和元分析传统 |
| 与 Strategic Management Journal 的区别 | 那边只收战略、竞争优势和企业绩效，微观的组织行为和人力资源研究不合适 |
| 与 Journal of Management Studies、Organization Science 的区别 | 前者更欢迎质性、过程和批判研究；后者看重新的组织理论和方法上的大胆尝试。这里多是先立假设，再用定量数据检验 |
| 容易被退的稿子 | “还没人在某情境下研究过 X”式的找空白文章；没有理论推进的元分析；被 AMJ 退稿后原样转投的文章 |
| 篇幅 | 上限 50 页，正文、注释、参考文献、附录和图表全算在内；明显超页的不审就退。初次投稿不能附在线补充材料，放不下的只能删 |
| 体例 | 标题不超过 15 词，摘要不超过 250 词，都填在 ScholarOne 里。用本刊自己的 JOM Style Guide，不是 APA。定量论文要写精确的 p 值（如 p = .072），不许用星号 |
| 审稿与声明 | 双向匿名。与作者其他论文共用数据的，要交匿名的数据透明度表。用了 AI，要在方法部分写明工具和用途。网上收集数据的，要报告怎样防机器人和敷衍作答。作者须知没有提投稿费 |

篇幅、匿名、AI 和提案规则都在 2026-12-28 重新核对过。对证据的要求、与邻刊的区别、哪些稿子容易被退，是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Management-Skills
/plugin install journal-of-management-skills
```

手动使用：先打开 [`skills/jmgmt-workflow/SKILL.md`](skills/jmgmt-workflow/SKILL.md)。

## 默认工作流

```text
jmgmt-workflow → jmgmt-topic-selection → jmgmt-theory-development → jmgmt-literature-positioning → jmgmt-methods → jmgmt-data-analysis → jmgmt-contribution-framing → jmgmt-tables-figures → jmgmt-writing-style → jmgmt-submission → jmgmt-review-process → jmgmt-rebuttal
```

## 技能列表

| # | Skill | 作用 |
|---|-------|------|
| 1 | [`jmgmt-workflow`](skills/jmgmt-workflow/SKILL.md) | 分清是微观实证、宏观实证、元分析还是综述，找出最先要补的一步，转到对应的技能 |
| 2 | [`jmgmt-topic-selection`](skills/jmgmt-topic-selection/SKILL.md) | 定题目，也定文章类型：实证、元分析还是综述；不合适就指出该投哪本 |
| 3 | [`jmgmt-theory-development`](skills/jmgmt-theory-development/SKILL.md) | 把构念、机制、边界条件和假设推导清楚，或为综述搭整合框架 |
| 4 | [`jmgmt-literature-positioning`](skills/jmgmt-literature-positioning/SKILL.md) | 找准要进入的讨论，指出其中一个站不住的默认前提，并说清为什么投这里而不是 AMJ、SMJ 或 JMS |
| 5 | [`jmgmt-methods`](skills/jmgmt-methods/SKILL.md) | 设计研究：防同源偏差、处理内生性、验证量表、对齐分析层次、制定元分析编码方案 |
| 6 | [`jmgmt-data-analysis`](skills/jmgmt-data-analysis/SKILL.md) | 做 SEM/CFA、HLM、回归与交互、中介调节，以及带误差校正的元分析 |
| 7 | [`jmgmt-contribution-framing`](skills/jmgmt-contribution-framing/SKILL.md) | 写出“我们对这个理论多知道了什么”，并据此写讨论部分 |
| 8 | [`jmgmt-tables-figures`](skills/jmgmt-tables-figures/SKILL.md) | 按本刊体例做相关系数表、测量模型表、理论模型图和森林图，用精确 p 值，不打星号 |
| 9 | [`jmgmt-writing-style`](skills/jmgmt-writing-style/SKILL.md) | 改引言、标题和摘要，把全稿压到 50 页以内 |
| 10 | [`jmgmt-submission`](skills/jmgmt-submission/SKILL.md) | 上传 ScholarOne 前核对页数、匿名、数据透明度表、AI 声明和体例 |
| 11 | [`jmgmt-review-process`](skills/jmgmt-review-process/SKILL.md) | 讲清初筛、多轮返修和 Review Issue 的流程，帮你读懂决定信 |
| 12 | [`jmgmt-rebuttal`](skills/jmgmt-rebuttal/SKILL.md) | 写返修回复：先答编辑看重的，再逐条答审稿人，改完仍守住 50 页 |

## 资源

- [`resources/README.md`](resources/README.md) — 资源目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 投稿规则的官方出处、核验日期和尚未查实的事项
- [`resources/external_tools.md`](resources/external_tools.md) — 写作和复现时用得上的工具清单
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 引言改写前后对照（虚构例子）
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 本刊真实论文，如 Barney（1991）的资源基础观和 Hinkin（1995）的量表开发综述，书目信息已核对
- [`resources/code/`](resources/code/) — Stata 与 Python 实证代码模板，适合档案面板数据；不含 SEM、HLM 和元分析

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
