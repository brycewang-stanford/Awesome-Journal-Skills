# Journal of Consumer Psychology Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Consumer Psychology Skills 封面"></p>

[English](README.md) | 简体中文

这里的 12 个技能（agent skills）用来准备投给 **Journal of Consumer Psychology（JCP）** 的稿子。JCP 是消费者心理学会（Society for Consumer Psychology，SCP）的会刊，现由 Wiley 出版，以实验研究为主。它关心的是消费者心里发生了什么：不只证明 X 影响了购买，还要讲清楚 X 改变了哪种心理状态，这种状态又怎样改变了选择。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么要为 JCP 单独准备

| 方面 | 具体情况 |
|------|----------|
| 选题 | 消费者的判断与决策、态度与说服、信息加工、情绪、动机，以及群体和文化差异。多数论文是实验室或实地实验；问卷、相关性研究等方法只要能加深对消费者心理的理解，也收 |
| 贡献 | 一个新的心理过程。完整的 Research Article 如果只写到“X 影响 Y”，很难站住；要能接着写“因为它改变了心理状态 M，所以在条件 C 下效应会消失” |
| 证据 | 几个实验各管一环：效应存在、过程成立、理论预言的调节、换材料换人群仍然成立。只测量中介变量说服力不够，最好直接操纵它，或设计一个能把过程关掉的条件 |
| 实验质量 | 操纵检验要证明只动了想动的变量；样本量事先算好；剔除规则事先定好，报告剔除前后的人数。预注册由作者自己决定 |
| 四种稿件 | Research Article 和 Conceptual Review 最多 50 页，双倍行距，摘要、参考文献和图表都算；Research Report 不到 4,000 词，摘要、标题页、参考文献和图表不算；Research Dialogue 只约稿。没有注册报告这一类 |
| 短文的门槛 | Research Report 可以靠一个新颖而扎实的发现立足，只需给出初步解释；过程证据不够确定本身不构成拒稿理由，除非有明显更可信的别的解释 |
| 常见的退稿 | 换个产品类别重做旧效应；一般心理学现象套一层消费的外衣；从企业该怎么做写起，却说不出消费者的心理机制 |
| 审稿方式 | 双盲，通常至少两位审稿人。稿件里也不能写数据是在哪里收集的 |
| 被拒之后 | 改过也不再受理。想再投，须经编辑邀请，研究、概念和行文都得是全新的，并在投稿信里写明旧稿编号 |
| 投稿材料 | 实证稿件必须附方法细节附录（Methodological Details Appendix），列出全部题项、情境和刺激材料。摘要最多 175 词。格式用 APA，作者指南写的仍是第 6 版 |
| 数据 | 首次投稿要承诺应要求提供数据；交修改稿时，要给出编辑和副主编能打开的在线数据链接 |
| 近期安排 | 2027 年 1 月 1 日至 31 日交的稿子和修改稿可以上传，但 2 月 1 日起才分派和送审 |
| 费用 | 查到的页面没有提到投稿费。开放获取自愿选择，$3,940 USD / £2,630 GBP / €3,320 EUR |

上表的稿件类型、审稿、材料和费用出自官方页面，其中一部分只见于 2024 年 3 月的存档，投稿前请到官网再确认；贡献、证据、实验质量和退稿几行主要是本包的归纳。下面与邻近期刊的比较，也是本包的判断：

| 文章的主要贡献 | 更合适的刊 |
|----------------|------------|
| 消费的意义与文化解读，或更宽的消费理论 | Journal of Consumer Research；它也发实验，但还收诠释取向的研究，JCP 没有这个传统 |
| 新的测量、方法或模型 | Journal of Marketing Research、Marketing Science |
| 企业的营销战略和决策 | Journal of Marketing |
| 与消费关系不大的一般心理效应 | Psychological Science 等心理学期刊 |

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Consumer-Psychology-Skills
/plugin install jcp-skills
```

手动使用：先打开 [`skills/jcp-workflow/SKILL.md`](skills/jcp-workflow/SKILL.md)。

## 默认工作流

```text
jcp-workflow → jcp-topic-selection → jcp-theory-development → jcp-literature-positioning → jcp-methods → jcp-data-analysis → jcp-contribution-framing → jcp-tables-figures → jcp-writing-style → jcp-submission → jcp-review-process → jcp-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`jcp-workflow`](skills/jcp-workflow/SKILL.md) | 判断稿子现在卡在哪一步，告诉你接下来用哪个技能 |
| 2 | [`jcp-topic-selection`](skills/jcp-topic-selection/SKILL.md) | 判断贡献是不是消费者的心理过程，决定投 JCP 还是 JCR 等刊，并选好稿件类型 |
| 3 | [`jcp-theory-development`](skills/jcp-theory-development/SKILL.md) | 给出具体的中介过程，推出能让效应消失或反转的调节变量，并排除竞争解释 |
| 4 | [`jcp-literature-positioning`](skills/jcp-literature-positioning/SKILL.md) | 写清楚学界原来认为过程是什么、你改了哪里，并与 JCR、JMR、Psychological Science 分开 |
| 5 | [`jcp-methods`](skills/jcp-methods/SKILL.md) | 设计一组实验：操纵与检验、混淆因素、样本量、预注册，每个实验验证过程的一环 |
| 6 | [`jcp-data-analysis`](skills/jcp-data-analysis/SKILL.md) | 分析效应、中介、调节和有调节的中介，报告效应量、置信区间和全部实验条件 |
| 7 | [`jcp-contribution-framing`](skills/jcp-contribution-framing/SKILL.md) | 把贡献写成“X 影响 Y，因为它改变了 M”，并让主张不超出实验能支持的范围 |
| 8 | [`jcp-tables-figures`](skills/jcp-tables-figures/SKILL.md) | 做条件均值表、中介路径图和带简单效应的交互图，让人看见心理过程 |
| 9 | [`jcp-writing-style`](skills/jcp-writing-style/SKILL.md) | 让引言从心理机制写起，把摘要压到 175 词以内，Research Report 压到 4,000 词以内 |
| 10 | [`jcp-submission`](skills/jcp-submission/SKILL.md) | 投稿前检查：稿件类型与长度、双盲、方法细节附录、数据安排、Research Exchange |
| 11 | [`jcp-review-process`](skills/jcp-review-process/SKILL.md) | 说明初筛和外审怎么走，读懂“过程太薄”这类意见，估计要不要补实验 |
| 12 | [`jcp-rebuttal`](skills/jcp-rebuttal/SKILL.md) | 补做实验后写 R&R 回复信，用新结果说明心理过程已经站住 |

## 资源

- [`resources/README.md`](resources/README.md)：资源目录，说明各文件的用途
- [`resources/official-source-map.md`](resources/official-source-map.md)：查过的官方页面、核验日期、确认的规则，以及仍未确认的事项
- [`resources/external_tools.md`](resources/external_tools.md)：准备稿件时用得上的工具和方法提示
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md)：一段引言改写前后的对照（例子是虚构的）
- [`resources/exemplars/library.md`](resources/exemplars/library.md)：已核对题录的 JCP 论文，按主题排列，引用前请自己读原文
- [`resources/code/`](resources/code/)：双重差分、工具变量、断点回归、DML 等 Stata 和 Python 代码模板；以实验为主的稿件多半用不上

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
