# Journal of Econometrics Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Econometrics Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你为 **Journal of Econometrics（JoE）** 写稿。JoE 是 Elsevier 出版的计量经济学方法期刊，1973 年创刊。它要的是方法上的真进展：新的估计量、检验、识别结果或渐近理论，既有证明，又有蒙特卡洛模拟，还要说得出对经济数据有什么用。它比 Econometric Theory 更看重方法用在哪里；反过来，只有实证发现、方法全是现成的稿子，一般也不收。

官方依据最新核验日期：2026-11-24（编辑部改为一位执行主编 Michael Jansson 加四位共同主编；75 美元投稿费、250 词摘要、单向匿名审稿与投稿入口分流均已复核）；2026-12-28 补充核实：关键词 1–7 个，以及投稿时需提交的声明。来源见 [`resources/official-source-map.md`](resources/official-source-map.md)，包括 ScienceDirect 作者指南、JoE 自己的投稿说明、Editorial Express 修改稿页面，以及当前“新投稿入口与 Editorial Express 说明并存”的矛盾之处。

## 为什么 JoE 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 经济研究中的识别、估计、检验、决策和预测问题，以及计量方法在经济学中的应用 |
| 怎样算对口 | 三个问题都答得上：现有方法在什么数据上失灵；你的方法好在哪里（假设更弱、更有效、检验水平更准、适用面更广）；哪类经济问题用得上 |
| 理论要拿出什么 | 正则条件写明且可以验证，每个定理有完整证明，给出收敛速度和方差的一致估计 |
| 模拟要拿出什么 | 检验要同时报告水平和校正水平后的功效，估计量要报告偏误、均方根误差和覆盖率。要和最接近的方法在同一组设定下比较，还要试厚尾、相依和接近边界的情形 |
| 实证例子的作用 | 用来说明方法改变了什么结论，不是另写一篇应用论文 |
| 投哪一类 | 普通论文，或不到 15 页的短文；专题（Themed Issue）对外征稿，走正常审稿；Annals Issue 和“how to”论文只约稿。2026 年 10 月的网页上有一个因果分析专题（After the Credibility Revolution）在征稿，2027 年 3 月 1 日截止 |
| 审稿 | 单向匿名，稿件不用隐去作者。编辑先筛，合适的通常送至少两位审稿人 |
| 投稿费 | 75 美元，不退，没有学生优惠，欧洲作者另加增值税；隔了一年以上的修改稿要再付一次 |
| 投稿入口 | 官方说法不一致：ScienceDirect 把新稿指向 Editorial Manager，Editorial Express 页面说自己只收修改稿，而期刊自己的网页仍写全部走 Editorial Express。新稿从 ScienceDirect 的投稿链接进入 |
| 格式 | 摘要最多 250 词，关键词 1 到 7 个。新稿交可编辑的 Word 或 LaTeX 源文件；Editorial Express 的修改稿只收 PDF，正文 40 页左右 |
| 声明和数据 | 没有利益冲突也要填 Elsevier 的声明工具，上传生成的 Word 文件；用过 AI 写稿的，在参考文献前说明。期刊鼓励公开数据和代码，本包没有查到强制存档的规定 |
| 和相近期刊的区别 | 证明本身就是贡献的，投 Econometric Theory；只讲透一个关键情形的短文，投 The Econometrics Journal；偏应用统计方法的，看 Journal of Business & Economic Statistics；重在用定量方法回答经济问题的，投 Quantitative Economics |
| 什么稿子会被退 | 应用论文里顺带“我们还提出一个估计量”；旧方法换名字；没有渐近理论或没有模拟；绕开最接近的已有方法；没有经济学动机的纯统计理论 |

投稿费、摘要和审稿方式于 2026-11-24 核对，关键词和声明于 2026-12-28 核对。ScienceDirect 的作者指南打不开原页，是通过搜索引擎显示的内容读到的，投稿前请自己再看一遍。四位共同主编是 Giuseppe Cavaliere、Yanqin Fan、Bo Honoré 和 Viktor Todorov（2026 年 10 月的网页存档）。对理论、模拟和实证例子的要求、什么稿子会被退、与其他期刊的比较，是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
/plugin install joe-skills
/reload-plugins
```

手动使用：先打开 [`skills/joe-workflow/SKILL.md`](skills/joe-workflow/SKILL.md)。

## 默认工作流

```text
joe-workflow → joe-topic-selection → joe-literature-positioning → joe-identification-strategy → joe-data-analysis → joe-contribution-framing → joe-tables-figures → joe-writing-style → joe-replication-and-data-policy → joe-review-process → joe-submission → joe-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`joe-workflow`](skills/joe-workflow/SKILL.md) | 按贡献、文献、理论、模拟、材料、投稿逐关检查，在第一处没过的地方停下，告诉你用哪个技能 |
| 2 | [`joe-topic-selection`](skills/joe-topic-selection/SKILL.md) | 判断题目是真的方法贡献，还是方法现成的应用论文；后者建议改投 |
| 3 | [`joe-literature-positioning`](skills/joe-literature-positioning/SKILL.md) | 找出最接近的估计量或检验，写清比它强在假设、适用面、效率、推断还是计算上 |
| 4 | [`joe-identification-strategy`](skills/joe-identification-strategy/SKILL.md) | 审查假设、识别结果和渐近理论：什么是假设的，什么是证明的，一般到什么程度 |
| 5 | [`joe-data-analysis`](skills/joe-data-analysis/SKILL.md) | 设计模拟，专挑可能失效的情形来试；再选一个看得出新方法好处的实证例子 |
| 6 | [`joe-contribution-framing`](skills/joe-contribution-framing/SKILL.md) | 把“给某个模型造了一个估计量”改写成别人也能用的一般方法，并说明适用范围 |
| 7 | [`joe-tables-figures`](skills/joe-tables-figures/SKILL.md) | 做检验水平、功效和估计量比较的表，画出渐近与有限样本表现的图 |
| 8 | [`joe-writing-style`](skills/joe-writing-style/SKILL.md) | 把摘要压到 250 词以内，引言先讲贡献，让定理和证明读得下去 |
| 9 | [`joe-replication-and-data-policy`](skills/joe-replication-and-data-policy/SKILL.md) | 整理可以重跑的模拟和估计代码，按 Elsevier 的 `[dataset]` 格式引用数据 |
| 10 | [`joe-review-process`](skills/joe-review-process/SKILL.md) | 说明编辑初筛和外审怎样进行、审稿人看什么，帮你在普通投稿和专题之间选 |
| 11 | [`joe-submission`](skills/joe-submission/SKILL.md) | 投稿前核对该走哪个系统、75 美元付费凭证、文件类型、摘要字数和各项声明 |
| 12 | [`joe-rebuttal`](skills/joe-rebuttal/SKILL.md) | 收到意见后补引理、放宽假设、加做模拟，再逐条回复；同时查一下是否要重新付费 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录和使用顺序
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期、互相矛盾的说法和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 做模拟和估计的工具，以及投稿系统一览
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一篇虚构的方法论文，引言改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 六篇本刊真实论文，涉及伪回归、GARCH、动态面板、空间计量等，书目信息已按 DOI 记录核对
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，可用于实证例子；蒙特卡洛程序要自己写

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。本项目与 Elsevier 和 Journal of Econometrics 没有隶属或背书关系。
