# Awesome Journal Skills (AJS)

<p align="center">
  <a href="CATALOG.md"><img src="assets/banner-zh.png" alt="Awesome Journal Skills：740 本期刊与会议，每一本都有自己的投稿 Skill" width="100%"></a>
  <a href="https://github.com/brycewang-stanford/StatsPAI"><img src="assets/partners-zh.png" alt="StatsPAI × Stanford REAP：由 Stanford REAP 团队开发与维护" width="100%"></a>
</p>

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://github.com/anthropics/claude-code)
[![StatsPAI from Stanford REAP](https://img.shields.io/badge/Maintained%20by-StatsPAI%20·%20Stanford%20REAP-2340F5)](https://github.com/brycewang-stanford/StatsPAI)
[![StatsPAI on PyPI](https://img.shields.io/pypi/v/StatsPAI.svg?label=StatsPAI%20on%20PyPI)](https://pypi.org/project/StatsPAI/)
[![JOSS](https://joss.theoj.org/papers/10.21105/joss.10604/status.svg)](https://doi.org/10.21105/joss.10604)

[English](README.en.md) | 简体中文

不同期刊看重的东西不一样：AER 常卡在识别策略，《管理世界》常卡在制度背景，《经济研究》常卡在理论贡献。这个仓库为每一本刊、每一个会单独写了投稿 Skill，供 Claude Code 等 AI Agent 调用。

## 三步上手

先装好 [Claude Code](https://github.com/anthropics/claude-code)，再在它的对话框里（不是终端）依次输入，每次一条。这里以 QJE 为例：

```text
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
/plugin install qje-skills
/reload-plugins
```

第一条添加本仓库，一次即可。然后把稿子交给它：

```text
用 qje-workflow 评估我这份稿子离 QJE 的发表标准还差什么，下一步该做什么。
```

**[搜索你的期刊 →](https://brycewang-stanford.github.io/Awesome-Journal-Skills/)** 输入刊名、缩写或中文名，直接拿到安装命令。也可以翻[完整目录](CATALOG.md)，或从下面的学科页进入。

投稿前先对照：[投稿费与版面费](https://brycewang-stanford.github.io/Awesome-Journal-Skills/rules/fees/) · [篇幅、摘要与关键词](https://brycewang-stanford.github.io/Awesome-Journal-Skills/rules/length/) · [审稿方式、AI 使用与预印本](https://brycewang-stanford.github.io/Awesome-Journal-Skills/rules/review/)。293 本有完整流程包的刊与会议，点刊名可看每条规则的官网来源和核验日期。

## 找到你的期刊

<!-- SECTIONS:START -->

| 学科 | 刊/会 | 代表 |
|---|---:|---|
| [**经济与管理**](journals/economics-business/) | 197 | AER · QJE · JPE · Econometrica · JF · AMJ ·《经济研究》·《管理世界》 |
| [**计算机与 AI**](journals/computer-science/) | 186 | NeurIPS · ICML · ICLR · CVPR · ACL · KDD · CHI · SOSP ·《计算机学报》 |
| [**数学与物理科学**](journals/math-physical-sciences/) | 61 | Annals of Mathematics · PRL · JACS · Advanced Materials · Nature Physics |
| [**社会科学**](journals/social-sciences/) | 55 | ASR · AJS · APSR · AJPS · Psychological Science · Demography ·《社会学研究》 |
| [**医学与健康**](journals/medicine/) | 54 | NEJM · The Lancet · JAMA · The BMJ · Nature Medicine · Circulation |
| [**生命科学**](journals/life-sciences/) | 44 | Cell · Cancer Cell · Molecular Cell · Neuron · Immunity · Nature Genetics |
| [**农业、环境与地球科学**](journals/agriculture-environment-earth/) | 43 | ES&T · Nature Geoscience · Global Change Biology · Field Crops Research |
| [**工程与技术**](journals/engineering/) | 40 | Proceedings of the IEEE · Automatica · Acta Materialia · Nature Electronics |
| [**人文学科**](journals/humanities/) | 37 | AHR · PMLA · Mind · Critical Inquiry · The Art Bulletin |
| [**体育科学**](journals/sport-science/) | 12 | 《体育科学》·《中国体育科技》·《北京体育大学学报》 |
| [**综合与交叉**](journals/multidisciplinary/) | 11 | Science · Nature · PNAS · Nature Communications · Science Advances |

<!-- SECTIONS:END -->

## 装上之后有什么

- **完整流程包（293 本刊/会）**：每包约 12 个 skill，从选题、识别、写作到投稿和回复审稿，附官网来源记录。
- **单页指南（447 本刊/会）**：一个 skill，讲清选题定位、证据门槛、写作体例和常见拒稿原因，适合选刊时比较。

以[《经济研究》](journals/economics-business/Economic-Research-Journal-Skills/)为例，完整流程包按这五个阶段工作：

| 阶段 | 它替你把关什么 |
|---|---|
| 选题与定位 | 理论贡献、文献站位、假设链条 |
| 实证设计 | 识别策略、数据口径、机制、异质性、稳健性 |
| 写作成稿 | 引言、中文提要、表图格式、政策含义 |
| 投稿与修改 | 审稿人视角自检、复制包、投稿前检查、逐条回复 |
| 编排 | `er-workflow` 判断下一步该用哪个 skill |

## 还能帮你做两件事

两者都在跨刊工具包里：`/plugin install research-toolkit-skills`。

**不知道投哪本。** 贴上标题和摘要，它从 740 本刊/会里排出冲刺、匹配、保底三档，并给出改投顺序。

```text
用 rt-journal-match：这是我的摘要，该投哪几本、按什么顺序投？
```

**投稿前检查。** 交上 `.tex`、`.md`、`.docx` 或 `.pdf`，它检查篇幅、匿名、声明、引用、图表、数字和残留标记，再模拟审稿。有完整流程包的刊/会按该刊的规则查，其余只做通用检查。

```text
用 rt-submission-readiness 检查 paper.pdf，下周投 Journal of Finance。
```

<a id="statspai"></a>

## 稿子里的数字：用 StatsPAI 跑出来

期刊包告诉你审稿人会追问什么，要回答还得把结果真的跑出来。[**StatsPAI**](https://github.com/brycewang-stanford/StatsPAI) 是同一团队（Stanford REAP）开发的开源 Python 因果推断与计量库（MIT 许可，[JOSS 已发表](https://doi.org/10.21105/joss.10604)）。本仓库实证类 pack 的跑数环节调用的就是它，[五条实证案例](showcase/README.md)也由它跑出。你的稿子没有回归或因果推断的话，可以跳过这一节。

`pip install statspai` 之后可以直接运行下面的例子（美国 50 个州的真实数据，交错 DID，与 R 的 `did` 包结果相同）：

```python
import statspai as sp

df = sp.datasets.castle_doctrine(event_time=True)
cs = sp.callaway_santanna(df, y="l_homicide", g="gvar", t="year", i="sid",
                          control_group="nevertreated", base_period="varying")
att = sp.aggte(cs, type="simple")
print(f"ATT {att.estimate:.4f}  SE {att.se:.4f}")     # ATT 0.1104  SE 0.0387
```

**让智能体来跑。** 在 Claude Code 里装上 StatsPAI 插件，它会在脚本运行时检查每一次估计器调用。Codex、Cursor 等客户端的配置见[智能体与 MCP 说明](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/ai-agents-mcp/)。

```text
/plugin marketplace add brycewang-stanford/statspai-plugin
/plugin install statspai@statspai
```

**想先学方法。** 免费在线教材[《用 AI 智能体做因果推断》](https://brycewang-stanford.github.io/statspai-book/zh/)，中英双语，配有 Python、Stata 和 R 代码。

<details>
<summary><b>审稿人常问的问题，用哪个函数回答</b></summary>

| 审稿人常问 | 用什么回答 | 可运行的例子 |
|---|---|---|
| 处理时点交错，TWFE 有没有偏误？平行趋势不成立怎么办？ | `sp.callaway_santanna` · `sp.bacon_decomposition` · `sp.honest_did` | [交错 DID](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/staggered-did-python-packages/) |
| 工具变量弱不弱？ | `sp.ivreg` · `sp.effective_f_test` · `sp.anderson_rubin_ci` | [工具变量](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/iv-2sls/) |
| 断点附近有没有人为操纵？ | `sp.rdrobust` · `sp.rddensity` | [断点回归](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/regression-discontinuity/) |
| 只有一个处理单位，怎么做推断？ | `sp.synth` · `sp.sdid` | [合成控制](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/synthetic-control/) |
| 控制变量很多，结果依赖函数形式吗？ | `sp.dml` · `sp.dml_sensitivity` | [双重机器学习](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/double-machine-learning/) |
| 回归表要 Word / Excel / LaTeX 格式 | `sp.regtable` | [回归表导出](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/regression-tables/) |
| 手上是 Stata do 文件 | `sp.stata("...", data=df)` | [从 Stata 迁移](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/stata-to-python/) |

</details>

<sub>不是每个函数都与 R / Stata 逐一对照过。写进论文之前，用 `sp.parity_status("函数名")` 查它的核对依据。</sub>

## 效果如何

| 测试 | 结果 |
|---|---|
| [选刊](shared-resources/journal-selection/eval/RESULTS.md) | 403 篇已发表论文，只给标题和摘要，71.2% 的真实发表刊排进前 10；625 篇中文论文，只给标题，55.2% |
| [投稿前检查](showcase/presubmission-benchmark/RESULTS.md) | 47 处植入的机械缺陷找到 45 处，漏检项已公开 |
| [实证案例](showcase/README.md) | 5 个真实数据案例，覆盖 DiD、IV、RDD、合成控制和 DML，附完整运行记录 |

费用、篇幅、截止日期会变，投稿前请以期刊官网为准。

<details>
<summary><b>其他安装方式</b></summary>

**手动拷贝：**

```bash
git clone https://github.com/brycewang-stanford/awesome-journal-skills.git
mkdir -p ~/.claude/skills
cp -R awesome-journal-skills/journals/economics-business/Economic-Research-Journal-Skills/skills/er-* ~/.claude/skills/
```

**AER 的完整流程包**在单独的仓库里，同样在 Claude Code 里输入：

```text
/plugin marketplace add https://github.com/brycewang-stanford/AER-skills
/plugin install aer-skills
```

</details>

## 参与和更新

- 最新版本与改动：[CHANGELOG](CHANGELOG.md)
- 想加一本刊，或发现事实有误：[提 issue](https://github.com/brycewang-stanford/Awesome-Journal-Skills/issues/new/choose)
- 想提交代码或内容：[贡献指南](CONTRIBUTING.md)
- 其他作者的科研 Skill：[相关项目](shared-resources/related-projects.md)

MIT 许可。

<p align="center">
  <a href="https://github.com/brycewang-stanford/StatsPAI"><img src="assets/partners-zh.png" alt="StatsPAI × Stanford REAP：由 Stanford REAP 团队开发与维护" width="720"></a><br>
  由 <a href="https://github.com/brycewang-stanford/StatsPAI"><strong>StatsPAI</strong></a> 团队（<a href="https://reap.fsi.stanford.edu/"><strong>Stanford REAP</strong></a>）维护 · 论文见 <a href="https://doi.org/10.21105/joss.10604">JOSS</a><br>
  应用产品：<a href="https://copaper.ai">CoPaper.AI</a>，以 StatsPAI 为计算引擎的实证研究 AI 助手
</p>

## Star History

<a href="https://star-history.com/#brycewang-stanford/Awesome-Journal-Skills&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=brycewang-stanford/Awesome-Journal-Skills&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=brycewang-stanford/Awesome-Journal-Skills&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=brycewang-stanford/Awesome-Journal-Skills&type=Date" />
  </picture>
</a>

<!-- BEGIN statspai-ecosystem (generated from brycewang-stanford/ecosystem.json) -->

## StatsPAI ecosystem

- **Library.** [StatsPAI](https://github.com/brycewang-stanford/StatsPAI) (causal inference and econometrics in Python, checked against R and Stata)
- **Tools and evidence.** [stata-code](https://github.com/brycewang-stanford/stata-code) (lets coding agents, Jupyter and VS Code drive Stata) · [statspai-book](https://github.com/brycewang-stanford/statspai-book) (Causal Inference with AI Agents, a free online book in English and Chinese) · [awesome-econometric-books-with-code](https://github.com/brycewang-stanford/awesome-econometric-books-with-code) (econometrics textbooks redone in Python and checked against Stata, number by number) · [p-hacking-lab](https://github.com/brycewang-stanford/p-hacking-lab) (measures specification search by coding agents)
- **Skills and workflows.** [Auto-Empirical-Research-Skills](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills) (agent skills for empirical research) · [Awesome-Journal-Skills](https://github.com/brycewang-stanford/Awesome-Journal-Skills) (journal-specific skill packs) · [Free-Research-Crew](https://github.com/brycewang-stanford/Free-Research-Crew) (a crew of RA agents, you stay the PI) · [Paper-WorkFlow](https://github.com/brycewang-stanford/Paper-WorkFlow) (staged workflow from idea to draft)

<!-- END statspai-ecosystem -->
