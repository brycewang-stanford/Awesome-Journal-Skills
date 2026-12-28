# Experimental Economics Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Experimental Economics Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你给 **Experimental Economics** 投稿。这本期刊属于 Economic Science Association（ESA），按方法收稿，不按题目收稿：实验室实验、实地实验、市场和博弈实验、实验方法研究都收，也收对有争议结果的重复研究。有两条规定没有商量余地：不能欺骗被试，被试必须有真实的报酬激励。题目再重要，做不到这两条就不用投。

**官方依据核验日期：2026-12-27**（自 2025 年 1 月起由 Cambridge University Press 代表 ESA 出版；投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 Experimental Economics 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 经济学各领域的实验室和实地实验，也包括会计、金融、政治学和决策心理学；由实验数据引出的理论和计量；实验方法论文；重复研究。文章类型有 Original Paper、Registered Report、Special Issue Submission 和 Experimental Tools |
| 两条硬规定 | 不得欺骗被试，被试的决策要有报酬激励。不告诉被试全部信息、用中性措辞，一般不算欺骗；对被试说假话就算，例如编造反馈、冒充其他参与者、在“随机”抽取上做手脚。这个划分是实验经济学的惯例，期刊网页没有给定义 |
| 最看重什么 | 设计。处理组和对照组最好只差一处，而且竞争的理论对这一处有不同预测。换个题目重做一遍标准的独裁者博弈，通常不够 |
| 审稿人盯的统计问题 | 样本量要有检验力依据；同组被试的决策互相影响，独立观测通常是场次或匹配组，不是单个决策；多个处理或多个结果要做多重检验校正。检验力足够的零结果也有价值 |
| 投稿时要交什么 | 被试看到的实验说明必须随稿提交。论文录用前还要交复现材料（原始说明及英译、程序、原始数据、说明文件），由数据编辑（Data Editor）审核 |
| 谁来审 | 单盲：审稿人知道作者是谁，稿件不用匿名。通常至少两位审稿人，录用要两位主编同意 |
| 格式 | 摘要 150 到 250 词，关键词 4 到 6 个，参考文献用 APA 第 7 版。必须有 “Statements and Declarations” 一节，缺相关声明的稿件会退回；通讯作者要有 ORCID。官方页面没有写页数或字数上限 |
| 费用 | 完全开放获取，录用后付 APC。官方费用页给了两组数字：价目表是 3,655 美元（会员 2,925 美元），可能另计税；表下文字是 3,450 美元（会员 2,760 美元）。先按高的预算，再向出版社确认；所在机构有协议的可以不付，没有专项经费的可申请全免 |
| 和相近期刊的区别 | 看点在题目而不在设计，投 Journal of Economic Behavior & Organization；看点是博弈论定理、实验只作例证，投 Games and Economic Behavior（投前先看它的编委会现状）；实验只是支撑更大论点的一环，投 AEJ: Microeconomics；短篇重复研究、零结果、软件说明和评论，投 ESA 的另一本刊物 Journal of the Economic Science Association（JESA） |
| 什么稿子会被退 | 有欺骗嫌疑；报酬是假设的，或小到不起作用；没有附实验说明；一个处理同时改了好几样东西，说不清是哪一样起作用；把每个决策都当成独立样本 |

两条硬规定、投稿流程、格式和费用于 2026-12-27 至 28 日核对，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。对设计和统计的看法，以及与其他期刊的比较，是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Experimental-Economics-Skills
/plugin install experimental-economics-skills
```

手动使用：先打开 [`skills/expecon-workflow/SKILL.md`](skills/expecon-workflow/SKILL.md)。

## 默认工作流

```text
expecon-workflow → expecon-topic-selection → expecon-literature-positioning → expecon-theory-model → expecon-identification → expecon-robustness → expecon-tables-figures → expecon-writing-style → expecon-replication-package → expecon-referee-strategy → expecon-submission → expecon-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`expecon-workflow`](skills/expecon-workflow/SKILL.md) | 先查欺骗和激励两条硬规定，再判断稿子卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`expecon-topic-selection`](skills/expecon-topic-selection/SKILL.md) | 判断问题是不是非用实验不可，选定处理对比，并在收数据之前决定要不要预注册 |
| 3 | [`expecon-literature-positioning`](skills/expecon-literature-positioning/SKILL.md) | 找出最接近的已有实验，说明你只改了哪一处，这一处能分辨哪两种理论 |
| 4 | [`expecon-identification`](skills/expecon-identification/SKILL.md) | 检查实验控制：激励是否相容、随机分配是否干净、有没有欺骗、处理是否与场次混在一起 |
| 5 | [`expecon-theory-model`](skills/expecon-theory-model/SKILL.md) | 写清被试面对的博弈，推出各种行为理论在每个处理下的预测，作为事先定好的假设 |
| 6 | [`expecon-robustness`](skills/expecon-robustness/SKILL.md) | 检查检验力、独立观测单位、多重检验，以及剔除规则和学习效应对结果的影响 |
| 7 | [`expecon-tables-figures`](skills/expecon-tables-figures/SKILL.md) | 让读者一眼看到处理效应和它的不确定性：先画原始行为，再给检验和回归 |
| 8 | [`expecon-writing-style`](skills/expecon-writing-style/SKILL.md) | 改摘要、引言和实验设计一节，让人只看正文就能重做实验 |
| 9 | [`expecon-replication-package`](skills/expecon-replication-package/SKILL.md) | 整理实验说明、z-Tree 或 oTree 程序、原始数据和分析代码，达到 ESA 的要求 |
| 10 | [`expecon-referee-strategy`](skills/expecon-referee-strategy/SKILL.md) | 投稿前按实验经济学审稿人的眼光挑毛病，决定哪些先改、哪些在文中说明 |
| 11 | [`expecon-submission`](skills/expecon-submission/SKILL.md) | 投稿前逐项检查：两条硬规定、实验说明、单盲署名、声明和 Editorial Manager 所需文件 |
| 12 | [`expecon-rebuttal`](skills/expecon-rebuttal/SKILL.md) | 收到修改意见后拟回复，尤其是审稿人要求加处理组、加场次时，决定做不做、怎么答 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 备稿清单：复现说明、数据字典、脚本和图表核对，以及要对照的 JEBO、GEB 等刊物
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，偏观察数据的方法；分析实地实验数据时可以取用

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
