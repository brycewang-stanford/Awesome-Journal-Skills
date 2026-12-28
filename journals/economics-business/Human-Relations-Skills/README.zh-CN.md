# Human Relations Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Human Relations Skills 封面"></p>

[English](README.md) | 简体中文

这里的 12 个技能（agent skills）用来准备投给 **Human Relations** 的稿子，从选题一直管到 R&R 回复。这本刊 1947 年创刊，由 SAGE 代 Tavistock Institute of Human Relations 出版，月刊，研究的是工作中人与人的关系：权力、身份认同、控制与反抗、情绪、雇佣制度。民族志、批判研究、问卷和混合方法，它同等看待；只报告一个效应、没有让人对职场关系多一层理解的稿子，它不要。

**官方依据核验日期：2026-06**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

**FT50：**《金融时报》2026 年 4 月修订名单时移除，本刊已不在名单内（见 [USC 图书馆](https://libguides.usc.edu/blogs/marshall/financial-times-50)、[McMaster 大学图书馆](https://libguides.mcmaster.ca/ft-top50)，2026-12-27 查阅）。

## 为什么要为 Human Relations 单独准备

编辑先看选题和贡献，过了这一关才送外审。数据扎实只是送审的必要条件，不是充分条件。

| 方面 | 具体情况 |
|------|----------|
| 选题 | 工作中以及围绕工作形成的社会关系。如果把“关系”拿掉问题照样成立，比如只谈公司绩效或个人特质，多半不是它的题目 |
| 贡献 | 官方要求对工作关系和组织工作过程的文献有较强的理论和（或）实证贡献，概念性论文要有实质性的理论贡献。本包建议以理论为主：先写清楚领域里原来怎么想，再写你的研究改变了哪一点 |
| 证据 | 质性研究要交代抽样理由、田野时间和编码过程，让人看得出概念是怎么从材料里长出来的；批判研究除了揭露，还要提出别人能接着用的理论主张；定量研究要过构念效度这一关，跨层理论要用多层模型 |
| 常见的退稿 | 个案生动但理论单薄；写成给管理者的操作建议；只因为 AI 或混合办公热门就选了这个题，却说不出其中的关系机制 |
| 综述 | 只在每年一次的批判性综述专刊征稿时收，平时投来直接退稿 |
| 审稿方式 | 双盲。稿件里不能有作者姓名、致谢和外部网站链接，引用自己的文章要用第三人称 |
| 篇幅 | 全文最多 13,000 词，摘要、尾注、参考文献和附录都算，图表不算；超长或格式不对会退回来重排。摘要 100–200 词 |
| 投稿信 | 要写明文章接续了本刊的哪些论文。AI 只许用来润色和校对，用了就在投稿时申报并写进投稿信，正文里不能写 |
| 同一批数据 | 已有别的论文用过同一数据集，要附一张数据透明度矩阵，列出重叠的变量或质性材料 |
| 投稿次数 | 同一作者 12 个月内最多投两篇独作，中间至少隔 6 个月 |
| 费用 | 期刊页面没有写投稿费，也不收版面费。开放获取自愿选择，2026 年价目表为 USD 4,170 / GBP 3,058 |

上表从“综述”往下各行出自期刊和出版社的官方页面；前面讲选题、贡献、证据和退稿的几行，除注明“官方要求”的以外，主要是本包的归纳。下面与容易弄混的几本刊的比较，也是本包的判断：

| 文章的重心 | 更合适的刊 | Human Relations 想看的 |
|------------|------------|------------------------|
| 组织理论内部的范式争论 | Organization Studies（2025 年 6 月起只收实证论文） | 让社会学、心理学等领域研究职场的人也读得进去，不只写给组织理论学者 |
| 企业、战略、对管理者的用处 | Journal of Management Studies | 以社会关系为对象，管理启示放在其次 |
| 劳动力市场、阶层、就业状况 | Work, Employment and Society | 把个案提升到组织和关系理论，不停在描述劳动过程 |
| 检验一个组织行为假设 | Academy of Management Journal | 要有社会情境，不套“有调节的中介”模板 |
| 以解构为主的批判 | Organization | 批判之后要给出建设性的理论主张 |

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Human-Relations-Skills
/plugin install human-relations-skills
```

手动使用：先打开 [`skills/humrel-workflow/SKILL.md`](skills/humrel-workflow/SKILL.md)。

## 默认工作流

```text
humrel-workflow → humrel-topic-selection → humrel-theory-development → humrel-literature-positioning → humrel-methods → humrel-data-analysis → humrel-contribution-framing → humrel-tables-figures → humrel-writing-style → humrel-submission → humrel-review-process → humrel-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`humrel-workflow`](skills/humrel-workflow/SKILL.md) | 判断稿子现在卡在哪一步，告诉你接下来用哪个技能 |
| 2 | [`humrel-topic-selection`](skills/humrel-topic-selection/SKILL.md) | 判断题目算不算“工作中的社会关系”问题，该投这里还是投 Organization Studies、JMS、WES 等邻刊 |
| 3 | [`humrel-theory-development`](skills/humrel-theory-development/SKILL.md) | 从权力、身份、制度等社会理论里搭出机制，决定写成过程理论还是变量理论，并说明边界条件 |
| 4 | [`humrel-literature-positioning`](skills/humrel-literature-positioning/SKILL.md) | 找准要加入的学术对话，写清楚它解释不了什么，并接上本刊近年的讨论 |
| 5 | [`humrel-methods`](skills/humrel-methods/SKILL.md) | 在民族志、批判、定量、混合方法之间选设计，补齐抽样理由、反身性或构念效度 |
| 6 | [`humrel-data-analysis`](skills/humrel-data-analysis/SKILL.md) | 让人看得见证据怎样变成理论：质性编码、批判性解读、多层模型与稳健性检验 |
| 7 | [`humrel-contribution-framing`](skills/humrel-contribution-framing/SKILL.md) | 把“我们发现了 X”改写成一句理论贡献，并让主张的大小与证据相称 |
| 8 | [`humrel-tables-figures`](skills/humrel-tables-figures/SKILL.md) | 做数据结构图、引文证据表、过程模型和回归表，顺带查图表有没有泄露田野点或作者 |
| 9 | [`humrel-writing-style`](skills/humrel-writing-style/SKILL.md) | 让理论贯穿全文，质性和批判稿交代研究者自己的立场；全文压到 13,000 词以内，引言和摘要留到最后写 |
| 10 | [`humrel-submission`](skills/humrel-submission/SKILL.md) | 投稿前逐项检查：匿名、字数、SAGE Harvard 参考文献、投稿信、AI 申报和数据透明度矩阵 |
| 11 | [`humrel-review-process`](skills/humrel-review-process/SKILL.md) | 说明编辑初筛和双盲外审怎么走，帮你读懂决定信，判断该坚持还是改投 |
| 12 | [`humrel-rebuttal`](skills/humrel-rebuttal/SKILL.md) | 稿子改完后写 R&R 回复信，重点回答“理论贡献有没有变深” |

## 资源

- [`resources/README.md`](resources/README.md)：资源目录，说明各文件的用途
- [`resources/official-source-map.md`](resources/official-source-map.md)：查过的官方页面、核验日期、确认的规则，以及仍未确认的事项
- [`resources/external_tools.md`](resources/external_tools.md)：准备稿件时用得上的工具和方法提示
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md)：一段引言改写前后的对照（例子是虚构的）
- [`resources/exemplars/library.md`](resources/exemplars/library.md)：五篇已核对题录的 Human Relations 论文，按主题排列，引用前请自己读原文
- [`resources/code/`](resources/code/)：双重差分、工具变量、断点回归、DML 等 Stata 和 Python 代码模板，适合本刊的定量稿件

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
