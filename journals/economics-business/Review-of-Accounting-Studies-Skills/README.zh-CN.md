# Review of Accounting Studies Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Review of Accounting Studies Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你为 **Review of Accounting Studies（RAST）** 写稿。RAST 是 Springer 出版的会计学期刊，发的是财务会计与报告方面的研究：披露、盈余质量、估值与资本市场、分析师预测、审计、税务。它有两点和别的会计期刊不同。一是理论建模的会计论文在这里和档案实证平起平坐，也发一些实验研究。二是早下结论：最后被录用的论文，多数在初投或第一次修改时就拿到了录用决定。所以稿子要改到接近定稿再投，别指望在审稿过程中慢慢补。

**官方依据复核日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 RAST 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 有扎实经济学基础的会计研究，档案实证、理论建模、实验三类都收。会计问题本身必须是研究对象，不能只当控制变量 |
| 实证稿要拿出什么 | 先说清会计信息作用在哪种摩擦上（信息不对称、代理、契约），再拿出可信的识别。应计质量、披露指数这类有争议的指标，要换几种度量再验证 |
| 建模稿要拿出什么 | 用最简单的信息结构得出命题，给出完整证明，而且比较静态要能读出会计含义。模型漂亮却说不出对报告有什么意义，过不了关 |
| 最对路的写法 | 把模型和数据接上：用数据检验披露理论的预测，或者用模型解释一个已知的实证规律。这是本包的判断 |
| 审稿 | 双向匿名，稿件里不能有姓名、单位、致谢等能认出作者的信息。期刊力求早作录用或退稿决定；修改重投（R&R）一般只给目前还不能录用、但看得清发表路径的新投稿 |
| 投稿费 | 每篇 500 美元，投稿后 7 天内在线付清，逾期稿件撤下，编辑部也不寄账单。未送完整审稿就退稿的，退款但扣 75 美元；审稿期间交修改稿不再收费 |
| 格式 | 摘要最多 150 词，关键词 4 到 6 个，参考文献用 APA 第 7 版，只用脚注不用尾注。投稿指南没有规定页数或字数，也没有提 JEL 代码 |
| 数据 | 必须写数据可得性声明；鼓励共享数据，但不强制 |
| 和相近期刊的区别 | The Accounting Review 以档案实证为主，看对文献的贡献有多大；Journal of Accounting Research 先看识别，并要求公开数据和代码；Journal of Accounting and Economics 偏契约和资本市场的经济学分析；Contemporary Accounting Research 范围宽，各种方法都接受。建模稿，以及把模型和数据接起来的稿子，更适合投 RAST |
| 什么稿子会被退 | 用了一个会计变量的资产定价论文；只报告两个会计变量相关，说不出机制；拿会计数据演示新估计方法；结论没有会计含义的纯经济学模型；识别或模型还没定型的半成品 |

审稿、费用和格式规定于 2026-12-27 核对；当时 Springer 网站打不开，读的是 2025 年 12 月到 2026 年 3 月的网页存档，费用和投稿系统另由 London Business School 的编辑部页面证实。主编（Managing Editor）是 London Business School 的 Lakshmanan (Shiva) Shivakumar。对稿件的具体要求、什么稿子会被退、与其他期刊的比较，都是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Review-of-Accounting-Studies-Skills
/plugin install review-of-accounting-studies-skills
```

手动使用：先打开 [`skills/revacc-workflow/SKILL.md`](skills/revacc-workflow/SKILL.md)。

## 默认工作流

```text
revacc-workflow → revacc-topic-selection → revacc-theory-development → revacc-literature-positioning → revacc-methods → revacc-data-analysis → revacc-contribution-framing → revacc-tables-figures → revacc-writing-style → revacc-submission → revacc-review-process → revacc-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`revacc-workflow`](skills/revacc-workflow/SKILL.md) | 先分清稿子是档案实证、建模还是实验，再判断卡在哪一步，告诉你下一步用哪个技能 |
| 2 | [`revacc-topic-selection`](skills/revacc-topic-selection/SKILL.md) | 检查题目是不是真正的财务会计问题，还是只借用会计数据的金融题；该改投别处时直接说 |
| 3 | [`revacc-theory-development`](skills/revacc-theory-development/SKILL.md) | 实证稿写清摩擦、渠道和预测方向；建模稿定好信息结构、均衡、命题和证明，删掉多余的假设 |
| 4 | [`revacc-literature-positioning`](skills/revacc-literature-positioning/SKILL.md) | 找准论文接的是披露、盈余、估值、分析师还是审计税务的哪场讨论，说清比最近的那篇多走了哪一步 |
| 5 | [`revacc-methods`](skills/revacc-methods/SKILL.md) | 为内生的会计选择找可信的冲击和设计（DID、IV、RDD、事件研究），或在求解前定下模型的基本设定 |
| 6 | [`revacc-data-analysis`](skills/revacc-data-analysis/SKILL.md) | 跑估计和稳健性检验：标准误按公司还是按公司和年份聚类、会计指标换口径、样本筛选和数据版本留底 |
| 7 | [`revacc-contribution-framing`](skills/revacc-contribution-framing/SKILL.md) | 把估计或命题写成一句话：会计学由此多知道了什么，在什么条件下成立 |
| 8 | [`revacc-tables-figures`](skills/revacc-tables-figures/SKILL.md) | 按会计论文的惯例排变量定义、描述统计、主回归和事件研究图；建模稿画比较静态图 |
| 9 | [`revacc-writing-style`](skills/revacc-writing-style/SKILL.md) | 让第一页就看得到结论和会计含义，把摘要压到 150 词以内；建模稿先讲直觉再写推导 |
| 10 | [`revacc-submission`](skills/revacc-submission/SKILL.md) | 上传 Editorial Manager 之前逐项检查：匿名是否彻底、7 天内付费、题名页、声明和文件是否齐全 |
| 11 | [`revacc-review-process`](skills/revacc-review-process/SKILL.md) | 解释早作决定的政策、怎样看待简短的退稿信、要不要走 RAST 年会这条路，以及何时改投别刊 |
| 12 | [`revacc-rebuttal`](skills/revacc-rebuttal/SKILL.md) | 收到 R&R 后，先解决编辑点名的识别、渠道、度量或模型问题，再逐条写回复 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 备稿清单：复现说明、稳健性记录、数据字典、分版本的脚本，以及要翻查的本刊往期论文
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，涉及披露、审计、估值、税务和盈余，书目信息已按 DOI 记录核对
- [`resources/code/`](resources/code/) — 实证稿可用的 Stata 和 Python 代码：DID、IV、RDD、DML、稳健性检验和制表

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
