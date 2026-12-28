# Journal of Risk and Uncertainty Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Risk and Uncertainty Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你给 **Journal of Risk and Uncertainty（JRU）** 投稿。这本期刊专登一类问题：人在风险和不确定性下怎样做决定，这种偏好又该怎样测准。期望效用理论和它的替代理论、风险态度和模糊态度的测量、统计生命价值（VSL）、保险需求，都在它的范围里，理论、实验和实证论文都收。只是背景里带点风险的论文，不适合投这里。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 JRU 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 决策理论、风险选择的实验、现实中的冒险行为、行为选择模型、风险与公共政策。也欢迎综述 |
| 明确不登什么 | 期刊的范围页写明不发四类稿件：金融和行为金融研究、博弈论、短文（note），以及把李克特量表当基数用的论文 |
| 结论要落在哪里 | 落在一个风险或不确定性的参数或函数上，比如效用曲率、概率加权、模糊态度、VSL、保险需求弹性。“小企业买保险太少”是市场现象；“买得少是因为模糊厌恶，不是因为低估了灾害概率”才是 JRU 的问题 |
| 理论稿的要求 | 说清模型预测哪种选择、排除哪种选择。什么数据都能拟合的模型等于没有解释；参照点要事先定好，不能事后凑 |
| 实验稿的要求 | 说明测量办法为什么能让被试说真话，靠的是什么假设；还要把效用曲率和概率加权分开。只用一张价格列表（如 Holt–Laury）得出的“风险厌恶系数”分不开这两样 |
| 实证稿的要求 | 把偏好同信念、同流动性约束分开。用工资和死亡风险估 VSL，要处理工人自己选择高风险工作的问题，并拿结果同已有的元分析比较 |
| 审稿 | 单盲：审稿人知道作者是谁，稿件不用匿名。引言要让其他学科的内行也看得懂。期刊主页给出的投稿到首次决定的中位时间是 32 天（2026 年 10 月的网页存档） |
| 篇幅和格式 | 全文不超过 40 页，注释、参考文献、表格和图表说明都算在内；超过 50 页不送审，直接退稿。摘要 150 到 250 词，关键词 4 到 6 个，要给 JEL 分类号。用 Word 投稿，数学内容多的可以用 LaTeX |
| 必交的声明 | 数据可得性声明，以及 “Statements and Declarations” 一节里的利益冲突声明；缺相关声明的稿件会退回 |
| 费用 | 不收投稿费。走订阅出版不花钱；选开放获取要付 2,290 英镑、3,190 美元或 2,590 欧元 |
| 和相近期刊的区别 | 把风险任务换成别的实验任务，贡献照样成立，说明贡献在实验方法，投 Experimental Economics；几个行为发现放在一起、没有统一的决策理论主张，投 Journal of Economic Behavior and Organization；主角是博弈或均衡，投 Games and Economic Behavior（投之前先看清现在由谁处理稿件）；给管理者做决策工具，投 Management Science；只有公理推导、没有可以检验的含义，投 Theory and Decision |
| 什么稿子会被退 | 给普通的行为异象贴上“风险”二字；以“首次在某国研究”为贡献；研究模糊态度却只同风险模型对话；只换一种函数形式，结果就变 |

以上规定于 2026-12-27 核对，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。当天出版社网站打不开，投稿指南全文读的是 2025 年 10 月的存档，开放获取价格来自搜索结果，投稿前请打开原网页再看一遍。论文写法上的要求、期刊之间的比较和退稿原因是本包的归纳，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Risk-and-Uncertainty-Skills
/plugin install jru-skills
```

手动使用：先打开 [`skills/jru-workflow/SKILL.md`](skills/jru-workflow/SKILL.md)。

## 默认工作流

```text
jru-workflow → jru-topic-selection → jru-literature-positioning → jru-theory-model → jru-identification → jru-robustness → jru-tables-figures → jru-writing-style → jru-replication-package → jru-referee-strategy → jru-submission → jru-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|------|------|
| 1 | [`jru-workflow`](skills/jru-workflow/SKILL.md) | 先看论文属于理论、实验、实证还是测量方法比较，再判断卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`jru-topic-selection`](skills/jru-topic-selection/SKILL.md) | 判断论文是不是在讲一个风险或不确定性的参数；不是的话，帮你改问法，或建议改投哪本期刊 |
| 3 | [`jru-literature-positioning`](skills/jru-literature-positioning/SKILL.md) | 说清论文接的是哪一支文献：期望效用之争、非期望效用、模糊、偏好测量、VSL 还是保险，并写明比最接近的两三篇多了什么 |
| 4 | [`jru-identification`](skills/jru-identification/SKILL.md) | 检查选择数据能不能推出你要的参数：实验看激励是否相容，实证看靠什么变异，偏好和信念有没有分开 |
| 5 | [`jru-theory-model`](skills/jru-theory-model/SKILL.md) | 把公理、函数形式和行为含义对上，写明模型预测什么选择、排除什么选择 |
| 6 | [`jru-robustness`](skills/jru-robustness/SKILL.md) | 按威胁安排检验：换函数形式、换测量工具、换报酬高低、允许人群异质、校正多重检验，看参数稳不稳 |
| 7 | [`jru-tables-figures`](skills/jru-tables-figures/SKILL.md) | 把概率加权函数、价值函数或模糊溢价画出来，配上期望效用基准线和置信区间，不让读者只看一表星号 |
| 8 | [`jru-writing-style`](skills/jru-writing-style/SKILL.md) | 改摘要和引言：开头讲决策上的难题，早早给出参数大小和精度，并分清风险与模糊、风险厌恶与损失厌恶 |
| 9 | [`jru-replication-package`](skills/jru-replication-package/SKILL.md) | 整理实验说明、决策界面、报酬规则、z-Tree 或 oTree 程序、随机种子和分析代码，并写数据可得性声明 |
| 10 | [`jru-referee-strategy`](skills/jru-referee-strategy/SKILL.md) | 投稿前分别站在决策理论家、实验学者、VSL 实证学者和期望效用支持者的立场挑毛病，把关键证据挪进正文 |
| 11 | [`jru-submission`](skills/jru-submission/SKILL.md) | 投稿前逐项检查：40 页上限、摘要和关键词、JEL 分类号、各项声明、可编辑源文件，以及投稿信里为什么选 JRU |
| 12 | [`jru-rebuttal`](skills/jru-rebuttal/SKILL.md) | 收到修改意见后先处理动摇核心参数的意见，补做分析并如实报告参数变了多少，再逐条回复 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 复现、数据说明和图表核对用的工具清单
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，适合分析观察数据；里面没有风险偏好的实验测量程序，也没有结构估计代码

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
