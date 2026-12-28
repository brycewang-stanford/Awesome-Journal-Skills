# Organization Studies Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Organization Studies Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你给 **Organization Studies（OS）** 投稿。OS 是 European Group for Organizational Studies（EGOS）的期刊，由 SAGE 出版，关心的是组织过程怎样展开、怎样被争夺，制度、实践、意义建构、权力是它的主要话题。民族志、过程研究和历史研究在这里是主流，定量论文也收，但数字要用来说明组织机制。它看重理论，却不收纯理论：从 2025 年 6 月起，研究论文必须有经验材料。

**官方依据核验日期：2026-06**；文章类型与 FT50 状态于 2026-12-27 查阅（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 OS 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 先看有没有经验材料 | 从 2025 年 6 月起，OS 不收没有经验材料的概念、理论或综述论文，建议作者改投姊妹刊 Organization Theory。EGOS 网站上的旧说明还写着收概念论文，本包以 SAGE 的新规定为准 |
| 其他文章类型 | “X and Organization Studies” 随笔不超过 7,500 词，Perspectives（虚拟专刊的导读）不超过 13,000 词，都要主编先点头，再送审；Agora 短评不超过 2,000 词，只能一人署名，事先联系主编；讨论方法的论文（Method/ology）不超过 13,000 词。随笔可不可以没有经验材料，官方没有写明，先问主编 |
| 贡献是什么 | 是别人能拿去用的理论贡献：新机制、新的过程模型，或者对旧概念的重新界定。“我们发现某现象”不算，“首次研究某行业”更不算 |
| 证据要求 | 质性论文要让读者看得见从原始材料到理论的每一步：编码结构、证据表、反例，还要交代研究者自己的位置怎样影响了观察。过程论文要说清一个阶段为什么会转到下一个阶段 |
| 定量论文 | 识别是手段。设计再干净，如果对组织没有新的理解，也不合适 |
| 文字 | 理论贯穿全文，发现部分也要边呈现边解释。可以写得舒展，但概念要准；引用布迪厄、福柯，就得真用他们的分析逻辑 |
| 审稿 | 双盲。作者信息和各项声明放在单独的标题页，不给审稿人看。至少要有两份独立审稿意见，稿件才可能进入修改或录用。投稿信不必概括论文，要写为什么适合 OS、哪些人已经看过稿子、谁同作者有利益冲突不宜审稿，以及数据有没有用在别的论文里 |
| 篇幅和格式 | 研究论文不超过 13,000 词，参考文献和附录都算在内。摘要不设小标题，不超过 300 词。关键词 5 到 7 个，其中 4 个从投稿系统的词表里选。2025 年 8 月 14 日起参考文献用 APA 第 7 版 |
| 费用 | 投稿和发表都不收费。自愿选开放获取的，2026 年价格是 4,170 美元或 3,058 英镑 |
| 考核要留意 | 《金融时报》2026 年 4 月 29 日公布的新版 FT50 已经去掉 OS。单位按 FT50 考核的，投稿前先问清楚 |
| 和相近期刊的区别 | 美国组织社会学传统的假设检验，投 Administrative Science Quarterly；以建模为主，或讲某项组织实践的因果效应，投 Organization Science；题目铺得宽、不专攻一场理论讨论，投 Journal of Management Studies；没有数据的纯理论，投 Academy of Management Review 或 Organization Theory |
| 什么稿子会被退 | 现象有趣，但没有理论贡献；个案讲得热闹，看不出怎样得出结论；把管理建议当贡献；借一个时髦概念给材料贴标签 |

文章类型和 FT50 一项于 2026-12-27 查阅，篇幅、摘要、关键词和费用于 2026-12-28 复核，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。SAGE 的网页拒绝自动读取，这些内容来自搜索结果和存档，投稿前请打开原网页再看一遍。论文写法上的要求、期刊之间的比较和退稿原因是本包的归纳，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Organization-Studies-Skills
/plugin install organization-studies-skills
```

手动使用：先打开 [`skills/orgstud-workflow/SKILL.md`](skills/orgstud-workflow/SKILL.md)。

## 默认工作流

```text
orgstud-workflow → orgstud-topic-selection → orgstud-theory-development → orgstud-literature-positioning → orgstud-methods → orgstud-data-analysis → orgstud-contribution-framing → orgstud-tables-figures → orgstud-writing-style → orgstud-submission → orgstud-review-process → orgstud-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|------|------|
| 1 | [`orgstud-workflow`](skills/orgstud-workflow/SKILL.md) | 先问有没有经验材料，再判断论文卡在哪里，告诉你下一步用哪个技能；没有经验材料的会建议改投 |
| 2 | [`orgstud-topic-selection`](skills/orgstud-topic-selection/SKILL.md) | 判断现象能不能引出理论问题，选定要加入哪场讨论（制度、过程、实践、意义建构或权力），并核对文章类型 |
| 3 | [`orgstud-theory-development`](skills/orgstud-theory-development/SKILL.md) | 从材料里提炼机制或过程模型：谁在什么结构里做什么，为什么会走到下一步，在哪里不成立 |
| 4 | [`orgstud-literature-positioning`](skills/orgstud-literature-positioning/SKILL.md) | 把文献综述写成论证：现有理论默认了什么，你的材料为什么让这个默认站不住 |
| 5 | [`orgstud-methods`](skills/orgstud-methods/SKILL.md) | 选择并论证研究设计：质性、民族志、过程、历史或定量；说明为什么选这些个案，在现场待了多久 |
| 6 | [`orgstud-data-analysis`](skills/orgstud-data-analysis/SKILL.md) | 做编码、过程分析或定量估计，让读者能从原始材料一步步核对到理论概念，并报告反例 |
| 7 | [`orgstud-contribution-framing`](skills/orgstud-contribution-framing/SKILL.md) | 把贡献写成一句别人能用的理论主张，让摘要、引言和讨论说的是同一件事 |
| 8 | [`orgstud-tables-figures`](skills/orgstud-tables-figures/SKILL.md) | 做数据结构图、证据表和过程模型图；定量论文做结果表，报告效应大小 |
| 9 | [`orgstud-writing-style`](skills/orgstud-writing-style/SKILL.md) | 改全文的文字和行文脉络，让理论贯穿各部分，过程论文用过程的语言写，不写成变量关系 |
| 10 | [`orgstud-submission`](skills/orgstud-submission/SKILL.md) | 投稿前逐项检查：文章类型、匿名、13,000 词上限、300 词摘要、关键词、APA 格式和标题页上的声明 |
| 11 | [`orgstud-review-process`](skills/orgstud-review-process/SKILL.md) | 讲明 OS 怎样审稿，帮你读懂决定信：编辑真正要你改什么，值得改还是该换一本期刊 |
| 12 | [`orgstud-rebuttal`](skills/orgstud-rebuttal/SKILL.md) | 拟修改计划和逐条回复：理论上的意见先做透，审稿人互相矛盾时说明怎样取舍 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 复现、数据说明和图表核对用的工具清单
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，只适合定量论文；质性编码和过程分析不靠它

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
