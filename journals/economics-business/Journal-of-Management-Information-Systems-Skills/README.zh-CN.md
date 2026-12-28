# Journal of Management Information Systems Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Management Information Systems Skills 封面"></p>

[English](README.md) | 简体中文

面向 **Journal of Management Information Systems（JMIS）** 投稿的 12 个 agent skills。JMIS 是 Taylor & Francis 出版的信息系统季刊，1984 年创刊，创刊以来主编一直是 Vladimir Zwass。它关心信息技术怎样管理、值多少钱、怎样改变企业和市场。IT 投资的回报、数字平台、电子商务、信息安全与隐私的经济学、商业分析，都是它的常见题目。计量、问卷、实验、解析模型和设计科学都收。这套技能帮你把技术写进机制，讲清管理或经济上的意义，再照它的要求把稿子用邮件寄给主编。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么要为 JMIS 单独做一套技能？

投稿前先做一个检查：把文中的技术删掉，问题还成立吗？如果成立，技术就只是背景，这篇文章多半不属于 JMIS。

| 看哪一点 | JMIS 的情况 |
|----------|-------------|
| 研究对象 | 技术、组织和经济的交叉处。答案要能让管理者、企业、平台或监管者改变做法。“预测哪些卖家会流失”是计算机题目；“改了排序算法，边缘卖家为什么退出，平台收入怎样变”才是 JMIS 的题目 |
| IT 价值与平台实证 | 企业投多少 IT、要不要进平台，都是自己选的，加控制变量不够。要有政策、分批上线、平台改版、数据泄露一类的外来变化 |
| 问卷与实验 | 同源偏差要在设计时就防，如分时点、分来源收集数据；只做 Harman 单因子检验说服不了审稿人。再测一遍技术接受模型（TAM）没有新意 |
| 模型与系统 | 解析模型看它给出什么新见解，换掉假设是否还成立。设计科学和机器学习文章要跟像样的基准比，并说明对哪项管理决策有用 |
| 与 MIS Quarterly 的区别 | 贡献若是一套设计理论，那边更合适；这里更看重技术的管理与经济含义 |
| 与 Information Systems Research 的区别 | 那边看重把行为研究和经济研究打通、兼顾社会与技术两面的文章；这里只用经济学方法也可以 |
| 与其他邻刊的区别 | Journal of the AIS 收各类信息系统理论；Management Science 面向整个管理学，不要求专为信息系统读者写。只有算法改进的，去计算机会议或期刊 |
| 容易被退的稿子 | 换个样本重做技术采纳模型；只把信息系统当数据来源的经济学文章；只描述平台现状、不影响任何决策的文章；不引信息系统已有研究的文章 |
| 怎样投 | 没有网上投稿系统。发邮件到 `jmis@fdu.edu`，主题写 “JMIS Submission”，稿件和投稿信作两个附件。投稿信里要有带作者姓名的标题页，以及单位、联系方式、简介和资助来源 |
| 审稿与声明 | 双向匿名，正文和文件属性都不能露出作者身份；自引可以留在参考文献表里。主编先看，再交副主编和审稿人。用了生成式 AI 的，文中要写明工具、版本、用法和原因，这是出版社的统一规定 |
| 格式 | 全稿不超过 50 页，含图表和参考文献，12 号字、双倍行距。官网写明，“以后再压缩”不算理由。摘要不超过 150 词，不能有引文。参考文献按字母排序，正文用 [9] 这样的编号 |
| 没有查到的 | 投稿页没有提投稿费；审稿周期和录用率也查不到。数据与代码政策待核实：出版社的作者须知页一直没能打开 |

对证据的要求、与邻刊的区别、哪些稿子容易被退，是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Management-Information-Systems-Skills
/plugin install jmis-skills
```

手动使用：先打开 [`skills/jmis-workflow/SKILL.md`](skills/jmis-workflow/SKILL.md)。

## 默认工作流

```text
jmis-workflow → jmis-topic-selection → jmis-theory-development → jmis-literature-positioning → jmis-methods → jmis-data-analysis → jmis-contribution-framing → jmis-tables-figures → jmis-writing-style → jmis-submission → jmis-review-process → jmis-rebuttal
```

## 技能列表

| # | Skill | 作用 |
|---|-------|------|
| 1 | [`jmis-workflow`](skills/jmis-workflow/SKILL.md) | 分清是 IT 价值计量、平台实证、问卷实验、解析模型还是系统设计，找出最先要补的一步，转到对应的技能 |
| 2 | [`jmis-topic-selection`](skills/jmis-topic-selection/SKILL.md) | 判断题目是信息系统的管理或经济问题，还是该去 MISQ、ISR 或计算机类期刊 |
| 3 | [`jmis-theory-development`](skills/jmis-theory-development/SKILL.md) | 写清 IT 怎样产生价值、平台的网络效应怎样起作用，或某个技术特征为什么改变行为 |
| 4 | [`jmis-literature-positioning`](skills/jmis-literature-positioning/SKILL.md) | 找准要接的那场信息系统讨论，说明推进了什么，避免写成借用 IT 数据的经济学文章 |
| 5 | [`jmis-methods`](skills/jmis-methods/SKILL.md) | 按论点选研究设计：计量、问卷、实验、解析模型或系统评测，并顾及 50 页上限 |
| 6 | [`jmis-data-analysis`](skills/jmis-data-analysis/SKILL.md) | 做估计和检验：内生性、量表效度、SEM/PLS、模型推导、机器学习基准对比 |
| 7 | [`jmis-contribution-framing`](skills/jmis-contribution-framing/SKILL.md) | 把结果写成明确的理论贡献和管理启示，让引言和讨论前后一致 |
| 8 | [`jmis-tables-figures`](skills/jmis-tables-figures/SKILL.md) | 整理回归表、测量模型、平台效应图和评测图，在 50 页内讲完要点 |
| 9 | [`jmis-writing-style`](skills/jmis-writing-style/SKILL.md) | 定稿前改引言和 150 词摘要，第一页就让人看到技术、问题和发现 |
| 10 | [`jmis-submission`](skills/jmis-submission/SKILL.md) | 发邮件给主编前核对匿名、页数、编号引文、投稿信和附件 |
| 11 | [`jmis-review-process`](skills/jmis-review-process/SKILL.md) | 讲清主编、副主编和审稿人各管什么，怎样读懂决定信 |
| 12 | [`jmis-rebuttal`](skills/jmis-rebuttal/SKILL.md) | 收到大修或小修后安排修改，逐条回复主编、副主编和审稿人 |

## 资源

- [`resources/README.md`](resources/README.md) — 资源目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 投稿规则的官方出处、核验日期和尚未查实的事项
- [`resources/external_tools.md`](resources/external_tools.md) — 写作和复现时用得上的工具清单
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 引言改写前后对照（虚构例子）
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 本刊真实论文，如 Tiwana（2015）写应用开发者为何离开平台，书目信息已核对
- [`resources/code/`](resources/code/) — Stata 与 Python 实证代码模板，适合 IT 价值和平台类计量；不含 SEM/PLS 和解析模型

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
