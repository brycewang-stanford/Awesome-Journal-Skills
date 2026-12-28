# Annual Review of Economics Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Annual Review of Economics Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你为 **Annual Review of Economics（AREcon）** 写综述。AREcon 是非营利出版机构 Annual Reviews 的经济学综述年刊，2009 年创刊，每年一卷，题目和作者由编委会定。事先没有约定就寄来的成稿，编委会不看；想写的人可以先发邮件提选题。它的文章不只写给本方向的专家，还要让其他方向的经济学家读得懂。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 AREcon 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 只登综述，不登作者自己的新估计。一篇文章要讲清楚：这个领域已经知道什么，哪些还在争，下一步该做什么 |
| 怎样拿到写作机会 | 主要靠编委会邀请，也接受作者提选题：发一封不带附件的邮件，主题栏注明刊名，正文写明拟定题目、作者名单、简历链接、约 150 词的摘要，再用几句话说明为什么需要这篇综述。编委会每年开一次会，答复可能要等将近一年 |
| 从选题到刊出 | 选题通过后，一般在会后 9 到 12 个月交稿，再过约 10 个月刊出。2027 年通过的题目，通常登在 2029 年那一卷 |
| 什么题目合适 | 文献已经成熟，本方向以外的经济学家也关心，而且现在缺一篇能带人入门的综述。刚兴起的题目，等文章刊出时可能已经过时 |
| 最看重什么 | 一条组织全文的主线，可以是分类、一个简单的统一模型或一串递进的问题。外方向的读者看一遍就应该能复述，并知道一篇新论文该放在哪里 |
| 怎么对待证据 | 按识别是否可信、估计的是不是同一个东西来权衡，不数正负结果各有几篇。比如早年的交错 DID 论文没有处理异质性处理效应，引用它的数值时就要说明。工作论文能不引就不引，非引不可的注明尚未发表 |
| 谁来审 | 一位或多位编委，和（或）一位外部审稿人，审准确、严谨和公允；是否匿名，官方页面没有写。现任共同主编是 Philippe Aghion、Timothy Besley 和 Hélène Rey |
| 格式 | 摘要最多 150 词，关键词最多 6 个，参考文献用作者—年份制。篇幅由约稿信规定，没有公开的统一数字；2026 年第 18 卷最近十篇排版后为 22 到 33 页 |
| AI 规定 | AI 不应代替作者拟提纲、写初稿，可以用来查遗漏、改可读性，用了要在致谢里说明；每篇来稿都要过 AI 文本检测。所以本包只帮你规划、检查和修改自己写的稿子，用了也要照规定说明 |
| 费用 | 不向作者收任何费用。各卷能否开放获取，取决于当年订阅的机构够不够多（Subscribe to Open） |
| 和相近出版物的区别 | Journal of Economic Literature 的综述更深更长；Journal of Economic Perspectives 更短，不讲技术，读者更广；Handbook 的章节求全。只有本方向的人关心的题目，适合专业期刊的综述栏目；有新的估计结果，应投原创研究期刊 |
| 什么稿子会被退 | 未经约定直接寄来的全文；逐篇罗列、没有主线的文献清单；以作者自己的研究为中心的回顾；满篇符号、外方向的人读不下去的稿子 |

以上流程和格式于 2026-12-27 核对，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。与其他出版物的比较是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Annual-Review-of-Economics-Skills
/plugin install annual-review-of-economics-skills
```

手动使用：先打开 [`skills/arecon-workflow/SKILL.md`](skills/arecon-workflow/SKILL.md)。

## 默认工作流

```text
arecon-workflow → arecon-topic-selection → arecon-proposal-framing → arecon-literature-synthesis → arecon-organizing-framework → arecon-evidence-standards → arecon-tables-figures → arecon-writing-style → arecon-editor-strategy → arecon-submission → arecon-review-process → arecon-revision
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`arecon-workflow`](skills/arecon-workflow/SKILL.md) | 判断综述进行到哪一步、卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`arecon-topic-selection`](skills/arecon-topic-selection/SKILL.md) | 判断一批文献够不够成熟、重要，适不适合写成 AREcon 综述，并把题目改写成一个关于这个领域的问题 |
| 3 | [`arecon-proposal-framing`](skills/arecon-proposal-framing/SKILL.md) | 帮你准备给编委会的选题邮件；已经受邀的，先把角度定下来 |
| 4 | [`arecon-literature-synthesis`](skills/arecon-literature-synthesis/SKILL.md) | 系统找文献：追引文、按关键词和 JEL 代码检索，查到没有新的重要文献为止，并记成证据对照表 |
| 5 | [`arecon-organizing-framework`](skills/arecon-organizing-framework/SKILL.md) | 为综述搭主线，解释文献中的矛盾，把空白处写成待解决的问题 |
| 6 | [`arecon-evidence-standards`](skills/arecon-evidence-standards/SKILL.md) | 评估被综述论文的识别是否可信，检查各派观点和自引是否公允 |
| 7 | [`arecon-tables-figures`](skills/arecon-tables-figures/SKILL.md) | 做“谁发现了什么”的汇总表和概念框架图；不放作者自己的回归表 |
| 8 | [`arecon-writing-style`](skills/arecon-writing-style/SKILL.md) | 改文字，让外方向的经济学家读得懂：先讲直觉，早给结论，结尾列出具体的待解问题 |
| 9 | [`arecon-editor-strategy`](skills/arecon-editor-strategy/SKILL.md) | 与编委会和出版编辑商定范围，预先想好审稿人会怎样看一篇综述 |
| 10 | [`arecon-submission`](skills/arecon-submission/SKILL.md) | 交稿前逐项检查：150 词摘要、约定篇幅、AI 规定、参考文献格式、图片授权 |
| 11 | [`arecon-review-process`](skills/arecon-review-process/SKILL.md) | 说明交稿后由谁审、审什么，以及按年卷出版的时间安排 |
| 12 | [`arecon-revision`](skills/arecon-revision/SKILL.md) | 收到编委会和审稿人意见后，处理遗漏、偏颇、结构和可读性问题，拟回复信 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 备稿清单：数据字典、脚本和图表核对，以及要对照的 JEL、JEP 和 Handbook 章节
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码；综述不报告自己的新估计，做荟萃分析或重算某篇论文的关键数字时才用得上

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
