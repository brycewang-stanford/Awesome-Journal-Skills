# Journal of the Association for Information Systems Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of the Association for Information Systems Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你给 **Journal of the Association for Information Systems（JAIS）** 投稿。JAIS 是 Association for Information Systems（AIS）的旗舰期刊，行为、经济、设计科学、质性和批判研究都收，但有一个共同要求：论文得对信息系统理论有所推进，信息技术在里面要真起作用。它把稿件分成七类，其中 Theory 一类专收原创理论，这是它同相近期刊最明显的不同。选对类别，是投 JAIS 的第一步。

**官方依据核验日期：2026-12-28**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 JAIS 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 先过一道检验 | 把论文里的信息技术换成一样非技术的东西，结论还成立吗？成立，说明技术只是背景，不是 JAIS 的题目 |
| 七类稿件 | Research Articles（实证、建模或设计研究）、Theory（新构念、新框架或理论整合）、Literature Reviews、Research Perspectives（对学科的反思）、Foundational Research on Novel Digital Phenomena（还没人研究过的数字现象）、Policy and Impact（从研究到政策）、Editorials（多为约稿）。类别写在投稿信里，系统里没有这一栏；类别不同，审稿人和标准也不同 |
| 两条容易踩的线 | Research Articles 不考虑以开发和检验构念为主的论文，有新构念可以考虑 Theory。Literature Reviews 不收只做归纳、描述或摸底的综述，也不收元分析；综述要提出新的研究方向，或者发展理论 |
| 理论的分量 | 理论贡献不足，补多少稳健性检验都没用。从经济学、心理学借来的理论，要说明信息系统的情境怎样改写它，不能只是套用 |
| 各类方法的底线 | 问卷和结构方程：交代信度、效度和共同方法偏差，附录给出完整的相关或协方差矩阵和描述统计。信息系统经济学：说清靠什么外生变化识别，比如平台改了政策、系统分批上线。设计科学：有像样的基准和评估，并提炼出可以推广的设计原则。质性研究：让人看得见从原始材料到构念的过程 |
| 篇幅 | 实证、理论、综述和新现象四类超过 15,000 词，编辑多半会从严审看，也可能退回要求压缩；Research Perspectives 约 10,000 词，Editorials 6,000 到 8,000 词，Policy and Impact 5,000 到 7,000 词。投 Policy and Impact 之前，应先同该栏目的资深编辑商量。不论哪一类，连同全部内容超过 65 页就不送审 |
| 投稿信 | 必交。写明类别、含参考文献和附录的总字数、2 到 3 位提名的资深编辑（Senior Editor）、所有有利益冲突的资深编辑、相关研究，以及以前在 JAIS 的投稿经过。不许推荐审稿人。另附一页生成式 AI 使用说明，每次投稿和修改都要交 |
| 审稿 | 双盲，由资深编辑主持。被拒的稿件不能再投，只有编辑请你修改的才能回来 |
| 其他规定 | 至少一位作者是 AIS 会员。参考文献用 APA 第 7 版；审稿人或编辑可以索取数据。官方页面没有写摘要字数和关键词个数，也没有提到出版费 |
| 和相近期刊的区别 | 核心是做出一个 IT 制品、理论较轻，投 MIS Quarterly；核心是一个硬的因果识别结果，投 Information Systems Research；偏系统应用或经济建模，投 JMIS；其实不是信息系统问题，投 Management Science |
| 什么稿子会被退 | 没有理论的行业报告或机器学习基准测试；旧构念换个新名字；“某理论在某场景下的应用”；只有“前人没研究过”，说不出在参与哪场讨论 |

以上规定于 2026-12-28 核对，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。论文写法上的要求、期刊之间的比较和退稿原因是本包的归纳，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-the-Association-for-Information-Systems-Skills
/plugin install jais-skills
```

手动使用：先打开 [`skills/jais-workflow/SKILL.md`](skills/jais-workflow/SKILL.md)。

## 默认工作流

```text
jais-workflow → jais-topic-selection → jais-theory-development → jais-literature-positioning → jais-methods → jais-data-analysis → jais-contribution-framing → jais-tables-figures → jais-writing-style → jais-submission → jais-review-process → jais-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|------|------|
| 1 | [`jais-workflow`](skills/jais-workflow/SKILL.md) | 先帮你认定论文属于七类中的哪一类，再判断卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`jais-topic-selection`](skills/jais-topic-selection/SKILL.md) | 判断信息技术在论文里是不是真起作用，选定类别和分析层次，说清为什么不投 MIS Quarterly 或 Information Systems Research |
| 3 | [`jais-theory-development`](skills/jais-theory-development/SKILL.md) | 按类别搭理论：新构念、行为机制、经济机制、设计理论，或对新现象的初步概括，并写明适用边界 |
| 4 | [`jais-literature-positioning`](skills/jais-literature-positioning/SKILL.md) | 找到论文要加入的那场信息系统讨论，引对经典，说明借来的理论在这里被怎样改写；综述稿还要交代取舍标准 |
| 5 | [`jais-methods`](skills/jais-methods/SKILL.md) | 为主张选合适的设计：问卷或实验、因果识别、设计科学的制作与评估、质性研究、综述方法 |
| 6 | [`jais-data-analysis`](skills/jais-data-analysis/SKILL.md) | 按各自传统的标准做分析和报告，并备好 JAIS 要求的相关或协方差矩阵、描述统计和可供查验的匿名数据 |
| 7 | [`jais-contribution-framing`](skills/jais-contribution-framing/SKILL.md) | 用一句话写清领域因此多知道了什么，检查这句话同所选类别对不对得上，让别的流派的审稿人也看得懂 |
| 8 | [`jais-tables-figures`](skills/jais-tables-figures/SKILL.md) | 做表格、理论框架图和结构方程所需的矩阵，保证正文不靠外部链接和多媒体也能独立读懂 |
| 9 | [`jais-writing-style`](skills/jais-writing-style/SKILL.md) | 改摘要、引言和理论部分的文字，首次出现的构念都给定义，参考文献按 APA 第 7 版 |
| 10 | [`jais-submission`](skills/jais-submission/SKILL.md) | 投稿前逐项检查：类别和篇幅、匿名、投稿信各项内容、AI 使用说明、结构方程的矩阵附录 |
| 11 | [`jais-review-process`](skills/jais-review-process/SKILL.md) | 讲明资深编辑怎样主持审稿、不同类别按什么标准审，帮你读懂决定信 |
| 12 | [`jais-rebuttal`](skills/jais-rebuttal/SKILL.md) | 先改稿再写回复：以资深编辑的信为准排次序，理论上的质疑用理论回答，并守住篇幅和匿名 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 复现、数据说明和图表核对用的工具清单
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，适合信息系统的经济学研究；没有结构方程、设计科学和质性研究的模板

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
