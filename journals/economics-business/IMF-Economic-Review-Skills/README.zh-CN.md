# IMF Economic Review Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="IMF Economic Review Skills 封面"></p>

[English](README.md) | 简体中文

这里的 12 个技能（agent skills）用来准备投给 **IMF Economic Review（IMFER）** 的稿子。它是国际货币基金组织的官方研究期刊，前身是 *IMF Staff Papers*，由 Palgrave Macmillan / Springer Nature 出版，外部学者也可以投。它发开放经济宏观的文章，分析要严谨，又偏重实证：汇率、资本流动、主权债务、金融危机、跨国溢出。写稿时要想着两种读者：一种细查识别策略，另一种想知道结论能帮一国当局做什么决定。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么要为 IMFER 单独准备

| 方面 | 具体情况 |
|------|----------|
| 选题 | 总得有东西跨过国境：资金、价格、政策溢出或危机传染。从金融、贸易、政治经济学、劳动、经济史、发展切入都欢迎，但落脚点是开放经济宏观 |
| 政策含义 | 说得出文章能帮哪一个决定：资本流动管理、债务重组、外汇干预，还是基金组织的贷款条件。结论只说到证据撑得住的地方，“资本管制是最优的”这种话会被认为说过了头 |
| 跨国面板 | 写明用了哪些国家、哪些年份。最先被问的是去掉某个大国后结果还在不在，所以把逐一剔除国家的结果放进正文 |
| 识别 | 要和全球金融周期分得开；危机越重越可能管制资本或向基金组织求援，这层内生性要正面处理。各国误差彼此相关，国家数又少，标准误也要相应调整 |
| 模型 | 说清楚每个参数是校准的、估计的，还是自由设定的；福利数字要给范围，并说明政策变了参数为什么不变 |
| 常见的退稿 | 封闭经济或只谈美国国内的宏观；只讲关税、引力模型的贸易文章；推不出一般结论的单国研究；计量方法文章，国际宏观应用只是陪衬 |
| 审稿方式 | 双盲。正文和图表文件里出现作者信息，会退回来改。主页 2026-03-13 快照给出的投稿到首次决定的中位时间是 21 天 |
| 稿件格式 | 作者指南没有规定页数、字数和摘要长度，也不要求关键词。摘要用斜体，后面接 JEL 分类号；用美式拼写，体例大体依 Chicago Manual of Style。联系方式和作者简介（每人最多 80 词）另放一个文件 |
| LaTeX 稿 | 期刊更希望收 Word。用 LaTeX 就交 PDF，再附源文件压缩包；只交 PDF，送审前就会退回 |
| 数据与代码 | 投稿时就要交数据可得性声明，一句话也行。录用后、发表前把数据、代码和 PDF 说明文件存进公开存储库，如 Harvard Dataverse、Open ICPSR 或 Zenodo；政策里还列着 OSF，但它从 2026 年 11 月 16 日起不接受新项目。数据不能公开的，投稿时告诉主编，程序仍然要交 |
| 费用 | 不收投稿费。期刊按订阅模式出版，主页没有列开放获取费 |

上表的审稿、格式、数据和费用出自期刊官方页面（读的是 2025 年 12 月和 2026 年 3 月的存档），从“选题”到“常见的退稿”这几行主要是本包的归纳。下面与邻近期刊的比较，也是本包的判断：

| 期刊 | 它的重心 | IMFER 的不同 |
|------|----------|--------------|
| Journal of International Economics | 国际贸易和国际金融，方法前沿，较少谈政策 | 政策含义要摆在前面 |
| Journal of International Money and Finance（JIMF） | 开放经济的货币与金融，范围宽，门槛低一些 | 更挑稿，也更看重政策 |
| Journal of Money, Credit and Banking（JMCB） | 货币经济学，常以封闭经济为对象 | 必须有国际或开放经济这一层 |
| Economic Policy | 偏欧洲的政策经济学，只发约稿 | 接受自由投稿，读者是全球的国际机构和央行 |
| AEJ: Macroeconomics | 一般宏观，只谈美国的题目也常见 | 要有国际维度，还要有政策用处 |

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/IMF-Economic-Review-Skills
/plugin install imf-economic-review-skills
```

手动使用：先打开 [`skills/imfer-workflow/SKILL.md`](skills/imfer-workflow/SKILL.md)。

## 默认工作流

```text
imfer-workflow → imfer-topic-selection → imfer-literature-positioning → imfer-identification → imfer-theory-model → imfer-robustness → imfer-tables-figures → imfer-writing-style → imfer-replication-package → imfer-referee-strategy → imfer-submission → imfer-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`imfer-workflow`](skills/imfer-workflow/SKILL.md) | 判断稿子现在卡在哪一步，告诉你接下来用哪个技能 |
| 2 | [`imfer-topic-selection`](skills/imfer-topic-selection/SKILL.md) | 检查题目有没有跨国的一面、能帮上哪个政策决定，不合适就建议改投 |
| 3 | [`imfer-literature-positioning`](skills/imfer-literature-positioning/SKILL.md) | 对照最接近的两三篇论文，用一句话写清楚多出来的贡献，并与 JIE、JIMF 分开 |
| 4 | [`imfer-identification`](skills/imfer-identification/SKILL.md) | 检查跨国面板、高频政策冲击、危机事件研究或结构模型的识别，处理全球金融周期和政策内生性 |
| 5 | [`imfer-theory-model`](skills/imfer-theory-model/SKILL.md) | 决定开放经济模型放多重，把参数对上数据，给出当局用得上的反事实结果 |
| 6 | [`imfer-robustness`](skills/imfer-robustness/SKILL.md) | 逐一剔除国家、避开危机时段、换口径、换标准误，看主要估计稳不稳 |
| 7 | [`imfer-tables-figures`](skills/imfer-tables-figures/SKILL.md) | 让读者一眼看到国家与年份范围、置信区间，以及以 GDP 占比或基点表示的效应大小 |
| 8 | [`imfer-writing-style`](skills/imfer-writing-style/SKILL.md) | 改引言和斜体摘要，第一页就给出问题、答案和政策含义，但不把话说过头 |
| 9 | [`imfer-replication-package`](skills/imfer-replication-package/SKILL.md) | 整理数据、代码和 PDF 说明文件，记下每个序列的来源和版本，写明受限数据怎样申请 |
| 10 | [`imfer-referee-strategy`](skills/imfer-referee-strategy/SKILL.md) | 投稿前预想学术型和政策型审稿人各会问什么，把关键检验先放进正文 |
| 11 | [`imfer-submission`](skills/imfer-submission/SKILL.md) | 投稿前检查：双盲、斜体摘要与 JEL、作者信息单独成文、LaTeX 源文件、数据声明 |
| 12 | [`imfer-rebuttal`](skills/imfer-rebuttal/SKILL.md) | 收到 R&R 后按编辑的轻重次序定修改方案，识别和政策两类意见都要答到 |

## 资源

- [`resources/README.md`](resources/README.md)：资源目录，说明各文件的用途
- [`resources/official-source-map.md`](resources/official-source-map.md)：查过的官方页面、核验日期、确认的规则，以及仍未确认的事项
- [`resources/external_tools.md`](resources/external_tools.md)：准备稿件时用得上的工具和方法提示
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md)：一段引言改写前后的对照（例子是虚构的）
- [`resources/exemplars/library.md`](resources/exemplars/library.md)：五篇已核对题录的 IMFER 论文，按主题排列，引用前请自己读原文
- [`resources/code/`](resources/code/)：双重差分、工具变量、断点回归、DML 等 Stata 和 Python 代码模板，可用于跨国面板等实证部分

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
