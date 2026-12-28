# Quantitative Economics Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Quantitative Economics Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你为 **Quantitative Economics（QE）** 写稿。QE 是计量经济学会（Econometric Society）办的综合性期刊，开放获取，和 Econometrica、Theoretical Economics 是姊妹刊。它要的是用过硬的定量方法回答一个具体的经济问题，因果实证、结构估计与计算、实验、模拟都可以。最好的稿子会给出一个学界原来没有的数：一个反事实结果、一个福利数字，或者一个过去只能假设、现在估出来的参数。投稿规矩也和多数期刊不同：作者里要有学会会员，稿件在审稿期间必须公开挂网。

官方依据核验日期：2026-06-20（投稿、编辑流程与编委会页已于 2026-11-24 复核）。来源见 [`resources/official-source-map.md`](resources/official-source-map.md)，包括 QE 的投稿说明、编辑流程、发表准备说明、学会的数据和代码政策，以及 Wiley 的期刊信息。

## 为什么 QE 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 理论、数据和计算结合，用来回答经济问题的论文；也欢迎用到统计和机器学习的研究 |
| 和相近期刊的区别 | 看摘要第一句最想说什么。想说一个数量结论，投 QE；想说一个新估计量或定理，投 Econometrica；只有模型和证明、没有数字，投 Theoretical Economics；答案只有一个小领域关心，投那个领域的期刊 |
| 结构模型要拿出什么 | 说清数据里的哪个特征识别哪个参数，报告未用于估计的矩拟合得怎样，用蒙特卡洛说明程序找得回真值。“估计收敛了”不算识别 |
| 因果实证要拿出什么 | 分批处理的 DID 要用允许处理效应异质的新估计量，弱工具变量要用稳健推断；效应大小还要能换成有经济含义的量 |
| 实验要拿出什么 | 投稿时就交实验说明或问卷。用自己收集数据的研究要有预注册，另交一个文件；2026 年 1 月 1 日之前已开始收数据的不要求 |
| 投稿门槛 | 至少一位作者是计量经济学会会员。投稿费普通会员 100 美元、学生会员 50 美元，直接退稿不退费；低收入国家作者可免，但免费和学生价都要求全部作者符合条件 |
| 审稿 | 由主编和共同主编处理，可以不送外审就退稿；完整审稿的目标是四到五个月，修改期限一般 12 个月。审稿期间稿件要挂在公开网站上（主编可以破例），审稿人查得到作者是谁 |
| 从 Econometrica 转来 | 被 Econometrica 拒过、又有审稿报告的，可以连同决定信和报告一起转来，免投稿费。要附信说明稿子改了什么、怎样回应原来的意见；QE 独立作决定。没有审稿报告的直接退稿不能转 |
| 格式 | 摘要最多 150 词，图表放在正文相应位置，补充附录最多 25 页且不能放关键结果的证明。不许用星号或粗体标显著性，要报告标准误和置信集 |
| 数据和代码 | 附条件录用后，一个月内把材料交学会的数据编辑，复现检查通过才正式录用。数据有限制的，初次投稿时就申请豁免，录用后再提来不及 |
| 发表费用 | 按页收，目前每页 24 美元（2026 年 1 月 1 日及以后投的稿），学生作者减半，低收入和中低收入国家的作者、没有科研经费的作者可申请减免 |
| 什么稿子会被退 | 新估计量配一个摆样子的应用；换批数据重估老模型，没有新数字；问题只有一个小领域关心；数据锁得太死、别人无法复现 |

费用、审稿和格式规定于 2026-11-24 逐页核对，转稿、实验和数据编辑的规定于 2026-12-28 又读了一遍。主编是 Bernard Salanié（Columbia University）。对结构模型和因果实证的要求、什么稿子会被退、投 QE 还是投别的期刊，是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
/plugin install qe-skills
/reload-plugins
```

手动使用：先打开 [`skills/qe-workflow/SKILL.md`](skills/qe-workflow/SKILL.md)。

## 默认工作流

```text
qe-workflow → qe-topic-selection → qe-literature-positioning → qe-contribution-framing → qe-identification-strategy → qe-data-analysis → qe-tables-figures → qe-writing-style → qe-replication-and-data-policy → qe-review-process → qe-submission → qe-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`qe-workflow`](skills/qe-workflow/SKILL.md) | 按稿子类型（结构与计算、因果实证、实验、模拟测量）判断卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`qe-topic-selection`](skills/qe-topic-selection/SKILL.md) | 判断题目该投 QE、Econometrica、Theoretical Economics 还是专业领域期刊，并把经济问题收紧成一句外行也关心的话 |
| 3 | [`qe-literature-positioning`](skills/qe-literature-positioning/SKILL.md) | 说清以前哪个数不知道、或只能假设，本文比最接近的那篇多做了哪一步 |
| 4 | [`qe-contribution-framing`](skills/qe-contribution-framing/SKILL.md) | 把贡献写成一句数量结论，而不是“我们建了一个模型”，并划清它不能说明什么 |
| 5 | [`qe-identification-strategy`](skills/qe-identification-strategy/SKILL.md) | 检查识别：结构模型看矩和参数的对应，实证看设计，实验看估计目标和预注册 |
| 6 | [`qe-data-analysis`](skills/qe-data-analysis/SKILL.md) | 做估计、构造矩、处理数据并检查数值精度，让结果站得住，也能被数据编辑复现 |
| 7 | [`qe-tables-figures`](skills/qe-tables-figures/SKILL.md) | 按 QE 的规定改图表：去掉显著性星号和粗体，报告标准误，图表放进正文 |
| 8 | [`qe-writing-style`](skills/qe-writing-style/SKILL.md) | 改摘要和引言，让不做这个领域的经济学者也看得出方法带来了什么结论 |
| 9 | [`qe-replication-and-data-policy`](skills/qe-replication-and-data-policy/SKILL.md) | 按计量经济学会的政策整理原始数据、代码和 README，并准备数据豁免申请 |
| 10 | [`qe-review-process`](skills/qe-review-process/SKILL.md) | 解释直接退稿、外审、修改和数据编辑复现各要多久，并判断要不要从 Econometrica 转稿 |
| 11 | [`qe-submission`](skills/qe-submission/SKILL.md) | 投稿前逐项检查：会员资格、投稿费、PDF 格式、公开挂网的链接、利益披露 |
| 12 | [`qe-rebuttal`](skills/qe-rebuttal/SKILL.md) | 收到 R&R 后，按共同主编来信排出轻重，先补估计和检验，再逐条写回复 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录和使用顺序
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 公开微观与宏观数据、实验预注册平台、估计和计算软件
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照，从问题、方法写到带标准误的主要估计
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 六篇本刊真实论文，按方法和题目排列，书目信息已按 DOI 记录核对
- [`resources/code/`](resources/code/) — 因果实证用的 Stata 和 Python 代码：DID、IV、RDD、DML；不含结构模型的估计代码

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
