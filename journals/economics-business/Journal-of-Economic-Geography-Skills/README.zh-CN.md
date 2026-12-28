# Journal of Economic Geography Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Economic Geography Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，给准备投 **Journal of Economic Geography（JEG）** 的人用。JEG 由牛津大学出版社出版，一年六期，编辑和编委从经济学和地理学两边各取一半，这也是它最特别的地方：一篇稿子既要让经济学家相信识别和推断，又要让地理学家看到空间真的在起作用。定量、定性和概念性的论文它都收，但“地区”只当固定效应用的稿子，不适合这里。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 JEG 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 广义的经济地理：集聚与产业集群、区域发展与分化、区位导向政策（place-based policy）、创新与知识溢出、贸易和全球价值链的空间格局、演化与制度视角的经济地理 |
| 什么题目合适 | 先问一句：不考虑空间，答案会不会变？不会变，就不是 JEG 的题目。还要说得出机制，“企业在这里扎堆”只是现象，“知识溢出随距离很快减弱，所以企业在这里扎堆”才是机制 |
| 文献要读两边 | 一边是新经济地理和量化空间模型，一边是演化、制度和全球生产网络等人文地理传统的研究。参考文献只来自一边，另一边的审稿人会认为你不了解这个领域 |
| 空间证据 | 空间自相关和邻近地区之间的溢出要正面处理：报告 Conley 标准误，换空间尺度和权重矩阵重做，对照地区不能受处理地区影响。用 Bartik 工具变量要说清依赖份额外生还是冲击外生。定性研究要写明推断逻辑和选案例的理由 |
| 地图 | 地图常常是最重要的一张图，要画出论文利用的空间差异，不能只标样本在哪里；分级方法要交代 |
| 先选栏目 | 投稿时要在 Economics 和 Geography 两个栏目里选一个，按主要贡献定，编辑有最后决定权。明显是经济学的稿子投到 Geography 会被拒 |
| 投稿费 | Economics 栏目 75 美元，审不审、录不录都不退。读到的条文没有提到 Geography 栏目收费，请在投稿系统里确认 |
| 审稿 | 双向匿名，稿件里要去掉作者姓名 |
| 篇幅与格式 | 一般论文不超过 8000 词，不含参考文献；摘要不超过 100 词，后面跟四个关键词和 JEL 代码。另有短文栏目 Emerging Voices，不超过 5000 词（不含参考文献和图表），图表合计最多 4 个，优先照顾青年学者 |
| 数据 | 鼓励公开，不强制；录用后才会问你有没有数据可以公开 |
| 和相近期刊的区别 | 城市经济机制干净、地点只是控制变量，投 Journal of Urban Economics；偏人文、偏定性，投 Economic Geography 或 Regional Studies；关心的是贸易总量，没有落到区域内外的空间重组，投 Journal of International Economics；贡献主要在空间计量方法，投 Regional Science and Urban Economics |
| 什么稿子会被退 | 数据恰好带有地点，空间却不影响结论；空间模型估得出来，却讲不出企业和人为什么搬迁；案例写得细，但提炼不出别处也能用的说法；换个空间尺度结果就没了 |

栏目、投稿费、篇幅和审稿方式是 2026-12-27 核对的，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)；其中栏目和投稿费只在搜索引擎显示的现行页面里读到，投稿时请再确认。选题标准以及与其他期刊的比较是本包的判断，不是期刊的官方说法。开放获取费的数额仍为 待核实。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Economic-Geography-Skills
/plugin install journal-of-economic-geography-skills
```

手动使用：先打开 [`skills/jegeo-workflow/SKILL.md`](skills/jegeo-workflow/SKILL.md)。

## 默认工作流

```text
jegeo-workflow → jegeo-topic-selection → jegeo-literature-positioning → jegeo-identification → jegeo-theory-model → jegeo-robustness → jegeo-tables-figures → jegeo-writing-style → jegeo-replication-package → jegeo-referee-strategy → jegeo-submission → jegeo-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`jegeo-workflow`](skills/jegeo-workflow/SKILL.md) | 看稿子是量化空间模型、区域政策评估、集聚测算还是演化/制度研究，眼下卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`jegeo-topic-selection`](skills/jegeo-topic-selection/SKILL.md) | 用经济学家和地理学家两种眼光检验题目，判断空间是不是必不可少，并选定 Economics 或 Geography 栏目 |
| 3 | [`jegeo-literature-positioning`](skills/jegeo-literature-positioning/SKILL.md) | 把贡献同时放到新经济地理和人文地理两边的文献里去写，找出两边都没有答上来的地方 |
| 4 | [`jegeo-identification`](skills/jegeo-identification/SKILL.md) | 检查空间 DID、边界断点、Bartik 工具变量、量化空间模型的参数识别，以及案例研究的推断逻辑，重点看空间溢出 |
| 5 | [`jegeo-theory-model`](skills/jegeo-theory-model/SKILL.md) | 让模型讲出地理学家听得懂的集聚与分散机制，或让概念框架给出经济学家能检验的命题 |
| 6 | [`jegeo-robustness`](skills/jegeo-robustness/SKILL.md) | 换空间尺度、权重矩阵和 Conley 截断距离重做，逐个剔除大地区，说明每项检验排除的是哪种空间问题 |
| 7 | [`jegeo-tables-figures`](skills/jegeo-tables-figures/SKILL.md) | 做能说明问题的地图、随距离衰减图和事件研究图，在表注里写清空间单元、权重矩阵和标准误 |
| 8 | [`jegeo-writing-style`](skills/jegeo-writing-style/SKILL.md) | 改引言和 100 词以内的摘要，让经济学家和地理学家读完第一段都知道论文在问什么 |
| 9 | [`jegeo-replication-package`](skills/jegeo-replication-package/SKILL.md) | 整理数据和代码，写清边界文件的年份、投影、地理编码和空间连接；涉密的位置数据给出替代办法 |
| 10 | [`jegeo-referee-strategy`](skills/jegeo-referee-strategy/SKILL.md) | 分别预想经济学家和地理学家会提的反对意见，决定哪些投稿前就改，并给出推荐审稿人的思路 |
| 11 | [`jegeo-submission`](skills/jegeo-submission/SKILL.md) | 投稿前逐项检查：栏目与投稿费、8000 词和 100 词的限制、去除作者信息、ORCID、关键词和 JEL 代码 |
| 12 | [`jegeo-rebuttal`](skills/jegeo-rebuttal/SKILL.md) | 收到审稿意见后，先分清每条意见出自哪个学科、真正要什么，再写两边都能接受的回复 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 可用的数据库、方法和软件
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，涉及产业集群、欧洲区域不平等、法国企业区、网络和创新的地理差异；书目信息已按 DOI 记录核对，引用结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，有 DID、IV、RDD 等模板；不含空间权重矩阵和 Conley 标准误，需要自己补

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
