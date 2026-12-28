# Econometric Theory Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Econometric Theory Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你为 **Econometric Theory（ET）** 写稿。ET 是 Cambridge University Press 出版的理论计量经济学期刊，由 Peter C. B. Phillips 创办。论文按定理加证明的体例写，贡献就是定理本身：在什么假设下，极限分布是什么，收敛有多快。时间序列与非平稳、高维、非标准推断都是常见题目。模拟和实证例子可以有，但只作说明。只有应用结果、外面套一层理论的稿子，不该投这里。

官方依据最新核验日期：2026-12-28。来源见 [`resources/official-source-map.md`](resources/official-source-map.md)，包括 Cambridge 的作者须知、投稿系统、文章类型、50 页上限、单向匿名审稿、APA 参考文献格式与 2026 年编辑部变化。

## 为什么 ET 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 计量经济学的概率论与统计学基础，用于建模、估计、预测和推断；与大数据、高性能计算、人工智能、随机过程、金融数学有关的理论也欢迎 |
| 怎样算对口 | 能用一句话说出你放宽了哪条假设，或者哪个极限分布以前没人证过。说不出来，多半只是已知定理的推论 |
| “识别”在这里指什么 | 不是找外生冲击，而是假设写得全、站得住，极限理论推得对。审稿人最常挑的毛病，是正则条件太强、没写明，或者偷偷假设了结论 |
| 证明 | 难的那一步要真证，不能一笔带过。主文连同全部证明应尽量自成一体，冗长的推导和辅助引理可以放补充材料 |
| 模拟与实例 | 鼓励，不强制。做模拟就要试接近单位根、弱识别、维数增长这些边界情形，也要写出近似在哪里不准 |
| 文章类型 | 普通论文（Article）最多 50 页，题名页、图表、参考文献和附录都算，超页要事先征得期刊同意。Miscellanea 发只有一两个新点的短文，一般不到 20 页，常在 15 页左右；可以直接投，但不多见，主要用来发修改时大幅压缩的普通论文。ET Interview 只约稿 |
| 审稿 | 单向匿名，审稿人知道作者是谁，稿件不必隐名。修改稿一般 6 个月内交，过了 12 个月按新投稿处理 |
| 格式 | 摘要最多 200 词，题名页列关键词；字号至少 11 磅，行距至少 1.5 倍，页边距至少 1.25 英寸；参考文献用 APA 格式。参考文献之前要有利益冲突声明和资助声明。用 AI 生成文字或图片（包括翻译）、协助分析数据的，要写明工具、版本、日期和用法 |
| 数据和代码 | 没有期刊自己的数据档案库。含模拟或实证的论文要给出代码和数据的公开网址，编委会可以把它列为发表条件 |
| 投稿和费用 | 2026 年 1 月 28 日起，新稿走 ScholarOne，交一个嵌入全部字体的 PDF；以前在 Editorial Express 投过的稿子，修改稿仍走原系统。官网费用页没有列投稿费，开放获取可选，2,610 英镑或 3,655 美元，可能另加税 |
| 和相近期刊的区别 | Journal of Econometrics 更看重方法在应用中的用处；Econometrica 除了理论还要有更广的经济学意义；The Econometrics Journal 篇幅短，而且必须有实证应用；Theoretical Economics 发的是经济理论，不是计量理论 |
| 什么稿子会被退 | 应用论文套一层理论；已知定理换个说法；只有收敛速度、没有极限分布的“新估计量”；关键一步的证明有缺口 |

投稿、篇幅和费用规定于 2026-12-28 核对。2026 年 1 月 1 日起，ET 由三位主编共同负责：Patrik Guggenberger（Pennsylvania State University）、Liangjun Su（清华大学）和 Yixiao Sun（UC San Diego）；Phillips 从 1985 年到 2025 年任主编，现为创刊主编。怎样算对口、什么稿子会被退、与其他期刊的比较，是本包的判断，不是期刊的官方说法。

## 快速开始

```bash
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
/plugin install ectheory-skills
/reload-plugins
```

手动使用：先打开 [`skills/ectheory-workflow/SKILL.md`](skills/ectheory-workflow/SKILL.md)。

## 默认工作流

```text
ectheory-workflow → ectheory-topic-selection → ectheory-literature-positioning → ectheory-identification-strategy → ectheory-contribution-framing → ectheory-data-analysis → ectheory-tables-figures → ectheory-writing-style → ectheory-replication-and-data-policy → ectheory-review-process → ectheory-submission → ectheory-rebuttal
```

顺序有讲究：先把假设和证明做对，再谈表述和格式。

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`ectheory-workflow`](skills/ectheory-workflow/SKILL.md) | 判断卡在假设、证明、模拟还是表述上，告诉你下一步用哪个技能 |
| 2 | [`ectheory-topic-selection`](skills/ectheory-topic-selection/SKILL.md) | 判断结果是不是一般性的基础理论，该写成普通论文还是 Miscellanea，或者该投别处 |
| 3 | [`ectheory-literature-positioning`](skills/ectheory-literature-positioning/SKILL.md) | 找出最接近的已有定理，说清你放宽了哪条假设、推广到什么环境、哪一点以前没有证过 |
| 4 | [`ectheory-identification-strategy`](skills/ectheory-identification-strategy/SKILL.md) | 逐条审查假设是否必要、能否放宽，核对收敛方式、速度和极限分布，并排出证明的步骤 |
| 5 | [`ectheory-contribution-framing`](skills/ectheory-contribution-framing/SKILL.md) | 开头就用文字说清主定理和适用范围，标明哪些已知结果是它的特例 |
| 6 | [`ectheory-data-analysis`](skills/ectheory-data-analysis/SKILL.md) | 设计蒙特卡洛，看有限样本的表现跟不跟得上渐近理论；实证例子只作说明，不喧宾夺主 |
| 7 | [`ectheory-tables-figures`](skills/ectheory-tables-figures/SKILL.md) | 做检验水平、功效和覆盖率的表，画极限行为的图，并符合 ET 的图片格式 |
| 8 | [`ectheory-writing-style`](skills/ectheory-writing-style/SKILL.md) | 理顺证明的写法，统一记号，按 ET 的字号、行距、摘要和 APA 要求排稿 |
| 9 | [`ectheory-replication-and-data-policy`](skills/ectheory-replication-and-data-policy/SKILL.md) | 准备代码和数据的公开网址，并把放不下的证明编成单独的补充材料，与主文同时送审 |
| 10 | [`ectheory-review-process`](skills/ectheory-review-process/SKILL.md) | 模拟逐步核对证明的审稿人，投稿前找出证明缺口和过强的假设 |
| 11 | [`ectheory-submission`](skills/ectheory-submission/SKILL.md) | 上传 ScholarOne 前检查 PDF、50 页上限、摘要、关键词、两项声明和补充材料 |
| 12 | [`ectheory-rebuttal`](skills/ectheory-rebuttal/SKILL.md) | 收到意见后先把数学补对，再逐条回复；不同意时拿反例、推导或文献说话 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录，并说明为什么不附通用的因果推断代码
- [`resources/official-source-map.md`](resources/official-source-map.md) — Cambridge 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 写定理和证明的 LaTeX 工具、渐近理论工具，以及蒙特卡洛和复现的注意事项
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照：原稿把结果埋在后面，改稿开头就讲定理
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，多与单整、协整和稳健推断有关，书目信息已按 DOI 记录核对

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
