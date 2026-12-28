# The Journal of Law and Economics Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="The Journal of Law and Economics Skills 封面"></p>

[English](README.md) | 简体中文

面向 **The Journal of Law and Economics（JLE）** 投稿的 12 个 agent skills。JLE 1958 年创刊，由芝加哥大学出版社出版，芝大布斯商学院和法学院共同支持，科斯的《社会成本问题》就发在这里。它用价格理论看法律：一条规则改变了谁的行为，价格、诉讼、犯罪或竞争因此变了多少。反垄断、管制、犯罪与威慑、产权与合同、公司与证券法、诉讼、知识产权都是它的常见题目。这套技能帮你把规则写准确，把因果识别做扎实，再按 JLE 的规矩投稿和返修。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么要为 JLE 单独做一套技能？

JLE 的审稿人是懂法律制度的经济学家。他们通常先看你有没有把规则写对，再看计量。

| 看哪一点 | JLE 的情况 |
|----------|------------|
| 研究对象 | 一条真实的法律、管制或执法安排，而且文章离了它就不成立。要写明约束谁、哪天起生效、谁被豁免、没有这条规则时会怎样 |
| 实证的要求 | 各州先后立法的，只交双向固定效应（TWFE）的结果不够。处理时点按规则生效日算，不按签署日。对照州如果同期也改了法，要查出来并剔除。靠法官分案的要做平衡性检验，靠管制门槛的要查有没有人为操纵，反垄断执法事件要有干净的对照市场 |
| 推断 | 法律变化多在州或辖区一级，聚类数常常很少。这时要报告 wild cluster bootstrap 或随机化推断；改按企业或案件聚类只会让标准误显得更小 |
| 理论的要求 | 理论文章也收，但刑罚、责任标准、执法概率要写进模型本身。贝克尔、科斯、斯蒂格勒和佩尔兹曼是起点，重推一遍不算贡献 |
| 与 Journal of Legal Studies 的区别 | 两刊同属芝加哥大学出版社。以法理或规范论证为主、数据只是点缀的，更适合那边；这里要的是规则的经济后果 |
| 与 JLEO 的区别 | 那边问治理结构和政治制度为什么是这个样子；这边问规则对行为和市场有什么影响 |
| 与其他邻刊的区别 | 扎实但推进不大的法经济学文章，American Law and Economics Review 更合适；读者不关心那条法律也会引用的，应去公共、劳动或产业组织的专业期刊，如 Journal of Public Economics |
| 容易被退的稿子 | 套了法律名目的一般应用微观文章；有一批法院数据却没有问题；把没有约束力的规则当成有约束力；用新数据重做一遍贝克尔 |
| 审稿 | 单向匿名：标题页写全部作者的姓名、邮箱和单位，不要匿名。投稿信会并入审稿人看到的 PDF，别在里面推荐审稿人；要推荐，至少 5 位，否则不予考虑 |
| 费用与声明 | 2026 年 5 月 1 日起每篇收 100 美元，不退，付款后才开始审。每位合作者都要交一份 JLE 专用的利益披露表，没有可披露的也要交，修改稿还要再交；缺表不审。大语言模型实质参与了写作或编程的，要在致谢脚注里说明，并在正文或附录里写清细节 |
| 格式 | 摘要严格限 150 词。投稿时引文格式不限，录用后改芝加哥作者—年份制。表中星号与常见写法不同：`+ P < .10`，`* P < .05`，`** P < .01`（据 2024 年 12 月的存档页）。官方说明没有写篇幅上限 |
| 数据 | 录用后、发表前要交数据、程序和计算说明，由本刊网站公开。用专有数据的，投稿时在投稿信里说明 |

对证据的要求、与邻刊的区别、哪些稿子容易被退，是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Law-and-Economics-Skills
/plugin install jle-skills
```

手动使用：先打开 [`skills/jle-workflow/SKILL.md`](skills/jle-workflow/SKILL.md)。

## 默认工作流

```text
jle-workflow → jle-topic-selection → jle-literature-positioning → jle-identification → jle-theory-model → jle-robustness → jle-tables-figures → jle-writing-style → jle-replication-package → jle-referee-strategy → jle-submission → jle-rebuttal
```

## 技能列表

| # | Skill | 作用 |
|---|-------|------|
| 1 | [`jle-workflow`](skills/jle-workflow/SKILL.md) | 分清是法律变动、法官分案、管制门槛、反垄断事件还是规则模型，找出最先要补的一步，转到对应的技能 |
| 2 | [`jle-topic-selection`](skills/jle-topic-selection/SKILL.md) | 判断题目该投 JLE，还是 Journal of Legal Studies、JLEO 或 American Law and Economics Review，并把要研究的规则和结果写成一句话 |
| 3 | [`jle-literature-positioning`](skills/jle-literature-positioning/SKILL.md) | 找出最近的三篇文章，说清比它们和贝克尔、科斯等经典多了什么 |
| 4 | [`jle-identification`](skills/jle-identification/SKILL.md) | 检查法律变动的 DID、法官分案、管制门槛断点和反垄断事件研究是否站得住 |
| 5 | [`jle-theory-model`](skills/jle-theory-model/SKILL.md) | 为规则配一个够用的模型：威慑、责任、合同或管制，用来解释系数或给出预测 |
| 6 | [`jle-robustness`](skills/jle-robustness/SKILL.md) | 换处理日期、换对照辖区、做安慰剂检验和少聚类推断，看估计值稳不稳 |
| 7 | [`jle-tables-figures`](skills/jle-tables-figures/SKILL.md) | 让规则的效果在一张图或一张表里就能看到，并符合芝加哥大学出版社的体例 |
| 8 | [`jle-writing-style`](skills/jle-writing-style/SKILL.md) | 改引言、摘要和制度背景一节，让不懂这门法律的经济学家第一段就看明白 |
| 9 | [`jle-replication-package`](skills/jle-replication-package/SKILL.md) | 按本刊数据政策准备数据、程序和说明文件，安排好密封卷宗等受限数据 |
| 10 | [`jle-referee-strategy`](skills/jle-referee-strategy/SKILL.md) | 预想懂法律制度的审稿人会问什么：规则写对没有，何时真正生效，对照州干不干净；也提醒你他们看得到作者名字 |
| 11 | [`jle-submission`](skills/jle-submission/SKILL.md) | 上传 Editorial Manager 前核对标题页、100 美元费用、摘要字数和每人一份的披露表 |
| 12 | [`jle-rebuttal`](skills/jle-rebuttal/SKILL.md) | 收到修改通知后，先处理编辑看重的制度和识别问题，再逐条回复 |

## 资源

- [`resources/README.md`](resources/README.md) — 资源目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 投稿规则的官方出处、核验日期和尚未查实的事项
- [`resources/external_tools.md`](resources/external_tools.md) — 写作和复现时用得上的工具清单
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 引言改写前后对照（虚构例子）
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 本刊真实论文，如科斯（1960）和 Peltzman（1976），书目信息已核对
- [`resources/code/`](resources/code/) — Stata 与 Python 实证代码模板，含交错 DID、IV、断点回归和少聚类推断；纯理论稿用不上

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
