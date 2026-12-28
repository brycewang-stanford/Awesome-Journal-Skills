# INFORMS Journal on Computing Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="INFORMS Journal on Computing Skills 封面"></p>

[English](README.md) | 简体中文

这里的 12 个技能（agent skills）用来准备投给 **INFORMS Journal on Computing（IJOC）** 的稿子。IJOC 是 INFORMS 办的运筹学与计算机科学交叉期刊，发算法、优化、仿真、面向运筹问题的机器学习和软件工具。它要的新东西在计算上：能解更大的问题、界更紧、同样时间里解得更好。拿现成求解器解一个实际问题，应用再重要，一般也不适合这里。

**官方依据核验日期：2026-12-27**（依据官方页面的存档快照与搜索渲染；投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么要为 IJOC 单独准备

| 方面 | 具体情况 |
|------|----------|
| 贡献 | 把应用背景拿掉，文章在算法、建模或计算方法上还剩下什么新东西？剩不下，就不适合这里 |
| 算例 | 尽量用公开的标准算例，输掉的、超时的也要报告。自己生成的算例要交代生成器、参数范围和随机种子 |
| 比较对象 | 和目前最好的方法、当前版本的求解器比，不和教科书算法比。双方的调参预算要一样，而且不能在测试算例上调参 |
| 报告结果 | 写明硬件、线程数和时间上限；随机算法跑多个种子并报告离散程度；用性能曲线（performance profile）和配对非参数检验，不要只说“最快” |
| 理论部分 | 精确算法要证明割平面或列生成有效、算法会终止；启发式要给伪代码；学习出来的策略要说明怎样保证解可行 |
| 常见的退稿 | 用 CPLEX 之类的现成求解器解一个应用问题；说“更快”，却不说在哪些算例上、比谁快；领域按应用场景选，和方法对不上 |
| 代码与数据 | 以计算实验为主要贡献的论文，公开软件和复现说明是最终录用的条件，存放在期刊的 GitHub 组织里。专有数据可以用模拟数据代替；以定理为主的论文多半不受此限 |
| 选领域 | 投稿时要选一个技术领域，由该领域的主编先筛。2025 年的一篇编者说明称，约 40% 的稿件在这一步被拒。领域页（2026-03-04 快照）列了九个，投稿指南仍写十个，以 ScholarOne 里显示的为准 |
| 盲审方式 | 待核实。期刊伦理页称 2026 年 1 月 1 日起双向匿名，投稿指南（2026-02-26 快照）仍写单盲。最好匿名主文件和单独的标题页都备好 |
| 审稿过程 | 投稿指南说审稿意见平均两个月内返回；作者不会知道副主编是谁。被拒的稿子没有书面许可不能再投 |
| 篇幅与格式 | 正文最多 25 页，摘要、参考文献和图表都算；附录另算，最多 10 页。单栏、1.5 倍行距、12 号字，不许用脚注，强烈建议用 LaTeX 模板。摘要最多 300 词，不能有公式 |
| 投稿信 | 必须有，写明为什么投 IJOC、为什么选这个领域；有会议论文版本也要说明 |
| 费用 | 按订阅方式发表不收费；INFORMS Open Option 开放获取自愿选择，US$3,150。投稿页没有提到投稿费 |

上表的审稿、篇幅、材料和费用出自官方页面（读的是存档和搜索引擎渲染的版本），从“贡献”到“常见的退稿”这几行主要是本包的归纳。下面与邻近期刊的比较，也是本包的判断：

| 文章的新意在哪 | 更合适的去处 |
|----------------|--------------|
| 运筹模型或理论本身 | Operations Research |
| 管理科学上的一般结论，计算只是手段 | Management Science |
| 纯数学规划的计算方法和软件 | Mathematical Programming Computation |
| 优化理论 | INFORMS Journal on Optimization |
| 计算机系统或机器学习理论，与运筹问题无关 | ACM / IEEE 的期刊和会议 |

运作管理方向的稿子还要对照 Manufacturing & Service Operations Management：如果新意在运作问题上而不在计算上，就先别投 IJOC。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/INFORMS-Journal-on-Computing-Skills
/plugin install informs-journal-on-computing-skills
```

手动使用：先打开 [`skills/ijoc-workflow/SKILL.md`](skills/ijoc-workflow/SKILL.md)。

## 默认工作流

```text
ijoc-workflow → ijoc-topic-selection → ijoc-theory-development → ijoc-literature-positioning → ijoc-methods → ijoc-data-analysis → ijoc-contribution-framing → ijoc-tables-figures → ijoc-writing-style → ijoc-submission → ijoc-review-process → ijoc-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`ijoc-workflow`](skills/ijoc-workflow/SKILL.md) | 判断稿子现在卡在哪一步，告诉你接下来用哪个技能 |
| 2 | [`ijoc-topic-selection`](skills/ijoc-topic-selection/SKILL.md) | 判断新意到底在计算还是在应用，并选好投稿时要填的技术领域 |
| 3 | [`ijoc-theory-development`](skills/ijoc-theory-development/SKILL.md) | 把模型和算法写严谨：有效性、复杂度、终止性，或仿真估计量的性质 |
| 4 | [`ijoc-literature-positioning`](skills/ijoc-literature-positioning/SKILL.md) | 同时对照运筹和计算机两边的文献，定下必须打败的最好方法 |
| 5 | [`ijoc-methods`](skills/ijoc-methods/SKILL.md) | 在大规模跑实验之前定好算例、对手、调参预算、时限和统计检验 |
| 6 | [`ijoc-data-analysis`](skills/ijoc-data-analysis/SKILL.md) | 跑实验并报告多种子、性能曲线和规模扩展结果，按期刊模板整理 GitHub 代码仓库 |
| 7 | [`ijoc-contribution-framing`](skills/ijoc-contribution-framing/SKILL.md) | 用一句话说清楚：什么方法，在什么算例上，比谁好多少 |
| 8 | [`ijoc-tables-figures`](skills/ijoc-tables-figures/SKILL.md) | 用性能曲线、对数坐标的规模图和分布图代替一长串运行时间 |
| 9 | [`ijoc-writing-style`](skills/ijoc-writing-style/SKILL.md) | 写出不带公式的 300 词摘要，让做运筹和做计算的人都尽快看到新意 |
| 10 | [`ijoc-submission`](skills/ijoc-submission/SKILL.md) | 投稿前检查：25 页上限、LaTeX 模板、领域选择、盲审方式、投稿信和代码仓库 |
| 11 | [`ijoc-review-process`](skills/ijoc-review-process/SKILL.md) | 说明领域主编初筛、副主编不具名和外审怎么走，教你读决定信、判断是否改投 |
| 12 | [`ijoc-rebuttal`](skills/ijoc-rebuttal/SKILL.md) | 用重跑的实验而不是口头解释回复审稿人，同时更新论文和代码仓库 |

## 资源

- [`resources/README.md`](resources/README.md)：资源目录，说明各文件的用途
- [`resources/official-source-map.md`](resources/official-source-map.md)：查过的官方页面、核验日期、确认的规则，以及仍未确认的事项
- [`resources/external_tools.md`](resources/external_tools.md)：准备稿件时用得上的工具和方法提示
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md)：一段引言改写前后的对照（例子是虚构的）
- [`resources/exemplars/library.md`](resources/exemplars/library.md)：五篇经 Crossref 核对题录的 IJOC 论文，涵盖求解器、仿真测试平台、算例生成和开源软件
- [`resources/code/`](resources/code/)：双重差分、工具变量、断点回归、DML 等 Stata 和 Python 代码模板；纯算法和计算实验的论文一般用不上

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
