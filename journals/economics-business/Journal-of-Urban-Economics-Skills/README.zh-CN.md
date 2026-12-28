# Journal of Urban Economics Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Urban Economics Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你给 **Journal of Urban Economics（JUE）** 投稿。这本期刊登城市经济学论文：集聚、住房供给、土地利用与分区管制、通勤与交通、地方公共财政、居民和企业的选址、区位导向性政策。它看重的是空间本身起什么作用，不是数据里有没有城市代码。一个简单的检验：把摘要里跟空间有关的词全划掉，剩下的话如果仍然讲得通，这篇就不像 JUE 的论文。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 JUE 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 要过的三关 | 一是机制：说得出结果由哪个空间机制产生，比如资本化、集聚溢出、居民分选（sorting）、拥堵或市场可达性。二是均衡：人和企业会搬家，估计结果要说明搬家之后意味着什么。三是增量：只说“某因素影响房价”不够，要有新机制、新设计、新的地理数据或对政策有用的量级 |
| 识别要防什么 | 三个老问题。一是分选：房价涨了，也许是富人搬了进来，不是政策起了作用。二是溢出：政策把需求挤到对照区，对照组就不干净了。三是空间相关：标准误没有考虑相邻地区彼此相关，精度就被夸大。不管用边界断点、Bartik（移动份额）工具变量还是区位导向性政策的 DID，都要正面回答 |
| 图表 | 最好有一张地图，画出识别用的那条边界、那条线路或那种暴露程度，而不只是把原始数据涂上颜色。旁边配断点图或事件研究图 |
| 审稿 | 单盲，标题页必须写作者姓名和单位，不写会退回。编辑可以不送审直接退稿；送审的话至少两位审稿人 |
| 费用 | 投稿费每篇新投稿 100 美元，全日制学生 50 美元，不退；欧洲作者另加增值税，部分低收入国家的作者可能免交。付了费才开始处理。受邀修改后再投不收。选开放获取另付 4,500 美元，不含税 |
| 格式 | 摘要不超过 250 词，英文关键词 1 到 7 个。利益冲突要用 Elsevier 的声明工具填写，没有冲突也要填；还要交 CRediT 作者贡献；写作中用了生成式 AI 的，在参考文献之前声明。是否还要 JEL 分类号：待核实 |
| 复现材料 | 强制。论文录用后、发表前，要把数据、代码和说明文件存进 Mendeley Data 或 ICPSR 这类数据仓库，放在作者个人网站上不算。数据不能公开的，只能在首次投稿的投稿信里申请豁免，过后不受理；编辑也可能因此不审这篇稿子 |
| 短文通道 | JUE Insight：正文加脚注不超过 6,000 词，图表不超过 5 个；少一个图表可多写 200 词，没有图表最多 7,000 词。标题以 “JUE Insight:” 开头，字数写进投稿信。审稿标准和长文一样。适合只有一个干净发现、不需要完整模型的论文 |
| 带着旧审稿意见来投 | 被名单上的综合性期刊或 AEJ 系列期刊退过的稿件，可以附上当时的全部来往信件，合成一个 PDF 当投稿信上传。漏掉任何一份就会被退稿 |
| 和相近期刊的区别 | 重点在税收或支出制度的设计，投 Journal of Public Economics；讲产业集群或演化经济地理，投 Journal of Economic Geography；贡献主要在区域科学或空间计量方法，投 Regional Science and Urban Economics；因果设计干净、城市只是场景，投 AEJ: Applied Economics |
| 什么稿子会被退 | 劳动或金融问题，只不过按城市汇总了数据；以“首次研究某城市”为贡献；用跨地区 OLS 讲因果；把边界附近的局部效应说成全市效应 |

以上规定于 2026-12-27 核对，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。现行投稿指南的网页当天无法直接打开，部分内容是从搜索结果和存档里读到的，付费投稿前请再看一遍原网页。论文写法上的要求、期刊之间的比较和退稿原因是本包的归纳，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Urban-Economics-Skills
/plugin install jue-skills
```

手动使用：先打开 [`skills/jue-workflow/SKILL.md`](skills/jue-workflow/SKILL.md)。

## 默认工作流

```text
jue-workflow → jue-topic-selection → jue-literature-positioning → jue-identification → jue-theory-model → jue-robustness → jue-tables-figures → jue-writing-style → jue-replication-package → jue-referee-strategy → jue-submission → jue-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|------|------|
| 1 | [`jue-workflow`](skills/jue-workflow/SKILL.md) | 先看论文属于住房、集聚、地方政策、邻里效应还是量化空间模型，再判断卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`jue-topic-selection`](skills/jue-topic-selection/SKILL.md) | 用机制、均衡、增量三关判断题目是不是城市经济学，并决定写完整论文还是走 JUE Insight |
| 3 | [`jue-literature-positioning`](skills/jue-literature-positioning/SKILL.md) | 说清论文推进的是哪一支文献（集聚、住房供给、空间均衡、邻里效应、地方公共财政等），比最接近的两三篇多了什么 |
| 4 | [`jue-identification`](skills/jue-identification/SKILL.md) | 检查空间识别设计：边界断点、Bartik 工具变量、历史或地理工具变量、区位导向性政策 DID、搬迁实验，逐一应对分选、溢出和空间相关 |
| 5 | [`jue-theory-model`](skills/jue-theory-model/SKILL.md) | 决定论文需要多少模型：几条空间均衡条件，还是完整的量化空间模型；并说明好处最后落到地价、工资还是企业 |
| 6 | [`jue-robustness`](skills/jue-robustness/SKILL.md) | 换空间单元、缓冲区半径、固定效应层级和空间标准误的距离截断，看估计值本身稳不稳，再做安慰剂检验 |
| 7 | [`jue-tables-figures`](skills/jue-tables-figures/SKILL.md) | 画出识别所用的地理变异，配断点图或事件研究图；主表先给核心系数，注明空间标准误的算法 |
| 8 | [`jue-writing-style`](skills/jue-writing-style/SKILL.md) | 改引言和摘要：先讲空间问题和机制，早点给出好懂的量级，不把局部估计写成全市结论 |
| 9 | [`jue-replication-package`](skills/jue-replication-package/SKILL.md) | 按 JUE 的强制规定整理数据、代码和说明文件，记下地理编码工具和边界图层的版本，处理涉密数据的豁免申请 |
| 10 | [`jue-referee-strategy`](skills/jue-referee-strategy/SKILL.md) | 投稿前按两类审稿人的眼光挑毛病：一类只看识别牢不牢，一类只看机制和量级对城市有没有意义 |
| 11 | [`jue-submission`](skills/jue-submission/SKILL.md) | 投稿前逐项检查：投稿费、标题页署名、摘要和关键词、各项声明、JUE Insight 的格式，以及投稿信里的数据豁免申请 |
| 12 | [`jue-rebuttal`](skills/jue-rebuttal/SKILL.md) | 收到修改意见后先处理编辑点名的空间识别问题，再决定哪些补做、哪些拿证据反驳、哪些婉拒 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 复现、数据说明和图表核对用的工具清单
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，有交错 DID、工具变量、断点回归和 DML；地图、空间标准误和量化空间模型要自己另写

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
