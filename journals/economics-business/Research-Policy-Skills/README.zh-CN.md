# Research Policy Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Research Policy Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你给 **Research Policy** 投稿。这是 Elsevier 出版的创新研究期刊，登创新怎样产生、扩散，又该怎样治理的论文：研发与技术变革、创新体系、科技政策、创业与技术管理、产学联系、知识产权。读者里经济学者、管理学者和做科技政策的人都有。用了专利数据，不等于就是这本期刊的论文；参考文献几乎全是经济学或管理学期刊的稿件，编辑会认为超出范围。

**官方依据核验日期：2026-12-28**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 Research Policy 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 第一道筛选 | 看是不是创新研究。期刊的常见问题页写明，参考文献“几乎全部”来自经济学或管理学期刊，是超出范围的信号。补几条引用不管用，问题本身要接上创新研究的讨论，比如吸收能力、部门创新体系、使命导向政策 |
| 贡献要怎么说 | 写清创新研究者原来怎么看，读完之后该怎么看。比如，“补贴使专利增加若干”是结果；“补贴起作用，靠的是带来新的合作，不是缓解融资约束”才是贡献。政策建议要从机制里推出来 |
| 方法 | 计量、专利和文献计量、问卷、案例、混合方法都收，没有哪种更受偏爱 |
| 用专利数据 | 专利不等于创新，引用不等于知识价值。要说明指标为什么适合你的问题，处理自引、审查员添加的引用和近年引用截断，变量构造写到别人能重做。专利数、引用数用计数模型，不要取对数跑 OLS |
| 政策评估 | 不能只比较政策前后；分批推行的政策不能只跑双向固定效应，要用 Callaway–Sant'Anna 一类的 DID 估计量。案例研究讲理论上的推广，不讲统计上的推广 |
| 审稿 | 双盲，稿件匿名，作者信息另传文件；自己发表过的文章照常引用。没有单一主编，投稿时由作者自己选一位专长最接近的编辑，近五年内与任何一位作者同单位、有合作或有其他工作、私人关系的不能选，隐瞒会被退稿 |
| 退稿率和时间 | 常见问题页说，新稿约一半不送审就退，最后发表的略低于 10%，但页面没有注明年份；2024 年的投稿指南写的是直接退稿、审后退稿、录用各约三分之一。期刊主页（2026 年 10 月存档）报告：投稿到首次决定 24 天，送审后到决定 111 天，到录用 469 天 |
| 篇幅和格式 | 研究论文最多 8,000 到 10,000 词，脚注、参考文献和表中文字都算；Research Note 3,000 到 5,000 词，要在投稿信里详细说明理由，审得不会更快，也不会更松。摘要不超过 250 词，关键词 1 到 7 个。必须另交 3 到 5 条要点（highlights），每条不超过 85 个字符。是否还要 JEL 分类号：待核实 |
| 费用 | 不收投稿费，订阅出版不收费。开放获取标价 4,500 美元，不含税，实际数额按作者情况在投稿时显示 |
| 和相近期刊的区别 | 讲企业竞争优势和绩效，投 Strategic Management Journal；讲产业动态和企业能力演化，投 Industrial and Corporate Change；讲一般的管理问题，投 Management Science；讲某项技术在实践中怎样管理，投 Technovation；讲新产品开发，投 JPIM。写创业的论文还要说明为什么不投 Journal of Business Venturing，结论应当落在创新或技术变革上 |
| 什么稿子会被退 | 经济学或战略管理论文，只在摘要里加了“创新”二字；因果估计很干净，却说不出对创新理论或政策有什么意义；以“首次研究某国某行业”为贡献；末尾硬添一段政策建议 |

以上规定和数字于 2026-11-24 至 2026-12-28 陆续核对，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。期刊网页拒绝自动读取，部分内容来自搜索结果和存档，投稿前请打开原网页再看一遍。论文写法上的要求、期刊之间的比较和退稿原因是本包的归纳，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Research-Policy-Skills
/plugin install research-policy-skills
```

手动使用：先打开 [`skills/respol-workflow/SKILL.md`](skills/respol-workflow/SKILL.md)。

## 默认工作流

```text
respol-workflow → respol-topic-selection → respol-theory-development → respol-literature-positioning → respol-methods → respol-data-analysis → respol-contribution-framing → respol-tables-figures → respol-writing-style → respol-submission → respol-review-process → respol-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|------|------|
| 1 | [`respol-workflow`](skills/respol-workflow/SKILL.md) | 先看论文是专利计量、政策评估、问卷、案例还是混合方法，再判断卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`respol-topic-selection`](skills/respol-topic-selection/SKILL.md) | 判断问题是不是真的属于创新研究，还是会被当成经济学或战略管理论文退回，并给出改投的去处 |
| 3 | [`respol-theory-development`](skills/respol-theory-development/SKILL.md) | 搭创新机制：起因、过程、结果和制度条件，把企业或专利层面的发现接到创新体系和政策上 |
| 4 | [`respol-literature-positioning`](skills/respol-literature-positioning/SKILL.md) | 把论文接到创新研究的经典讨论上，指出认识上缺了什么，而不只是缺某国某行业的数据 |
| 5 | [`respol-methods`](skills/respol-methods/SKILL.md) | 选择并论证方法：专利和文献计量、政策因果评估、问卷、案例或混合方法，说明指标到底测到了什么 |
| 6 | [`respol-data-analysis`](skills/respol-data-analysis/SKILL.md) | 构造专利和引用变量、做估计或质性编码，换用不同的创新指标检验结果，并把步骤写到别人能重做 |
| 7 | [`respol-contribution-framing`](skills/respol-contribution-framing/SKILL.md) | 把结果写成对创新研究的推进，并从机制推出具体的政策或管理含义，不说过头话 |
| 8 | [`respol-tables-figures`](skills/respol-tables-figures/SKILL.md) | 做回归表、专利网络图、事件研究图或案例证据表，让经济学者、管理学者和做政策的人不看正文也能明白 |
| 9 | [`respol-writing-style`](skills/respol-writing-style/SKILL.md) | 改引言和摘要：先讲创新上的难题，两页之内说出发现和贡献，解释各学科的术语 |
| 10 | [`respol-submission`](skills/respol-submission/SKILL.md) | 投稿前逐项检查：文章类型、篇幅、匿名、要点文件、数据说明、所选编辑有没有利益冲突 |
| 11 | [`respol-review-process`](skills/respol-review-process/SKILL.md) | 讲明双盲审稿、超范围退稿和编辑分工，帮你判断要不要改成 Research Note，以及怎样读决定信 |
| 12 | [`respol-rebuttal`](skills/respol-rebuttal/SKILL.md) | 把审稿意见分成必须解决、调整定位和可做可不做三类，逐条拟回复，同时守住对创新研究的贡献 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 复现、数据说明和图表核对用的工具清单
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，适合用 DID、工具变量、断点回归评估创新政策；专利数据清洗、计数模型和质性编码要自己另写

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
