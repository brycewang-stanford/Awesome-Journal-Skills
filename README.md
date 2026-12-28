# Awesome Journal Skills (AJS)

<p align="center">
  <img src="assets/banner-zh.png" alt="Awesome Journal Skills (AJS)：4202 个 Agent Skill、303 个 Pack、740 个期刊与会议 venue" width="100%">
</p>

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://github.com/anthropics/claude-code)
[![Powered by StatsPAI](https://img.shields.io/badge/Powered%20by-StatsPAI-orange)](https://github.com/brycewang-stanford/StatsPAI)
[![StatsPAI on PyPI](https://img.shields.io/pypi/v/StatsPAI.svg?label=StatsPAI%20on%20PyPI)](https://pypi.org/project/StatsPAI/)
[![JOSS](https://joss.theoj.org/papers/10.21105/joss.10604/status.svg)](https://doi.org/10.21105/joss.10604)

[English](README.en.md) | 简体中文

<div align="center">
  <table>
    <tr>
      <td align="center">
        <a href="https://github.com/brycewang-stanford/StatsPAI"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/statspai-logo-dark.png" /><img src="assets/statspai-logo.png" alt="StatsPAI" width="300" /></picture></a>
      </td>
      <td width="56"></td>
      <td align="center">
        <a href="https://reap.fsi.stanford.edu/"><img src="assets/stanford-reap-logo.png" alt="Stanford REAP" width="360" /></a>
      </td>
    </tr>
  </table>
  <sub><strong>Stanford REAP × StatsPAI</strong> · 由斯坦福实证方法论团队精选与维护</sub>
</div>

## ✅ 投稿前打磨：先跑一遍机检，再让"审稿人"挑刺

把**真实稿件文件**（`.tex` / `.md` / `.docx` / `.pdf`）交给它，它会按目标刊**已对照官网核实**的规则逐项检查，再走完整的投稿前流程：

```bash
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
/plugin install research-toolkit-skills      # 投稿前全流程（自带预检脚本与已核实的各刊机读规则，`--list-venues` 可查）
/plugin install jf-skills                    # 目标刊的深度包（以 JF 为例，提供该刊的审稿标准）
```

```text
用 rt-submission-readiness 检查 paper.pdf，下周投 Journal of Finance。
```

第 0 步是**确定性预检**（也可以直接在仓库里运行：`python3 tools/preflight.py paper.pdf --venue "Journal of Finance"`），检查以下几类问题，每条结论都附位置与负责修复的 skill：

- **篇幅**：摘要、字数、页数上限。
- **匿名**：双盲稿中的作者信息、自我引用、致谢与基金号、非匿名代码链接、文件元数据。
- **声明**：目标刊要求的全部声明。
- **引用**：正文引用与参考文献一一对应（可加 `--online` 在 Crossref 与 doi.org 上核验文献真实存在）。
- **图表**：编号、交叉引用与标准误注释。
- **数字**：摘要和引言里的数字能否在表格中找到。
- **残留**：TODO 与修订痕迹。

之后依次是九维打分卡、按该刊**真实审稿表**的独立审稿模拟（含专门剔除不公平意见的核验人）、论断—证据润色、按政策生成投稿信与声明，作者改完后**复检并给出差异**。效果用**植入缺陷基准**实测，并公开漏检项：[showcase/presubmission-benchmark](showcase/presubmission-benchmark/README.md)。

> **🆕 v1.3.0（2026-12-28）**
> - **事实核对**：全部单刊包、广度合集和根目录期刊卡都对照官方页面核对了一遍；深度包列出的 2,628 篇范文逐篇查证，改正 564 处。
> - **机读规则**：293 个深度包现在都有机读规则（共 4,400 余条，此前只有 163 个包）。
> - **预检更准**：在 48 次新的测试运行中，FAIL 从 392 条降到 116 条，其中 113 条属实；233 处植入错误找到 199 处（此前 146 处）。
> - **选刊**：可以直接按刊名或缩写查找。
> - **代码模板**：Stata / Python / R 模板都在已知效应的模拟数据上实际跑过并修正。
>
> 有些出版社拒绝自动读取，这类事实来自存档页或搜索结果，各包的 source map 里都有注明。明细见 [CHANGELOG](CHANGELOG.md)，未覆盖的部分见[验收记录](.maintenance/ACCEPTANCE-2026-12.md)。

<a id="statspai"></a>

## ⚙️ 稿子里的数字：用 StatsPAI 跑出来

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

| 审稿人常问 | 用什么回答 | 可运行的例子 |
|---|---|---|
| 处理时点交错，TWFE 有没有偏误？平行趋势不成立怎么办？ | `sp.callaway_santanna` · `sp.bacon_decomposition` · `sp.honest_did` | [交错 DID](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/staggered-did-python-packages/) |
| 工具变量弱不弱？ | `sp.ivreg` · `sp.effective_f_test` · `sp.anderson_rubin_ci` | [工具变量](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/iv-2sls/) |
| 断点附近有没有人为操纵？ | `sp.rdrobust` · `sp.rddensity` | [断点回归](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/regression-discontinuity/) |
| 只有一个处理单位，怎么做推断？ | `sp.synth` · `sp.sdid` | [合成控制](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/synthetic-control/) |
| 控制变量很多，结果依赖函数形式吗？ | `sp.dml` · `sp.dml_sensitivity` | [双重机器学习](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/double-machine-learning/) |
| 回归表要 Word / Excel / LaTeX 格式 | `sp.regtable` | [回归表导出](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/regression-tables/) |
| 手上是 Stata do 文件 | `sp.stata("...", data=df)` | [从 Stata 迁移](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/stata-to-python/) |

**让智能体来跑。** 在 Claude Code 里装上 StatsPAI 插件，它会在脚本运行时检查每一次估计器调用。Codex、Cursor 等客户端的配置见[智能体与 MCP 说明](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/ai-agents-mcp/)。

```text
/plugin marketplace add brycewang-stanford/statspai-plugin
/plugin install statspai@statspai
```

**想先学方法。** 免费在线教材[《用 AI 智能体做因果推断》](https://brycewang-stanford.github.io/statspai-book/zh/)，中英双语，配有 Python、Stata 和 R 代码。

<sub>不是每个函数都与 R / Stata 逐一对照过。写进论文之前，用 `sp.parity_status("函数名")` 查它的核对依据。</sub>

---

<p align="center"><b>按 11 个主流学科板块覆盖</b></p>

<ul>
  <li><h1><a href="#discipline-cross">综合·交叉</a></h1></li>
  <li><h1><a href="#discipline-business">经管与商科</a></h1></li>
  <li><h1><a href="#discipline-social-sciences">社会科学</a></h1></li>
  <li><h1><a href="#discipline-humanities">人文学科</a></h1></li>
  <li><h1><a href="#discipline-math-physical">数学与物理科学</a></h1></li>
  <li><h1><a href="#discipline-life-sciences">生命科学</a></h1></li>
  <li><h1><a href="#discipline-medicine-health">医学与健康</a></h1></li>
  <li><h1><a href="#discipline-engineering-tech">工程与技术</a></h1></li>
  <li><h1><a href="#discipline-cs-ai">计算机科学与 AI</a></h1></li>
  <li><h1><a href="#discipline-agri-env-earth">农业·环境·地球科学</a></h1></li>
  <li><h1><a href="#discipline-sport-science">体育科学</a></h1></li>
</ul>

<p align="center">
点击任一学科名可跳转到对应说明；每类下的代表子领域在正文总览中完整列出。下方封面墙按 venue 导航，完整分类见<a href="#-覆盖一览">覆盖一览</a>。
</p>
<p align="center">
  <sub>
    <a href="#-快速浏览与布局指南">🧭 布局指南</a> ·
    <a href="#-skill-pack-一览">📚 Skill Pack 一览</a> ·
    <a href="#-如何使用">⚡ 如何使用</a> ·
    <a href="#statspai">⚙️ 用 StatsPAI 跑数</a> ·
    <a href="showcase/README.md">🧪 自动实证 Showcase（真实运行证据）</a> ·
    <a href="shared-resources/journal-selection/venue-index.tsv">🔎 Venue 索引（740 个 venue，机读表）</a> ·
    <a href="#-路线图">🗺 路线图</a> ·
    <a href="README.en.md">🌐 English</a>
  </sub>
</p>

<p align="center">
  <a href="Economic-Research-Journal-Skills/"><img src="assets/covers/economic-research.png" alt="《经济研究》 Economic Research" width="160"></a>
  <a href="Journal-of-Management-World-Skills/"><img src="assets/covers/management-world.png" alt="《管理世界》 Management World" width="160"></a>
  <a href="Social-Sciences-in-China-Skills/"><img src="assets/covers/social-sciences-in-china.png" alt="《中国社会科学》 Social Sciences in China" width="160"></a>
  <a href="China-Industrial-Economics-Skills/"><img src="assets/covers/china-industrial-economics.png" alt="《中国工业经济》 China Industrial Economics" width="160"></a>
  <a href="Journal-of-World-Economy-Skills/"><img src="assets/covers/journal-of-world-economy.png" alt="《世界经济》 The Journal of World Economy" width="160"></a>
  <a href="China-Economic-Quarterly-Skills/"><img src="assets/covers/china-economic-quarterly.png" alt="《经济学(季刊)》 China Economic Quarterly" width="160"></a>
  <a href="Journal-of-Quantitative-and-Technological-Economics-Skills/"><img src="assets/covers/journal-of-quantitative-technological-economics.png" alt="《数量经济技术经济研究》" width="160"></a>
  <a href="Accounting-Research-Skills/"><img src="assets/covers/accounting-research.png" alt="《会计研究》 Accounting Research" width="160"></a>
  <a href="Journal-of-Financial-Research-Skills/"><img src="assets/covers/journal-of-financial-research.png" alt="《金融研究》 Journal of Financial Research" width="160"></a>
  <a href="Journal-of-Management-Sciences-in-China-Skills/"><img src="assets/covers/journal-of-management-sciences-china.png" alt="《管理科学学报》 J. of Management Sciences in China" width="160"></a>
  <a href="Nankai-Business-Review-Skills/"><img src="assets/covers/nankai-business-review.png" alt="《南开管理评论》 Nankai Business Review" width="160"></a>
  <a href="Sociological-Studies-Skills/"><img src="assets/covers/sociological-studies.png" alt="《社会学研究》 Sociological Studies" width="160"></a>
</p>
<p align="center">
  <sub>中文顶尖社科期刊 —— 每张封面直达一个按刊定制的 Skill 包。</sub>
</p>
<p align="center">
  <a href="English-SocialScience-Journal-Skills/skills/american-economic-review/"><img src="assets/covers/american-economic-review.png" alt="American Economic Review" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/quarterly-journal-of-economics/"><img src="assets/covers/quarterly-journal-of-economics.png" alt="Quarterly Journal of Economics" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-political-economy/"><img src="assets/covers/journal-of-political-economy.png" alt="Journal of Political Economy" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/econometrica/"><img src="assets/covers/econometrica.png" alt="Econometrica" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/review-of-economic-studies/"><img src="assets/covers/review-of-economic-studies.png" alt="Review of Economic Studies" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-finance/"><img src="assets/covers/journal-of-finance.png" alt="Journal of Finance" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-financial-economics/"><img src="assets/covers/journal-of-financial-economics.png" alt="Journal of Financial Economics" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/review-of-financial-studies/"><img src="assets/covers/review-of-financial-studies.png" alt="Review of Financial Studies" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/academy-of-management-journal/"><img src="assets/covers/academy-of-management-journal.png" alt="Academy of Management Journal" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/academy-of-management-review/"><img src="assets/covers/academy-of-management-review.png" alt="Academy of Management Review" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/administrative-science-quarterly/"><img src="assets/covers/administrative-science-quarterly.png" alt="Administrative Science Quarterly" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/strategic-management-journal/"><img src="assets/covers/strategic-management-journal.png" alt="Strategic Management Journal" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-marketing/"><img src="assets/covers/journal-of-marketing.png" alt="Journal of Marketing" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-marketing-research/"><img src="assets/covers/journal-of-marketing-research.png" alt="Journal of Marketing Research" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/marketing-science/"><img src="assets/covers/marketing-science.png" alt="Marketing Science" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/the-accounting-review/"><img src="assets/covers/the-accounting-review.png" alt="The Accounting Review" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-accounting-research/"><img src="assets/covers/journal-of-accounting-research.png" alt="Journal of Accounting Research" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-accounting-and-economics/"><img src="assets/covers/journal-of-accounting-and-economics.png" alt="Journal of Accounting and Economics" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/management-science/"><img src="assets/covers/management-science.png" alt="Management Science" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/operations-research/"><img src="assets/covers/operations-research.png" alt="Operations Research" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/mis-quarterly/"><img src="assets/covers/mis-quarterly.png" alt="MIS Quarterly" width="160"></a>
  <a href="English-SocialScience-Journal-Skills/skills/information-systems-research/"><img src="assets/covers/information-systems-research.png" alt="Information Systems Research" width="160"></a>
</p>
<p align="center">
  <sub>英文经管顶尖期刊 —— 来自 <a href="English-SocialScience-Journal-Skills/">English-SocialScience-Journal-Skills</a> 广度合集（<b>100 本期刊 + 选刊路由</b>）。Top-5、Top-3、FT50、UTD24 等标签用于说明分层。</sub>
</p>
<details open>
<summary><b>🔬 默认展开：自然科学 · 医学国际顶刊 —— 154 本旗舰封面墙</b>　综合多学科 · 生命科学 · 临床医学 · Nature 子刊 · 物理天文 · 化学材料 · 地球环境 · 数学计算 · 跨学科前沿</summary>

<!-- STEM-WALL-START -->
<h3 align="center">🔬 自然科学 · 医学国际顶刊 —— 覆盖 154 本旗舰期刊</h3>
<p align="center"><sub>点击任意封面进入对应 Skill 包。<b>深度包（12 技能）</b>：Science · Nature · Cell · Cancer Cell · PNAS · PNAS Nexus · NEJM · JAMA · The Lancet · PRL · JACS · ES&amp;T；其余链接至 <a href="English-NaturalScience-Journal-Skills/">English-NaturalScience-Journal-Skills</a> 广度合集页。</sub></p>

<p align="center"><b>综合 · 多学科 <i>Multidisciplinary</i></b></p>
<p align="center">
  <a href="Science-Skills/"><img src="assets/covers/science.png" alt="Science" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature/"><img src="assets/covers/nature.png" alt="Nature" width="108"></a>
  <a href="PNAS-Skills/"><img src="assets/covers/pnas.png" alt="PNAS" width="108"></a>
  <a href="PNAS-Nexus-Skills/"><img src="assets/covers/pnas-nexus.svg" alt="PNAS Nexus" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/science-advances/"><img src="assets/covers/science-advances.png" alt="Science Advances" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-communications/"><img src="assets/covers/nature-communications.png" alt="Nature Communications" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/national-science-review/"><img src="assets/covers/national-science-review.png" alt="National Science Review" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-innovation/"><img src="assets/covers/the-innovation.png" alt="The Innovation" width="108"></a>
</p>

<p align="center"><b>生命科学 <i>Life Sciences</i></b></p>
<p align="center">
  <a href="Cell-Skills/"><img src="assets/covers/cell.png" alt="Cell" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/molecular-cell/"><img src="assets/covers/molecular-cell.png" alt="Molecular Cell" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/cell-stem-cell/"><img src="assets/covers/cell-stem-cell.png" alt="Cell Stem Cell" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/cell-metabolism/"><img src="assets/covers/cell-metabolism.png" alt="Cell Metabolism" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/cell-host-and-microbe/"><img src="assets/covers/cell-host-and-microbe.png" alt="Cell Host & Microbe" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/developmental-cell/"><img src="assets/covers/developmental-cell.png" alt="Developmental Cell" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/current-biology/"><img src="assets/covers/current-biology.png" alt="Current Biology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/immunity/"><img src="assets/covers/immunity.png" alt="Immunity" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/neuron/"><img src="assets/covers/neuron.png" alt="Neuron" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-plant-cell/"><img src="assets/covers/the-plant-cell.png" alt="The Plant Cell" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/genome-biology/"><img src="assets/covers/genome-biology.png" alt="Genome Biology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nucleic-acids-research/"><img src="assets/covers/nucleic-acids-research.png" alt="Nucleic Acids Research" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-embo-journal/"><img src="assets/covers/the-embo-journal.png" alt="The EMBO Journal" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/elife/"><img src="assets/covers/elife.png" alt="eLife" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/plos-biology/"><img src="assets/covers/plos-biology.png" alt="PLOS Biology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/molecular-biology-and-evolution/"><img src="assets/covers/molecular-biology-and-evolution.png" alt="Molecular Biology & Evolution" width="108"></a>
</p>

<p align="center"><b>临床医学 <i>Clinical Medicine</i></b></p>
<p align="center">
  <a href="NEJM-Skills/"><img src="assets/covers/nejm.png" alt="NEJM" width="108"></a>
  <a href="Lancet-Skills/"><img src="assets/covers/the-lancet.png" alt="The Lancet" width="108"></a>
  <a href="JAMA-Skills/"><img src="assets/covers/jama.png" alt="JAMA" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-bmj/"><img src="assets/covers/the-bmj.png" alt="The BMJ" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/annals-of-internal-medicine/"><img src="assets/covers/annals-of-internal-medicine.png" alt="Annals of Internal Medicine" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-medicine/"><img src="assets/covers/nature-medicine.png" alt="Nature Medicine" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/ca-a-cancer-journal-for-clinicians/"><img src="assets/covers/ca-a-cancer-journal-for-clinicians.png" alt="CA: A Cancer Journal for Clinicians" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-clinical-oncology/"><img src="assets/covers/journal-of-clinical-oncology.png" alt="Journal of Clinical Oncology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-clinical-investigation/"><img src="assets/covers/journal-of-clinical-investigation.png" alt="Journal of Clinical Investigation" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-experimental-medicine/"><img src="assets/covers/journal-of-experimental-medicine.png" alt="Journal of Experimental Medicine" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/cancer-discovery/"><img src="assets/covers/cancer-discovery.png" alt="Cancer Discovery" width="108"></a>
  <a href="Cancer-Cell-Skills/"><img src="assets/covers/cancer-cell.png" alt="Cancer Cell" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-lancet-oncology/"><img src="assets/covers/the-lancet-oncology.png" alt="The Lancet Oncology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-lancet-neurology/"><img src="assets/covers/the-lancet-neurology.png" alt="The Lancet Neurology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-lancet-infectious-diseases/"><img src="assets/covers/the-lancet-infectious-diseases.png" alt="The Lancet Infectious Diseases" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/circulation/"><img src="assets/covers/circulation.png" alt="Circulation" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/european-heart-journal/"><img src="assets/covers/european-heart-journal.png" alt="European Heart Journal" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-the-american-college-of-cardiology/"><img src="assets/covers/journal-of-the-american-college-of-cardiology.png" alt="J. Am. College of Cardiology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/blood/"><img src="assets/covers/blood.png" alt="Blood" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/gastroenterology/"><img src="assets/covers/gastroenterology.png" alt="Gastroenterology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/gut/"><img src="assets/covers/gut.png" alt="Gut" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/diabetes-care/"><img src="assets/covers/diabetes-care.png" alt="Diabetes Care" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/plos-medicine/"><img src="assets/covers/plos-medicine.png" alt="PLOS Medicine" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/molecular-psychiatry/"><img src="assets/covers/molecular-psychiatry.png" alt="Molecular Psychiatry" width="108"></a>
</p>

<p align="center"><b>Nature 子刊 <i>Nature Research</i></b></p>
<p align="center">
  <a href="English-NaturalScience-Journal-Skills/skills/nature-genetics/"><img src="assets/covers/nature-genetics.png" alt="Nature Genetics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-methods/"><img src="assets/covers/nature-methods.png" alt="Nature Methods" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-biotechnology/"><img src="assets/covers/nature-biotechnology.png" alt="Nature Biotechnology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-cell-biology/"><img src="assets/covers/nature-cell-biology.png" alt="Nature Cell Biology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-immunology/"><img src="assets/covers/nature-immunology.png" alt="Nature Immunology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-microbiology/"><img src="assets/covers/nature-microbiology.png" alt="Nature Microbiology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-neuroscience/"><img src="assets/covers/nature-neuroscience.png" alt="Nature Neuroscience" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-structural-and-molecular-biology/"><img src="assets/covers/nature-structural-and-molecular-biology.png" alt="Nature Structural & Molecular Biology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-human-behaviour/"><img src="assets/covers/nature-human-behaviour.png" alt="Nature Human Behaviour" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-machine-intelligence/"><img src="assets/covers/nature-machine-intelligence.png" alt="Nature Machine Intelligence" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-materials/"><img src="assets/covers/nature-materials.png" alt="Nature Materials" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-nanotechnology/"><img src="assets/covers/nature-nanotechnology.png" alt="Nature Nanotechnology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-chemistry/"><img src="assets/covers/nature-chemistry.png" alt="Nature Chemistry" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-catalysis/"><img src="assets/covers/nature-catalysis.png" alt="Nature Catalysis" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-physics/"><img src="assets/covers/nature-physics.png" alt="Nature Physics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-photonics/"><img src="assets/covers/nature-photonics.png" alt="Nature Photonics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-astronomy/"><img src="assets/covers/nature-astronomy.png" alt="Nature Astronomy" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-geoscience/"><img src="assets/covers/nature-geoscience.png" alt="Nature Geoscience" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-climate-change/"><img src="assets/covers/nature-climate-change.png" alt="Nature Climate Change" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-ecology-and-evolution/"><img src="assets/covers/nature-ecology-and-evolution.png" alt="Nature Ecology & Evolution" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-energy/"><img src="assets/covers/nature-energy.png" alt="Nature Energy" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-sustainability/"><img src="assets/covers/nature-sustainability.png" alt="Nature Sustainability" width="108"></a>
</p>

<p align="center"><b>物理与天文 <i>Physics &amp; Astronomy</i></b></p>
<p align="center">
  <a href="Physical-Review-Letters-Skills/"><img src="assets/covers/physical-review-letters.png" alt="Physical Review Letters" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/physical-review-x/"><img src="assets/covers/physical-review-x.png" alt="Physical Review X" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/physical-review-b/"><img src="assets/covers/physical-review-b.png" alt="Physical Review B" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/physical-review-d/"><img src="assets/covers/physical-review-d.png" alt="Physical Review D" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/reviews-of-modern-physics/"><img src="assets/covers/reviews-of-modern-physics.png" alt="Reviews of Modern Physics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/reports-on-progress-in-physics/"><img src="assets/covers/reports-on-progress-in-physics.png" alt="Reports On Progress In Physics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/prx-quantum/"><img src="assets/covers/prx-quantum.png" alt="PRX Quantum" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-astrophysical-journal/"><img src="assets/covers/the-astrophysical-journal.png" alt="The Astrophysical Journal" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/monthly-notices-of-the-royal-astronomical-society/"><img src="assets/covers/monthly-notices-of-the-royal-astronomical-society.png" alt="MNRAS" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/astronomy-and-astrophysics/"><img src="assets/covers/astronomy-and-astrophysics.png" alt="Astronomy & Astrophysics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-astronomical-journal/"><img src="assets/covers/the-astronomical-journal.png" alt="The Astronomical Journal" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-high-energy-physics/"><img src="assets/covers/journal-of-high-energy-physics.png" alt="Journal of High Energy Physics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/new-journal-of-physics/"><img src="assets/covers/new-journal-of-physics.png" alt="New Journal of Physics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/physical-review-e/"><img src="assets/covers/physical-review-e.png" alt="Physical Review E" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/physical-review-applied/"><img src="assets/covers/physical-review-applied.png" alt="Physical Review Applied" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-reviews-physics/"><img src="assets/covers/nature-reviews-physics.png" alt="Nature Reviews Physics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/physics-reports/"><img src="assets/covers/physics-reports.png" alt="Physics Reports" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/classical-and-quantum-gravity/"><img src="assets/covers/classical-and-quantum-gravity.png" alt="Classical and Quantum Gravity" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/living-reviews-in-relativity/"><img src="assets/covers/living-reviews-in-relativity.png" alt="Living Reviews in Relativity" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/astrophysical-journal-letters/"><img src="assets/covers/astrophysical-journal-letters.png" alt="The Astrophysical Journal Letters" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/annual-review-of-astronomy-and-astrophysics/"><img src="assets/covers/annual-review-of-astronomy-and-astrophysics.png" alt="Annual Review of Astronomy and Astrophysics" width="108"></a>
</p>

<p align="center"><b>化学与材料 <i>Chemistry &amp; Materials</i></b></p>
<p align="center">
  <a href="Journal-of-the-American-Chemical-Society-Skills/"><img src="assets/covers/journal-of-the-american-chemical-society.png" alt="Journal of the American Chemical Society" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/angewandte-chemie-international-edition/"><img src="assets/covers/angewandte-chemie-international-edition.png" alt="Angewandte Chemie Int. Ed." width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/chemical-reviews/"><img src="assets/covers/chemical-reviews.png" alt="Chemical Reviews" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/chemical-society-reviews/"><img src="assets/covers/chemical-society-reviews.png" alt="Chemical Society Reviews" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/accounts-of-chemical-research/"><img src="assets/covers/accounts-of-chemical-research.png" alt="Accounts of Chemical Research" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/chem/"><img src="assets/covers/chem.png" alt="Chem" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/acs-nano/"><img src="assets/covers/acs-nano.png" alt="ACS Nano" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/advanced-materials/"><img src="assets/covers/advanced-materials.png" alt="Advanced Materials" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/joule/"><img src="assets/covers/joule.png" alt="Joule" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/energy-and-environmental-science/"><img src="assets/covers/energy-and-environmental-science.png" alt="Energy & Environmental Science" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-reviews-chemistry/"><img src="assets/covers/nature-reviews-chemistry.png" alt="Nature Reviews Chemistry" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/acs-catalysis/"><img src="assets/covers/acs-catalysis.png" alt="ACS Catalysis" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-reviews-materials/"><img src="assets/covers/nature-reviews-materials.png" alt="Nature Reviews Materials" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/matter/"><img src="assets/covers/matter.png" alt="Matter" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-synthesis/"><img src="assets/covers/nature-synthesis.png" alt="Nature Synthesis" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/jacs-au/"><img src="assets/covers/jacs-au.png" alt="JACS Au" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/acs-central-science/"><img src="assets/covers/acs-central-science.png" alt="ACS Central Science" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/coordination-chemistry-reviews/"><img src="assets/covers/coordination-chemistry-reviews.png" alt="Coordination Chemistry Reviews" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/advanced-energy-materials/"><img src="assets/covers/advanced-energy-materials.png" alt="Advanced Energy Materials" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/advanced-functional-materials/"><img src="assets/covers/advanced-functional-materials.png" alt="Advanced Functional Materials" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/acs-energy-letters/"><img src="assets/covers/acs-energy-letters.png" alt="ACS Energy Letters" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/npj-computational-materials/"><img src="assets/covers/npj-computational-materials.png" alt="npj Computational Materials" width="108"></a>
</p>

<p align="center"><b>地球 · 环境 · 生态 <i>Earth &amp; Environment</i></b></p>
<p align="center">
  <a href="Environmental-Science-and-Technology-Skills/"><img src="assets/covers/environmental-science-and-technology.png" alt="Environmental Science & Technology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/ecology-letters/"><img src="assets/covers/ecology-letters.png" alt="Ecology Letters" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/one-earth/"><img src="assets/covers/one-earth.png" alt="One Earth" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/trends-in-ecology-and-evolution/"><img src="assets/covers/trends-in-ecology-and-evolution.png" alt="Trends in Ecology & Evolution" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/global-ecology-and-biogeography/"><img src="assets/covers/global-ecology-and-biogeography.png" alt="Global Ecology and Biogeography" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-isme-journal/"><img src="assets/covers/the-isme-journal.png" alt="The ISME Journal" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/geophysical-research-letters/"><img src="assets/covers/geophysical-research-letters.png" alt="Geophysical Research Letters" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/reviews-of-geophysics/"><img src="assets/covers/reviews-of-geophysics.png" alt="Reviews of Geophysics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-water/"><img src="assets/covers/nature-water.png" alt="Nature Water" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/water-research/"><img src="assets/covers/water-research.png" alt="Water Research" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/atmospheric-chemistry-and-physics/"><img src="assets/covers/atmospheric-chemistry-and-physics.png" alt="Atmospheric Chemistry and Physics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/annual-review-of-ecology-evolution-and-systematics/"><img src="assets/covers/annual-review-of-ecology-evolution-and-systematics.png" alt="Annual Review of Ecology, Evolution, and Systematics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/molecular-ecology/"><img src="assets/covers/molecular-ecology.png" alt="Molecular Ecology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-ecology/"><img src="assets/covers/journal-of-ecology.png" alt="Journal of Ecology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/functional-ecology/"><img src="assets/covers/functional-ecology.png" alt="Functional Ecology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-geophysical-research-atmospheres/"><img src="assets/covers/journal-of-geophysical-research-atmospheres.png" alt="JGR: Atmospheres" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-reviews-earth-and-environment/"><img src="assets/covers/nature-reviews-earth-and-environment.png" alt="Nature Reviews Earth & Environment" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/earths-future/"><img src="assets/covers/earths-future.png" alt="Earth's Future" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-cryosphere/"><img src="assets/covers/the-cryosphere.png" alt="The Cryosphere" width="108"></a>
</p>

<p align="center"><b>数学 · 计算 <i>Mathematics &amp; Computation</i></b></p>
<p align="center">
  <a href="English-NaturalScience-Journal-Skills/skills/annals-of-mathematics/"><img src="assets/covers/annals-of-mathematics.png" alt="Annals of Mathematics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/inventiones-mathematicae/"><img src="assets/covers/inventiones-mathematicae.png" alt="Inventiones Mathematicae" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-the-american-mathematical-society/"><img src="assets/covers/journal-of-the-american-mathematical-society.png" alt="J. Amer. Math. Soc." width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-machine-learning-research/"><img src="assets/covers/journal-of-machine-learning-research.png" alt="JMLR" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/ieee-transactions-on-pattern-analysis-and-machine-intelligence/"><img src="assets/covers/ieee-transactions-on-pattern-analysis-and-machine-intelligence.png" alt="IEEE TPAMI" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/communications-on-pure-and-applied-mathematics/"><img src="assets/covers/communications-on-pure-and-applied-mathematics.png" alt="Communications on Pure and Applied Mathematics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/advances-in-mathematics/"><img src="assets/covers/advances-in-mathematics.png" alt="Advances in Mathematics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/duke-mathematical-journal/"><img src="assets/covers/duke-mathematical-journal.png" alt="Duke Mathematical Journal" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/siam-review/"><img src="assets/covers/siam-review.png" alt="SIAM Review" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-the-acm/"><img src="assets/covers/journal-of-the-acm.png" alt="Journal of the ACM" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/acta-mathematica/"><img src="assets/covers/acta-mathematica.png" alt="Acta Mathematica" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/geometry-and-topology/"><img src="assets/covers/geometry-and-topology.png" alt="Geometry & Topology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/foundations-of-computational-mathematics/"><img src="assets/covers/foundations-of-computational-mathematics.png" alt="Foundations of Computational Mathematics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/siam-journal-on-computing/"><img src="assets/covers/siam-journal-on-computing.png" alt="SIAM Journal on Computing" width="108"></a>
</p>

<p align="center"><b>跨学科前沿 <i>Frontiers</i></b></p>
<p align="center">
  <a href="English-NaturalScience-Journal-Skills/skills/science-immunology/"><img src="assets/covers/science-immunology.png" alt="Science Immunology" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/science-robotics/"><img src="assets/covers/science-robotics.png" alt="Science Robotics" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/science-translational-medicine/"><img src="assets/covers/science-translational-medicine.png" alt="Science Translational Medicine" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/trends-in-cognitive-sciences/"><img src="assets/covers/trends-in-cognitive-sciences.png" alt="Trends In Cognitive Sciences" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/science-signaling/"><img src="assets/covers/science-signaling.png" alt="Science Signaling" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/cell-reports-medicine/"><img src="assets/covers/cell-reports-medicine.png" alt="Cell Reports Medicine" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-reviews-methods-primers/"><img src="assets/covers/nature-reviews-methods-primers.png" alt="Nature Reviews Methods Primers" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-reviews-drug-discovery/"><img src="assets/covers/nature-reviews-drug-discovery.png" alt="Nature Reviews Drug Discovery" width="108"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-lancet-digital-health/"><img src="assets/covers/the-lancet-digital-health.png" alt="The Lancet Digital Health" width="108"></a>
</p>
<!-- STEM-WALL-END -->

</details>

按**期刊与会议**组织的 Agent Skill 包索引——每个 skill 覆盖论文生命周期的一个环节：选题、定位核心进展、识别策略、表格与图件规范、复制包 / 数据可得性准备、投稿与修改回复。收录范围横跨以下 **11 个主流学科板块**：**综合·交叉**（综合性大刊、交叉科学、计算社会科学、生物信息、网络科学），**经管与商科**（经济学、金融、会计、管理、营销、运营、信息系统、创新创业），**社会科学**（社会学、人类学、政治学、法学、公共管理、人口学、传播学、地理学、心理学），**人文学科**（历史、哲学、文学、艺术、宗教学），**数学与物理科学**（数学、统计、物理、天文、化学、材料、能源），**生命科学**（细胞、分子、基因组、免疫、微生物、神经、植物、生态演化），**医学与健康**（临床综合、肿瘤、心血管、神经、感染、内科、公共卫生、转化医学），**工程与技术**（控制、通信、电子、电力、机器人、生医工程、制造、航空、土木交通、化工过程），**计算机科学与 AI**（机器学习、人工智能、数据挖掘、自然语言处理、计算机视觉、机器人、人机交互、系统、安全、软件工程），**农业·环境·地球科学**（农业、食品、植物、土壤、作物、环境、气候、地球、大气、水文、海洋），以及**体育科学**（运动人体科学、运动医学、训练学、体育人文社会学）。

每个 pack 都是**针对单一期刊**的方法论沉淀：它编码了某一本期刊的编委偏好、格式规范、识别标准和审稿文化。通用的"科研写作"Skill 包做不到这一点。

---

> ### 🎯 一句话：把"投哪本、怎么写、为什么被拒"变成一套可安装、按刊定制的 AI 工作流。
>
> 你的稿子在 **AER** 卡在识别策略，在 **《管理世界》** 卡在缺中国制度背景，在 **《经济研究》** 卡在缺经典理论文献——**同一篇文章，退稿点完全不同**。一套泛泛的"学术写作"助手永远学不会这种差异。本仓库为每一本期刊单独编码它的编委偏好、格式红线和审稿文化。

### ⚡ 30 秒上手

```bash
# 1) 把本仓库添加为 marketplace（一次即可）
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
# 2) 安装目标期刊的 pack（以 QJE 为例；pack 名见各深度包 / 广度合集页面）
/plugin install qje-skills
/reload-plugins
```

然后把目标期刊的稿子交给它的 workflow skill：

```text
用 qje-workflow 评估我这份稿子离 QJE 的发表标准还差什么，下一步该做什么。
```

**还没定投哪本？** 直接装跨刊工具包，让它替你选：

```bash
/plugin install research-toolkit-skills
```

```text
用 rt-journal-match：这是我的摘要，该投哪几本、按什么顺序投？
```

它会先给稿子画像，再从 **740 本刊/会**的索引里排出 reach / match / safe 三档，并提前写好改投阶梯。

选刊的检索环节不是自说自话，而是**一条可以自己跑的命令**：

```bash
python3 tools/match_venues.py --title "..." --abstract "..." \
        --discipline economics/labor --lane empirical --top 15
python3 tools/match_venues.py --title 中国工业经济      # 也可以直接查刊名或缩写：AER、QJE、NeurIPS
```

评测打的就是这条命令走的同一段代码——1745 篇论文的 gold set 切成调参一半、报数一半，**只给标题**这种最苛刻的问法，留出集 recall@10 = 65.8%；贴上摘要（作者真正会做的事）是 72.5%，给对学科是 77.8%（[`eval/RESULTS.md`](shared-resources/journal-selection/eval/RESULTS.md)）。每本刊/会有**两套词表**：一套来自这个仓库自己写的流程散文，一套来自它实际发表过的文章标题——后者是 2026-08 新增的，只它一项就把标题检索从 45.7% 抬到 65.8%，并把「真实 venue 在任何深度都检索不到」的比例从 15% 压到 3.6%。检索只负责**给出该读哪几本**，投不投仍要打开每本刊自己的 pack 和 source-map 来判断。

定了阶梯还可以算账：`rt-ladder-ev` 把「先冲顶刊再降级」和「直接从第二档起投」换算成月数与最终发出去的概率——真正吃掉一年的是**顺序**，不是某一本刊。

> **只想找某一本刊？**[**CATALOG.md**](CATALOG.md) 按学科列出全部 740 本刊/会，每本都标注了要安装的插件名（机器可读版：[`catalog.json`](catalog.json)）。

### 🧭 目录

| 🧭 入门 · 理念 | 📚 浏览 · 索引 | 🚀 使用 · 协作 |
|---|---|---|
| [快速浏览与布局指南](#-快速浏览与布局指南) | [Skill Pack 一览](#-skill-pack-一览) | [如何使用](#-如何使用) |
| [为什么按期刊](#-为什么要按期刊做-skills) | [根目录 201 个期刊入口](#-根目录-201-个期刊文件夹) | [Pack 选择速查](#-pack-选择速查) |
| [路线图](#-路线图) | [仓库结构](#-仓库结构) | [贡献](#-贡献) |
| [相关项目](#-相关项目) | [维护团队](#-维护团队) | [🌐 English README](README.en.md) |
| [用 StatsPAI 跑数](#statspai) | [自动实证 Showcase](showcase/README.md) | [StatsPAI 任务示例](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/) |

### 📊 覆盖一览

| 板块 | 子领域 | 代表 venue | 形态 |
|------|--------|-----------|------|
| <a id="discipline-cross"></a>🌐 **综合·交叉** | 综合性大刊 · 交叉科学 · 计算社科 · 生物信息 · 网络科学 | Science · PNAS · Nature Communications · Science Advances · PNAS Nexus · Nature Human Behaviour | 深度包 + 英文自然科学广度合集 + 第三方 Nature 系 |
| <a id="discipline-business"></a>💼 **经济学与管理学** | 经济 · 金融 · 管理 · 会计 · 营销 · 运营 · 信息系统 | AER · QJE · JPE · Econometrica · JF · AMJ · TAR · MISQ ·《经济研究》·《管理世界》 | 深度包 + 中英文广度合集 |
| <a id="discipline-social-sciences"></a>🧭 **社会科学** | 社会学 · 人类学 · 政治学 · 心理学 · 教育 · 人口 · 传播 · 公共管理 · 法学 · 地理 | ASR · AJS · APSR · AJPS · JPSP · Demography · POQ · HLR · Progress in Human Geography | 深度包 + 中英文广度合集 |
| <a id="discipline-humanities"></a>🏛 **人文学科** | 历史 · 艺术史 · 哲学 · 文学 · 宗教 · 批评理论 | AHR · PMLA · Mind · Critical Inquiry · The Art Bulletin · JAAR | 深度包 + 英文人文广度合集 |
| <a id="discipline-math-physical"></a>📐 **数学与物理科学** | 数学 · 物理 · 天文 · 化学 · 材料 · 能源 | Annals of Mathematics · PRL · Nature Physics · JACS · Nature Materials · Nature Energy | 深度包 + 英文自然科学广度合集 |
| <a id="discipline-life-sciences"></a>🧬 **生命科学** | 细胞 · 分子 · 基因组 · 免疫 · 微生物 · 神经 · 植物 · 生态演化 | Cell · Cancer Cell · Molecular Cell · Neuron · Immunity · The Plant Cell · eLife | 深度包 + 英文自然科学广度合集 |
| <a id="discipline-medicine-health"></a>🩺 **医学与健康** | 临床综合 · 肿瘤 · 心血管 · 神经 · 感染 · 内科 · 公共健康 · 转化医学 | NEJM · The Lancet · JAMA · BMJ · JCO · Circulation · Blood · Gastroenterology | 深度包 + 临床医学广度合集 + 英文自然科学广度合集 |
| <a id="discipline-engineering-tech"></a>⚙️ **工程与技术** | 控制 · 通信 · 信号 · 电力 · 机器人 · 光子 · 生医工程 · 材料 | Proceedings of the IEEE · TAC · Automatica · Optica · Nature Electronics · Acta Materialia | 英文工程技术广度合集 |
| <a id="discipline-cs-ai"></a>🤖 **计算机科学与 AI** | AI/ML · CV · NLP · 数据挖掘 · 系统 · 数据库 · 安全 · HCI · 理论 | NeurIPS · ICML · ICLR · AAAI · IJCAI · AISTATS · UAI · COLT · MLSys · KDD · WebConf · WSDM · SIGIR · CVPR · ICCV · ACL · EMNLP · ICRA · CHI · SOSP · OSDI · IEEE S&P · ACM CCS · ICSE · NAACL · ECCV · PLDI · SIGMOD · STOC · NSDI · USENIX Security · NDSS · FOCS · SODA · POPL · OOPSLA · VLDB · CIKM · EuroSys · ASPLOS · UIST · CSCW · ISCA · MICRO · RSS · CoRL · INTERSPEECH · COLM · HPCA · IROS · ICDE · ICDM · RecSys · MobiCom · ACM MM · ICASSP · SIGCOMM · EACL · AAMAS · WACV · MobiSys · SenSys · ISSTA · FSE · ASE · PODS · CoNEXT · IMC · IPSN · VIS · ICSME · ECAI · ATC · FAST · PPoPP · CAV · ICALP · PODC · SIGMETRICS · PerCom · SIGGRAPH · INFOCOM · ITCS · HRI · SoCC · DAC · EDBT · TACAS · FAccT · ICDT + 155 个会议 | CS/AI 深度包 + 会议广度合集 |
| <a id="discipline-agri-env-earth"></a>🌱 **农业·环境·地球科学** | 农业系统 · 作物 · 环境科学 · 气候 · 生态保护 · 地球系统 | Field Crops Research · Agricultural Systems · ES&T · Global Environmental Change · Conservation Biology · Global Change Biology | 深度包 + 农业环境广度合集 |
| <a id="discipline-sport-science"></a>🏅 **体育科学** | 运动训练 · 体育教育 · 运动人体科学 · 体育社会科学 | 《体育科学》·《北京体育大学学报》·《上海体育大学学报》 | 中文体育学广度合集 |

<sub>共 <b>303 个 pack / 4202 个 skill</b>。"深度包"= 单刊单会全流程（约 12 个 skill）；"广度合集"= 每个 venue 一个轻量"选刊定位 + 写作风格"skill 加一个 router。</sub>

---

## 🧭 快速浏览与布局指南

可以按三步理解这个仓库：

| 你看到的入口 | 它是什么 | 什么时候用 |
|---|---|---|
| **封面卡和根目录期刊文件夹**，例如 `American-Economic-Review/` 或 `Jingji-Yanjiu/` | 只负责导航；它们指向 canonical skill 位置，故意不放 `SKILL.md`。 | 你在 GitHub 根目录按期刊名浏览。 |
| **深度包**，例如 `Economic-Research-Journal-Skills/`、`Cell-Skills/` 或 `Quarterly-Journal-of-Economics-Skills/` | 单刊全流程工作流，通常含 9-13 个 skills，覆盖选题、定位、方法、表格、投稿和回复。 | 目标期刊已确定，且需要完整投稿生命周期支持。 |
| **广度合集**：`Chinese-SocialScience-Journal-Skills/`、`English-SocialScience-Journal-Skills/`、`English-NaturalScience-Journal-Skills/`、`Engineering-Technology-Journal-Skills/`、`Agriculture-Environment-Journal-Skills/`、`Clinical-Medicine-Journal-Skills/`、`English-Humanities-Journal-Skills/`、`Chinese-Sport-Science-Journal-Skills/`、`Computer-Science-Conference-Skills/` | 每本期刊一个轻量 fit-and-house-style skill，另有 router skill 用于选刊。 | 你需要覆盖 100 本期刊级别的路线图，或还在比较投稿目标。 |
| **第三方收录（外链）**，例如 [nature-skills](https://github.com/Yuan1z0825/nature-skills)、[claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar) 或 [codex-claude-academic-skills](https://github.com/zLanqing/codex-claude-academic-skills) | 第三方上游包或通用学术工具，以外链形式收录（不再 vendored 进本仓库）。 | 你需要跨期刊的研究、写作或工作流支持。 |

经验法则：浏览时从根目录文件夹或封面卡开始；选刊时用广度合集；目标期刊确定后再进入对应深度包。

<details open>
<summary><b>📂 点击展开：仓库根目录的 201 个期刊入口文件夹</b>（100 中文拼音目录 + 100 英文目录 + 1 个独立深度包入口，方便在 GitHub 首页直接按刊名浏览）</summary>

<!-- ROOT-JOURNAL-FOLDERS:START -->

## 📂 根目录 201 个期刊文件夹

为了让用户在仓库首页的根目录就能看到完整的期刊阵列，现在有 201 个轻量入口文件夹：100 本中文经管路线图期刊使用拼音目录名，100 本英文经管 / 商科期刊使用英文题名目录名，另有 1 个独立深度包入口。这些目录只负责导航；真正可安装的 `SKILL.md` 仍保留在对应 bundle 内，因此插件路径和经审计的 skill 计数不会被重复放大。

### 中文经管路线图 · 100 个拼音目录

|  |  |  |  |
|---|---|---|---|
| [Kuaiji-Yu-Jingji-Yanjiu/](Kuaiji-Yu-Jingji-Yanjiu/)<br><sub>《会计与经济研究》</sub> | [Kuaiji-Yanjiu/](Kuaiji-Yanjiu/)<br><sub>《会计研究》</sub> | [Yatai-Jingji/](Yatai-Jingji/)<br><sub>《亚太经济》</sub> | [Shenji-Yu-Jingji-Yanjiu/](Shenji-Yu-Jingji-Yanjiu/)<br><sub>《审计与经济研究》</sub> |
| [Shenji-Yanjiu/](Shenji-Yanjiu/)<br><sub>《审计研究》</sub> | [Zhongguo-Kexueyuan-Yuankan/](Zhongguo-Kexueyuan-Yuankan/)<br><sub>《中国科学院院刊》</sub> | [Jingji-Guanli/](Jingji-Guanli/)<br><sub>《经济管理》</sub> | [Kuaiji-Pinglun/](Kuaiji-Pinglun/)<br><sub>《中国会计评论》</sub> |
| [Jingjixue-Jikan/](Jingjixue-Jikan/)<br><sub>《经济学（季刊）》</sub> | [Zhongguo-Jingji-Wenti/](Zhongguo-Jingji-Wenti/)<br><sub>《中国经济问题》</sub> | [Zhongguo-Gongye-Jingji/](Zhongguo-Gongye-Jingji/)<br><sub>《中国工业经济》</sub> | [Gonggong-Guanli-Pinglun/](Gonggong-Guanli-Pinglun/)<br><sub>《公共管理评论》</sub> |
| [Zhongguo-Nongcun-Jingji/](Zhongguo-Nongcun-Jingji/)<br><sub>《中国农村经济》</sub> | [Zhongguo-Nongcun-Guancha/](Zhongguo-Nongcun-Guancha/)<br><sub>《中国农村观察》</sub> | [Zhongguo-Ruan-Kexue/](Zhongguo-Ruan-Kexue/)<br><sub>《中国软科学》</sub> | [Guanli-Xuebao/](Guanli-Xuebao/)<br><sub>《管理学报》</sub> |
| [Zhongguo-Guanli-Kexue/](Zhongguo-Guanli-Kexue/)<br><sub>《中国管理科学》</sub> | [Zhongguo-Xingzheng-Guanli/](Zhongguo-Xingzheng-Guanli/)<br><sub>《中国行政管理》</sub> | [Jinrong-Pinglun/](Jinrong-Pinglun/)<br><sub>《金融评论》</sub> | [Jingji-Shehui-Tizhi-Bijiao/](Jingji-Shehui-Tizhi-Bijiao/)<br><sub>《经济社会体制比较》</sub> |
| [Xiandai-Riben-Jingji/](Xiandai-Riben-Jingji/)<br><sub>《现代日本经济》</sub> | [Dangdai-Caijing/](Dangdai-Caijing/)<br><sub>《当代财经》</sub> | [Dianzi-Zhengwu/](Dianzi-Zhengwu/)<br><sub>《电子政务》</sub> | [Huadong-Jingji-Guanli/](Huadong-Jingji-Guanli/)<br><sub>《华东经济管理》</sub> |
| [Jingji-Zongheng/](Jingji-Zongheng/)<br><sub>《经济纵横》</sub> | [Jingjixue-Dongtai/](Jingjixue-Dongtai/)<br><sub>《经济学动态》</sub> | [Jingji-Wenti/](Jingji-Wenti/)<br><sub>《经济问题》</sub> | [Jingji-Yanjiu/](Jingji-Yanjiu/)<br><sub>《经济研究》</sub> |
| [Jingji-Pinglun/](Jingji-Pinglun/)<br><sub>《经济评论》</sub> | [Jingji-Kexue/](Jingji-Kexue/)<br><sub>《经济科学》</sub> | [Jingji-Lilun-Yu-Jingji-Guanli/](Jingji-Lilun-Yu-Jingji-Guanli/)<br><sub>《经济理论与经济管理》</sub> | [Jingjixuejia/](Jingjixuejia/)<br><sub>《经济学家》</sub> |
| [Caijing-Kexue/](Caijing-Kexue/)<br><sub>《财经科学》</sub> | [Caimao-Jingji/](Caimao-Jingji/)<br><sub>《财贸经济》</sub> | [Jinrong-Jianguan-Yanjiu/](Jinrong-Jianguan-Yanjiu/)<br><sub>《金融监管研究》</sub> | [Waiguo-Jingji-Yu-Guanli/](Waiguo-Jingji-Yu-Guanli/)<br><sub>《外国经济与管理》</sub> |
| [Zhongguo-Keji-Luntan/](Zhongguo-Keji-Luntan/)<br><sub>《中国科技论坛》</sub> | [Gongcheng-Guanli-Keji-Qianyan/](Gongcheng-Guanli-Keji-Qianyan/)<br><sub>《工程管理科技前沿》</sub> | [Zhili-Yanjiu/](Zhili-Yanjiu/)<br><sub>《治理研究》</sub> | [Chanye-Jingji-Yanjiu/](Chanye-Jingji-Yanjiu/)<br><sub>《产业经济研究》</sub> |
| [Jingji-Wenti-Tansuo/](Jingji-Wenti-Tansuo/)<br><sub>《经济问题探索》</sub> | [Guoji-Jingji-Pinglun/](Guoji-Jingji-Pinglun/)<br><sub>《国际经济评论》</sub> | [Guoji-Jingmao-Tansuo/](Guoji-Jingmao-Tansuo/)<br><sub>《国际经贸探索》</sub> | [Nongye-Jingji-Wenti/](Nongye-Jingji-Wenti/)<br><sub>《农业经济问题》</sub> |
| [Nongye-Jishu-Jingji/](Nongye-Jishu-Jingji/)<br><sub>《农业技术经济》</sub> | [Shangye-Jingji-Yu-Guanli/](Shangye-Jingji-Yu-Guanli/)<br><sub>《商业经济与管理》</sub> | [Zhongyang-Caijing-Daxue-Xuebao/](Zhongyang-Caijing-Daxue-Xuebao/)<br><sub>《中央财经大学学报》</sub> | [Caijing-Yanjiu/](Caijing-Yanjiu/)<br><sub>《财经研究》</sub> |
| [Jinrong-Yanjiu/](Jinrong-Yanjiu/)<br><sub>《金融研究》</sub> | [Guangdong-Caijing-Daxue-Xuebao/](Guangdong-Caijing-Daxue-Xuebao/)<br><sub>《广东财经大学学报》</sub> | [Guanli-Gongcheng-Xuebao/](Guanli-Gongcheng-Xuebao/)<br><sub>《管理工程学报》</sub> | [Guoji-Maoyi-Wenti/](Guoji-Maoyi-Wenti/)<br><sub>《国际贸易问题》</sub> |
| [Jiangxi-Caijing-Daxue-Xuebao/](Jiangxi-Caijing-Daxue-Xuebao/)<br><sub>《江西财经大学学报》</sub> | [Hongguan-Zhiliang-Yanjiu/](Hongguan-Zhiliang-Yanjiu/)<br><sub>《宏观质量研究》</sub> | [Guanli-Xuekan/](Guanli-Xuekan/)<br><sub>《管理学刊》</sub> | [Guanli-Kexue-Xuebao/](Guanli-Kexue-Xuebao/)<br><sub>《管理科学学报》</sub> |
| [Gonggong-Guanli-Xuebao/](Gonggong-Guanli-Xuebao/)<br><sub>《公共管理学报》</sub> | [Shuliang-Jingji-Jishu-Jingji-Yanjiu/](Shuliang-Jingji-Jishu-Jingji-Yanjiu/)<br><sub>《数量经济技术经济研究》</sub> | [Shanghai-Caijing-Daxue-Xuebao/](Shanghai-Caijing-Daxue-Xuebao/)<br><sub>《上海财经大学学报》</sub> | [Shanxi-Caijing-Daxue-Xuebao/](Shanxi-Caijing-Daxue-Xuebao/)<br><sub>《山西财经大学学报》</sub> |
| [Shijie-Jingji/](Shijie-Jingji/)<br><sub>《世界经济》</sub> | [Zhongnan-Caijing-Zhengfa-Daxue-Xuebao/](Zhongnan-Caijing-Zhengfa-Daxue-Xuebao/)<br><sub>《中南财经政法大学学报》</sub> | [Hongguan-Jingji-Yanjiu/](Hongguan-Jingji-Yanjiu/)<br><sub>《宏观经济研究》</sub> | [Guanli-Pinglun/](Guanli-Pinglun/)<br><sub>《管理评论》</sub> |
| [Guanli-Kexue/](Guanli-Kexue/)<br><sub>《管理科学》</sub> | [Guanli-Shijie/](Guanli-Shijie/)<br><sub>《管理世界》</sub> | [Xiandai-Jingji-Tantao/](Xiandai-Jingji-Tantao/)<br><sub>《现代经济探讨》</sub> | [Dangdai-Jingji-Kexue/](Dangdai-Jingji-Kexue/)<br><sub>《当代经济科学》</sub> |
| [Xiandai-Caijing-Tianjin-Caijing-Daxue-Xuebao/](Xiandai-Caijing-Tianjin-Caijing-Daxue-Xuebao/)<br><sub>《现代财经（天津财经大学学报）》</sub> | [Xiandai-Jinrong-Yanjiu/](Xiandai-Jinrong-Yanjiu/)<br><sub>《现代金融研究》</sub> | [Nankai-Guanli-Pinglun/](Nankai-Guanli-Pinglun/)<br><sub>《南开管理评论》</sub> | [Nankai-Jingji-Yanjiu/](Nankai-Jingji-Yanjiu/)<br><sub>《南开经济研究》</sub> |
| [Zuzhi-Yu-Guanli/](Zuzhi-Yu-Guanli/)<br><sub>《组织与管理》</sub> | [Gonggong-Guanli-Yu-Zhengce-Pinglun/](Gonggong-Guanli-Yu-Zhengce-Pinglun/)<br><sub>《公共管理与政策评论》</sub> | [Caizheng-Yanjiu/](Caizheng-Yanjiu/)<br><sub>《财政研究》</sub> | [Gaige/](Gaige/)<br><sub>《改革》</sub> |
| [Jingji-Tizhi-Gaige/](Jingji-Tizhi-Gaige/)<br><sub>《经济体制改革》</sub> | [Yanjiu-Yu-Fazhan-Guanli/](Yanjiu-Yu-Fazhan-Guanli/)<br><sub>《研究与发展管理》</sub> | [Jingji-Yu-Guanli-Yanjiu/](Jingji-Yu-Guanli-Yanjiu/)<br><sub>《经济与管理研究》</sub> | [Caijing-Wenti-Yanjiu/](Caijing-Wenti-Yanjiu/)<br><sub>《财经问题研究》</sub> |
| [Zhengzhi-Jingjixue-Pinglun/](Zhengzhi-Jingjixue-Pinglun/)<br><sub>《政治经济学评论》</sub> | [Nongcun-Jingji/](Nongcun-Jingji/)<br><sub>《农村经济》</sub> | [Keji-Jinbu-Yu-Duice/](Keji-Jinbu-Yu-Duice/)<br><sub>《科技进步与对策》</sub> | [Kexuexue-Yu-Kexue-Jishu-Guanli/](Kexuexue-Yu-Kexue-Jishu-Guanli/)<br><sub>《科学学与科学技术管理》</sub> |
| [Keyan-Guanli/](Keyan-Guanli/)<br><sub>《科研管理》</sub> | [Kexue-Juece/](Kexue-Juece/)<br><sub>《科学决策》</sub> | [Kexue-Guanli-Yanjiu/](Kexue-Guanli-Yanjiu/)<br><sub>《科学管理研究》</sub> | [Zhengquan-Shichang-Daobao/](Zhengquan-Shichang-Daobao/)<br><sub>《证券市场导报》</sub> |
| [Shanghai-Jingji-Yanjiu/](Shanghai-Jingji-Yanjiu/)<br><sub>《上海经济研究》</sub> | [Shehui-Baozhang-Pinglun/](Shehui-Baozhang-Pinglun/)<br><sub>《社会保障评论》</sub> | [Ruan-Kexue/](Ruan-Kexue/)<br><sub>《软科学》</sub> | [Nanfang-Jingji/](Nanfang-Jingji/)<br><sub>《南方经济》</sub> |
| [Laodong-Jingji-Yanjiu/](Laodong-Jingji-Yanjiu/)<br><sub>《劳动经济研究》</sub> | [Kexuexue-Yanjiu/](Kexuexue-Yanjiu/)<br><sub>《科学学研究》</sub> | [Jinrong-Jingjixue-Yanjiu/](Jinrong-Jingjixue-Yanjiu/)<br><sub>《金融经济学研究》</sub> | [Guoji-Jinrong-Yanjiu/](Guoji-Jinrong-Yanjiu/)<br><sub>《国际金融研究》</sub> |
| [Xitong-Gongcheng-Lilun-Yu-Shijian/](Xitong-Gongcheng-Lilun-Yu-Shijian/)<br><sub>《系统工程理论与实践》</sub> | [Shuiwu-Yanjiu/](Shuiwu-Yanjiu/)<br><sub>《税务研究》</sub> | [Shijie-Jingji-Wenhui/](Shijie-Jingji-Wenhui/)<br><sub>《世界经济文汇》</sub> | [Shijie-Jingji-Yanjiu/](Shijie-Jingji-Yanjiu/)<br><sub>《世界经济研究》</sub> |

### 英文经管 / 商科 · 100 个目录

|  |  |  |  |
|---|---|---|---|
| [American-Economic-Review/](American-Economic-Review/)<br><sub>American Economic Review</sub> | [Quarterly-Journal-of-Economics/](Quarterly-Journal-of-Economics/)<br><sub>Quarterly Journal of Economics</sub> | [Journal-of-Political-Economy/](Journal-of-Political-Economy/)<br><sub>Journal of Political Economy</sub> | [Econometrica/](Econometrica/)<br><sub>Econometrica</sub> |
| [Review-of-Economic-Studies/](Review-of-Economic-Studies/)<br><sub>Review of Economic Studies</sub> | [AER-Insights/](AER-Insights/)<br><sub>AER: Insights</sub> | [AEJ-Applied-Economics/](AEJ-Applied-Economics/)<br><sub>AEJ: Applied Economics</sub> | [AEJ-Macroeconomics/](AEJ-Macroeconomics/)<br><sub>AEJ: Macroeconomics</sub> |
| [AEJ-Microeconomics/](AEJ-Microeconomics/)<br><sub>AEJ: Microeconomics</sub> | [AEJ-Economic-Policy/](AEJ-Economic-Policy/)<br><sub>AEJ: Economic Policy</sub> | [Journal-of-Economic-Literature/](Journal-of-Economic-Literature/)<br><sub>Journal of Economic Literature</sub> | [Journal-of-Economic-Perspectives/](Journal-of-Economic-Perspectives/)<br><sub>Journal of Economic Perspectives</sub> |
| [Review-of-Economics-and-Statistics/](Review-of-Economics-and-Statistics/)<br><sub>Review of Economics and Statistics</sub> | [Journal-of-Econometrics/](Journal-of-Econometrics/)<br><sub>Journal of Econometrics</sub> | [Journal-of-Monetary-Economics/](Journal-of-Monetary-Economics/)<br><sub>Journal of Monetary Economics</sub> | [Journal-of-Economic-Growth/](Journal-of-Economic-Growth/)<br><sub>Journal of Economic Growth</sub> |
| [Journal-of-Labor-Economics/](Journal-of-Labor-Economics/)<br><sub>Journal of Labor Economics</sub> | [Journal-of-the-European-Economic-Association/](Journal-of-the-European-Economic-Association/)<br><sub>Journal of the European Economic Association</sub> | [The-Economic-Journal/](The-Economic-Journal/)<br><sub>The Economic Journal</sub> | [RAND-Journal-of-Economics/](RAND-Journal-of-Economics/)<br><sub>RAND Journal of Economics</sub> |
| [Journal-of-International-Economics/](Journal-of-International-Economics/)<br><sub>Journal of International Economics</sub> | [Journal-of-Public-Economics/](Journal-of-Public-Economics/)<br><sub>Journal of Public Economics</sub> | [Journal-of-Development-Economics/](Journal-of-Development-Economics/)<br><sub>Journal of Development Economics</sub> | [Journal-of-Economic-Theory/](Journal-of-Economic-Theory/)<br><sub>Journal of Economic Theory</sub> |
| [Journal-of-Money-Credit-and-Banking/](Journal-of-Money-Credit-and-Banking/)<br><sub>Journal of Money, Credit and Banking</sub> | [Review-of-Economic-Dynamics/](Review-of-Economic-Dynamics/)<br><sub>Review of Economic Dynamics</sub> | [European-Economic-Review/](European-Economic-Review/)<br><sub>European Economic Review</sub> | [Journal-of-Human-Resources/](Journal-of-Human-Resources/)<br><sub>Journal of Human Resources</sub> |
| [International-Economic-Review/](International-Economic-Review/)<br><sub>International Economic Review</sub> | [Experimental-Economics/](Experimental-Economics/)<br><sub>Experimental Economics</sub> | [Journal-of-Applied-Econometrics/](Journal-of-Applied-Econometrics/)<br><sub>Journal of Applied Econometrics</sub> | [Journal-of-Business-and-Economic-Statistics/](Journal-of-Business-and-Economic-Statistics/)<br><sub>Journal of Business & Economic Statistics</sub> |
| [Journal-of-Health-Economics/](Journal-of-Health-Economics/)<br><sub>Journal of Health Economics</sub> | [Journal-of-Environmental-Economics-and-Management/](Journal-of-Environmental-Economics-and-Management/)<br><sub>Journal of Environmental Economics and Management</sub> | [Journal-of-Urban-Economics/](Journal-of-Urban-Economics/)<br><sub>Journal of Urban Economics</sub> | [Games-and-Economic-Behavior/](Games-and-Economic-Behavior/)<br><sub>Games and Economic Behavior</sub> |
| [Journal-of-Law-and-Economics/](Journal-of-Law-and-Economics/)<br><sub>Journal of Law and Economics</sub> | [Journal-of-Law-Economics-and-Organization/](Journal-of-Law-Economics-and-Organization/)<br><sub>Journal of Law, Economics, and Organization</sub> | [World-Development/](World-Development/)<br><sub>World Development</sub> | [World-Bank-Economic-Review/](World-Bank-Economic-Review/)<br><sub>World Bank Economic Review</sub> |
| [IMF-Economic-Review/](IMF-Economic-Review/)<br><sub>IMF Economic Review</sub> | [Annual-Review-of-Economics/](Annual-Review-of-Economics/)<br><sub>Annual Review of Economics</sub> | [Brookings-Papers-on-Economic-Activity/](Brookings-Papers-on-Economic-Activity/)<br><sub>Brookings Papers on Economic Activity</sub> | [Economic-Policy/](Economic-Policy/)<br><sub>Economic Policy</sub> |
| [Journal-of-Risk-and-Uncertainty/](Journal-of-Risk-and-Uncertainty/)<br><sub>Journal of Risk and Uncertainty</sub> | [Quantitative-Economics/](Quantitative-Economics/)<br><sub>Quantitative Economics</sub> | [The-Econometrics-Journal/](The-Econometrics-Journal/)<br><sub>The Econometrics Journal</sub> | [Econometric-Theory/](Econometric-Theory/)<br><sub>Econometric Theory</sub> |
| [Journal-of-Economic-Behavior-and-Organization/](Journal-of-Economic-Behavior-and-Organization/)<br><sub>Journal of Economic Behavior & Organization</sub> | [Journal-of-Economic-Geography/](Journal-of-Economic-Geography/)<br><sub>Journal of Economic Geography</sub> | [Journal-of-Finance/](Journal-of-Finance/)<br><sub>Journal of Finance</sub> | [Journal-of-Financial-Economics/](Journal-of-Financial-Economics/)<br><sub>Journal of Financial Economics</sub> |
| [Review-of-Financial-Studies/](Review-of-Financial-Studies/)<br><sub>Review of Financial Studies</sub> | [Review-of-Finance/](Review-of-Finance/)<br><sub>Review of Finance</sub> | [Journal-of-Financial-and-Quantitative-Analysis/](Journal-of-Financial-and-Quantitative-Analysis/)<br><sub>Journal of Financial and Quantitative Analysis</sub> | [Journal-of-Financial-Intermediation/](Journal-of-Financial-Intermediation/)<br><sub>Journal of Financial Intermediation</sub> |
| [Journal-of-Financial-Markets/](Journal-of-Financial-Markets/)<br><sub>Journal of Financial Markets</sub> | [Journal-of-Banking-and-Finance/](Journal-of-Banking-and-Finance/)<br><sub>Journal of Banking & Finance</sub> | [Journal-of-Corporate-Finance/](Journal-of-Corporate-Finance/)<br><sub>Journal of Corporate Finance</sub> | [Journal-of-International-Money-and-Finance/](Journal-of-International-Money-and-Finance/)<br><sub>Journal of International Money and Finance</sub> |
| [Mathematical-Finance/](Mathematical-Finance/)<br><sub>Mathematical Finance</sub> | [Journal-of-Empirical-Finance/](Journal-of-Empirical-Finance/)<br><sub>Journal of Empirical Finance</sub> | [Financial-Management/](Financial-Management/)<br><sub>Financial Management</sub> | [Academy-of-Management-Journal/](Academy-of-Management-Journal/)<br><sub>Academy of Management Journal</sub> |
| [Academy-of-Management-Review/](Academy-of-Management-Review/)<br><sub>Academy of Management Review</sub> | [Academy-of-Management-Annals/](Academy-of-Management-Annals/)<br><sub>Academy of Management Annals</sub> | [Administrative-Science-Quarterly/](Administrative-Science-Quarterly/)<br><sub>Administrative Science Quarterly</sub> | [Strategic-Management-Journal/](Strategic-Management-Journal/)<br><sub>Strategic Management Journal</sub> |
| [Organization-Science/](Organization-Science/)<br><sub>Organization Science</sub> | [Journal-of-Management/](Journal-of-Management/)<br><sub>Journal of Management</sub> | [Journal-of-Management-Studies/](Journal-of-Management-Studies/)<br><sub>Journal of Management Studies</sub> | [Organization-Studies/](Organization-Studies/)<br><sub>Organization Studies</sub> |
| [Human-Relations/](Human-Relations/)<br><sub>Human Relations</sub> | [Human-Resource-Management/](Human-Resource-Management/)<br><sub>Human Resource Management</sub> | [Journal-of-International-Business-Studies/](Journal-of-International-Business-Studies/)<br><sub>Journal of International Business Studies</sub> | [Research-Policy/](Research-Policy/)<br><sub>Research Policy</sub> |
| [Journal-of-Business-Venturing/](Journal-of-Business-Venturing/)<br><sub>Journal of Business Venturing</sub> | [Entrepreneurship-Theory-and-Practice/](Entrepreneurship-Theory-and-Practice/)<br><sub>Entrepreneurship Theory and Practice</sub> | [Journal-of-Marketing/](Journal-of-Marketing/)<br><sub>Journal of Marketing</sub> | [Journal-of-Marketing-Research/](Journal-of-Marketing-Research/)<br><sub>Journal of Marketing Research</sub> |
| [Marketing-Science/](Marketing-Science/)<br><sub>Marketing Science</sub> | [Journal-of-Consumer-Research/](Journal-of-Consumer-Research/)<br><sub>Journal of Consumer Research</sub> | [Journal-of-Consumer-Psychology/](Journal-of-Consumer-Psychology/)<br><sub>Journal of Consumer Psychology</sub> | [Journal-of-the-Academy-of-Marketing-Science/](Journal-of-the-Academy-of-Marketing-Science/)<br><sub>Journal of the Academy of Marketing Science</sub> |
| [The-Accounting-Review/](The-Accounting-Review/)<br><sub>The Accounting Review</sub> | [Journal-of-Accounting-Research/](Journal-of-Accounting-Research/)<br><sub>Journal of Accounting Research</sub> | [Journal-of-Accounting-and-Economics/](Journal-of-Accounting-and-Economics/)<br><sub>Journal of Accounting and Economics</sub> | [Review-of-Accounting-Studies/](Review-of-Accounting-Studies/)<br><sub>Review of Accounting Studies</sub> |
| [Contemporary-Accounting-Research/](Contemporary-Accounting-Research/)<br><sub>Contemporary Accounting Research</sub> | [Accounting-Organizations-and-Society/](Accounting-Organizations-and-Society/)<br><sub>Accounting, Organizations and Society</sub> | [Management-Science/](Management-Science/)<br><sub>Management Science</sub> | [Operations-Research/](Operations-Research/)<br><sub>Operations Research</sub> |
| [Manufacturing-and-Service-Operations-Management/](Manufacturing-and-Service-Operations-Management/)<br><sub>Manufacturing & Service Operations Management</sub> | [Journal-of-Operations-Management/](Journal-of-Operations-Management/)<br><sub>Journal of Operations Management</sub> | [Production-and-Operations-Management/](Production-and-Operations-Management/)<br><sub>Production and Operations Management</sub> | [MIS-Quarterly/](MIS-Quarterly/)<br><sub>MIS Quarterly</sub> |
| [Information-Systems-Research/](Information-Systems-Research/)<br><sub>Information Systems Research</sub> | [Journal-of-Management-Information-Systems/](Journal-of-Management-Information-Systems/)<br><sub>Journal of Management Information Systems</sub> | [Journal-of-the-Association-for-Information-Systems/](Journal-of-the-Association-for-Information-Systems/)<br><sub>Journal of the Association for Information Systems</sub> | [INFORMS-Journal-on-Computing/](INFORMS-Journal-on-Computing/)<br><sub>INFORMS Journal on Computing</sub> |

### 独立深度包入口 · 1 个目录

|  |
|---|
| [Xitong-Gongcheng-Xuebao/](Xitong-Gongcheng-Xuebao/)<br><sub>《系统工程学报》</sub> |

<!-- ROOT-JOURNAL-FOLDERS:END -->

</details>

---

## 🎯 为什么要"按期刊"做 Skills？

不同顶刊对手稿的约束**显著不同**：

- **AER** 退稿点常在识别策略（TWFE、弱 IV、naive RDD）
- **《管理世界》** 退稿点常在缺中国制度背景
- **《经济研究》** 退稿点常在缺经典理论文献

一套"经济学写作"Skill 不可能同时编码这些差异。本索引下的每个 pack 都是按期刊定制的。

---

## 🔬 一个深度包里有什么？

以最完整的 **《经济研究》深度包**（18 个 skill）为例：一个深度包就是把一篇实证论文从选题到回复审稿的**完整生命周期**，拆成可被 agent 逐环节调用的工序。每个 skill 只负责一个环节，但都编码了**这一本期刊**的具体红线，而不是泛泛的"学术写作"。

| 阶段 | Skills | 它替你把关什么 |
|------|--------|----------------|
| **① 选题与定位** | `er-topic-selection` · `er-literature-review` · `er-theory-hypotheses` | 理论贡献是否够格、文献站位、假设链条 |
| **② 实证设计** | `er-identification` · `er-data-sample` · `er-mechanism` · `er-heterogeneity` · `er-robustness` | 识别策略、数据口径、机制与异质性、稳健性 |
| **③ 写作成稿** | `er-introduction` · `er-abstract` · `er-tables-figures` · `er-style` · `er-policy-implication` | 引言叙事、中文提要规范、表图格式、政策含义 |
| **④ 投稿与修改** | `er-reviewer-lens` · `er-reproducibility` · `er-submission` · `er-rebuttal` | 审稿人视角自检、复制包、投稿前 preflight、逐条回复 |
| **⑤ 编排** | `er-workflow` | 贯穿全程，决定下一步该调用哪个 skill |

> **深度包 vs 广度合集：** 一个**广度合集**里的期刊只有 1 个"选刊定位 + 写作风格"轻量 skill —— 适合**选刊阶段**横向比较；目标定下来后，再装对应**深度包**走完整 18 步流程。不同期刊的深度包阶段数略有差异（约 11–18 步）。

---

## 📚 Skill Pack 一览

> **收录范围。** 本索引聚焦**经管社科中英文顶刊**、**人文与广义社科顶刊**（社会学 / 人类学 / 法学 / 地理学 / 政治学 / 心理学 / 人口学 / 传播 / 历史 / 艺术 / 哲学 / 文学 / 宗教）、**自然科学 / 临床 / 物理 / 环境 / 农业英文顶刊**、**工程技术英文顶刊**，以及 **AI 优先的计算机科学顶会**。每个重点期刊都是一个**深度包**（单刊全流程，约 12 步）；九个**广度合集**则为每个 venue 提供一个“选刊/选会定位 + 写作风格”技能——[Computer-Science-Conference-Skills](Computer-Science-Conference-Skills/) 覆盖 155 个 CS 会议 + router，[Chinese-SocialScience-Journal-Skills](Chinese-SocialScience-Journal-Skills/) 覆盖 103 个中文社科期刊 profile，[English-SocialScience-Journal-Skills](English-SocialScience-Journal-Skills/) 覆盖 100 本英文主流经管/商科期刊，[English-NaturalScience-Journal-Skills](English-NaturalScience-Journal-Skills/) 覆盖 154 本英文主流自然科学/临床/物理/形式科学期刊，[Engineering-Technology-Journal-Skills](Engineering-Technology-Journal-Skills/) 覆盖 40 本英文工程技术旗舰期刊，[Agriculture-Environment-Journal-Skills](Agriculture-Environment-Journal-Skills/) 覆盖 30 本英文农业·环境·地球科学旗舰期刊，[Clinical-Medicine-Journal-Skills](Clinical-Medicine-Journal-Skills/) 覆盖 30 本英文临床专科旗舰期刊，[English-Humanities-Journal-Skills](English-Humanities-Journal-Skills/) 覆盖 36 本英文人文旗舰期刊，[Chinese-Sport-Science-Journal-Skills](Chinese-Sport-Science-Journal-Skills/) 覆盖 12 本中文体育学旗舰期刊。重点中文期刊、英文侧的 AER、以及 5 本自然科学旗舰（Science、Cell、PNAS、NEJM、The Lancet），有意同时以两种形态收录。自然科学另以**自有深度包**形态提供，与收录的第三方 Nature 包并列。

### 计算机科学 · AI 优先会议广度合集

| 合集 | Pack | 覆盖 | 技能数 |
|------|------|------|-------:|
| **155 个 CS/AI 会议 profile** | [Computer-Science-Conference-Skills/](Computer-Science-Conference-Skills/) | 155 个会议 skill + `cs-ai-conference-workflow` 路由 | 156 |

### 计算机科学 · AI 优先会议深度包

| 会议 | Pack | 覆盖 | 技能数 |
|------|------|------|-------:|
| **NeurIPS** Conference on Neural Information Processing Systems | [NeurIPS-Skills/](NeurIPS-Skills/) | 主会投稿、OpenReview 作者回复、camera-ready、artifact、可复现性、补充材料、审稿流程、写作风格、相关工作、实验、workflow 与选题定位 | 12 |
| **ICML** International Conference on Machine Learning | [ICML-Skills/](ICML-Skills/) | 主会投稿、OpenReview rebuttal、PMLR camera-ready、artifact、可复现性、补充材料、审稿流程、写作风格、相关工作、实验、workflow 与选题定位 | 12 |
| **ICLR** International Conference on Learning Representations | [ICLR-Skills/](ICLR-Skills/) | OpenReview 投稿、作者讨论、camera-ready、artifact、可复现性、补充材料、审稿流程、写作风格、相关工作、实验、workflow 与选题定位 | 12 |
| **AAAI** AAAI Conference on Artificial Intelligence | [AAAI-Skills/](AAAI-Skills/) | 主技术轨投稿、两阶段审稿、rebuttal、AI-assisted review 处理、camera-ready、artifact、可复现性、补充材料、写作风格、实验、workflow 与选题定位 | 12 |
| **IJCAI** International Joint Conference on Artificial Intelligence | [IJCAI-Skills/](IJCAI-Skills/) | Chairing Tool 投稿、两阶段审稿、1 页 author response、camera-ready、artifact、可复现性、补充材料、相关工作、实验、workflow 与选题定位 | 12 |
| **AISTATS** International Conference on Artificial Intelligence and Statistics | [AISTATS-Skills/](AISTATS-Skills/) | OpenReview 投稿、text-only author-reviewer discussion、PMLR camera-ready、artifact、可复现性 checklist、补充材料、统计写作、实验、workflow 与选题定位 | 12 |
| **UAI** Conference on Uncertainty in Artificial Intelligence | [UAI-Skills/](UAI-Skills/) | AUAI 主会 OpenReview 投稿、作者回复、PMLR camera-ready、artifact、可复现性、补充材料、概率建模写作、实验、workflow 与选题定位 | 12 |
| **COLT** Conference on Learning Theory | [COLT-Skills/](COLT-Skills/) | 学习理论投稿、证明组织与附录、作者回复、PMLR camera-ready、理论型可复现性与代码规范、审稿流程、写作风格、相关工作、workflow 与选题定位 | 12 |
| **MLSys** Conference on Machine Learning and Systems | [MLSys-Skills/](MLSys-Skills/) | Research/Industrial 双轨投稿、artifact evaluation 徽章、性能测量方法学、可复现性、补充材料、审稿流程、系统写作、实验、workflow 与选题定位 | 12 |
| **KDD** ACM SIGKDD Conference on Knowledge Discovery and Data Mining | [KDD-Skills/](KDD-Skills/) | Research/ADS 双轨与双投稿周期、sigconf 与 ACM TAPS、rebuttal 与 Resubmit、部署证据、可复现性、补充材料、实验、workflow 与选题定位 | 12 |
| **The Web Conference** ACM Web Conference (WWW) | [The-Web-Conference-Skills/](The-Web-Conference-Skills/) | 十研究轨选择、EasyChair 投稿、摘要期作者名单冻结、单 PDF 12 页页数算术、7 篇投稿上限、rebuttal、camera-ready、可复现性、实验、workflow 与选题定位 | 12 |
| **WSDM** ACM International Conference on Web Search and Data Mining | [WSDM-Skills/](WSDM-Skills/) | EasyChair 投稿、含附录页数预算、ethical-considerations 必备节、无 rebuttal 场景下的防桌拒、匿名化、审稿流程、写作风格、实验、workflow 与选题定位 | 12 |
| **SIGIR** ACM SIGIR Conference on Research and Development in Information Retrieval | [SIGIR-Skills/](SIGIR-Skills/) | full/short 双格式页数预算（附录计内）、per-track OpenReview、PC 提名义务、IR 评测严谨性（测试集/显著性）、ACM TAPS、可复现性、workflow 与选题定位 | 12 |
| **CVPR** IEEE/CVF Conference on Computer Vision and Pattern Recognition | [CVPR-Skills/](CVPR-Skills/) | 摘要注册与 OpenReview profile 义务、8 页含图表限制、Compute Reporting Form、reviewer 义务、超大规模评审、补充材料、CVF 开放获取 camera-ready、workflow 与选题定位 | 12 |
| **ICCV** IEEE/CVF International Conference on Computer Vision | [ICCV-Skills/](ICCV-Skills/) | 双年届会节奏与 CVPR/ECCV 三角改投策略、OpenReview 注册、审稿流程、rebuttal、补充材料、可复现性、CVF 开放获取 camera-ready、实验、workflow 与选题定位 | 12 |
| **ACL** Annual Meeting of the Association for Computational Linguistics | [ACL-Skills/](ACL-Skills/) | ACL Rolling Review 周期与 commitment 两段制、long/short 页数规则、Responsible NLP checklist、Findings 层级、meta-review 应对、ACL Anthology camera-ready、workflow 与选题定位 | 12 |
| **EMNLP** Conference on Empirical Methods in Natural Language Processing | [EMNLP-Skills/](EMNLP-Skills/) | ARR 投稿与 EMNLP commitment、实证基准与误差分析文化、long/short 格式、Findings 层级、伦理评审、demo/industry 轨、可复现性、实验、workflow 与选题定位 | 12 |
| **ICRA** IEEE International Conference on Robotics and Automation | [ICRA-Skills/](ICRA-Skills/) | PaperPlaza 投稿、6+2 页规则、RA-L 与直投双通道决策、视频附件规范、真机实验预期、单盲评审、IEEE Xplore camera-ready、实验、workflow 与选题定位 | 12 |
| **CHI** ACM CHI Conference on Human Factors in Computing Systems | [CHI-Skills/](CHI-Skills/) | PCS 投稿、subcommittee 选择策略、贡献类型多样性、字数规范（无固定页限）、1AC/2AC 评审与 rebuttal、无障碍 camera-ready、视频 figure、workflow 与选题定位 | 12 |
| **SOSP** ACM Symposium on Operating Systems Principles | [SOSP-Skills/](SOSP-Skills/) | HotCRP 投稿、12 页正文规则、双盲与冲突申报、作者回应、sysartifacts 徽章、SIGOPS Hall of Fame 传承、SOSP/OSDI 双年会改投日历、workflow 与选题定位 | 12 |
| **OSDI** USENIX Symposium on Operating Systems Design and Implementation | [OSDI-Skills/](OSDI-Skills/) | USENIX 开放获取、HotCRP 投稿、12 页无附录规则、artifact 徽章（Available/Functional/Reproduced）、回应流程、系统实验方法学、workflow 与选题定位 | 12 |
| **IEEE S&P** IEEE Symposium on Security and Privacy | [IEEE-SP-Skills/](IEEE-SP-Skills/) | 多 cycle 投稿与 Revise 大修路径、compsoc 13+5 页格式、ORCID 强制匹配、Research Ethics Committee 与负责任披露、SoK 论文类型、artifact 徽章、workflow 与选题定位 | 12 |
| **ACM CCS** ACM Conference on Computer and Communications Security | [ACM-CCS-Skills/](ACM-CCS-Skills/) | 双 cycle HotCRP 投稿、sigconf 12 页正文、ethics considerations 附录、minor revision 机制、ACM artifact 徽章梯、四大安全会改投日历、workflow 与选题定位 | 12 |
| **ICSE** IEEE/ACM International Conference on Software Engineering | [ICSE-Skills/](ICSE-Skills/) | 双 cycle research track、10+2 页 IEEE 格式、双匿名与开放科学政策、threats-to-validity 文化、NIER/SEIP/Demo 改投、artifact 徽章、workflow 与选题定位 | 12 |
| **NAACL** Nations of the Americas Chapter of the ACL | [NAACL-Skills/](NAACL-Skills/) | ARR 投稿与 commitment、2024 更名与美洲身份、隔年办会现实（2026 停办）、Findings 层级、Responsible NLP checklist、主题轨、workflow 与选题定位 | 12 |
| **ECCV** European Conference on Computer Vision | [ECCV-Skills/](ECCV-Skills/) | 偶数年节奏与 CVPR/ICCV 改投三角、LNCS 单栏 14 页含图表、一页 rebuttal、Springer + ECVA 开放获取（非 CVF）、审稿义务执法、workflow 与选题定位 | 12 |
| **PLDI** ACM SIGPLAN Conference on Programming Language Design and Implementation | [PLDI-Skills/](PLDI-Skills/) | PACMPL 期刊化出版、HotCRP 双盲、20 页 acmsmall、SIGPLAN 实证评测指南、Zenodo artifact 徽章、SIGPLAN 家族改投、workflow 与选题定位 | 12 |
| **SIGMOD** ACM SIGMOD International Conference on Management of Data | [SIGMOD-Skills/](SIGMOD-Skills/) | PACMMOD 多轮投稿与修订结果、ARI 可复现性徽章、双盲跨轮匿名、industrial 轨、VLDB/PVLDB 改投抉择、workflow 与选题定位 | 12 |
| **STOC** ACM Symposium on Theory of Computing | [STOC-Skills/](STOC-Skills/) | SIGACT 旗舰理论会、arXiv 全文版文化、证明组织与可重derive性、STOC/FOCS 改投日历、TheoryFest、workflow 与选题定位 | 12 |
| **NSDI** USENIX Symposium on Networked Systems Design and Implementation | [NSDI-Skills/](NSDI-Skills/) | 一年双截止日历、网络系统边界（对 OSDI/SOSP）、USENIX 开放获取、sysartifacts 徽章、部署证据文化、workflow 与选题定位 | 12 |
| **USENIX Security** USENIX Security Symposium | [USENIX-Security-Skills/](USENIX-Security-Skills/) | 双 cycle 与 Shepherd Approval 机制（'26 取消 Major Revision）、13 页 + 伦理与开放科学必备附录、两阶段 artifact 评审、四大安全会改投、workflow 与选题定位 | 12 |
| **NDSS** Network and Distributed System Security Symposium | [NDSS-Skills/](NDSS-Skills/) | 双周期两轮评审含 early reject、Minor/Major Revision、Ethics Review Board、Internet Society 免费开放获取、secartifacts 徽章、workflow 与选题定位 | 12 |
| **FOCS** IEEE Symposium on Foundations of Computer Science | [FOCS-Skills/](FOCS-Skills/) | IEEE TCMF 理论旗舰、STOC/FOCS 春秋双拍改投、arXiv 全文版文化、证明组织、Machtey 奖谱系、workflow 与选题定位 | 12 |
| **SODA** ACM-SIAM Symposium on Discrete Algorithms | [SODA-Skills/](SODA-Skills/) | ACM-SIAM 联办与一月会期、理论三角日历、SOSA/ALENEX/ANALCO 卫星会路由、SIAM 格式规范、workflow 与选题定位 | 12 |
| **POPL** ACM SIGPLAN Symposium on Principles of Programming Languages | [POPL-Skills/](POPL-Skills/) | PACMPL 出版、25 页正文上限、2023 起全双盲、条件录用与强制修订、机械化证明 artifact 文化（Coq/Lean 无 admit）、workflow 与选题定位 | 12 |
| **OOPSLA** ACM SIGPLAN OOPSLA (SPLASH) | [OOPSLA-Skills/](OOPSLA-Skills/) | PACMPL 两轮投稿制、四种评审结果与跨轮 Major Revision、23/25 页 acmsmall、Data-Availability 声明、SPLASH 伞形结构、workflow 与选题定位 | 12 |
| **VLDB** International Conference on Very Large Data Bases | [VLDB-Skills/](VLDB-Skills/) | PVLDB 每月滚动投稿与修订窗口、选月策略、可复现性徽章、scalable data science 等轨制、SIGMOD/PVLDB 改投抉择、workflow 与选题定位 | 12 |
| **CIKM** ACM International Conference on Information and Knowledge Management | [CIKM-Skills/](CIKM-Skills/) | IR+DM+KM 三社区定位、full/short/resource 轨、对 SIGIR/WSDM/KDD 的秋季改投角色、知识图谱与企业场景、workflow 与选题定位 | 12 |
| **EuroSys** European Conference on Computer Systems | [EuroSys-Skills/](EuroSys-Skills/) | 欧洲 SIGOPS 旗舰、双截止日历、系统会改投矩阵、sysartifacts 徽章、HotCRP 双盲、workflow 与选题定位 | 12 |
| **ASPLOS** ACM ASPLOS | [ASPLOS-Skills/](ASPLOS-Skills/) | 体系结构+PL+OS 交叉定位、多截止周期与修订机制、硬件评测方法学（模拟器/真机/FPGA）、ACM artifact 徽章、workflow 与选题定位 | 12 |
| **UIST** ACM Symposium on User Interface Software and Technology | [UIST-Skills/](UIST-Skills/) | 界面系统贡献门槛（技术/硬件/工具包）、PCS 投稿、视频 figure 演示文化、CHI vs UIST 路由、单轨社区、workflow 与选题定位 | 12 |
| **CSCW** ACM CSCW / PACMHCI | [CSCW-Skills/](CSCW-Skills/) | PACMHCI 期刊机制与 2027 起滚动投稿转型（双机制并教）、R&R 文化、质性+量化方法多元、敏感社区数据匿名化、workflow 与选题定位 | 12 |
| **ISCA** ACM/IEEE International Symposium on Computer Architecture | [ISCA-Skills/](ISCA-Skills/) | 体系结构旗舰六月档、rebuttal 与修订机制、模拟方法学严谨性（gem5/负载选择）、artifact 评审、ISCA/MICRO/ASPLOS/HPCA 改投日历、workflow 与选题定位 | 12 |
| **MICRO** IEEE/ACM International Symposium on Microarchitecture | [MICRO-Skills/](MICRO-Skills/) | 微体系结构十月档、双盲与 rebuttal、流水线级模拟与功耗建模证据、Test-of-Time 传承、workflow 与选题定位 | 12 |
| **RSS** Robotics: Science and Systems | [RSS-Skills/](RSS-Skills/) | 单轨精选与科学主张门槛、roboticsproceedings 免费开放获取、ICRA/IROS/RSS/CoRL 改投日历、真机证据、workflow 与选题定位 | 12 |
| **CoRL** Conference on Robot Learning | [CoRL-Skills/](CoRL-Skills/) | 机器人学习交叉定位（对 ICRA/RSS/NeurIPS/ICLR 的路由）、OpenReview rebuttal、PMLR、sim-to-real 与评测集统计严谨性、workflow 与选题定位 | 12 |
| **INTERSPEECH** Annual Conference of ISCA | [INTERSPEECH-Skills/](INTERSPEECH-Skills/) | 语音旗舰 4 页+引文格式、ISCA 档案开放获取、WER/MOS 评测与显著性检验、语料许可卫生、workflow 与选题定位 | 12 |
| **COLM** Conference on Language Modeling | [COLM-Skills/](COLM-Skills/) | 2024 新创 LM 专会定位（对 ACL/EMNLP/ICLR/NeurIPS 的路由）、OpenReview rebuttal、评测污染与算力披露、API 模型可复现性告诫、workflow 与选题定位 | 12 |
| **HPCA** IEEE International Symposium on High-Performance Computer Architecture | [HPCA-Skills/](HPCA-Skills/) | 冬季开会/七月截稿档期、IEEE-CS TCCA 主办与 IEEE reproducibility badging（非 ACM）、11 页正文+全作者引文、单一 rebuttal/revision 窗口、ISCA/MICRO/ASPLOS/HPCA 改投、workflow 与选题定位 | 12 |
| **IROS** IEEE/RSJ International Conference on Intelligent Robots and Systems | [IROS-Skills/](IROS-Skills/) | 秋季 IEEE/RSJ 大会、PaperPlaza 投稿、6+2 页含引文、视频 60s/10MB、2026 转双匿名、ICRA/IROS/RSS/CoRL 改投日历、workflow 与选题定位 | 12 |
| **ICDE** IEEE International Conference on Data Engineering | [ICDE-Skills/](ICDE-Skills/) | 两轮投稿与修订机制、CMT、IEEE 12 页格式、SIGMOD/VLDB/ICDE 三角路由、TKDE 关系、10 年影响力奖谱系、workflow 与选题定位 | 12 |
| **ICDM** IEEE International Conference on Data Mining | [ICDM-Skills/](ICDM-Skills/) | IEEE 数据挖掘旗舰（对 KDD/CIKM/WSDM/SDM 路由）、严格匿名、无 rebuttal 传统、录用时 regular/short 降级机制、10 年最高影响力奖谱系、workflow 与选题定位 | 12 |
| **RecSys** ACM Conference on Recommender Systems | [RecSys-Skills/](RecSys-Skills/) | 单一推荐社区路由、专设 Reproducibility track、offline/online 与 off-policy 评测、Industry 密度、ACM 双栏 8 页、2026 取消 LBR 新增 R&P Notes、workflow 与选题定位 | 12 |
| **MobiCom** ACM International Conference on Mobile Computing and Networking | [MobiCom-Skills/](MobiCom-Skills/) | SIGMOBILE 旗舰（对 MobiSys/SenSys/NSDI 路由）、一年双截止与修订、真机测试床与 RF/能耗测量严谨性、artifact 徽章、workflow 与选题定位 | 12 |
| **ACM MM** ACM International Conference on Multimedia | [ACM-MM-Skills/](ACM-MM-Skills/) | SIGMM 旗舰与多媒体 vs 纯 CV 边界（对 CVPR/ICCV 路由）、主题域投稿结构、sigconf 格式与 rebuttal、Brave New Ideas/Grand Challenges 轨、workflow 与选题定位 | 12 |
| **ICASSP** IEEE International Conference on Acoustics, Speech and Signal Processing | [ICASSP-Skills/](ICASSP-Skills/) | IEEE SPS 全信号处理旗舰（对 INTERSPEECH 路由）、4+1 页格式、单盲 + 可选 rebuttal（只给主席看，不转回审稿人）、CMS 投稿门户（非 CMT）、九月档期、SPL/TASLP 期刊延续、workflow 与选题定位 | 12 |
| **SIGCOMM** ACM SIGCOMM Conference | [SIGCOMM-Skills/](SIGCOMM-Skills/) | 单一年度截稿、research/experience 双轨、early-reject + rebuttal + shepherd 主持的 one-shot revision、TAPS 出版、ACM artifact 徽章、SIGCOMM/NSDI/MobiCom 路由、workflow 与选题定位 | 12 |
| **EACL** European Chapter of the ACL | [EACL-Skills/](EACL-Skills/) | *ACL 家族欧洲分会、ARR 单周期与 commitment、long/short + Findings、Responsible NLP checklist、区域分会轮换路由（对 ACL/EMNLP/NAACL）、workflow 与选题定位 | 12 |
| **AAMAS** Autonomous Agents and Multiagent Systems | [AAMAS-Skills/](AAMAS-Skills/) | IFAAMAS 多智能体旗舰、OpenReview 双盲、Main/AAAI-track/JAAMAS-track/Blue Sky 多轨、8 页 + 引文不限、JAAMAS 期刊关系、workflow 与选题定位 | 12 |
| **WACV** IEEE/CVF Winter Conference on Applications of Computer Vision | [WACV-Skills/](WACV-Skills/) | 双轮 Revise-and-Resubmit、Applications/Algorithms 双轨、CVF 开放获取 + IEEE Xplore、CVPR/ICCV/ECCV/WACV 冬季路由、8 页、workflow 与选题定位 | 12 |
| **MobiSys** ACM Conference on Mobile Systems, Applications, and Services | [MobiSys-Skills/](MobiSys-Skills/) | SIGMOBILE 移动系统与应用旗舰、on-device 评测严谨性（能耗/延迟/部署）、artifact 徽章、对 MobiCom/SenSys/NSDI 路由、workflow 与选题定位 | 12 |
| **SenSys** ACM Conference on Embedded Networked Sensor Systems | [SenSys-Skills/](SenSys-Skills/) | SIGMOBILE 传感/嵌入式/IoT 旗舰、真实部署与低功耗测量严谨性、强 artifact 文化、对 MobiCom/MobiSys/IPSN 路由、workflow 与选题定位 | 12 |
| **ISSTA** ACM SIGSOFT International Symposium on Software Testing and Analysis | [ISSTA-Skills/](ISSTA-Skills/) | 软件测试与分析旗舰、18 页规则、Major-Revision 双阶段、ACM 徽章 + Zenodo 文化、Defects4J 类基准严谨性、对 ICSE/FSE/ASE 路由、workflow 与选题定位 | 12 |
| **ESEC/FSE** ACM Conference on the Foundations of Software Engineering | [FSE-Skills/](FSE-Skills/) | SIGSOFT 基础 SE 旗舰、PACMSE 期刊化多周期、双盲 + 开放科学、threats-to-validity 文化（独立于 ICSE）、对 ICSE/ASE/ISSTA 路由、workflow 与选题定位 | 12 |
| **ASE** IEEE/ACM International Conference on Automated Software Engineering | [ASE-Skills/](ASE-Skills/) | 自动化软件工程旗舰、IEEE/ACM 双主办双论文集、10+2 页（2027 用 IEEE 格式，2026 用 acmart）、双盲 + early-rejection、Available/Reusable 徽章、"自动化即贡献"选题、对 ICSE/FSE/ISSTA 路由、workflow 与选题定位 | 12 |
| **ICSME** IEEE International Conference on Software Maintenance and Evolution | [ICSME-Skills/](ICSME-Skills/) | 软件维护与演化旗舰、IEEE 单轮 early-decision、IEEEtran 10+2、Journal-First/Registered-Reports/RENE 轨、mining-software-repositories 证据文化、ROSE 研究对象徽章、对 ICSE/FSE/ASE 路由、workflow 与选题定位 | 12 |
| **PODS** ACM Symposium on Principles of Database Systems | [PODS-Skills/](PODS-Skills/) | 数据库理论旗舰、与 SIGMOD 同址、多投稿周期、EasyChair 轻量双盲、acmsmall 15 页 + 随文证明附录、以证明附录/arXiv 完整版替代 artifact、带 shepherd 的 revision、对 SIGMOD/VLDB/ICDE 路由、workflow 与选题定位 | 12 |
| **CoNEXT** ACM Conference on emerging Networking EXperiments and Technologies | [CoNEXT-Skills/](CoNEXT-Skills/) | 网络实验与技术旗舰、每年两个投稿周期汇入一个年度程序、PACMNET 期刊化、one-shot major revision + shepherd、复现委员会徽章、对 SIGCOMM/NSDI/IMC 路由、workflow 与选题定位 | 12 |
| **IMC** ACM Internet Measurement Conference | [IMC-Skills/](IMC-Skills/) | 互联网测量旗舰、观测点代表性与数据集发布、强制 Ethics 关卡与 IRB/责任披露、双截止日 One-Shot-Revision、Replicability Track、社区贡献奖、对 SIGCOMM/NSDI/CoNEXT 路由、workflow 与选题定位 | 12 |
| **IPSN** ACM/IEEE Conference on Information Processing in Sensor Networks | [IPSN-Skills/](IPSN-Skills/) | 传感网信息处理旗舰、IP/SPOTS 双轨、CPS-IoT Week 同址、ACM 主模板 12 页、硬件 artifact 复现、TinyML/压缩感知/定位、已并入新 SenSys 的投稿导流、对 SenSys/MobiSys/MobiCom 路由、workflow 与选题定位 | 12 |
| **VIS** IEEE Visualization Conference | [VIS-Skills/](VIS-Skills/) | 数据可视化旗舰、论文以 IEEE TVCG 期刊集成发表、两轮含 conditional-accept、PCS/VGTC 9+2、六大领域模型、Graphics Replicability Stamp、任务-编码论证评估文化、workflow 与选题定位 | 12 |
| **ECAI** European Conference on Artificial Intelligence | [ECAI-Skills/](ECAI-Skills/) | 欧洲通用 AI 旗舰（EurAI）、双身份格式（独立版 + PAIS：2024/2025 为 IOS Press FAIA 7+1，2027 为 7+2、出版方待公布；合办 IJCAI-ECAI 2026 为 `ijcai.sty` 7+2）、abstract→full 两截止、summary-reject + 单轮 rebuttal、无 artifact 徽章轨、对 AAMAS/KDD/UAI 路由、workflow 与选题定位 | 12 |
| **ATC** USENIX / ACM SIGOPS Annual Technical Conference | [ATC-Skills/](ATC-Skills/) | 广义实用系统旗舰、2026 年 USENIX→ACM SIGOPS 转型、两轮扩展摘要门、部署系统/经验论文通道、shepherding 条件录用、USENIX 血统 artifact 徽章、对 OSDI/NSDI/EuroSys/SOSP 路由、workflow 与选题定位 | 12 |
| **FAST** USENIX Conference on File and Storage Technologies | [FAST-Skills/](FAST-Skills/) | 存储专属旗舰、真机测量与写放大/尾延迟/耐久/崩溃一致性证据、两截止日 + one-shot revision、USENIX 三徽章、SNIA/YCSB trace 文化、对 OSDI/ATC/EuroSys 路由、workflow 与选题定位 | 12 |
| **PPoPP** ACM SIGPLAN Symposium on Principles and Practice of Parallel Programming | [PPoPP-Skills/](PPoPP-Skills/) | 并行编程旗舰、"并行是否为要点"选题、并发正确性 + 可扩展性双证据门、acmart sigplan 双栏 10 页、double-blind + rebuttal、与 CGO 共享徽章政策、对 PLDI/ASPLOS/POPL 路由、workflow 与选题定位 | 12 |
| **CAV** International Conference on Computer Aided Verification | [CAV-Skills/](CAV-Skills/) | 形式化验证旗舰、Springer LNCS 开放获取、Regular/Tool/Application/Industrial 多轨与部分双盲、两阶段 early-reject 评审、AEC 三徽章、SV-COMP/SMT-COMP 基准与证明证书文化、对 POPL/PLDI 路由、workflow 与选题定位 | 12 |
| **ICALP** EATCS International Colloquium on Automata, Languages, and Programming | [ICALP-Skills/](ICALP-Skills/) | 欧洲理论旗舰、Track A/B 双委员会、单一二月截止、LIPIcs 开放获取 15 页 + full version、轻量双盲、无 artifact 而以证明严谨/可验证证书替代、对 STOC/FOCS/SODA 路由、workflow 与选题定位 | 12 |
| **PODC** ACM Symposium on Principles of Distributed Computing | [PODC-Skills/](PODC-Skills/) | 分布式计算理论旗舰、与 SPAA 同址、10 页 merits + Brief Announcements、acmart 轻量双盲、消息传递/共享内存 + 失败模型证明文化（无 artifact）、与 PODS 命名区分、对 STOC/SODA/DISC 路由、workflow 与选题定位 | 12 |
| **SIGMETRICS** ACM SIGMETRICS Conference (Measurement & Modeling of Systems) | [SIGMETRICS-Skills/](SIGMETRICS-Skills/) | 系统性能评测旗舰、POMACS 三滚动周期期刊模型、one-shot revision + 强制 shepherding、性能上界证明 + 测量验证双文化、acmsmall 20 页、对 IMC/SIGCOMM/NSDI 路由、workflow 与选题定位 | 12 |
| **PerCom** IEEE International Conference on Pervasive Computing and Communications | [PerCom-Skills/](PerCom-Skills/) | 以人为中心普适计算旗舰、IEEEtran 9+1、early-rejection 关卡的单轮 rebuttal、leave-one-subject-out/F1/人体被试伦理证据、Mark Weiser 最佳论文、与 UbiComp/IMWUT 对比、对 MobiSys/SenSys/IPSN 路由、workflow 与选题定位 | 12 |
| **SIGGRAPH** ACM SIGGRAPH (Technical Papers) | [SIGGRAPH-Skills/](SIGGRAPH-Skills/) | 计算机图形学旗舰、以 ACM TOG 期刊整合发表、Journal/Conference 单轮同评、每年两周期、≤1000 词纯文本 rebuttal + 条件录用第二阶段、以结果视频为首要证据、GRSI/CRCG replicability stamp、workflow 与选题定位 | 12 |
| **INFOCOM** IEEE International Conference on Computer Communications | [INFOCOM-Skills/](INFOCOM-Skills/) | IEEE 大型网络旗舰、EDAS 双盲 + 自动审稿分配、early-reject、传统无 rebuttal（防御式写作）、IEEEtran 双栏 10 页、每作者 5 篇上限、分析/优化传统（调度/排队/AoI/博弈）、对 SIGCOMM/NSDI/CoNEXT 路由、workflow 与选题定位 | 12 |
| **ITCS** Innovations in Theoretical Computer Science | [ITCS-Skills/](ITCS-Skills/) | 理论"概念创新"旗舰、"是否值得提出的新问题"选题、LIPIcs 开放获取、单一九月截止、轻量双盲、无 rebuttal/无 artifact 而以证明严谨 + 概念贡献替代、Graduating Bits 文化、对 STOC/FOCS/SODA/ICALP 路由、workflow 与选题定位 | 12 |
| **HRI** ACM/IEEE International Conference on Human-Robot Interaction | [HRI-Skills/](HRI-Skills/) | 人机交互-机器人交叉旗舰、强制具身机器人人体被试研究、五贡献类型 track、IRB 伦理 + Wizard-of-Oz、被试间/内设计 + effect size + 质性严谨、两阶段双盲 + rebuttal、video figure 一等公民、对 CHI/ICRA/IROS/CoRL 路由、workflow 与选题定位 | 12 |
| **SoCC** ACM Symposium on Cloud Computing | [SoCC-Skills/](SoCC-Skills/) | 云计算系统旗舰、SIGMOD+SIGOPS 联合主办、系统与数据交叉、每年两轮评审（无跨轮重投）、acmart 双盲 + 每轮 rebuttal、尾延迟与成本一等公民、对 OSDI/NSDI/EuroSys/ATC 路由、workflow 与选题定位 | 12 |
| **DAC** Design Automation Conference | [DAC-Skills/](DAC-Skills/) | EDA/芯片设计旗舰、QoR/PPA on ISPD/EPFL 等基准、Research vs Engineering 双赛道抉择、单轮 TPC 无 rebuttal、无制品徽章、6+1 页 ACM 双栏、ML-for-EDA/硬件安全、对 ISCA/MICRO/HPCA 路由、workflow 与选题定位 | 12 |
| **EDBT** International Conference on Extending Database Technology | [EDBT-Skills/](EDBT-Skills/) | 欧洲数据库系统旗舰、OpenProceedings 开放获取（CC-BY-NC-ND 无 APC）、三轮滚动投稿 + cycle 内 revise-and-resubmit、与 ICDT 理论同址、Experiments-&-Analysis 论文与可复现、对 SIGMOD/VLDB/ICDE/PODS 路由、workflow 与选题定位 | 12 |
| **TACAS** International Conference on Tools and Algorithms for the Construction and Analysis of Systems | [TACAS-Skills/](TACAS-Skills/) | ETAPS 验证工具与算法旗舰、四类论文（研究/工具/工具演示/案例研究）分类分页、按类别盲审、与 PC 并行的强制 artifact 评审（门控工具论文）、Springer LNCS 金色开放、承办 SV-COMP、与 CAV 明确区分、对 POPL/PLDI 路由、workflow 与选题定位 | 12 |
| **FAccT** ACM Conference on Fairness, Accountability, and Transparency | [FAccT-Skills/](FAccT-Skills/) | 跨学科负责任 AI 旗舰、公平/问责/透明性作为一等贡献、CS+法学+社科混合评审组、2026 三首创（OpenReview + Accept/Revise/Reject + 生成式 AI 使用声明）、Positionality/尾注匿名、datasheet/model-card 文档文化、对 NeurIPS/ICML/CHI 路由、workflow 与选题定位 | 12 |
| **ICDT** International Conference on Database Theory | [ICDT-Skills/](ICDT-Skills/) | 欧洲数据库理论旗舰、与 EDBT 同址、LIPIcs 开放获取（区别于 PODS 的 ACM PACMMOD）、每年两轮（第一轮含 revision）、自 2024 起匿名评审、完整证明/arXiv 完整版文化、对 PODS/SIGMOD/VLDB 路由、workflow 与选题定位 | 12 |

这个合集把 AI 会议放在最前面：NeurIPS、ICML、ICLR、AAAI、IJCAI、AISTATS、UAI、COLT、MLSys、KDD、CVPR、ACL、EMNLP、SIGIR、ICRA、CHI、SOSP、IEEE S&P、ICSE、PLDI、SIGMOD、STOC，以及 130+ 个其它 CS 会议。每个 profile 都是“会议 fit + 当年投稿要求核验清单”；deadline、页数、模板、AI 使用政策、artifact 规则、rebuttal 格式、camera-ready 要求等易变事实，必须以当前官方 CFP / author kit 为准。

### 计算机科学 · 中文期刊深度包

面向 CCF 推荐中文科技期刊的**中文期刊**深度包（区别于上面的英文会议）：中文投审稿流程（初审→外审→复审→主编终审）、GB/T 7714 参考文献、中英文摘要与中图分类号(TP)、专题/专刊、稿酬或版面费等本土规范，均为**期刊而非会议**语义。

| 期刊 | Pack | 覆盖 | 技能数 |
|------|------|------|-------:|
| **《计算机学报》** Chinese Journal of Computers (CJC) | [Chinese-Journal-of-Computers-Skills/](Chinese-Journal-of-Computers-Skills/) | CCF-A 计算机全学科综合旗舰月刊、原创长文传统、三审多轮修回、cjc.ict.ac.cn 网上投稿、GB/T 7714、中图分类号 TP、workflow 与选题定位 | 12 |
| **《软件学报》** Journal of Software (JOS) | [Journal-of-Software-Skills/](Journal-of-Software-Skills/) | CCF-A 软件学科旗舰（软件工程/系统软件/PL/数据库/网络/安全）、ChinaSoft 联动专刊、初审→外审→复审→主编终审、中英文要素 + GB/T 7714、workflow 与选题定位 | 12 |
| **《计算机研究与发展》** Journal of Computer Research and Development (JCRD) | [Journal-of-Computer-Research-and-Development-Skills/](Journal-of-Computer-Research-and-Development-Skills/) | CCF-A 计算机综合、以专题(客座编辑)组稿 + 综述与原创并重、双盲评审、crad.ict.ac.cn、workflow 与选题定位 | 12 |
| **《自动化学报》** Acta Automatica Sinica (AAS) | [Acta-Automatica-Sinica-Skills/](Acta-Automatica-Sinica-Skills/) | 控制/模式识别/机器人/智能系统旗舰、双盲三审、作者承诺前置、中英文双语、稿酬制(非版面费)、aas-cn(ScholarOne)、workflow 与选题定位 | 12 |
| **《中国科学：信息科学》** Scientia Sinica Informationis (SSI) | [Scientia-Sinica-Informationis-Skills/](Scientia-Sinica-Informationis-Skills/) | 国家级大信息学科综合旗舰(计算机+控制+通信+微电子)、评述/论文/快报四栏目、与英文姊妹刊 Science China Information Sciences 择一投稿、LaTeX、workflow 与选题定位 | 12 |
| **《电子学报》** Acta Electronica Sinica (AES) | [Acta-Electronica-Sinica-Skills/](Acta-Electronica-Sinica-Skills/) | 电子信息学科旗舰(电子/信号/电路/电磁场/集成电路)、双盲多级评审、6 个月答复红线、与英文版 Chinese Journal of Electronics 分流、workflow 与选题定位 | 12 |
| **《模式识别与人工智能》** Pattern Recognition and Artificial Intelligence (PR&AI) | [Pattern-Recognition-and-Artificial-Intelligence-Skills/](Pattern-Recognition-and-Artificial-Intelligence-Skills/) | AI 细分专业刊(模式识别/机器学习/CV/NLP/智能系统)、Magtech 投稿、18000–44000 字长文、官方 6 个月审稿口径、workflow 与选题定位 | 12 |
| **《计算机辅助设计与图形学学报》** Journal of Computer-Aided Design & Computer Graphics (JCAD&CG) | [Journal-of-CAD-and-Computer-Graphics-Skills/](Journal-of-CAD-and-Computer-Graphics-Skills/) | CCF-A 图形/几何阵地(图形学/CAD/几何设计/可视化/VR/图像)、几何精度与渲染质量证据、jcad.cn、workflow 与选题定位 | 12 |
| **《通信学报》** Journal on Communications (JOC) | [Journal-on-Communications-Skills/](Journal-on-Communications-Skills/) | 通信学科旗舰(通信理论/无线移动/网络/信息安全与密码/信号处理)、链路级/系统级仿真证据、CBPT 三审、workflow 与选题定位 | 12 |
| **《计算机科学》** Computer Science journal (JSJKX) | [Computer-Science-Journal-Skills/](Computer-Science-Journal-Skills/) | 计算机全学科中文综合刊、栏目/专题活跃、单盲审稿、鼓励长文、jsjkx.com、明确为期刊而非会议、workflow 与选题定位 | 12 |

### 工程与技术 · 中文期刊 —— 深度独立包

| 封面 | 期刊 | Pack | 学科 | 技能数 |
|:----:|------|------|------|-------:|
| — | **《系统工程学报》** Journal of Systems Engineering | [Journal-of-Systems-Engineering-Skills/](Journal-of-Systems-Engineering-Skills/) | 系统工程 | 12 |
| — | **《计量经济学报》** China Journal of Econometrics | [China-Journal-of-Econometrics-Skills/](China-Journal-of-Econometrics-Skills/) | 计量经济学 | 12 |
| — | **《统计研究》** Statistical Research | [Statistical-Research-Skills/](Statistical-Research-Skills/) | 统计学 | 12 |
| — | **《情报学报》** Journal of the China Society for Scientific and Technical Information | [Journal-of-the-China-Society-for-Scientific-and-Technical-Information-Skills/](Journal-of-the-China-Society-for-Scientific-and-Technical-Information-Skills/) | 情报学 | 12 |

### 社会科学 · 中文顶刊 —— 深度独立包

| 封面 | 期刊 | Pack | 学科 | 技能数 |
|:----:|------|------|------|-------:|
| <a href="Economic-Research-Journal-Skills/"><img src="assets/covers/economic-research.png" alt="《经济研究》" width="56"></a> | **《经济研究》** | [Economic-Research-Journal-Skills/](Economic-Research-Journal-Skills/) | 经济学（CSSCI 来源期刊，2025–2026） | 18 |
| <a href="Journal-of-Management-World-Skills/"><img src="assets/covers/management-world.png" alt="《管理世界》" width="56"></a> | **《管理世界》** | [Journal-of-Management-World-Skills/](Journal-of-Management-World-Skills/) | 管理学 + 应用经济 | 11 |
| <a href="Social-Sciences-in-China-Skills/"><img src="assets/covers/social-sciences-in-china.png" alt="《中国社会科学》" width="56"></a> | **《中国社会科学》** | [Social-Sciences-in-China-Skills/](Social-Sciences-in-China-Skills/) | 综合社科 | 11 |
| <a href="China-Industrial-Economics-Skills/"><img src="assets/covers/china-industrial-economics.png" alt="《中国工业经济》" width="56"></a> | **《中国工业经济》** | [China-Industrial-Economics-Skills/](China-Industrial-Economics-Skills/) | 产业经济 | 13 |
| <a href="Journal-of-Quantitative-and-Technological-Economics-Skills/"><img src="assets/covers/journal-of-quantitative-technological-economics.png" alt="《数量经济技术经济研究》" width="56"></a> | **《数量经济技术经济研究》** | [Journal-of-Quantitative-and-Technological-Economics-Skills/](Journal-of-Quantitative-and-Technological-Economics-Skills/) | 数量经济 | 13 |
| <a href="Accounting-Research-Skills/"><img src="assets/covers/accounting-research.png" alt="《会计研究》" width="56"></a> | **《会计研究》** | [Accounting-Research-Skills/](Accounting-Research-Skills/) | 会计 | 13 |
| <a href="China-Economic-Quarterly-Skills/"><img src="assets/covers/china-economic-quarterly.png" alt="《经济学(季刊)》" width="56"></a> | **《经济学(季刊)》** | [China-Economic-Quarterly-Skills/](China-Economic-Quarterly-Skills/) | 经济学 | 12 |
| <a href="Journal-of-Financial-Research-Skills/"><img src="assets/covers/journal-of-financial-research.png" alt="《金融研究》" width="56"></a> | **《金融研究》** | [Journal-of-Financial-Research-Skills/](Journal-of-Financial-Research-Skills/) | 金融 | 12 |
| <a href="Journal-of-World-Economy-Skills/"><img src="assets/covers/journal-of-world-economy.png" alt="《世界经济》" width="56"></a> | **《世界经济》** | [Journal-of-World-Economy-Skills/](Journal-of-World-Economy-Skills/) | 国际经济 | 12 |
| <a href="Journal-of-Management-Sciences-in-China-Skills/"><img src="assets/covers/journal-of-management-sciences-china.png" alt="《管理科学学报》" width="56"></a> | **《管理科学学报》** | [Journal-of-Management-Sciences-in-China-Skills/](Journal-of-Management-Sciences-in-China-Skills/) | 管理科学 | 12 |
| <a href="Nankai-Business-Review-Skills/"><img src="assets/covers/nankai-business-review.png" alt="《南开管理评论》" width="56"></a> | **《南开管理评论》** | [Nankai-Business-Review-Skills/](Nankai-Business-Review-Skills/) | 管理学 | 12 |
| <a href="Sociological-Studies-Skills/"><img src="assets/covers/sociological-studies.png" alt="《社会学研究》" width="56"></a> | **《社会学研究》** | [Sociological-Studies-Skills/](Sociological-Studies-Skills/) | 社会学 | 12 |
| <a href="China-Rural-Economy-Skills/"><img src="assets/covers/china-rural-economy.png" alt="《中国农村经济》" width="56"></a> | **《中国农村经济》** Chinese Rural Economy | [China-Rural-Economy-Skills/](China-Rural-Economy-Skills/) | 农业与农村经济 | 12 |
| <a href="Journal-of-Finance-and-Economics-Skills/"><img src="assets/covers/journal-of-finance-and-economics.png" alt="《财经研究》" width="56"></a> | **《财经研究》** Journal of Finance and Economics | [Journal-of-Finance-and-Economics-Skills/](Journal-of-Finance-and-Economics-Skills/) | 综合性经济与财经 | 12 |
| <a href="Chinese-Public-Administration-Skills/"><img src="assets/covers/chinese-public-administration.png" alt="《中国行政管理》" width="56"></a> | **《中国行政管理》** Chinese Public Administration | [Chinese-Public-Administration-Skills/](Chinese-Public-Administration-Skills/) | 公共管理与治理 | 12 |
| <a href="Finance-and-Trade-Economics-Skills/"><img src="Finance-and-Trade-Economics-Skills/assets/cover.svg" alt="《财贸经济》" width="56"></a> | **《财贸经济》** Finance & Trade Economics | [Finance-and-Trade-Economics-Skills/](Finance-and-Trade-Economics-Skills/) | 财政 · 金融 · 贸易 | 12 |
| <a href="Chinese-Journal-of-Management-Science-Skills/"><img src="Chinese-Journal-of-Management-Science-Skills/assets/cover.svg" alt="《中国管理科学》" width="56"></a> | **《中国管理科学》** Chinese Journal of Management Science | [Chinese-Journal-of-Management-Science-Skills/](Chinese-Journal-of-Management-Science-Skills/) | 管理科学与工程 | 12 |

### 社会科学 · 中文顶刊 —— 广度合集

| 合集 | Pack | 覆盖 | 技能数 |
|------|------|------|-------:|
| **102 个中文社科期刊 profile** | [Chinese-SocialScience-Journal-Skills/](Chinese-SocialScience-Journal-Skills/) | 102 个期刊 skill + 1 个 router | 103 |

<details open>
<summary><b>🖼️ 点击展开：全部 102 本中文社科期刊封面墙</b>（按学科分组）</summary>

<!-- COVER-GALLERY:cn-soc:START -->
<p align="center"><sub>📚 <b>全部 102 本中文社科期刊封面</b> &mdash; 按学科分组</sub></p>

<p align="center">
  <a href="Chinese-SocialScience-Journal-Skills/skills/economic-research/"><img src="assets/covers/economic-research.png" alt="《经济研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/china-industrial-economics/"><img src="assets/covers/china-industrial-economics.png" alt="《中国工业经济》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-world-economy/"><img src="assets/covers/journal-of-world-economy.png" alt="《世界经济》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/china-economic-quarterly/"><img src="assets/covers/china-economic-quarterly.png" alt="《经济学(季刊)》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/asia-pacific-economic-review/"><img src="assets/covers/asia-pacific-economic-review.png" alt="《亚太经济》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/china-economic-studies/"><img src="assets/covers/china-economic-studies.png" alt="《中国经济问题》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/china-rural-economy/"><img src="assets/covers/china-rural-economy.png" alt="《中国农村经济》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/china-rural-survey/"><img src="assets/covers/china-rural-survey.png" alt="《中国农村观察》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/comparative-economic-and-social-systems/"><img src="assets/covers/comparative-economic-and-social-systems.png" alt="《经济社会体制比较》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/contemporary-economy-of-japan/"><img src="assets/covers/contemporary-economy-of-japan.png" alt="《现代日本经济》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/contemporary-finance-and-economics/"><img src="assets/covers/contemporary-finance-and-economics.png" alt="《当代财经》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/east-china-economic-management/"><img src="assets/covers/east-china-economic-management.png" alt="《华东经济管理》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/economic-aspects/"><img src="assets/covers/economic-aspects.png" alt="《经济纵横》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/economic-perspectives/"><img src="assets/covers/economic-perspectives.png" alt="《经济学动态》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/economic-problems/"><img src="assets/covers/economic-problems.png" alt="《经济问题》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/economic-review-cn/"><img src="assets/covers/economic-review-cn.png" alt="《经济评论》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/economic-science/"><img src="assets/covers/economic-science.png" alt="《经济科学》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/economic-theory-and-business-management/"><img src="assets/covers/economic-theory-and-business-management.png" alt="《经济理论与经济管理》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/economist-cn/"><img src="assets/covers/economist-cn.png" alt="《经济学家》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/finance-and-economics/"><img src="assets/covers/finance-and-economics.png" alt="《财经科学》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/finance-and-trade-economics/"><img src="assets/covers/finance-and-trade-economics.png" alt="《财贸经济》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/industrial-economics-research/"><img src="assets/covers/industrial-economics-research.png" alt="《产业经济研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/inquiry-into-economic-issues/"><img src="assets/covers/inquiry-into-economic-issues.png" alt="《经济问题探索》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/international-economic-review-cn/"><img src="assets/covers/international-economic-review-cn.png" alt="《国际经济评论》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/international-economics-and-trade-research/"><img src="assets/covers/international-economics-and-trade-research.png" alt="《国际经贸探索》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/issues-in-agricultural-economy/"><img src="assets/covers/issues-in-agricultural-economy.png" alt="《农业经济问题》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-agrotechnical-economics/"><img src="assets/covers/journal-of-agrotechnical-economics.png" alt="《农业技术经济》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-business-economics/"><img src="assets/covers/journal-of-business-economics.png" alt="《商业经济与管理》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-central-university-of-finance-and-economics/"><img src="assets/covers/journal-of-central-university-of-finance-and-economics.png" alt="《中央财经大学学报》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-finance-and-economics/"><img src="assets/covers/journal-of-finance-and-economics.png" alt="《财经研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-guangdong-university-of-finance-and-economics/"><img src="assets/covers/journal-of-guangdong-university-of-finance-and-economics.png" alt="《广东财经大学学报》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-international-trade/"><img src="assets/covers/journal-of-international-trade.png" alt="《国际贸易问题》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-jiangxi-university-of-finance-and-economics/"><img src="assets/covers/journal-of-jiangxi-university-of-finance-and-economics.png" alt="《江西财经大学学报》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-macro-quality-research/"><img src="assets/covers/journal-of-macro-quality-research.png" alt="《宏观质量研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-shanghai-university-of-finance-and-economics/"><img src="assets/covers/journal-of-shanghai-university-of-finance-and-economics.png" alt="《上海财经大学学报》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-shanxi-university-of-finance-and-economics/"><img src="assets/covers/journal-of-shanxi-university-of-finance-and-economics.png" alt="《山西财经大学学报》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-zhongnan-university-of-economics-and-law/"><img src="assets/covers/journal-of-zhongnan-university-of-economics-and-law.png" alt="《中南财经政法大学学报》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/macroeconomics/"><img src="assets/covers/macroeconomics.png" alt="《宏观经济研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/modern-economic-research/"><img src="assets/covers/modern-economic-research.png" alt="《现代经济探讨》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/modern-economic-science/"><img src="assets/covers/modern-economic-science.png" alt="《当代经济科学》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/modern-finance-and-economics/"><img src="assets/covers/modern-finance-and-economics.png" alt="《现代财经（天津财经大学学报）》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/nankai-economic-studies/"><img src="assets/covers/nankai-economic-studies.png" alt="《南开经济研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/public-finance-research/"><img src="assets/covers/public-finance-research.png" alt="《财政研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/reform/"><img src="assets/covers/reform.png" alt="《改革》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/reform-of-economic-system/"><img src="assets/covers/reform-of-economic-system.png" alt="《经济体制改革》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/research-on-economics-and-management/"><img src="assets/covers/research-on-economics-and-management.png" alt="《经济与管理研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/research-on-financial-and-economic-issues/"><img src="assets/covers/research-on-financial-and-economic-issues.png" alt="《财经问题研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/review-of-political-economy/"><img src="assets/covers/review-of-political-economy.png" alt="《政治经济学评论》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/rural-economy/"><img src="assets/covers/rural-economy.png" alt="《农村经济》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/shanghai-journal-of-economics/"><img src="assets/covers/shanghai-journal-of-economics.png" alt="《上海经济研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/south-china-journal-of-economics/"><img src="assets/covers/south-china-journal-of-economics.png" alt="《南方经济》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/studies-in-labor-economics/"><img src="assets/covers/studies-in-labor-economics.png" alt="《劳动经济研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/world-economic-papers/"><img src="assets/covers/world-economic-papers.png" alt="《世界经济文汇》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/world-economic-studies/"><img src="assets/covers/world-economic-studies.png" alt="《世界经济研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-financial-research/"><img src="assets/covers/journal-of-financial-research.png" alt="《金融研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/chinese-review-of-financial-studies/"><img src="assets/covers/chinese-review-of-financial-studies.png" alt="《金融评论》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/financial-regulation-research/"><img src="assets/covers/financial-regulation-research.png" alt="《金融监管研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/modern-financial-research/"><img src="assets/covers/modern-financial-research.png" alt="《现代金融研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/securities-market-herald/"><img src="assets/covers/securities-market-herald.png" alt="《证券市场导报》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/studies-of-financial-economics/"><img src="assets/covers/studies-of-financial-economics.png" alt="《金融经济学研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/studies-of-international-finance/"><img src="assets/covers/studies-of-international-finance.png" alt="《国际金融研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/management-world/"><img src="assets/covers/management-world.png" alt="《管理世界》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/nankai-business-review/"><img src="assets/covers/nankai-business-review.png" alt="《南开管理评论》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-management-sciences-china/"><img src="assets/covers/journal-of-management-sciences-china.png" alt="《管理科学学报》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/business-management-journal/"><img src="assets/covers/business-management-journal.png" alt="《经济管理》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/chinese-journal-of-management/"><img src="assets/covers/chinese-journal-of-management.png" alt="《管理学报》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/chinese-journal-of-management-science/"><img src="assets/covers/chinese-journal-of-management-science.png" alt="《中国管理科学》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/foreign-economics-and-management/"><img src="assets/covers/foreign-economics-and-management.png" alt="《外国经济与管理》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/frontiers-of-engineering-management-science-and-technology/"><img src="assets/covers/frontiers-of-engineering-management-science-and-technology.png" alt="《工程管理科技前沿》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-industrial-engineering-and-engineering-management/"><img src="assets/covers/journal-of-industrial-engineering-and-engineering-management.png" alt="《管理工程学报》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-management/"><img src="assets/covers/journal-of-management.png" alt="《管理学刊》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/management-review/"><img src="assets/covers/management-review.png" alt="《管理评论》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/management-science-cn/"><img src="assets/covers/management-science-cn.png" alt="《管理科学》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/organization-and-management/"><img src="assets/covers/organization-and-management.png" alt="《组织与管理》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/accounting-research/"><img src="assets/covers/accounting-research.png" alt="《会计研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/accounting-and-economics-research/"><img src="assets/covers/accounting-and-economics-research.png" alt="《会计与经济研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/auditing-and-economics-research/"><img src="assets/covers/auditing-and-economics-research.png" alt="《审计与经济研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/auditing-research/"><img src="assets/covers/auditing-research.png" alt="《审计研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/china-accounting-review/"><img src="assets/covers/china-accounting-review.png" alt="《中国会计评论》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/tax-research/"><img src="assets/covers/tax-research.png" alt="《税务研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-quantitative-technological-economics/"><img src="assets/covers/journal-of-quantitative-technological-economics.png" alt="《数量经济技术经济研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/bulletin-of-chinese-academy-of-sciences/"><img src="assets/covers/bulletin-of-chinese-academy-of-sciences.png" alt="《中国科学院院刊》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/china-soft-science/"><img src="assets/covers/china-soft-science.png" alt="《中国软科学》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/forum-on-science-and-technology-in-china/"><img src="assets/covers/forum-on-science-and-technology-in-china.png" alt="《中国科技论坛》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/research-and-development-management/"><img src="assets/covers/research-and-development-management.png" alt="《研究与发展管理》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/science-and-technology-progress-and-policy/"><img src="assets/covers/science-and-technology-progress-and-policy.png" alt="《科技进步与对策》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/science-of-science-and-management-of-st/"><img src="assets/covers/science-of-science-and-management-of-st.png" alt="《科学学与科学技术管理》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/science-research-management/"><img src="assets/covers/science-research-management.png" alt="《科研管理》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/scientific-decision-making/"><img src="assets/covers/scientific-decision-making.png" alt="《科学决策》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/scientific-management-research/"><img src="assets/covers/scientific-management-research.png" alt="《科学管理研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/soft-science/"><img src="assets/covers/soft-science.png" alt="《软科学》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/studies-in-science-of-science/"><img src="assets/covers/studies-in-science-of-science.png" alt="《科学学研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/systems-engineering-theory-and-practice/"><img src="assets/covers/systems-engineering-theory-and-practice.png" alt="《系统工程理论与实践》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/china-public-administration-review/"><img src="assets/covers/china-public-administration-review.png" alt="《公共管理评论》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/chinese-public-administration/"><img src="assets/covers/chinese-public-administration.png" alt="《中国行政管理》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/e-government/"><img src="assets/covers/e-government.png" alt="《电子政务》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/governance-studies/"><img src="assets/covers/governance-studies.png" alt="《治理研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/journal-of-public-management/"><img src="assets/covers/journal-of-public-management.png" alt="《公共管理学报》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/public-administration-and-policy-review/"><img src="assets/covers/public-administration-and-policy-review.png" alt="《公共管理与政策评论》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/social-sciences-in-china/"><img src="assets/covers/social-sciences-in-china.png" alt="《中国社会科学》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/sociological-studies/"><img src="assets/covers/sociological-studies.png" alt="《社会学研究》" width="100"></a>
  <a href="Chinese-SocialScience-Journal-Skills/skills/social-security-studies/"><img src="assets/covers/social-security-studies.png" alt="《社会保障评论》" width="100"></a>
</p>
<!-- COVER-GALLERY:cn-soc:END -->

</details>

### 社会科学 · 英文顶刊 —— 深度独立包

| 封面 | 期刊 | Pack | 学科 | 技能数 |
|:----:|------|------|------|-------:|
| <a href="https://github.com/brycewang-stanford/AER-skills"><img src="assets/covers/aer.png" alt="American Economic Review" width="56"></a> | **American Economic Review** + AER:Insights + AEJ 系列 | [AER-skills](https://github.com/brycewang-stanford/AER-skills) | 经济学（Top-5） | 9 |
| <a href="Quarterly-Journal-of-Economics-Skills/"><img src="assets/covers/quarterly-journal-of-economics.png" alt="Quarterly Journal of Economics" width="56"></a> | **Quarterly Journal of Economics** (QJE) | [Quarterly-Journal-of-Economics-Skills/](Quarterly-Journal-of-Economics-Skills/) | 经济学（Top-5） | 12 |
| <a href="Journal-of-Political-Economy-Skills/"><img src="assets/covers/journal-of-political-economy.png" alt="Journal of Political Economy" width="56"></a> | **Journal of Political Economy** (JPE) | [Journal-of-Political-Economy-Skills/](Journal-of-Political-Economy-Skills/) | 经济学（Top-5） | 12 |
| <a href="Econometrica-Skills/"><img src="assets/covers/econometrica.png" alt="Econometrica" width="56"></a> | **Econometrica** | [Econometrica-Skills/](Econometrica-Skills/) | 计量与经济理论（Top-5） | 12 |
| <a href="Review-of-Economic-Studies-Skills/"><img src="assets/covers/review-of-economic-studies.png" alt="The Review of Economic Studies" width="56"></a> | **The Review of Economic Studies** (REStud) | [Review-of-Economic-Studies-Skills/](Review-of-Economic-Studies-Skills/) | 经济学（Top-5） | 12 |
| <a href="Journal-of-Development-Economics-Skills/"><img src="assets/covers/journal-of-development-economics.png" alt="Journal of Development Economics" width="56"></a> | **Journal of Development Economics** (JDE) | [Journal-of-Development-Economics-Skills/](Journal-of-Development-Economics-Skills/) | 发展经济学 | 12 |
| <a href="Journal-of-Public-Economics-Skills/"><img src="assets/covers/journal-of-public-economics.png" alt="Journal of Public Economics" width="56"></a> | **Journal of Public Economics** (JPubE) | [Journal-of-Public-Economics-Skills/](Journal-of-Public-Economics-Skills/) | 公共经济学 | 12 |
| <a href="Journal-of-Labor-Economics-Skills/"><img src="assets/covers/journal-of-labor-economics.png" alt="Journal of Labor Economics" width="56"></a> | **Journal of Labor Economics** (JOLE) | [Journal-of-Labor-Economics-Skills/](Journal-of-Labor-Economics-Skills/) | 劳动经济学 | 12 |
| <a href="Journal-of-International-Economics-Skills/"><img src="assets/covers/journal-of-international-economics.png" alt="Journal of International Economics" width="56"></a> | **Journal of International Economics** (JIE) | [Journal-of-International-Economics-Skills/](Journal-of-International-Economics-Skills/) | 国际经济学 | 12 |
| <a href="Journal-of-Monetary-Economics-Skills/"><img src="assets/covers/journal-of-monetary-economics.png" alt="Journal of Monetary Economics" width="56"></a> | **Journal of Monetary Economics** (JME) | [Journal-of-Monetary-Economics-Skills/](Journal-of-Monetary-Economics-Skills/) | 货币经济学与宏观经济学 | 12 |
| <a href="RAND-Journal-of-Economics-Skills/"><img src="assets/covers/rand-journal-of-economics.png" alt="RAND Journal of Economics" width="56"></a> | **RAND Journal of Economics** (RJE) | [RAND-Journal-of-Economics-Skills/](RAND-Journal-of-Economics-Skills/) | 产业组织 | 12 |
| <a href="Journal-of-Econometrics-Skills/"><img src="assets/covers/journal-of-econometrics.png" alt="Journal of Econometrics" width="56"></a> | **Journal of Econometrics** (JoE) | [Journal-of-Econometrics-Skills/](Journal-of-Econometrics-Skills/) | 计量经济学方法 | 12 |
| <a href="Econometric-Theory-Skills/"><img src="assets/covers/econometric-theory.png" alt="Econometric Theory" width="56"></a> | **Econometric Theory** (ET) | [Econometric-Theory-Skills/](Econometric-Theory-Skills/) | 计量经济学理论 | 12 |
| <a href="Quantitative-Economics-Skills/"><img src="assets/covers/quantitative-economics.png" alt="Quantitative Economics" width="56"></a> | **Quantitative Economics** (QE) | [Quantitative-Economics-Skills/](Quantitative-Economics-Skills/) | 数量经济学 | 12 |
| <a href="Journal-of-Applied-Econometrics-Skills/"><img src="assets/covers/journal-of-applied-econometrics.png" alt="Journal of Applied Econometrics" width="56"></a> | **Journal of Applied Econometrics** (JAE) | [Journal-of-Applied-Econometrics-Skills/](Journal-of-Applied-Econometrics-Skills/) | 应用计量经济学 | 12 |
| <a href="Journal-of-Business-and-Economic-Statistics-Skills/"><img src="assets/covers/journal-of-business-and-economic-statistics.png" alt="Journal of Business & Economic Statistics" width="56"></a> | **Journal of Business & Economic Statistics** (JBES) | [Journal-of-Business-and-Economic-Statistics-Skills/](Journal-of-Business-and-Economic-Statistics-Skills/) | 商业与经济统计 | 12 |
| <a href="The-Econometrics-Journal-Skills/"><img src="assets/covers/the-econometrics-journal.png" alt="The Econometrics Journal" width="56"></a> | **The Econometrics Journal** (EctJ) | [The-Econometrics-Journal-Skills/](The-Econometrics-Journal-Skills/) | 计量经济学（RES/OUP） | 12 |
| <a href="Review-of-Economic-Dynamics-Skills/"><img src="assets/covers/review-of-economic-dynamics.png" alt="Review of Economic Dynamics" width="56"></a> | **Review of Economic Dynamics** (RED) | [Review-of-Economic-Dynamics-Skills/](Review-of-Economic-Dynamics-Skills/) | 动态经济学 | 12 |
| <a href="Journal-of-Economic-Growth-Skills/"><img src="assets/covers/journal-of-economic-growth.png" alt="Journal of Economic Growth" width="56"></a> | **Journal of Economic Growth** (JEG) | [Journal-of-Economic-Growth-Skills/](Journal-of-Economic-Growth-Skills/) | 增长与动态宏观经济学 | 12 |
| <a href="Journal-of-Economic-Theory-Skills/"><img src="assets/covers/journal-of-economic-theory.png" alt="Journal of Economic Theory" width="56"></a> | **Journal of Economic Theory** (JET) | [Journal-of-Economic-Theory-Skills/](Journal-of-Economic-Theory-Skills/) | 经济理论 | 12 |
| <a href="Games-and-Economic-Behavior-Skills/"><img src="assets/covers/games-and-economic-behavior.png" alt="Games and Economic Behavior" width="56"></a> | **Games and Economic Behavior** (GEB) | [Games-and-Economic-Behavior-Skills/](Games-and-Economic-Behavior-Skills/) | 博弈论 | 12 |
| <a href="Journal-of-Human-Resources-Skills/"><img src="assets/covers/journal-of-human-resources.png" alt="Journal of Human Resources" width="56"></a> | **Journal of Human Resources** (JHR) | [Journal-of-Human-Resources-Skills/](Journal-of-Human-Resources-Skills/) | 实证微观经济学 | 12 |
| <a href="Journal-of-Finance-Skills/"><img src="assets/covers/journal-of-finance.png" alt="The Journal of Finance" width="56"></a> | **The Journal of Finance** (JF) | [Journal-of-Finance-Skills/](Journal-of-Finance-Skills/) | 金融（Top-3） | 12 |
| <a href="Journal-of-Financial-Economics-Skills/"><img src="assets/covers/journal-of-financial-economics.png" alt="Journal of Financial Economics" width="56"></a> | **Journal of Financial Economics** (JFE) | [Journal-of-Financial-Economics-Skills/](Journal-of-Financial-Economics-Skills/) | 金融（Top-3） | 12 |
| <a href="Review-of-Financial-Studies-Skills/"><img src="assets/covers/review-of-financial-studies.png" alt="The Review of Financial Studies" width="56"></a> | **The Review of Financial Studies** (RFS) | [Review-of-Financial-Studies-Skills/](Review-of-Financial-Studies-Skills/) | 金融（Top-3） | 12 |
| <a href="Review-of-Finance-Skills/"><img src="assets/covers/review-of-finance.png" alt="Review of Finance" width="56"></a> | **Review of Finance** (RoF) | [Review-of-Finance-Skills/](Review-of-Finance-Skills/) | 金融 | 12 |
| <a href="Journal-of-Financial-and-Quantitative-Analysis-Skills/"><img src="assets/covers/journal-of-financial-and-quantitative-analysis.png" alt="Journal of Financial and Quantitative Analysis" width="56"></a> | **Journal of Financial and Quantitative Analysis** (JFQA) | [Journal-of-Financial-and-Quantitative-Analysis-Skills/](Journal-of-Financial-and-Quantitative-Analysis-Skills/) | 数量金融 | 12 |
| <a href="Journal-of-Financial-Intermediation-Skills/"><img src="assets/covers/journal-of-financial-intermediation.png" alt="Journal of Financial Intermediation" width="56"></a> | **Journal of Financial Intermediation** (JFI) | [Journal-of-Financial-Intermediation-Skills/](Journal-of-Financial-Intermediation-Skills/) | 银行与金融中介 | 12 |
| <a href="Journal-of-Corporate-Finance-Skills/"><img src="assets/covers/journal-of-corporate-finance.png" alt="Journal of Corporate Finance" width="56"></a> | **Journal of Corporate Finance** (JCF) | [Journal-of-Corporate-Finance-Skills/](Journal-of-Corporate-Finance-Skills/) | 公司金融 | 12 |
| <a href="Journal-of-Banking-and-Finance-Skills/"><img src="assets/covers/journal-of-banking-and-finance.png" alt="Journal of Banking and Finance" width="56"></a> | **Journal of Banking & Finance** (JBF) | [Journal-of-Banking-and-Finance-Skills/](Journal-of-Banking-and-Finance-Skills/) | 银行与金融 | 12 |
| <a href="Mathematical-Finance-Skills/"><img src="assets/covers/mathematical-finance.png" alt="Mathematical Finance" width="56"></a> | **Mathematical Finance** | [Mathematical-Finance-Skills/](Mathematical-Finance-Skills/) | 金融数学 | 12 |
| <a href="Academy-of-Management-Journal-Skills/"><img src="assets/covers/academy-of-management-journal.png" alt="Academy of Management Journal" width="56"></a> | **Academy of Management Journal** (AMJ) | [Academy-of-Management-Journal-Skills/](Academy-of-Management-Journal-Skills/) | 管理学（实证） | 12 |
| <a href="Academy-of-Management-Review-Skills/"><img src="assets/covers/academy-of-management-review.png" alt="Academy of Management Review" width="56"></a> | **Academy of Management Review** (AMR) | [Academy-of-Management-Review-Skills/](Academy-of-Management-Review-Skills/) | 管理学理论 | 12 |
| <a href="Administrative-Science-Quarterly-Skills/"><img src="assets/covers/administrative-science-quarterly.png" alt="Administrative Science Quarterly" width="56"></a> | **Administrative Science Quarterly** (ASQ) | [Administrative-Science-Quarterly-Skills/](Administrative-Science-Quarterly-Skills/) | 组织理论 | 12 |
| <a href="Strategic-Management-Journal-Skills/"><img src="assets/covers/strategic-management-journal.png" alt="Strategic Management Journal" width="56"></a> | **Strategic Management Journal** (SMJ) | [Strategic-Management-Journal-Skills/](Strategic-Management-Journal-Skills/) | 战略管理 | 12 |
| <a href="Management-Science-Skills/"><img src="assets/covers/management-science.png" alt="Management Science" width="56"></a> | **Management Science** | [Management-Science-Skills/](Management-Science-Skills/) | 管理科学 / INFORMS | 12 |
| <a href="Operations-Research-Skills/"><img src="assets/covers/operations-research.png" alt="Operations Research" width="56"></a> | **Operations Research** (OR) | [Operations-Research-Skills/](Operations-Research-Skills/) | 运筹学 | 12 |
| <a href="Manufacturing-and-Service-Operations-Management-Skills/"><img src="assets/covers/manufacturing-and-service-operations-management.png" alt="Manufacturing & Service Operations Management" width="56"></a> | **Manufacturing & Service Operations Management** (M&SOM) | [Manufacturing-and-Service-Operations-Management-Skills/](Manufacturing-and-Service-Operations-Management-Skills/) | 运营管理 | 12 |
| <a href="Journal-of-Operations-Management-Skills/"><img src="assets/covers/journal-of-operations-management.png" alt="Journal of Operations Management" width="56"></a> | **Journal of Operations Management** (JOM) | [Journal-of-Operations-Management-Skills/](Journal-of-Operations-Management-Skills/) | 实证运营管理 | 12 |
| <a href="Production-and-Operations-Management-Skills/"><img src="assets/covers/production-and-operations-management.png" alt="Production and Operations Management" width="56"></a> | **Production and Operations Management** (POM) | [Production-and-Operations-Management-Skills/](Production-and-Operations-Management-Skills/) | 运营管理 | 12 |
| <a href="Journal-of-Marketing-Skills/"><img src="assets/covers/journal-of-marketing.png" alt="Journal of Marketing" width="56"></a> | **Journal of Marketing** (JM) | [Journal-of-Marketing-Skills/](Journal-of-Marketing-Skills/) | 营销学 | 12 |
| <a href="Journal-of-Marketing-Research-Skills/"><img src="assets/covers/journal-of-marketing-research.png" alt="Journal of Marketing Research" width="56"></a> | **Journal of Marketing Research** (JMR) | [Journal-of-Marketing-Research-Skills/](Journal-of-Marketing-Research-Skills/) | 营销研究 | 12 |
| <a href="Marketing-Science-Skills/"><img src="assets/covers/marketing-science.png" alt="Marketing Science" width="56"></a> | **Marketing Science** | [Marketing-Science-Skills/](Marketing-Science-Skills/) | 数量营销 | 12 |
| <a href="Journal-of-Consumer-Research-Skills/"><img src="assets/covers/journal-of-consumer-research.png" alt="Journal of Consumer Research" width="56"></a> | **Journal of Consumer Research** (JCR) | [Journal-of-Consumer-Research-Skills/](Journal-of-Consumer-Research-Skills/) | 消费者研究 | 12 |
| <a href="MIS-Quarterly-Skills/"><img src="assets/covers/mis-quarterly.png" alt="MIS Quarterly" width="56"></a> | **MIS Quarterly** (MISQ) | [MIS-Quarterly-Skills/](MIS-Quarterly-Skills/) | 信息系统 | 12 |
| <a href="Information-Systems-Research-Skills/"><img src="assets/covers/information-systems-research.png" alt="Information Systems Research" width="56"></a> | **Information Systems Research** (ISR) | [Information-Systems-Research-Skills/](Information-Systems-Research-Skills/) | 信息系统 | 12 |
| <a href="The-Accounting-Review-Skills/"><img src="assets/covers/the-accounting-review.png" alt="The Accounting Review" width="56"></a> | **The Accounting Review** (TAR) | [The-Accounting-Review-Skills/](The-Accounting-Review-Skills/) | 会计学 | 12 |
| <a href="Journal-of-Accounting-Research-Skills/"><img src="assets/covers/journal-of-accounting-research.png" alt="Journal of Accounting Research" width="56"></a> | **Journal of Accounting Research** (JAR) | [Journal-of-Accounting-Research-Skills/](Journal-of-Accounting-Research-Skills/) | 会计学 | 12 |
| <a href="Journal-of-Accounting-and-Economics-Skills/"><img src="assets/covers/journal-of-accounting-and-economics.png" alt="Journal of Accounting and Economics" width="56"></a> | **Journal of Accounting and Economics** (JAE) | [Journal-of-Accounting-and-Economics-Skills/](Journal-of-Accounting-and-Economics-Skills/) | 会计学 | 12 |
| <a href="Contemporary-Accounting-Research-Skills/"><img src="assets/covers/contemporary-accounting-research.png" alt="Contemporary Accounting Research" width="56"></a> | **Contemporary Accounting Research** (CAR) | [Contemporary-Accounting-Research-Skills/](Contemporary-Accounting-Research-Skills/) | 会计学 | 12 |
| <a href="Organization-Science-Skills/"><img src="assets/covers/organization-science.png" alt="Organization Science" width="56"></a> | **Organization Science** | [Organization-Science-Skills/](Organization-Science-Skills/) | 组织理论 | 12 |
| <a href="Journal-of-International-Business-Studies-Skills/"><img src="assets/covers/journal-of-international-business-studies.png" alt="Journal of International Business Studies" width="56"></a> | **Journal of International Business Studies** (JIBS) | [Journal-of-International-Business-Studies-Skills/](Journal-of-International-Business-Studies-Skills/) | 国际商务 | 12 |
| <a href="Journal-of-Business-Venturing-Skills/"><img src="assets/covers/journal-of-business-venturing.png" alt="Journal of Business Venturing" width="56"></a> | **Journal of Business Venturing** (JBV) | [Journal-of-Business-Venturing-Skills/](Journal-of-Business-Venturing-Skills/) | 创业学 | 12 |
| <a href="AEJ-Applied-Economics-Skills/"><img src="assets/covers/aej-applied-economics.png" alt="American Economic Journal: Applied Economics" width="56"></a> | **American Economic Journal: Applied Economics** (AEJ: Applied) | [AEJ-Applied-Economics-Skills/](AEJ-Applied-Economics-Skills/) | 应用微观经济学 | 12 |
| <a href="AEJ-Macroeconomics-Skills/"><img src="assets/covers/aej-macroeconomics.png" alt="American Economic Journal: Macroeconomics" width="56"></a> | **American Economic Journal: Macroeconomics** (AEJ: Macro) | [AEJ-Macroeconomics-Skills/](AEJ-Macroeconomics-Skills/) | 宏观经济学 | 12 |
| <a href="AEJ-Microeconomics-Skills/"><img src="assets/covers/aej-microeconomics.png" alt="American Economic Journal: Microeconomics" width="56"></a> | **American Economic Journal: Microeconomics** (AEJ: Micro) | [AEJ-Microeconomics-Skills/](AEJ-Microeconomics-Skills/) | 微观经济理论 | 12 |
| <a href="AEJ-Economic-Policy-Skills/"><img src="assets/covers/aej-economic-policy.png" alt="American Economic Journal: Economic Policy" width="56"></a> | **American Economic Journal: Economic Policy** (AEJ: Policy) | [AEJ-Economic-Policy-Skills/](AEJ-Economic-Policy-Skills/) | 经济政策 | 12 |
| <a href="AER-Insights-Skills/"><img src="assets/covers/aer-insights.png" alt="American Economic Review: Insights" width="56"></a> | **American Economic Review: Insights** (AER: Insights) | [AER-Insights-Skills/](AER-Insights-Skills/) | 经济学（短文顶刊） | 12 |
| <a href="Journal-of-the-European-Economic-Association-Skills/"><img src="assets/covers/journal-of-the-european-economic-association.png" alt="Journal of the European Economic Association" width="56"></a> | **Journal of the European Economic Association** (JEEA) | [Journal-of-the-European-Economic-Association-Skills/](Journal-of-the-European-Economic-Association-Skills/) | 经济学（综合） | 12 |
| <a href="The-Economic-Journal-Skills/"><img src="assets/covers/the-economic-journal.png" alt="The Economic Journal" width="56"></a> | **The Economic Journal** (EJ) | [The-Economic-Journal-Skills/](The-Economic-Journal-Skills/) | 经济学（综合） | 12 |
| <a href="International-Economic-Review-Skills/"><img src="assets/covers/international-economic-review.png" alt="International Economic Review" width="56"></a> | **International Economic Review** (IER) | [International-Economic-Review-Skills/](International-Economic-Review-Skills/) | 经济学（理论/计量） | 12 |
| <a href="Review-of-Economics-and-Statistics-Skills/"><img src="assets/covers/review-of-economics-and-statistics.png" alt="The Review of Economics and Statistics" width="56"></a> | **The Review of Economics and Statistics** (REStat) | [Review-of-Economics-and-Statistics-Skills/](Review-of-Economics-and-Statistics-Skills/) | 应用经济学 | 12 |
| <a href="European-Economic-Review-Skills/"><img src="assets/covers/european-economic-review.png" alt="European Economic Review" width="56"></a> | **European Economic Review** (EER) | [European-Economic-Review-Skills/](European-Economic-Review-Skills/) | 经济学（综合） | 12 |
| <a href="Journal-of-Economic-Literature-Skills/"><img src="assets/covers/journal-of-economic-literature.png" alt="Journal of Economic Literature" width="56"></a> | **Journal of Economic Literature** (JEL) | [Journal-of-Economic-Literature-Skills/](Journal-of-Economic-Literature-Skills/) | 经济学综述 | 12 |
| <a href="Journal-of-Economic-Perspectives-Skills/"><img src="assets/covers/journal-of-economic-perspectives.png" alt="Journal of Economic Perspectives" width="56"></a> | **Journal of Economic Perspectives** (JEP) | [Journal-of-Economic-Perspectives-Skills/](Journal-of-Economic-Perspectives-Skills/) | 经济学（非技术综述） | 12 |
| <a href="Journal-of-Money-Credit-and-Banking-Skills/"><img src="assets/covers/journal-of-money-credit-and-banking.png" alt="Journal of Money, Credit and Banking" width="56"></a> | **Journal of Money, Credit and Banking** (JMCB) | [Journal-of-Money-Credit-and-Banking-Skills/](Journal-of-Money-Credit-and-Banking-Skills/) | 货币与银行 | 12 |
| <a href="Journal-of-Financial-Markets-Skills/"><img src="assets/covers/journal-of-financial-markets.png" alt="Journal of Financial Markets" width="56"></a> | **Journal of Financial Markets** (JFM) | [Journal-of-Financial-Markets-Skills/](Journal-of-Financial-Markets-Skills/) | 金融市场 | 12 |
| <a href="Journal-of-International-Money-and-Finance-Skills/"><img src="assets/covers/journal-of-international-money-and-finance.png" alt="Journal of International Money and Finance" width="56"></a> | **Journal of International Money and Finance** (JIMF) | [Journal-of-International-Money-and-Finance-Skills/](Journal-of-International-Money-and-Finance-Skills/) | 国际金融 | 12 |
| <a href="Financial-Management-Skills/"><img src="assets/covers/financial-management.png" alt="Financial Management" width="56"></a> | **Financial Management** (FM) | [Financial-Management-Skills/](Financial-Management-Skills/) | 公司金融 | 12 |
| <a href="Journal-of-Health-Economics-Skills/"><img src="assets/covers/journal-of-health-economics.png" alt="Journal of Health Economics" width="56"></a> | **Journal of Health Economics** (JHE) | [Journal-of-Health-Economics-Skills/](Journal-of-Health-Economics-Skills/) | 健康经济学 | 12 |
| <a href="Journal-of-Urban-Economics-Skills/"><img src="assets/covers/journal-of-urban-economics.png" alt="Journal of Urban Economics" width="56"></a> | **Journal of Urban Economics** (JUE) | [Journal-of-Urban-Economics-Skills/](Journal-of-Urban-Economics-Skills/) | 城市经济学 | 12 |
| <a href="Journal-of-Environmental-Economics-and-Management-Skills/"><img src="assets/covers/journal-of-environmental-economics-and-management.png" alt="Journal of Environmental Economics and Management" width="56"></a> | **Journal of Environmental Economics and Management** (JEEM) | [Journal-of-Environmental-Economics-and-Management-Skills/](Journal-of-Environmental-Economics-and-Management-Skills/) | 环境经济学 | 12 |
| <a href="Journal-of-Economic-Behavior-and-Organization-Skills/"><img src="assets/covers/journal-of-economic-behavior-and-organization.png" alt="Journal of Economic Behavior & Organization" width="56"></a> | **Journal of Economic Behavior & Organization** (JEBO) | [Journal-of-Economic-Behavior-and-Organization-Skills/](Journal-of-Economic-Behavior-and-Organization-Skills/) | 行为与组织经济学 | 12 |
| <a href="Journal-of-Law-and-Economics-Skills/"><img src="assets/covers/journal-of-law-and-economics.png" alt="The Journal of Law and Economics" width="56"></a> | **The Journal of Law and Economics** (JLE) | [Journal-of-Law-and-Economics-Skills/](Journal-of-Law-and-Economics-Skills/) | 法与经济学 | 12 |
| <a href="World-Development-Skills/"><img src="assets/covers/world-development.png" alt="World Development" width="56"></a> | **World Development** (WD) | [World-Development-Skills/](World-Development-Skills/) | 发展研究 | 12 |
| <a href="World-Bank-Economic-Review-Skills/"><img src="assets/covers/world-bank-economic-review.png" alt="The World Bank Economic Review" width="56"></a> | **The World Bank Economic Review** (WBER) | [World-Bank-Economic-Review-Skills/](World-Bank-Economic-Review-Skills/) | 发展经济学 | 12 |
| <a href="Journal-of-Economic-Geography-Skills/"><img src="assets/covers/journal-of-economic-geography.png" alt="Journal of Economic Geography" width="56"></a> | **Journal of Economic Geography** (JEG) | [Journal-of-Economic-Geography-Skills/](Journal-of-Economic-Geography-Skills/) | 经济地理 | 12 |
| <a href="Journal-of-Risk-and-Uncertainty-Skills/"><img src="assets/covers/journal-of-risk-and-uncertainty.png" alt="Journal of Risk and Uncertainty" width="56"></a> | **Journal of Risk and Uncertainty** (JRU) | [Journal-of-Risk-and-Uncertainty-Skills/](Journal-of-Risk-and-Uncertainty-Skills/) | 风险与不确定性 | 12 |
| <a href="Experimental-Economics-Skills/"><img src="assets/covers/experimental-economics.png" alt="Experimental Economics" width="56"></a> | **Experimental Economics** (Exp. Econ.) | [Experimental-Economics-Skills/](Experimental-Economics-Skills/) | 实验经济学 | 12 |
| <a href="Journal-of-Management-Skills/"><img src="assets/covers/journal-of-management.png" alt="Journal of Management" width="56"></a> | **Journal of Management** (JOM) | [Journal-of-Management-Skills/](Journal-of-Management-Skills/) | 管理学 | 12 |
| <a href="Journal-of-Management-Studies-Skills/"><img src="assets/covers/journal-of-management-studies.png" alt="Journal of Management Studies" width="56"></a> | **Journal of Management Studies** (JMS) | [Journal-of-Management-Studies-Skills/](Journal-of-Management-Studies-Skills/) | 管理学 | 12 |
| <a href="Research-Policy-Skills/"><img src="assets/covers/research-policy.png" alt="Research Policy" width="56"></a> | **Research Policy** (RP) | [Research-Policy-Skills/](Research-Policy-Skills/) | 创新研究 | 12 |
| <a href="Organization-Studies-Skills/"><img src="assets/covers/organization-studies.png" alt="Organization Studies" width="56"></a> | **Organization Studies** (OS) | [Organization-Studies-Skills/](Organization-Studies-Skills/) | 组织研究 | 12 |
| <a href="Academy-of-Management-Annals-Skills/"><img src="assets/covers/academy-of-management-annals.png" alt="Academy of Management Annals" width="56"></a> | **Academy of Management Annals** (AMA) | [Academy-of-Management-Annals-Skills/](Academy-of-Management-Annals-Skills/) | 管理学综述 | 12 |
| <a href="Review-of-Accounting-Studies-Skills/"><img src="assets/covers/review-of-accounting-studies.png" alt="Review of Accounting Studies" width="56"></a> | **Review of Accounting Studies** (RAST) | [Review-of-Accounting-Studies-Skills/](Review-of-Accounting-Studies-Skills/) | 会计学 | 12 |
| <a href="Accounting-Organizations-and-Society-Skills/"><img src="assets/covers/accounting-organizations-and-society.png" alt="Accounting, Organizations and Society" width="56"></a> | **Accounting, Organizations and Society** (AOS) | [Accounting-Organizations-and-Society-Skills/](Accounting-Organizations-and-Society-Skills/) | 会计学（跨学科） | 12 |
| <a href="Journal-of-the-Academy-of-Marketing-Science-Skills/"><img src="assets/covers/journal-of-the-academy-of-marketing-science.png" alt="Journal of the Academy of Marketing Science" width="56"></a> | **Journal of the Academy of Marketing Science** (JAMS) | [Journal-of-the-Academy-of-Marketing-Science-Skills/](Journal-of-the-Academy-of-Marketing-Science-Skills/) | 营销学 | 12 |
| <a href="Journal-of-Consumer-Psychology-Skills/"><img src="assets/covers/journal-of-consumer-psychology.png" alt="Journal of Consumer Psychology" width="56"></a> | **Journal of Consumer Psychology** (JCP) | [Journal-of-Consumer-Psychology-Skills/](Journal-of-Consumer-Psychology-Skills/) | 消费者心理 | 12 |
| <a href="Journal-of-International-Marketing-Skills/"><img src="Journal-of-International-Marketing-Skills/assets/cover.svg" alt="Journal of International Marketing" width="56"></a> | **Journal of International Marketing** (JIM) | [Journal-of-International-Marketing-Skills/](Journal-of-International-Marketing-Skills/) | 国际营销 | 12 |
| <a href="Journal-of-Public-Policy-and-Marketing-Skills/"><img src="Journal-of-Public-Policy-and-Marketing-Skills/assets/cover.svg" alt="Journal of Public Policy &amp; Marketing" width="56"></a> | **Journal of Public Policy & Marketing** (JPP&M) | [Journal-of-Public-Policy-and-Marketing-Skills/](Journal-of-Public-Policy-and-Marketing-Skills/) | 营销与公共政策 | 12 |
| <a href="Human-Resource-Management-Skills/"><img src="assets/covers/human-resource-management.png" alt="Human Resource Management" width="56"></a> | **Human Resource Management** (HRM) | [Human-Resource-Management-Skills/](Human-Resource-Management-Skills/) | 人力资源管理 | 12 |
| <a href="Human-Relations-Skills/"><img src="assets/covers/human-relations.png" alt="Human Relations" width="56"></a> | **Human Relations** | [Human-Relations-Skills/](Human-Relations-Skills/) | 组织与管理 | 12 |
| <a href="Entrepreneurship-Theory-and-Practice-Skills/"><img src="assets/covers/entrepreneurship-theory-and-practice.png" alt="Entrepreneurship Theory and Practice" width="56"></a> | **Entrepreneurship Theory and Practice** (ETP) | [Entrepreneurship-Theory-and-Practice-Skills/](Entrepreneurship-Theory-and-Practice-Skills/) | 创业学 | 12 |
| <a href="Journal-of-Management-Information-Systems-Skills/"><img src="assets/covers/journal-of-management-information-systems.png" alt="Journal of Management Information Systems" width="56"></a> | **Journal of Management Information Systems** (JMIS) | [Journal-of-Management-Information-Systems-Skills/](Journal-of-Management-Information-Systems-Skills/) | 信息系统 | 12 |
| <a href="Journal-of-the-Association-for-Information-Systems-Skills/"><img src="assets/covers/journal-of-the-association-for-information-systems.png" alt="Journal of the Association for Information Systems" width="56"></a> | **Journal of the Association for Information Systems** (JAIS) | [Journal-of-the-Association-for-Information-Systems-Skills/](Journal-of-the-Association-for-Information-Systems-Skills/) | 信息系统 | 12 |
| <a href="INFORMS-Journal-on-Computing-Skills/"><img src="assets/covers/informs-journal-on-computing.png" alt="INFORMS Journal on Computing" width="56"></a> | **INFORMS Journal on Computing** (IJOC) | [INFORMS-Journal-on-Computing-Skills/](INFORMS-Journal-on-Computing-Skills/) | 计算与运筹 | 12 |
| <a href="IMF-Economic-Review-Skills/"><img src="assets/covers/imf-economic-review.png" alt="IMF Economic Review" width="56"></a> | **IMF Economic Review** (IMFER) | [IMF-Economic-Review-Skills/](IMF-Economic-Review-Skills/) | 国际宏观经济学 | 12 |
| <a href="Economic-Policy-Skills/"><img src="assets/covers/economic-policy.png" alt="Economic Policy" width="56"></a> | **Economic Policy** (EP) | [Economic-Policy-Skills/](Economic-Policy-Skills/) | 经济政策 | 12 |
| <a href="Journal-of-Law-Economics-and-Organization-Skills/"><img src="assets/covers/journal-of-law-economics-and-organization.png" alt="Journal of Law, Economics, and Organization" width="56"></a> | **Journal of Law, Economics, and Organization** (JLEO) | [Journal-of-Law-Economics-and-Organization-Skills/](Journal-of-Law-Economics-and-Organization-Skills/) | 法与经济学 | 12 |
| <a href="Annual-Review-of-Economics-Skills/"><img src="assets/covers/annual-review-of-economics.png" alt="Annual Review of Economics" width="56"></a> | **Annual Review of Economics** (ARE) | [Annual-Review-of-Economics-Skills/](Annual-Review-of-Economics-Skills/) | 经济学综述 | 12 |
| <a href="Comparative-Political-Studies-Skills/"><img src="Comparative-Political-Studies-Skills/assets/cover.svg" alt="Comparative Political Studies" width="56"></a> | **Comparative Political Studies** (CPS) | [Comparative-Political-Studies-Skills/](Comparative-Political-Studies-Skills/) | 政治学（比较） | 12 |
| <a href="British-Journal-of-Political-Science-Skills/"><img src="British-Journal-of-Political-Science-Skills/assets/cover.svg" alt="British Journal of Political Science" width="56"></a> | **British Journal of Political Science** (BJPS) | [British-Journal-of-Political-Science-Skills/](British-Journal-of-Political-Science-Skills/) | 政治学（综合） | 12 |
| <a href="European-Sociological-Review-Skills/"><img src="European-Sociological-Review-Skills/assets/cover.svg" alt="European Sociological Review" width="56"></a> | **European Sociological Review** (ESR) | [European-Sociological-Review-Skills/](European-Sociological-Review-Skills/) | 社会学（定量） | 12 |
| <a href="Public-Administration-Review-Skills/"><img src="Public-Administration-Review-Skills/assets/cover.svg" alt="Public Administration Review" width="56"></a> | **Public Administration Review** (PAR) | [Public-Administration-Review-Skills/](Public-Administration-Review-Skills/) | 公共管理 | 12 |
| <a href="Journal-of-Public-Administration-Research-and-Theory-Skills/"><img src="Journal-of-Public-Administration-Research-and-Theory-Skills/assets/cover.svg" alt="Journal of Public Administration Research and Theory" width="56"></a> | **Journal of Public Administration Research and Theory** (JPART) | [Journal-of-Public-Administration-Research-and-Theory-Skills/](Journal-of-Public-Administration-Research-and-Theory-Skills/) | 公共管理（理论） | 12 |
| <a href="Journal-of-Policy-Analysis-and-Management-Skills/"><img src="Journal-of-Policy-Analysis-and-Management-Skills/assets/cover.svg" alt="Journal of Policy Analysis and Management" width="56"></a> | **Journal of Policy Analysis and Management** (JPAM) | [Journal-of-Policy-Analysis-and-Management-Skills/](Journal-of-Policy-Analysis-and-Management-Skills/) | 公共政策分析 | 12 |
| <a href="Governance-Journal-Skills/"><img src="Governance-Journal-Skills/assets/cover.svg" alt="Governance" width="56"></a> | **Governance** | [Governance-Journal-Skills/](Governance-Journal-Skills/) | 治理与制度 | 12 |
| <a href="Population-and-Development-Review-Skills/"><img src="Population-and-Development-Review-Skills/assets/cover.svg" alt="Population and Development Review" width="56"></a> | **Population and Development Review** (PDR) | [Population-and-Development-Review-Skills/](Population-and-Development-Review-Skills/) | 人口与发展 | 12 |
| <a href="Communication-Research-Skills/"><img src="Communication-Research-Skills/assets/cover.svg" alt="Communication Research" width="56"></a> | **Communication Research** (CR) | [Communication-Research-Skills/](Communication-Research-Skills/) | 传播学（定量） | 12 |
| <a href="New-Media-and-Society-Skills/"><img src="New-Media-and-Society-Skills/assets/cover.svg" alt="New Media & Society" width="56"></a> | **New Media & Society** | [New-Media-and-Society-Skills/](New-Media-and-Society-Skills/) | 数字媒体与社会 | 12 |
| <a href="Annals-of-the-American-Association-of-Geographers-Skills/"><img src="Annals-of-the-American-Association-of-Geographers-Skills/assets/cover.svg" alt="Annals of the American Association of Geographers" width="56"></a> | **Annals of the American Association of Geographers** (Annals of the AAG) | [Annals-of-the-American-Association-of-Geographers-Skills/](Annals-of-the-American-Association-of-Geographers-Skills/) | 地理学 | 12 |
| <a href="American-Anthropologist-Skills/"><img src="American-Anthropologist-Skills/assets/cover.svg" alt="American Anthropologist" width="56"></a> | **American Anthropologist** (AA) | [American-Anthropologist-Skills/](American-Anthropologist-Skills/) | 人类学 | 12 |

### 社会科学 · 英文顶刊 —— 广度合集

| 合集 | Pack | 覆盖 | 技能数 |
|------|------|------|-------:|
| **100 本英文经管路线图期刊** | [English-SocialScience-Journal-Skills/](English-SocialScience-Journal-Skills/) | 一刊一个“选刊定位 + 写作风格”技能 + `en-journal-workflow` 路由 | 101 |

该合集覆盖下方完整英文路线图：经济学 50 · 金融 13 · 管理/战略/组织 15 · 营销 6 · 会计 6 · 运营与信息系统 10。与中文广度合集一致，每个 profile 都是“选刊 / 改写框架”工具，并把易变事实（影响因子、版面费、字数限制）交由单刊“官方核验清单”在投稿前重新核对。

<details open>
<summary><b>🖼️ 点击展开：全部 100 本英文社科期刊封面墙</b>（按学科分组）</summary>

<!-- COVER-GALLERY:en-soc:START -->
<p align="center"><sub>📚 <b>全部 100 本英文社科期刊封面</b> &mdash; 按学科分组</sub></p>

<p align="center">
  <a href="English-SocialScience-Journal-Skills/skills/american-economic-review/"><img src="assets/covers/american-economic-review.png" alt="《American Economic Review》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/quarterly-journal-of-economics/"><img src="assets/covers/quarterly-journal-of-economics.png" alt="《Quarterly Journal of Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-political-economy/"><img src="assets/covers/journal-of-political-economy.png" alt="《Journal of Political Economy》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/econometrica/"><img src="assets/covers/econometrica.png" alt="《Econometrica》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/review-of-economic-studies/"><img src="assets/covers/review-of-economic-studies.png" alt="《Review of Economic Studies》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/aer-insights/"><img src="assets/covers/aer-insights.png" alt="《AER: Insights》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/aej-applied-economics/"><img src="assets/covers/aej-applied-economics.png" alt="《American Economic Journal: Applied Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/aej-macroeconomics/"><img src="assets/covers/aej-macroeconomics.png" alt="《American Economic Journal: Macroeconomics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/aej-microeconomics/"><img src="assets/covers/aej-microeconomics.png" alt="《American Economic Journal: Microeconomics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/aej-economic-policy/"><img src="assets/covers/aej-economic-policy.png" alt="《American Economic Journal: Economic Policy》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-economic-literature/"><img src="assets/covers/journal-of-economic-literature.png" alt="《Journal of Economic Literature》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-economic-perspectives/"><img src="assets/covers/journal-of-economic-perspectives.png" alt="《Journal of Economic Perspectives》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/review-of-economics-and-statistics/"><img src="assets/covers/review-of-economics-and-statistics.png" alt="《Review of Economics and Statistics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-econometrics/"><img src="assets/covers/journal-of-econometrics.png" alt="《Journal of Econometrics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-monetary-economics/"><img src="assets/covers/journal-of-monetary-economics.png" alt="《Journal of Monetary Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-economic-growth/"><img src="assets/covers/journal-of-economic-growth.png" alt="《Journal of Economic Growth》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-labor-economics/"><img src="assets/covers/journal-of-labor-economics.png" alt="《Journal of Labor Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-the-european-economic-association/"><img src="assets/covers/journal-of-the-european-economic-association.png" alt="《Journal of the European Economic Association》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/the-economic-journal/"><img src="assets/covers/the-economic-journal.png" alt="《The Economic Journal》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/rand-journal-of-economics/"><img src="assets/covers/rand-journal-of-economics.png" alt="《RAND Journal of Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-international-economics/"><img src="assets/covers/journal-of-international-economics.png" alt="《Journal of International Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-public-economics/"><img src="assets/covers/journal-of-public-economics.png" alt="《Journal of Public Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-development-economics/"><img src="assets/covers/journal-of-development-economics.png" alt="《Journal of Development Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-economic-theory/"><img src="assets/covers/journal-of-economic-theory.png" alt="《Journal of Economic Theory》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-money-credit-and-banking/"><img src="assets/covers/journal-of-money-credit-and-banking.png" alt="《Journal of Money, Credit and Banking》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/review-of-economic-dynamics/"><img src="assets/covers/review-of-economic-dynamics.png" alt="《Review of Economic Dynamics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/european-economic-review/"><img src="assets/covers/european-economic-review.png" alt="《European Economic Review》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-human-resources/"><img src="assets/covers/journal-of-human-resources.png" alt="《Journal of Human Resources》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/international-economic-review/"><img src="assets/covers/international-economic-review.png" alt="《International Economic Review》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/experimental-economics/"><img src="assets/covers/experimental-economics.png" alt="《Experimental Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-applied-econometrics/"><img src="assets/covers/journal-of-applied-econometrics.png" alt="《Journal of Applied Econometrics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-business-and-economic-statistics/"><img src="assets/covers/journal-of-business-and-economic-statistics.png" alt="《Journal of Business and Economic Statistics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-health-economics/"><img src="assets/covers/journal-of-health-economics.png" alt="《Journal of Health Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-environmental-economics-and-management/"><img src="assets/covers/journal-of-environmental-economics-and-management.png" alt="《Journal of Environmental Economics and Management》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-urban-economics/"><img src="assets/covers/journal-of-urban-economics.png" alt="《Journal of Urban Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/games-and-economic-behavior/"><img src="assets/covers/games-and-economic-behavior.png" alt="《Games and Economic Behavior》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-law-and-economics/"><img src="assets/covers/journal-of-law-and-economics.png" alt="《Journal of Law and Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-law-economics-and-organization/"><img src="assets/covers/journal-of-law-economics-and-organization.png" alt="《Journal of Law, Economics, and Organization》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/world-development/"><img src="assets/covers/world-development.png" alt="《World Development》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/world-bank-economic-review/"><img src="assets/covers/world-bank-economic-review.png" alt="《World Bank Economic Review》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/imf-economic-review/"><img src="assets/covers/imf-economic-review.png" alt="《IMF Economic Review》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/annual-review-of-economics/"><img src="assets/covers/annual-review-of-economics.png" alt="《Annual Review of Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/brookings-papers-on-economic-activity/"><img src="assets/covers/brookings-papers-on-economic-activity.png" alt="《Brookings Papers on Economic Activity》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/economic-policy/"><img src="assets/covers/economic-policy.png" alt="《Economic Policy》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-risk-and-uncertainty/"><img src="assets/covers/journal-of-risk-and-uncertainty.png" alt="《Journal of Risk and Uncertainty》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/quantitative-economics/"><img src="assets/covers/quantitative-economics.png" alt="《Quantitative Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/the-econometrics-journal/"><img src="assets/covers/the-econometrics-journal.png" alt="《The Econometrics Journal》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/econometric-theory/"><img src="assets/covers/econometric-theory.png" alt="《Econometric Theory》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-economic-behavior-and-organization/"><img src="assets/covers/journal-of-economic-behavior-and-organization.png" alt="《Journal of Economic Behavior and Organization》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-economic-geography/"><img src="assets/covers/journal-of-economic-geography.png" alt="《Journal of Economic Geography》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-finance/"><img src="assets/covers/journal-of-finance.png" alt="《Journal of Finance》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-financial-economics/"><img src="assets/covers/journal-of-financial-economics.png" alt="《Journal of Financial Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/review-of-financial-studies/"><img src="assets/covers/review-of-financial-studies.png" alt="《Review of Financial Studies》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/review-of-finance/"><img src="assets/covers/review-of-finance.png" alt="《Review of Finance》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-financial-and-quantitative-analysis/"><img src="assets/covers/journal-of-financial-and-quantitative-analysis.png" alt="《Journal of Financial and Quantitative Analysis》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-financial-intermediation/"><img src="assets/covers/journal-of-financial-intermediation.png" alt="《Journal of Financial Intermediation》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-financial-markets/"><img src="assets/covers/journal-of-financial-markets.png" alt="《Journal of Financial Markets》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-banking-and-finance/"><img src="assets/covers/journal-of-banking-and-finance.png" alt="《Journal of Banking and Finance》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-corporate-finance/"><img src="assets/covers/journal-of-corporate-finance.png" alt="《Journal of Corporate Finance》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-international-money-and-finance/"><img src="assets/covers/journal-of-international-money-and-finance.png" alt="《Journal of International Money and Finance》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/mathematical-finance/"><img src="assets/covers/mathematical-finance.png" alt="《Mathematical Finance》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-empirical-finance/"><img src="assets/covers/journal-of-empirical-finance.png" alt="《Journal of Empirical Finance》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/financial-management/"><img src="assets/covers/financial-management.png" alt="《Financial Management》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/academy-of-management-journal/"><img src="assets/covers/academy-of-management-journal.png" alt="《Academy of Management Journal》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/academy-of-management-review/"><img src="assets/covers/academy-of-management-review.png" alt="《Academy of Management Review》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/academy-of-management-annals/"><img src="assets/covers/academy-of-management-annals.png" alt="《Academy of Management Annals》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/administrative-science-quarterly/"><img src="assets/covers/administrative-science-quarterly.png" alt="《Administrative Science Quarterly》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/strategic-management-journal/"><img src="assets/covers/strategic-management-journal.png" alt="《Strategic Management Journal》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/organization-science/"><img src="assets/covers/organization-science.png" alt="《Organization Science》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-management-en/"><img src="assets/covers/journal-of-management-en.png" alt="《Journal of Management》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-management-studies/"><img src="assets/covers/journal-of-management-studies.png" alt="《Journal of Management Studies》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/organization-studies/"><img src="assets/covers/organization-studies.png" alt="《Organization Studies》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/human-relations/"><img src="assets/covers/human-relations.png" alt="《Human Relations》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/human-resource-management/"><img src="assets/covers/human-resource-management.png" alt="《Human Resource Management》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-international-business-studies/"><img src="assets/covers/journal-of-international-business-studies.png" alt="《Journal of International Business Studies》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/research-policy/"><img src="assets/covers/research-policy.png" alt="《Research Policy》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-business-venturing/"><img src="assets/covers/journal-of-business-venturing.png" alt="《Journal of Business Venturing》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/entrepreneurship-theory-and-practice/"><img src="assets/covers/entrepreneurship-theory-and-practice.png" alt="《Entrepreneurship Theory and Practice》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-marketing/"><img src="assets/covers/journal-of-marketing.png" alt="《Journal of Marketing》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-marketing-research/"><img src="assets/covers/journal-of-marketing-research.png" alt="《Journal of Marketing Research》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/marketing-science/"><img src="assets/covers/marketing-science.png" alt="《Marketing Science》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-consumer-research/"><img src="assets/covers/journal-of-consumer-research.png" alt="《Journal of Consumer Research》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-consumer-psychology/"><img src="assets/covers/journal-of-consumer-psychology.png" alt="《Journal of Consumer Psychology》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-the-academy-of-marketing-science/"><img src="assets/covers/journal-of-the-academy-of-marketing-science.png" alt="《Journal of the Academy of Marketing Science》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/the-accounting-review/"><img src="assets/covers/the-accounting-review.png" alt="《The Accounting Review》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-accounting-research/"><img src="assets/covers/journal-of-accounting-research.png" alt="《Journal of Accounting Research》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-accounting-and-economics/"><img src="assets/covers/journal-of-accounting-and-economics.png" alt="《Journal of Accounting and Economics》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/review-of-accounting-studies/"><img src="assets/covers/review-of-accounting-studies.png" alt="《Review of Accounting Studies》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/contemporary-accounting-research/"><img src="assets/covers/contemporary-accounting-research.png" alt="《Contemporary Accounting Research》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/accounting-organizations-and-society/"><img src="assets/covers/accounting-organizations-and-society.png" alt="《Accounting, Organizations and Society》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/management-science/"><img src="assets/covers/management-science.png" alt="《Management Science》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/operations-research/"><img src="assets/covers/operations-research.png" alt="《Operations Research》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/manufacturing-and-service-operations-management/"><img src="assets/covers/manufacturing-and-service-operations-management.png" alt="《Manufacturing and Service Operations Management》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-operations-management/"><img src="assets/covers/journal-of-operations-management.png" alt="《Journal of Operations Management》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/production-and-operations-management/"><img src="assets/covers/production-and-operations-management.png" alt="《Production and Operations Management》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/mis-quarterly/"><img src="assets/covers/mis-quarterly.png" alt="《MIS Quarterly》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/information-systems-research/"><img src="assets/covers/information-systems-research.png" alt="《Information Systems Research》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-management-information-systems/"><img src="assets/covers/journal-of-management-information-systems.png" alt="《Journal of Management Information Systems》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/journal-of-the-association-for-information-systems/"><img src="assets/covers/journal-of-the-association-for-information-systems.png" alt="《Journal of the Association for Information Systems》" width="100"></a>
  <a href="English-SocialScience-Journal-Skills/skills/informs-journal-on-computing/"><img src="assets/covers/informs-journal-on-computing.png" alt="《INFORMS Journal on Computing》" width="100"></a>
</p>
<!-- COVER-GALLERY:en-soc:END -->

</details>

### 社会科学 · 人文与广义社科 —— 深度独立包

经管之外，本仓库已把单刊深度包扩展到**社会学、政治学与国际关系、心理学、传播学、教育学、人口学、法学、人类学、地理学、语言学**，以及**历史、艺术、哲学、文学、宗教**等人文学科的旗舰刊。每个包同样是单刊全流程（约 12 个 skill），编码该刊的理论传统、方法偏好、格式规范与审稿文化——例如 ASR/AJS 的理论—机制叙事、APSR 的形式化与因果识别并重、JPSP 的多研究 + 预注册规范、AHR 的史学史定位、PMLA 的 MLA 文体。

| 学科 | 期刊 | Pack | 技能数 |
|------|------|------|-------:|
| 社会学 / 犯罪学 | American Sociological Review (ASR) | [American-Sociological-Review-Skills/](American-Sociological-Review-Skills/) | 12 |
| 社会学 | American Journal of Sociology (AJS) | [American-Journal-of-Sociology-Skills/](American-Journal-of-Sociology-Skills/) | 12 |
| 社会学 | Social Forces | [Social-Forces-Skills/](Social-Forces-Skills/) | 12 |
| 社会心理学 | Social Psychology Quarterly (SPQ) | [Social-Psychology-Quarterly-Skills/](Social-Psychology-Quarterly-Skills/) | 12 |
| 家庭社会学 | Journal of Marriage and Family (JMF) | [Journal-of-Marriage-and-Family-Skills/](Journal-of-Marriage-and-Family-Skills/) | 12 |
| 犯罪学 | Criminology | [Criminology-Skills/](Criminology-Skills/) | 12 |
| 人口学 | Demography | [Demography-Skills/](Demography-Skills/) | 12 |
| 政治学 | American Political Science Review (APSR) | [American-Political-Science-Review-Skills/](American-Political-Science-Review-Skills/) | 12 |
| 政治学 | American Journal of Political Science (AJPS) | [American-Journal-of-Political-Science-Skills/](American-Journal-of-Political-Science-Skills/) | 12 |
| 政治学 | The Journal of Politics (JOP) | [Journal-of-Politics-Skills/](Journal-of-Politics-Skills/) | 12 |
| 国际关系 | World Politics | [World-Politics-Skills/](World-Politics-Skills/) | 12 |
| 国际关系 | International Organization (IO) | [International-Organization-Skills/](International-Organization-Skills/) | 12 |
| 心理学 | Journal of Personality and Social Psychology (JPSP) | [Journal-of-Personality-and-Social-Psychology-Skills/](Journal-of-Personality-and-Social-Psychology-Skills/) | 12 |
| 心理学 | Psychological Bulletin | [Psychological-Bulletin-Skills/](Psychological-Bulletin-Skills/) | 12 |
| 心理学 | Psychological Science | [Psychological-Science-Skills/](Psychological-Science-Skills/) | 12 |
| 传播学 | Journal of Communication | [Journal-of-Communication-Skills/](Journal-of-Communication-Skills/) | 12 |
| 舆论 / 调查 | Public Opinion Quarterly (POQ) | [Public-Opinion-Quarterly-Skills/](Public-Opinion-Quarterly-Skills/) | 12 |
| 教育学 | American Educational Research Journal (AERJ) | [American-Educational-Research-Journal-Skills/](American-Educational-Research-Journal-Skills/) | 12 |
| 历史 | The American Historical Review (AHR) | [American-Historical-Review-Skills/](American-Historical-Review-Skills/) | 12 |
| 艺术史 | The Art Bulletin | [The-Art-Bulletin-Skills/](The-Art-Bulletin-Skills/) | 12 |
| 哲学 | Mind | [Mind-Skills/](Mind-Skills/) | 12 |
| 文学 / 语言 | PMLA | [PMLA-Skills/](PMLA-Skills/) | 12 |
| 语言学 | Language (Linguistic Society of America) | [Language-Linguistic-Society-Skills/](Language-Linguistic-Society-Skills/) | 12 |
| 地理学 | Progress in Human Geography (PiHG) | [Progress-in-Human-Geography-Skills/](Progress-in-Human-Geography-Skills/) | 12 |
| 批评理论 | Critical Inquiry | [Critical-Inquiry-Skills/](Critical-Inquiry-Skills/) | 12 |
| 宗教 | Journal of the American Academy of Religion (JAAR) | [Journal-of-the-American-Academy-of-Religion-Skills/](Journal-of-the-American-Academy-of-Religion-Skills/) | 12 |
| 社会学 | Annual Review of Sociology | [Annual-Review-of-Sociology-Skills/](Annual-Review-of-Sociology-Skills/) | 12 |
| 社会学方法 | Sociological Methods & Research (SMR) | [Sociological-Methods-and-Research-Skills/](Sociological-Methods-and-Research-Skills/) | 12 |
| 社会学理论 | Sociological Theory | [Sociological-Theory-Skills/](Sociological-Theory-Skills/) | 12 |
| 心理学 | Psychological Review | [Psychological-Review-Skills/](Psychological-Review-Skills/) | 12 |
| 心理学 | Perspectives on Psychological Science | [Perspectives-on-Psychological-Science-Skills/](Perspectives-on-Psychological-Science-Skills/) | 12 |
| 心理学 | Annual Review of Psychology | [Annual-Review-of-Psychology-Skills/](Annual-Review-of-Psychology-Skills/) | 12 |
| 认知心理学 | Cognitive Psychology | [Cognitive-Psychology-Skills/](Cognitive-Psychology-Skills/) | 12 |
| 发展心理学 | Developmental Psychology | [Developmental-Psychology-Skills/](Developmental-Psychology-Skills/) | 12 |
| 应用 / 组织心理学 | Journal of Applied Psychology | [Journal-of-Applied-Psychology-Skills/](Journal-of-Applied-Psychology-Skills/) | 12 |
| 教育心理学 | Journal of Educational Psychology | [Journal-of-Educational-Psychology-Skills/](Journal-of-Educational-Psychology-Skills/) | 12 |
| 教育学 | Review of Educational Research | [Review-of-Educational-Research-Skills/](Review-of-Educational-Research-Skills/) | 12 |
| 法学 | Harvard Law Review (HLR) | [Harvard-Law-Review-Skills/](Harvard-Law-Review-Skills/) | 12 |
| 法学 | The Yale Law Journal | [Yale-Law-Journal-Skills/](Yale-Law-Journal-Skills/) | 12 |
| 人类学 | Current Anthropology | [Current-Anthropology-Skills/](Current-Anthropology-Skills/) | 12 |

<details open>
<summary><b>🖼️ 点击展开：24 本人文与广义社科新刊封面墙</b>（社会学 · 政治学 · 心理学 · 传播 · 教育 · 历史 · 艺术 · 哲学 · 文学 · 宗教）</summary>

<p align="center"><sub>📚 覆盖 24 本人文 / 广义社科顶刊 · 每本一个独立深度包</sub></p>

<p align="center">
  <a href="American-Sociological-Review-Skills/"><img src="assets/covers/american-sociological-review.png" alt="American Sociological Review" width="100"></a>
  <a href="American-Journal-of-Sociology-Skills/"><img src="assets/covers/american-journal-of-sociology.png" alt="American Journal of Sociology" width="100"></a>
  <a href="Social-Forces-Skills/"><img src="assets/covers/social-forces.png" alt="Social Forces" width="100"></a>
  <a href="Social-Psychology-Quarterly-Skills/"><img src="assets/covers/social-psychology-quarterly.png" alt="Social Psychology Quarterly" width="100"></a>
  <a href="Journal-of-Marriage-and-Family-Skills/"><img src="assets/covers/journal-of-marriage-and-family.png" alt="Journal of Marriage and Family" width="100"></a>
  <a href="Criminology-Skills/"><img src="assets/covers/criminology.png" alt="Criminology" width="100"></a>
  <a href="Demography-Skills/"><img src="assets/covers/demography.png" alt="Demography" width="100"></a>
  <a href="American-Political-Science-Review-Skills/"><img src="assets/covers/american-political-science-review.png" alt="American Political Science Review" width="100"></a>
  <a href="American-Journal-of-Political-Science-Skills/"><img src="assets/covers/american-journal-of-political-science.png" alt="American Journal of Political Science" width="100"></a>
  <a href="Journal-of-Politics-Skills/"><img src="assets/covers/journal-of-politics.png" alt="The Journal of Politics" width="100"></a>
  <a href="World-Politics-Skills/"><img src="assets/covers/world-politics.png" alt="World Politics" width="100"></a>
  <a href="International-Organization-Skills/"><img src="assets/covers/international-organization.png" alt="International Organization" width="100"></a>
  <a href="Journal-of-Personality-and-Social-Psychology-Skills/"><img src="assets/covers/journal-of-personality-and-social-psychology.png" alt="Journal of Personality and Social Psychology" width="100"></a>
  <a href="Psychological-Bulletin-Skills/"><img src="assets/covers/psychological-bulletin.png" alt="Psychological Bulletin" width="100"></a>
  <a href="Psychological-Science-Skills/"><img src="assets/covers/psychological-science.png" alt="Psychological Science" width="100"></a>
  <a href="Journal-of-Communication-Skills/"><img src="assets/covers/journal-of-communication.png" alt="Journal of Communication" width="100"></a>
  <a href="Public-Opinion-Quarterly-Skills/"><img src="assets/covers/public-opinion-quarterly.png" alt="Public Opinion Quarterly" width="100"></a>
  <a href="American-Educational-Research-Journal-Skills/"><img src="assets/covers/american-educational-research-journal.png" alt="American Educational Research Journal" width="100"></a>
  <a href="American-Historical-Review-Skills/"><img src="assets/covers/american-historical-review.png" alt="The American Historical Review" width="100"></a>
  <a href="The-Art-Bulletin-Skills/"><img src="assets/covers/the-art-bulletin.png" alt="The Art Bulletin" width="100"></a>
  <a href="Mind-Skills/"><img src="assets/covers/mind.png" alt="Mind" width="100"></a>
  <a href="PMLA-Skills/"><img src="assets/covers/pmla.png" alt="PMLA" width="100"></a>
  <a href="Critical-Inquiry-Skills/"><img src="assets/covers/critical-inquiry.png" alt="Critical Inquiry" width="100"></a>
  <a href="Journal-of-the-American-Academy-of-Religion-Skills/"><img src="assets/covers/journal-of-the-american-academy-of-religion.png" alt="Journal of the American Academy of Religion" width="100"></a>
</p>

</details>

### 自然科学 · 英文顶刊 —— 深度独立包

| 封面 | 期刊 | Pack | 学科 | 技能数 |
|:----:|------|------|------|-------:|
| <a href="Science-Skills/"><img src="assets/covers/science.png" alt="Science (AAAS)" width="56"></a> | **Science**（AAAS） | [Science-Skills/](Science-Skills/) | 综合（自然科学） | 12 |
| <a href="Cell-Skills/"><img src="assets/covers/cell.png" alt="Cell (Cell Press)" width="56"></a> | **Cell**（Cell Press） | [Cell-Skills/](Cell-Skills/) | 生命科学 / 分子生物 | 12 |
| <a href="PNAS-Skills/"><img src="assets/covers/pnas.png" alt="PNAS" width="56"></a> | **PNAS** | [PNAS-Skills/](PNAS-Skills/) | 综合（生物 / 物理 / 社科） | 12 |
| <a href="PNAS-Nexus-Skills/"><img src="assets/covers/pnas-nexus.svg" alt="PNAS Nexus" width="56"></a> | **PNAS Nexus**（OUP，金色 OA） | [PNAS-Nexus-Skills/](PNAS-Nexus-Skills/) | 综合 · 跨学科（开放获取） | 12 |
| <a href="NEJM-Skills/"><img src="assets/covers/nejm.png" alt="NEJM 新英格兰医学杂志" width="56"></a> | **NEJM** 新英格兰医学杂志 | [NEJM-Skills/](NEJM-Skills/) | 临床医学 | 12 |
| <a href="Lancet-Skills/"><img src="assets/covers/lancet.png" alt="The Lancet 柳叶刀" width="56"></a> | **The Lancet** 柳叶刀 | [Lancet-Skills/](Lancet-Skills/) | 临床医学 / 全球健康 | 12 |
| <a href="JAMA-Skills/"><img src="assets/covers/jama.png" alt="JAMA" width="56"></a> | **JAMA** 美国医学会杂志 | [JAMA-Skills/](JAMA-Skills/) | 临床医学 | 12 |
| <a href="Cancer-Cell-Skills/"><img src="assets/covers/cancer-cell.png" alt="Cancer Cell" width="56"></a> | **Cancer Cell**（Cell Press） | [Cancer-Cell-Skills/](Cancer-Cell-Skills/) | 肿瘤 / 分子生物学 | 12 |
| <a href="Physical-Review-Letters-Skills/"><img src="assets/covers/physical-review-letters.png" alt="Physical Review Letters" width="56"></a> | **Physical Review Letters** (PRL) | [Physical-Review-Letters-Skills/](Physical-Review-Letters-Skills/) | 物理（快报） | 12 |
| <a href="Journal-of-the-American-Chemical-Society-Skills/"><img src="assets/covers/journal-of-the-american-chemical-society.png" alt="Journal of the American Chemical Society" width="56"></a> | **J. of the American Chemical Society** (JACS) | [Journal-of-the-American-Chemical-Society-Skills/](Journal-of-the-American-Chemical-Society-Skills/) | 化学 | 12 |
| <a href="Annals-of-Mathematics-Skills/"><img src="assets/covers/annals-of-mathematics.png" alt="Annals of Mathematics" width="56"></a> | **Annals of Mathematics** | [Annals-of-Mathematics-Skills/](Annals-of-Mathematics-Skills/) | 纯数学 | 12 |
| <a href="Advanced-Materials-Skills/"><img src="Advanced-Materials-Skills/assets/cover.svg" alt="Advanced Materials" width="56"></a> | **Advanced Materials** (Adv. Mater.) | [Advanced-Materials-Skills/](Advanced-Materials-Skills/) | 材料科学 | 12 |
| <a href="Molecular-Cell-Skills/"><img src="Molecular-Cell-Skills/assets/cover.svg" alt="Molecular Cell" width="56"></a> | **Molecular Cell**（Cell Press） | [Molecular-Cell-Skills/](Molecular-Cell-Skills/) | 分子生物学（机制） | 12 |
| <a href="Nature-Geoscience-Skills/"><img src="Nature-Geoscience-Skills/assets/cover.svg" alt="Nature Geoscience" width="56"></a> | **Nature Geoscience** (Nat. Geosci.) | [Nature-Geoscience-Skills/](Nature-Geoscience-Skills/) | 地球科学 | 12 |
| <a href="Earth-and-Planetary-Science-Letters-Skills/"><img src="Earth-and-Planetary-Science-Letters-Skills/assets/cover.svg" alt="Earth and Planetary Science Letters" width="56"></a> | **Earth and Planetary Science Letters** (EPSL) | [Earth-and-Planetary-Science-Letters-Skills/](Earth-and-Planetary-Science-Letters-Skills/) | 地球与行星科学 | 12 |

每个自然科学包都按刊定制：Science 编码"一句话总结"与广泛意义初筛；Cell 编码 STAR Methods + Key Resources Table 以及 Highlights/eTOC/图形摘要三件套；PNAS 编码 ≤120 词的 Significance Statement 与 Direct/Contributed 投稿通道；**PNAS Nexus（PNAS 的金色开放获取姊妹刊，由 OUP 出版）则编码完全不同的另一套：金色 OA + APC + CC BY/CC BY-NC 许可证选择、无 Direct/Contributed 通道、从 PNAS 转投的 transfer 通道、50–120 词 Significance Statement、以页数计的篇幅与文章类型（含 Registered Reports）、强制数据/代码存放，以及投稿时对参考文献格式不作硬性要求**；NEJM 与 The Lancet 编码试验注册、CONSORT/STROBE/PRISMA 报告规范、结构化临床摘要、ICMJE 伦理与利益声明，以及（柳叶刀的）*Research in context* 面板。

### 自然科学 · 环境 / 生态 / 农业 —— 深度独立包

面向环境科学、生态保护与农业系统研究者的单刊深度包（各约 12 个 skill），编码各刊的方法学红线与数据 / 报告规范——例如 ES&T 的环境相关性与分析方法可重复性、Conservation Biology 的保护实践含义、Global Change Biology 的跨尺度机制证据、Field Crops Research 的田间多点多季试验设计。

| 学科 | 期刊 | Pack | 技能数 |
|------|------|------|-------:|
| 环境科学与技术 | Environmental Science & Technology (ES&T) | [Environmental-Science-and-Technology-Skills/](Environmental-Science-and-Technology-Skills/) | 12 |
| 保护生物学 | Conservation Biology | [Conservation-Biology-Skills/](Conservation-Biology-Skills/) | 12 |
| 全球变化生态 | Global Change Biology | [Global-Change-Biology-Skills/](Global-Change-Biology-Skills/) | 12 |
| 全球环境变化 | Global Environmental Change | [Global-Environmental-Change-Skills/](Global-Environmental-Change-Skills/) | 12 |
| 农业系统 | Agricultural Systems | [Agricultural-Systems-Skills/](Agricultural-Systems-Skills/) | 12 |
| 作物科学 | Field Crops Research | [Field-Crops-Research-Skills/](Field-Crops-Research-Skills/) | 12 |

<details open>
<summary><b>🖼️ 点击展开：6 本环境 / 生态 / 农业新刊封面墙</b></summary>

<p align="center"><sub>📚 覆盖 6 本环境 / 生态 / 农业顶刊 · 每本一个独立深度包</sub></p>

<p align="center">
  <a href="Environmental-Science-and-Technology-Skills/"><img src="assets/covers/environmental-science-and-technology.png" alt="Environmental Science &amp; Technology" width="100"></a>
  <a href="Conservation-Biology-Skills/"><img src="assets/covers/conservation-biology.png" alt="Conservation Biology" width="100"></a>
  <a href="Global-Change-Biology-Skills/"><img src="assets/covers/global-change-biology.png" alt="Global Change Biology" width="100"></a>
  <a href="Global-Environmental-Change-Skills/"><img src="assets/covers/global-environmental-change.png" alt="Global Environmental Change" width="100"></a>
  <a href="Agricultural-Systems-Skills/"><img src="assets/covers/agricultural-systems.png" alt="Agricultural Systems" width="100"></a>
  <a href="Field-Crops-Research-Skills/"><img src="assets/covers/field-crops-research.png" alt="Field Crops Research" width="100"></a>
</p>

</details>

### 自然科学 · 英文顶刊 —— 广度合集

| 合集 | Pack | 覆盖 | 技能数 |
|------|------|------|-------:|
| **154 本英文自然科学 / 临床 / 物理 / 形式科学期刊** | [English-NaturalScience-Journal-Skills/](English-NaturalScience-Journal-Skills/) | 一刊一个“选刊定位 + 写作风格”技能 + `en-natsci-journal-workflow` 路由 | 155 |

这是英文经管广度合集的自然科学姊妹包——“另一个 100”如今已扩展到 154 本：综合/多学科 9 · 细胞/分子/基因组生物学 16 · 生态/演化/植物 12 · 免疫/微生物/实验医学 4 · 开放获取与基因组学 3 · 神经科学与行为 4 · 临床综合 9 · 临床专科 11 · 转化与肿瘤 5 · 物理 17 · 天文 7 · 化学 16 · 材料与能源 11 · 地球/环境/气候 14 · CS/AI/工程 6 · 数学 10。与其它广度合集一致，每个 profile 都把易变事实（影响因子、版面费、字数/图数限制）交由单刊“官方核验清单”在投稿前重新核对；临床类还需核对适用报告规范（CONSORT/PRISMA/STROBE/ARRIVE）。

<details open>
<summary><b>🖼️ 点击展开：全部 154 本英文自然科学期刊封面墙</b>（按学科分组）</summary>

<!-- COVER-GALLERY:en-nat:START -->
<p align="center"><sub>📚 <b>全部 154 本英文自然科学期刊封面</b> &mdash; 按学科分组</sub></p>

<p align="center">
  <a href="English-NaturalScience-Journal-Skills/skills/nature/"><img src="assets/covers/nature.png" alt="《Nature》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/science/"><img src="assets/covers/science.png" alt="《Science》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/pnas/"><img src="assets/covers/pnas.png" alt="《Proceedings of the National Academy of Sciences》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/science-advances/"><img src="assets/covers/science-advances.png" alt="《Science Advances》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-communications/"><img src="assets/covers/nature-communications.png" alt="《Nature Communications》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/national-science-review/"><img src="assets/covers/national-science-review.png" alt="《National Science Review》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-innovation/"><img src="assets/covers/the-innovation.png" alt="《The Innovation》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/science-signaling/"><img src="assets/covers/science-signaling.png" alt="《Science Signaling》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-reviews-methods-primers/"><img src="assets/covers/nature-reviews-methods-primers.png" alt="《Nature Reviews Methods Primers》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/cell/"><img src="assets/covers/cell.png" alt="《Cell》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/molecular-cell/"><img src="assets/covers/molecular-cell.png" alt="《Molecular Cell》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/developmental-cell/"><img src="assets/covers/developmental-cell.png" alt="《Developmental Cell》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/cell-stem-cell/"><img src="assets/covers/cell-stem-cell.png" alt="《Cell Stem Cell》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/current-biology/"><img src="assets/covers/current-biology.png" alt="《Current Biology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-cell-biology/"><img src="assets/covers/nature-cell-biology.png" alt="《Nature Cell Biology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-genetics/"><img src="assets/covers/nature-genetics.png" alt="《Nature Genetics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-methods/"><img src="assets/covers/nature-methods.png" alt="《Nature Methods》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-biotechnology/"><img src="assets/covers/nature-biotechnology.png" alt="《Nature Biotechnology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-structural-and-molecular-biology/"><img src="assets/covers/nature-structural-and-molecular-biology.png" alt="《Nature Structural & Molecular Biology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-embo-journal/"><img src="assets/covers/the-embo-journal.png" alt="《The EMBO Journal》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/genome-biology/"><img src="assets/covers/genome-biology.png" alt="《Genome Biology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nucleic-acids-research/"><img src="assets/covers/nucleic-acids-research.png" alt="《Nucleic Acids Research》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-plant-cell/"><img src="assets/covers/the-plant-cell.png" alt="《The Plant Cell》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/plos-biology/"><img src="assets/covers/plos-biology.png" alt="《PLOS Biology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/elife/"><img src="assets/covers/elife.png" alt="《eLife》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/cell-metabolism/"><img src="assets/covers/cell-metabolism.png" alt="《Cell Metabolism》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/ecology-letters/"><img src="assets/covers/ecology-letters.png" alt="《Ecology Letters》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-ecology-and-evolution/"><img src="assets/covers/nature-ecology-and-evolution.png" alt="《Nature Ecology & Evolution》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/molecular-biology-and-evolution/"><img src="assets/covers/molecular-biology-and-evolution.png" alt="《Molecular Biology and Evolution》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/trends-in-ecology-and-evolution/"><img src="assets/covers/trends-in-ecology-and-evolution.png" alt="《Trends in Ecology & Evolution》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/global-ecology-and-biogeography/"><img src="assets/covers/global-ecology-and-biogeography.png" alt="《Global Ecology and Biogeography》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-isme-journal/"><img src="assets/covers/the-isme-journal.png" alt="《The ISME Journal》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/annual-review-of-ecology-evolution-and-systematics/"><img src="assets/covers/annual-review-of-ecology-evolution-and-systematics.png" alt="《Annual Review of Ecology, Evolution, and Systematics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/molecular-ecology/"><img src="assets/covers/molecular-ecology.png" alt="《Molecular Ecology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-ecology/"><img src="assets/covers/journal-of-ecology.png" alt="《Journal of Ecology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/functional-ecology/"><img src="assets/covers/functional-ecology.png" alt="《Functional Ecology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/immunity/"><img src="assets/covers/immunity.png" alt="《Immunity》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-immunology/"><img src="assets/covers/nature-immunology.png" alt="《Nature Immunology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-microbiology/"><img src="assets/covers/nature-microbiology.png" alt="《Nature Microbiology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/cell-host-and-microbe/"><img src="assets/covers/cell-host-and-microbe.png" alt="《Cell Host & Microbe》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-experimental-medicine/"><img src="assets/covers/journal-of-experimental-medicine.png" alt="《Journal of Experimental Medicine》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/science-immunology/"><img src="assets/covers/science-immunology.png" alt="《Science Immunology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/neuron/"><img src="assets/covers/neuron.png" alt="《Neuron》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-neuroscience/"><img src="assets/covers/nature-neuroscience.png" alt="《Nature Neuroscience》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/trends-in-cognitive-sciences/"><img src="assets/covers/trends-in-cognitive-sciences.png" alt="《Trends in Cognitive Sciences》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/molecular-psychiatry/"><img src="assets/covers/molecular-psychiatry.png" alt="《Molecular Psychiatry》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-human-behaviour/"><img src="assets/covers/nature-human-behaviour.png" alt="《Nature Human Behaviour》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nejm/"><img src="assets/covers/nejm.png" alt="《The New England Journal of Medicine》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-lancet/"><img src="assets/covers/lancet.png" alt="《The Lancet》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/jama/"><img src="assets/covers/jama.png" alt="《JAMA》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-bmj/"><img src="assets/covers/the-bmj.png" alt="《The BMJ》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/annals-of-internal-medicine/"><img src="assets/covers/annals-of-internal-medicine.png" alt="《Annals of Internal Medicine》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/plos-medicine/"><img src="assets/covers/plos-medicine.png" alt="《PLOS Medicine》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-medicine/"><img src="assets/covers/nature-medicine.png" alt="《Nature Medicine》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/science-translational-medicine/"><img src="assets/covers/science-translational-medicine.png" alt="《Science Translational Medicine》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/circulation/"><img src="assets/covers/circulation.png" alt="《Circulation》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/european-heart-journal/"><img src="assets/covers/european-heart-journal.png" alt="《European Heart Journal》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-the-american-college-of-cardiology/"><img src="assets/covers/journal-of-the-american-college-of-cardiology.png" alt="《Journal of the American College of Cardiology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/gastroenterology/"><img src="assets/covers/gastroenterology.png" alt="《Gastroenterology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/gut/"><img src="assets/covers/gut.png" alt="《Gut》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/blood/"><img src="assets/covers/blood.png" alt="《Blood》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/diabetes-care/"><img src="assets/covers/diabetes-care.png" alt="《Diabetes Care》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-lancet-infectious-diseases/"><img src="assets/covers/the-lancet-infectious-diseases.png" alt="《The Lancet Infectious Diseases》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-lancet-neurology/"><img src="assets/covers/the-lancet-neurology.png" alt="《The Lancet Neurology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-clinical-investigation/"><img src="assets/covers/journal-of-clinical-investigation.png" alt="《Journal of Clinical Investigation》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/cell-reports-medicine/"><img src="assets/covers/cell-reports-medicine.png" alt="《Cell Reports Medicine》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-reviews-drug-discovery/"><img src="assets/covers/nature-reviews-drug-discovery.png" alt="《Nature Reviews Drug Discovery》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-lancet-digital-health/"><img src="assets/covers/the-lancet-digital-health.png" alt="《The Lancet Digital Health》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/cancer-cell/"><img src="assets/covers/cancer-cell.png" alt="《Cancer Cell》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/cancer-discovery/"><img src="assets/covers/cancer-discovery.png" alt="《Cancer Discovery》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-clinical-oncology/"><img src="assets/covers/journal-of-clinical-oncology.png" alt="《Journal of Clinical Oncology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/ca-a-cancer-journal-for-clinicians/"><img src="assets/covers/ca-a-cancer-journal-for-clinicians.png" alt="《CA: A Cancer Journal for Clinicians》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-lancet-oncology/"><img src="assets/covers/the-lancet-oncology.png" alt="《The Lancet Oncology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/physical-review-letters/"><img src="assets/covers/physical-review-letters.png" alt="《Physical Review Letters》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/physical-review-b/"><img src="assets/covers/physical-review-b.png" alt="《Physical Review B》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/physical-review-d/"><img src="assets/covers/physical-review-d.png" alt="《Physical Review D》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/physical-review-x/"><img src="assets/covers/physical-review-x.png" alt="《Physical Review X》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/reviews-of-modern-physics/"><img src="assets/covers/reviews-of-modern-physics.png" alt="《Reviews of Modern Physics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/reports-on-progress-in-physics/"><img src="assets/covers/reports-on-progress-in-physics.png" alt="《Reports on Progress in Physics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-physics/"><img src="assets/covers/nature-physics.png" alt="《Nature Physics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-photonics/"><img src="assets/covers/nature-photonics.png" alt="《Nature Photonics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/prx-quantum/"><img src="assets/covers/prx-quantum.png" alt="《PRX Quantum》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-high-energy-physics/"><img src="assets/covers/journal-of-high-energy-physics.png" alt="《Journal of High Energy Physics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/new-journal-of-physics/"><img src="assets/covers/new-journal-of-physics.png" alt="《New Journal of Physics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/physical-review-e/"><img src="assets/covers/physical-review-e.png" alt="《Physical Review E》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/physical-review-applied/"><img src="assets/covers/physical-review-applied.png" alt="《Physical Review Applied》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-reviews-physics/"><img src="assets/covers/nature-reviews-physics.png" alt="《Nature Reviews Physics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/physics-reports/"><img src="assets/covers/physics-reports.png" alt="《Physics Reports》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/classical-and-quantum-gravity/"><img src="assets/covers/classical-and-quantum-gravity.png" alt="《Classical and Quantum Gravity》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/living-reviews-in-relativity/"><img src="assets/covers/living-reviews-in-relativity.png" alt="《Living Reviews in Relativity》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-astrophysical-journal/"><img src="assets/covers/the-astrophysical-journal.png" alt="《The Astrophysical Journal》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/monthly-notices-of-the-royal-astronomical-society/"><img src="assets/covers/monthly-notices-of-the-royal-astronomical-society.png" alt="《Monthly Notices of the Royal Astronomical Society》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-astronomy/"><img src="assets/covers/nature-astronomy.png" alt="《Nature Astronomy》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/astronomy-and-astrophysics/"><img src="assets/covers/astronomy-and-astrophysics.png" alt="《Astronomy & Astrophysics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-astronomical-journal/"><img src="assets/covers/the-astronomical-journal.png" alt="《The Astronomical Journal》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/astrophysical-journal-letters/"><img src="assets/covers/astrophysical-journal-letters.png" alt="《The Astrophysical Journal Letters》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/annual-review-of-astronomy-and-astrophysics/"><img src="assets/covers/annual-review-of-astronomy-and-astrophysics.png" alt="《Annual Review of Astronomy and Astrophysics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-the-american-chemical-society/"><img src="assets/covers/journal-of-the-american-chemical-society.png" alt="《Journal of the American Chemical Society》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/angewandte-chemie-international-edition/"><img src="assets/covers/angewandte-chemie-international-edition.png" alt="《Angewandte Chemie International Edition》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/chemical-reviews/"><img src="assets/covers/chemical-reviews.png" alt="《Chemical Reviews》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/chemical-society-reviews/"><img src="assets/covers/chemical-society-reviews.png" alt="《Chemical Society Reviews》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/accounts-of-chemical-research/"><img src="assets/covers/accounts-of-chemical-research.png" alt="《Accounts of Chemical Research》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-chemistry/"><img src="assets/covers/nature-chemistry.png" alt="《Nature Chemistry》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-catalysis/"><img src="assets/covers/nature-catalysis.png" alt="《Nature Catalysis》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/chem/"><img src="assets/covers/chem.png" alt="《Chem》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/acs-nano/"><img src="assets/covers/acs-nano.png" alt="《ACS Nano》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-reviews-chemistry/"><img src="assets/covers/nature-reviews-chemistry.png" alt="《Nature Reviews Chemistry》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/acs-catalysis/"><img src="assets/covers/acs-catalysis.png" alt="《ACS Catalysis》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-synthesis/"><img src="assets/covers/nature-synthesis.png" alt="《Nature Synthesis》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/jacs-au/"><img src="assets/covers/jacs-au.png" alt="《JACS Au》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/acs-central-science/"><img src="assets/covers/acs-central-science.png" alt="《ACS Central Science》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/coordination-chemistry-reviews/"><img src="assets/covers/coordination-chemistry-reviews.png" alt="《Coordination Chemistry Reviews》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/advanced-materials/"><img src="assets/covers/advanced-materials.png" alt="《Advanced Materials》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-materials/"><img src="assets/covers/nature-materials.png" alt="《Nature Materials》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-nanotechnology/"><img src="assets/covers/nature-nanotechnology.png" alt="《Nature Nanotechnology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/energy-and-environmental-science/"><img src="assets/covers/energy-and-environmental-science.png" alt="《Energy & Environmental Science》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/joule/"><img src="assets/covers/joule.png" alt="《Joule》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-energy/"><img src="assets/covers/nature-energy.png" alt="《Nature Energy》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-reviews-materials/"><img src="assets/covers/nature-reviews-materials.png" alt="《Nature Reviews Materials》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/matter/"><img src="assets/covers/matter.png" alt="《Matter》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/advanced-energy-materials/"><img src="assets/covers/advanced-energy-materials.png" alt="《Advanced Energy Materials》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/advanced-functional-materials/"><img src="assets/covers/advanced-functional-materials.png" alt="《Advanced Functional Materials》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/acs-energy-letters/"><img src="assets/covers/acs-energy-letters.png" alt="《ACS Energy Letters》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/npj-computational-materials/"><img src="assets/covers/npj-computational-materials.png" alt="《npj Computational Materials》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-geoscience/"><img src="assets/covers/nature-geoscience.png" alt="《Nature Geoscience》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-climate-change/"><img src="assets/covers/nature-climate-change.png" alt="《Nature Climate Change》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-sustainability/"><img src="assets/covers/nature-sustainability.png" alt="《Nature Sustainability》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/one-earth/"><img src="assets/covers/one-earth.png" alt="《One Earth》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/environmental-science-and-technology/"><img src="assets/covers/environmental-science-and-technology.png" alt="《Environmental Science & Technology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/geophysical-research-letters/"><img src="assets/covers/geophysical-research-letters.png" alt="《Geophysical Research Letters》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/reviews-of-geophysics/"><img src="assets/covers/reviews-of-geophysics.png" alt="《Reviews of Geophysics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-water/"><img src="assets/covers/nature-water.png" alt="《Nature Water》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/water-research/"><img src="assets/covers/water-research.png" alt="《Water Research》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/atmospheric-chemistry-and-physics/"><img src="assets/covers/atmospheric-chemistry-and-physics.png" alt="《Atmospheric Chemistry and Physics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-geophysical-research-atmospheres/"><img src="assets/covers/journal-of-geophysical-research-atmospheres.png" alt="《JGR: Atmospheres》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-reviews-earth-and-environment/"><img src="assets/covers/nature-reviews-earth-and-environment.png" alt="《Nature Reviews Earth & Environment》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/earths-future/"><img src="assets/covers/earths-future.png" alt="《Earth's Future》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/the-cryosphere/"><img src="assets/covers/the-cryosphere.png" alt="《The Cryosphere》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/ieee-transactions-on-pattern-analysis-and-machine-intelligence/"><img src="assets/covers/ieee-transactions-on-pattern-analysis-and-machine-intelligence.png" alt="《IEEE Transactions on Pattern Analysis and Machine Intelligence》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-machine-learning-research/"><img src="assets/covers/journal-of-machine-learning-research.png" alt="《Journal of Machine Learning Research》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/nature-machine-intelligence/"><img src="assets/covers/nature-machine-intelligence.png" alt="《Nature Machine Intelligence》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/science-robotics/"><img src="assets/covers/science-robotics.png" alt="《Science Robotics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-the-acm/"><img src="assets/covers/journal-of-the-acm.png" alt="《Journal of the ACM》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/siam-journal-on-computing/"><img src="assets/covers/siam-journal-on-computing.png" alt="《SIAM Journal on Computing》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/annals-of-mathematics/"><img src="assets/covers/annals-of-mathematics.png" alt="《Annals of Mathematics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/inventiones-mathematicae/"><img src="assets/covers/inventiones-mathematicae.png" alt="《Inventiones Mathematicae》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/journal-of-the-american-mathematical-society/"><img src="assets/covers/journal-of-the-american-mathematical-society.png" alt="《Journal of the American Mathematical Society》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/communications-on-pure-and-applied-mathematics/"><img src="assets/covers/communications-on-pure-and-applied-mathematics.png" alt="《Communications on Pure and Applied Mathematics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/advances-in-mathematics/"><img src="assets/covers/advances-in-mathematics.png" alt="《Advances in Mathematics》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/duke-mathematical-journal/"><img src="assets/covers/duke-mathematical-journal.png" alt="《Duke Mathematical Journal》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/siam-review/"><img src="assets/covers/siam-review.png" alt="《SIAM Review》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/acta-mathematica/"><img src="assets/covers/acta-mathematica.png" alt="《Acta Mathematica》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/geometry-and-topology/"><img src="assets/covers/geometry-and-topology.png" alt="《Geometry & Topology》" width="100"></a>
  <a href="English-NaturalScience-Journal-Skills/skills/foundations-of-computational-mathematics/"><img src="assets/covers/foundations-of-computational-mathematics.png" alt="《Foundations of Computational Mathematics》" width="100"></a>
</p>
<!-- COVER-GALLERY:en-nat:END -->

</details>

### 自然科学 · 英文顶刊 —— 第三方收录

| 期刊 | 仓库 | 学科 | 状态 |
|------|------|------|------|
| **Nature**（学术表达 + 科研绘图） | [nature-skills](https://github.com/Yuan1z0825/nature-skills) | 自然科学（Nature 系） | upstream |
| **Nature 风格手稿**（起草 · 修改 · 审计 · 重投） | [Nature-Paper-Skills](https://github.com/Boom5426/Nature-Paper-Skills) | 自然科学（Nature 系） | upstream |

### 通用研究工具 —— 第三方收录

| Pack | 仓库 | 范围 | 状态 |
|------|------|------|------|
| **Claude Scholar** | [claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar) | 选题 → 写作 → 发表（Claude Code / OpenCode / Codex） | upstream |
| **Codex/Claude 学术 Skills** | [codex-claude-academic-skills](https://github.com/zLanqing/codex-claude-academic-skills) | 阅读 · 写作 · 科学计算 | upstream |
| **Econ Writing Skill** | [econ-writing-skill](https://github.com/hanlulong/econ-writing-skill) | 经济学论文写作：50+ 权威指南提炼（Claude Code / Codex） | upstream |
| **Econ Paper Review Skill** | [econ-paper-review-skill](https://github.com/hanlulong/econ-paper-review-skill) | 经济学论文 AI 审稿：可验证审稿意见 + 修改计划（Claude Code / Codex） | upstream |
| **Econ Slides Skill** | [econ-slides-skill](https://github.com/hanlulong/econ-slides-skill) | 论文 → Beamer 学术演讲 + 定时讲稿（Claude Code / Codex） | upstream |

<sub><b>计数口径。</b> 首页 <b>4202</b> = 仓库内全部 <code>SKILL.md</code>，分布在 <b>303 个 pack</b> 中。九个广度合集与深度独立包均计入，因此同时双形态收录的 venue（既有广度 profile，又有深度包）会被计两次。三段对账：<b>3523</b>（293 个仓库内深度包，单刊/单会全流程，每包约 12 个 skill）+ <b>668</b>（9 个广度合集：中文社科 103 + 英文社科 101 + 英文自然科学 155 + 工程技术 41 + 农业环境 31 + 临床医学 31 + 英文人文 37 + 中文体育 13 + CS 会议 156）+ <b>11</b>（1 个跨刊工具包 Research-Toolkit-Skills，按投稿生命周期组织：选刊→阶梯定价→刊物核验→改投改写→执行→就绪→拒稿风险→预演→回应→复现）= <b>4202</b>。AER、Nature 系等第三方包以外链形式收录，不再 vendored，故不计入本仓库的 SKILL.md 计数。该数字由 <code>python3 tools/audit_repo.py</code> 在 CI 中强制校验，README 与实际文件数不允许漂移。</sub>

---

## 🗂 仓库结构

本仓库的 pack 全部为**仓库内目录包**（在本仓库内编写维护），并由根级 [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) 聚合，可一次 `/plugin marketplace add` 后安装任意 pack。AER 及第三方包（Nature 系、claude-scholar、codex-claude-academic-skills 等）不再作为 git submodule vendored，改为以外链形式收录——这样 `/plugin marketplace add` 递归克隆时不会再被第三方包的嵌套 submodule 拖垮。

根目录还额外提供 **201 个轻量期刊入口文件夹**，用于首页浏览冲击力：100 本中文经管路线图期刊使用拼音目录名（`Jingji-Yanjiu/`、`Guanli-Shijie/` 等），100 本英文经管 / 商科期刊使用英文题名目录名（`American-Economic-Review/`、`Journal-of-Finance/` 等），另有 1 个独立深度包入口。这些目录只放导航 README；真正可安装的 `SKILL.md` 仍保留在下方 canonical bundle 路径里。

```text
awesome-journal-skills/
│   # 根目录期刊入口（navigation alias，不含 SKILL.md）
├── Jingji-Yanjiu/                 → 《经济研究》根目录入口
├── Guanli-Shijie/                 → 《管理世界》根目录入口
├── American-Economic-Review/      → American Economic Review 根目录入口
├── Journal-of-Finance/            → Journal of Finance 根目录入口
├── Xitong-Gongcheng-Xuebao/       → 《系统工程学报》根目录入口
├── ...                            → 其余 196 个根目录期刊入口
│   # 仓库内目录包（first-party，在本仓库内编写维护）
├── Economic-Research-Journal-Skills/      → 《经济研究》（18 skills）
├── Journal-of-Management-World-Skills/    → 《管理世界》（11 skills）
├── Social-Sciences-in-China-Skills/       → 《中国社会科学》（11 skills）
├── China-Economic-Quarterly-Skills/       → 《经济学(季刊)》（12 skills）
├── Journal-of-World-Economy-Skills/       → 《世界经济》（12 skills）
├── Journal-of-Financial-Research-Skills/  → 《金融研究》（12 skills）
├── China-Industrial-Economics-Skills/     → 《中国工业经济》（13 skills）
├── Journal-of-Management-Sciences-in-China-Skills/  → 《管理科学学报》（12 skills）
├── Journal-of-Systems-Engineering-Skills/           → 《系统工程学报》（12 skills）
├── Nankai-Business-Review-Skills/         → 《南开管理评论》（12 skills）
├── Accounting-Research-Skills/            → 《会计研究》（13 skills）
├── Sociological-Studies-Skills/           → 《社会学研究》（12 skills）
├── Journal-of-Quantitative-and-Technological-Economics-Skills/  → 《数量经济技术经济研究》（13 skills）
├── China-Rural-Economy-Skills/            → 《中国农村经济》（12 skills）
├── Journal-of-Finance-and-Economics-Skills/  → 《财经研究》（12 skills）
├── Chinese-Public-Administration-Skills/  → 《中国行政管理》（12 skills）
│   # 英文社科深度包（本仓库内编写维护）
├── Quarterly-Journal-of-Economics-Skills/ → Quarterly Journal of Economics（12 skills）
├── Journal-of-Political-Economy-Skills/   → Journal of Political Economy（12 skills）
├── Econometrica-Skills/                   → Econometrica（12 skills）
├── Review-of-Economic-Studies-Skills/     → Review of Economic Studies（12 skills）
├── Journal-of-Econometrics-Skills/        → Journal of Econometrics（12 skills）
├── Econometric-Theory-Skills/             → Econometric Theory（12 skills）
├── Quantitative-Economics-Skills/         → Quantitative Economics（12 skills）
├── Journal-of-Applied-Econometrics-Skills/  → Journal of Applied Econometrics（12 skills）
├── Journal-of-Business-and-Economic-Statistics-Skills/  → JBES（12 skills）
├── The-Econometrics-Journal-Skills/       → The Econometrics Journal（12 skills）
├── Review-of-Economic-Dynamics-Skills/    → Review of Economic Dynamics（12 skills）
├── Journal-of-Finance-Skills/             → The Journal of Finance（12 skills）
├── Journal-of-Financial-Economics-Skills/ → Journal of Financial Economics（12 skills）
├── Review-of-Financial-Studies-Skills/    → The Review of Financial Studies（12 skills）
├── Review-of-Finance-Skills/              → Review of Finance（12 skills）
├── Journal-of-Financial-and-Quantitative-Analysis-Skills/  → JFQA（12 skills）
├── Journal-of-Financial-Intermediation-Skills/  → Journal of Financial Intermediation（12 skills）
├── Journal-of-Corporate-Finance-Skills/   → Journal of Corporate Finance（12 skills）
├── Academy-of-Management-Journal-Skills/  → Academy of Management Journal（12 skills）
├── Academy-of-Management-Review-Skills/   → Academy of Management Review（12 skills）
├── Administrative-Science-Quarterly-Skills/  → Administrative Science Quarterly（12 skills）
├── Strategic-Management-Journal-Skills/   → Strategic Management Journal（12 skills）
├── Management-Science-Skills/             → Management Science（12 skills）
├── Operations-Research-Skills/            → Operations Research（12 skills）
├── Manufacturing-and-Service-Operations-Management-Skills/  → M&SOM（12 skills）
├── Journal-of-Operations-Management-Skills/  → Journal of Operations Management（12 skills）
├── Production-and-Operations-Management-Skills/  → Production and Operations Management（12 skills）
├── Journal-of-Marketing-Skills/           → Journal of Marketing（12 skills）
├── Journal-of-Marketing-Research-Skills/  → Journal of Marketing Research（12 skills）
├── Marketing-Science-Skills/              → Marketing Science（12 skills）
├── Journal-of-Consumer-Research-Skills/   → Journal of Consumer Research（12 skills）
├── MIS-Quarterly-Skills/                  → MIS Quarterly（12 skills）
├── Information-Systems-Research-Skills/   → Information Systems Research（12 skills）
├── The-Accounting-Review-Skills/          → The Accounting Review（12 skills）
├── Journal-of-Accounting-Research-Skills/ → Journal of Accounting Research（12 skills）
├── Journal-of-Accounting-and-Economics-Skills/  → Journal of Accounting and Economics（12 skills）
├── Contemporary-Accounting-Research-Skills/  → Contemporary Accounting Research（12 skills）
├── Organization-Science-Skills/           → Organization Science（12 skills）
├── Journal-of-International-Business-Studies-Skills/  → JIBS（12 skills）
├── Journal-of-Business-Venturing-Skills/  → Journal of Business Venturing（12 skills）
│   # 人文与广义社科深度包（社会学 / 政治学 / 心理学 / 人口 / 传播 / 历史 / 艺术 / 哲学 / 文学 / 宗教）
├── American-Sociological-Review-Skills/   → American Sociological Review（12 skills）
├── American-Journal-of-Sociology-Skills/  → American Journal of Sociology（12 skills）
├── Social-Forces-Skills/                  → Social Forces（12 skills）
├── Social-Psychology-Quarterly-Skills/    → Social Psychology Quarterly（12 skills）
├── Journal-of-Marriage-and-Family-Skills/ → Journal of Marriage and Family（12 skills）
├── Criminology-Skills/                    → Criminology（12 skills）
├── Demography-Skills/                     → Demography（12 skills）
├── American-Political-Science-Review-Skills/ → American Political Science Review（12 skills）
├── American-Journal-of-Political-Science-Skills/ → American Journal of Political Science（12 skills）
├── Journal-of-Politics-Skills/            → The Journal of Politics（12 skills）
├── World-Politics-Skills/                 → World Politics（12 skills）
├── International-Organization-Skills/      → International Organization（12 skills）
├── Journal-of-Personality-and-Social-Psychology-Skills/ → JPSP（12 skills）
├── Psychological-Bulletin-Skills/         → Psychological Bulletin（12 skills）
├── Psychological-Science-Skills/          → Psychological Science（12 skills）
├── Journal-of-Communication-Skills/       → Journal of Communication（12 skills）
├── Public-Opinion-Quarterly-Skills/       → Public Opinion Quarterly（12 skills）
├── American-Educational-Research-Journal-Skills/ → American Educational Research Journal（12 skills）
├── American-Historical-Review-Skills/     → The American Historical Review（12 skills）
├── The-Art-Bulletin-Skills/               → The Art Bulletin（12 skills）
├── Mind-Skills/                           → Mind（哲学）（12 skills）
├── PMLA-Skills/                           → PMLA（文学 / 语言）（12 skills）
├── Critical-Inquiry-Skills/               → Critical Inquiry（12 skills）
├── Journal-of-the-American-Academy-of-Religion-Skills/ → JAAR（12 skills）
├── Chinese-SocialScience-Journal-Skills/  → 中文广度合集，102 个期刊 profile + router（103 skills）
├── Chinese-Sport-Science-Journal-Skills/  → 中文体育学广度合集，12 本期刊 fit 技能 + 路由（13 skills）
├── English-SocialScience-Journal-Skills/  → 英文经管广度合集，100 本期刊 fit 技能 + 路由（101 skills）
├── English-NaturalScience-Journal-Skills/ → 英文自然科学广度合集，154 本期刊 fit 技能 + 路由（155 skills）
├── Engineering-Technology-Journal-Skills/ → 英文工程技术广度合集，40 本期刊 fit 技能 + 路由（41 skills）
├── Agriculture-Environment-Journal-Skills/ → 英文农业·环境·地球广度合集，30 本期刊 fit 技能 + 路由（31 skills）
├── Clinical-Medicine-Journal-Skills/      → 英文临床专科广度合集，30 本期刊 fit 技能 + 路由（31 skills）
├── English-Humanities-Journal-Skills/     → 英文人文广度合集，36 本期刊 fit 技能 + 路由（37 skills）
│   # CS/AI 会议深度包（本仓库内编写维护）
├── AAAI-Skills/                   → AAAI 主技术轨（12 skills）
├── AISTATS-Skills/                → AISTATS 主会（12 skills）
├── IJCAI-Skills/                  → IJCAI 主会（12 skills）
├── NeurIPS-Skills/                → NeurIPS 主会（12 skills）
├── ICML-Skills/                   → ICML 主会（12 skills）
├── ICLR-Skills/                   → ICLR 主会（12 skills）
├── UAI-Skills/                    → UAI 主会（12 skills）
├── COLT-Skills/                   → COLT 主会（12 skills）
├── MLSys-Skills/                  → MLSys 主会（12 skills）
├── KDD-Skills/                    → KDD 主会（12 skills）
├── The-Web-Conference-Skills/     → The Web Conference 主会（12 skills）
├── WSDM-Skills/                   → WSDM 主会（12 skills）
├── SIGIR-Skills/                  → SIGIR 主会（12 skills）
├── CVPR-Skills/                   → CVPR 主会（12 skills）
├── ICCV-Skills/                   → ICCV 主会（12 skills）
├── ACL-Skills/                    → ACL 主会（12 skills）
├── EMNLP-Skills/                  → EMNLP 主会（12 skills）
├── ICRA-Skills/                   → ICRA 主会（12 skills）
├── CHI-Skills/                    → CHI 主会（12 skills）
├── SOSP-Skills/                   → SOSP 主会（12 skills）
├── OSDI-Skills/                   → OSDI 主会（12 skills）
├── IEEE-SP-Skills/                → IEEE S&P 主会（12 skills）
├── ACM-CCS-Skills/                → ACM CCS 主会（12 skills）
├── ICSE-Skills/                   → ICSE 主会（12 skills）
├── NAACL-Skills/                  → NAACL 主会（12 skills）
├── ECCV-Skills/                   → ECCV 主会（12 skills）
├── PLDI-Skills/                   → PLDI 主会（12 skills）
├── SIGMOD-Skills/                 → SIGMOD 主会（12 skills）
├── STOC-Skills/                   → STOC 主会（12 skills）
├── NSDI-Skills/                   → NSDI 主会（12 skills）
├── USENIX-Security-Skills/        → USENIX Security 主会（12 skills）
├── NDSS-Skills/                   → NDSS 主会（12 skills）
├── FOCS-Skills/                   → FOCS 主会（12 skills）
├── SODA-Skills/                   → SODA 主会（12 skills）
├── POPL-Skills/                   → POPL 主会（12 skills）
├── OOPSLA-Skills/                 → OOPSLA / SPLASH（12 skills）
├── VLDB-Skills/                   → VLDB / PVLDB（12 skills）
├── CIKM-Skills/                   → CIKM 主会（12 skills）
├── EuroSys-Skills/                → EuroSys 主会（12 skills）
├── ASPLOS-Skills/                 → ASPLOS 主会（12 skills）
├── UIST-Skills/                   → UIST 主会（12 skills）
├── CSCW-Skills/                   → CSCW / PACMHCI（12 skills）
├── ISCA-Skills/                   → ISCA 主会（12 skills）
├── MICRO-Skills/                  → MICRO 主会（12 skills）
├── RSS-Skills/                    → RSS 主会（12 skills）
├── CoRL-Skills/                   → CoRL 主会（12 skills）
├── INTERSPEECH-Skills/            → INTERSPEECH 主会（12 skills）
├── COLM-Skills/                   → COLM 主会（12 skills）
├── HPCA-Skills/                   → HPCA 主会（12 skills）
├── IROS-Skills/                   → IROS 主会（12 skills）
├── ICDE-Skills/                   → ICDE 主会（12 skills）
├── ICDM-Skills/                   → ICDM 主会（12 skills）
├── RecSys-Skills/                 → RecSys 主会（12 skills）
├── MobiCom-Skills/                → MobiCom 主会（12 skills）
├── ACM-MM-Skills/                 → ACM MM 主会（12 skills）
├── ICASSP-Skills/                 → ICASSP 主会（12 skills）
├── SIGCOMM-Skills/                → SIGCOMM 主会（12 skills）
├── EACL-Skills/                   → EACL 主会（12 skills）
├── AAMAS-Skills/                  → AAMAS 主会（12 skills）
├── WACV-Skills/                   → WACV 主会（12 skills）
├── MobiSys-Skills/                → MobiSys 主会（12 skills）
├── SenSys-Skills/                 → SenSys 主会（12 skills）
├── ISSTA-Skills/                  → ISSTA 主会（12 skills）
├── FSE-Skills/                    → ESEC/FSE 主会（12 skills）
├── ASE-Skills/                    → ASE 主会（12 skills）
├── ICSME-Skills/                  → ICSME 主会（12 skills）
├── PODS-Skills/                   → PODS 主会（12 skills）
├── CoNEXT-Skills/                 → CoNEXT 主会（12 skills）
├── IMC-Skills/                    → IMC 主会（12 skills）
├── IPSN-Skills/                   → IPSN 主会（12 skills）
├── VIS-Skills/                    → IEEE VIS 主会（12 skills）
├── ECAI-Skills/                   → ECAI 主会（12 skills）
├── ATC-Skills/                    → USENIX/ACM SIGOPS ATC 主会（12 skills）
├── FAST-Skills/                   → USENIX FAST 主会（12 skills）
├── PPoPP-Skills/                  → PPoPP 主会（12 skills）
├── CAV-Skills/                    → CAV 主会（12 skills）
├── ICALP-Skills/                  → ICALP 主会（12 skills）
├── PODC-Skills/                   → PODC 主会（12 skills）
├── SIGMETRICS-Skills/             → SIGMETRICS 主会（12 skills）
├── PerCom-Skills/                 → PerCom 主会（12 skills）
├── SIGGRAPH-Skills/               → SIGGRAPH 主会（12 skills）
├── INFOCOM-Skills/                → INFOCOM 主会（12 skills）
├── ITCS-Skills/                   → ITCS 主会（12 skills）
├── HRI-Skills/                    → HRI 主会（12 skills）
├── SoCC-Skills/                   → ACM SoCC 主会（12 skills）
├── DAC-Skills/                    → DAC 主会（12 skills）
├── EDBT-Skills/                   → EDBT 主会（12 skills）
├── TACAS-Skills/                  → TACAS 主会（12 skills）
├── FAccT-Skills/                  → FAccT 主会（12 skills）
├── ICDT-Skills/                   → ICDT 主会（12 skills）
│   # 计算机·中文期刊深度包（本仓库内编写维护）
├── Chinese-Journal-of-Computers-Skills/ → 《计算机学报》CJC（12 skills）
├── Journal-of-Software-Skills/    → 《软件学报》JOS（12 skills）
├── Journal-of-Computer-Research-and-Development-Skills/ → 《计算机研究与发展》JCRD（12 skills）
├── Acta-Automatica-Sinica-Skills/ → 《自动化学报》AAS（12 skills）
├── Scientia-Sinica-Informationis-Skills/ → 《中国科学:信息科学》SSI（12 skills）
├── Acta-Electronica-Sinica-Skills/ → 《电子学报》AES（12 skills）
├── Pattern-Recognition-and-Artificial-Intelligence-Skills/ → 《模式识别与人工智能》PR&AI（12 skills）
├── Journal-of-CAD-and-Computer-Graphics-Skills/ → 《计算机辅助设计与图形学学报》JCAD&CG（12 skills）
├── Journal-on-Communications-Skills/ → 《通信学报》JOC（12 skills）
├── Computer-Science-Journal-Skills/ → 《计算机科学》CS journal（12 skills）
│   # 自然科学与临床深度包（本仓库内编写维护）
├── Science-Skills/                → Science（AAAS）（12 skills）
├── Cell-Skills/                   → Cell（Cell Press）（12 skills）
├── PNAS-Skills/                   → PNAS（12 skills）
├── PNAS-Nexus-Skills/             → PNAS Nexus（金色 OA 姊妹刊）（12 skills）
├── NEJM-Skills/                   → 新英格兰医学杂志（12 skills）
├── Lancet-Skills/                 → 柳叶刀 The Lancet（12 skills）
├── JAMA-Skills/                   → JAMA 美国医学会杂志（12 skills）
├── Cancer-Cell-Skills/            → Cancer Cell（12 skills）
├── Physical-Review-Letters-Skills/  → Physical Review Letters（12 skills）
├── Journal-of-the-American-Chemical-Society-Skills/  → JACS（12 skills）
├── Annals-of-Mathematics-Skills/  → Annals of Mathematics（12 skills）
│   # 环境 / 生态 / 农业深度包（本仓库内编写维护）
├── Environmental-Science-and-Technology-Skills/ → Environmental Science & Technology（12 skills）
├── Conservation-Biology-Skills/   → Conservation Biology（12 skills）
├── Global-Change-Biology-Skills/  → Global Change Biology（12 skills）
├── Global-Environmental-Change-Skills/ → Global Environmental Change（12 skills）
├── Agricultural-Systems-Skills/   → Agricultural Systems（12 skills）
├── Field-Crops-Research-Skills/   → Field Crops Research（12 skills）
│   # 根级 marketplace 清单（聚合全部 300 个仓库内 pack）
└── .claude-plugin/marketplace.json
```

克隆本仓库（已无 git submodule，普通克隆即可）：

```bash
git clone https://github.com/brycewang-stanford/awesome-journal-skills.git
cd awesome-journal-skills
```

---

## 🧪 自动实证 Showcase（真实运行证据）

本仓库的「自动实证」能力有一个可查证的证据层：[`showcase/`](showcase/README.md) 收录五条**真实执行**的端到端实证案例（研究问题 → 设计识别 → 估计 → 稳健性审计 → 论文级结论），所有数字均**逐字**摘自实际运行的 StatsPAI MCP 工具调用，并附完整调用记录与稳健性检查。五条案例覆盖共享执行手册（[`shared-resources/empirical-methods/execution-with-mcp.md`](shared-resources/empirical-methods/execution-with-mcp.md)）的全部五个设计族，既给用户看真实链路，也给 skill 作者当验收基准。

| 设计 | 案例 | 关键结果 |
|---|---|---|
| 合成控制 (SCM) | [加州 Prop 99 禁烟法案](showcase/scm-california-prop99/README.md) | ATT −18.19（安慰剂 p=0.026） |
| 交错 DiD (CS-DiD) | [Castle Doctrine 法案与凶杀率](showcase/did-castle-doctrine/README.md) | ATT +0.110（p=0.004，Honest DiD 稳健） |
| 工具变量 (IV) | [Card 1995 大学距离与教育回报](showcase/iv-card-college-proximity/README.md) | 0.132，附 AR/CLR/tF 弱 IV 面板 |
| 断点回归 (RDD) | [差额胜选与议员投票行为](showcase/rdd-close-elections/README.md) | RD 效应 43.85 ADA 分（密度检验 p=0.72） |
| 双重机器学习 (DML) | [教育回报的 DML 估计](showcase/dml-returns-to-schooling/README.md) | 0.074（灵活控制基准） |

**换成你自己的数据。** 五条案例都由 [StatsPAI](https://github.com/brycewang-stanford/StatsPAI) 跑出，`pip install statspai` 即可使用。DID、IV、断点、合成控制和 DML 各有一页[可运行的例子](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/)，也可以[交给智能体来跑](#statspai)。

**投稿前打磨也有证据层**（2026-11-23，2026-12-28 补测）：
- [植入缺陷基准](showcase/presubmission-benchmark/RESULTS.md)：在 6 个 venue 家族中，确定性预检抓到 45/47 处机械缺陷，6 篇合成对照稿零误报（另在 12 篇未见过的真实预印本上测试，45 条 FAIL 中 3 条为误报；2026-12-28 又换一批稿件跑了 48 次，116 条 FAIL 中 113 条属实）；审稿模拟以"主要意见"抓到 23/24 处实质缺陷，预检的 2 处已知盲区也全部补上。
- [真实预印本全流程](showcase/presubmission-real-preprint/README.md)：对 arXiv:2611.21070 按 AER: Insights 跑完整流程，并把这次运行暴露的预检问题逐条修复。

---

## 🚀 如何使用

### 方式 A —— Claude Code 插件（推荐）

**推荐：把本仓库作为一个 marketplace 添加，然后安装任意仓库内 pack（pack 名见各深度包 / 广度合集页面）：**

```bash
# 添加本仓库（一次即可）
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
/plugin install qje-skills                    # 例：QJE 深度包
/plugin install english-natsci-journal-skills # 例：英文自然科学广度合集
/reload-plugins
```

AER 以独立仓库维护，需单独添加；管理世界、经济研究等其余 pack 都在本仓库的 marketplace 里：

```bash
# AER（独立仓库）
/plugin marketplace add https://github.com/brycewang-stanford/AER-skills
/plugin install aer-skills

# 管理世界 / 经济研究：在本仓库 marketplace 中（上面已添加）
/plugin install management-world-skills
/plugin install economic-research-skills

/reload-plugins
```

### 方式 B —— 手动拷贝

```bash
git clone https://github.com/brycewang-stanford/AER-skills.git
git clone https://github.com/brycewang-stanford/awesome-journal-skills.git

mkdir -p ~/.claude/skills
cp -R AER-skills/skills/aer-* ~/.claude/skills/
cp -R awesome-journal-skills/Journal-of-Management-World-Skills/skills/mw-* ~/.claude/skills/
cp -R awesome-journal-skills/Economic-Research-Journal-Skills/skills/er-* ~/.claude/skills/
```

### 第一条 Prompt

```
用 aer-workflow（或 mw-workflow / er-workflow）告诉我这份目标[期刊]的稿子下一步该做什么。
```

---

## 🧩 Pack 选择速查

| 你的稿子是…                                  | 用这个 pack                  |
|------------------------------------------|---------------------------|
| 因果识别为主的实证文章，目标 top-5 经济学           | `AER-skills`              |
| AI / ML / CS 会议论文，需要先选会和定位              | `Computer-Science-Conference-Skills` |
| 中国情境实证 + 政策可操作                          | `management-world-skills` |
| 中国情境 + 理论贡献突出                            | `Economic-Research-Journal-Skills`|
| 要重跑回归、补稳健性检验或导出回归表 | [StatsPAI 插件](#statspai) |

---

## 🗺 路线图

**进度：** 九个广度合集已全部落地（含 AI 优先 CS 会议合集、工程技术合集、农业·环境合集、临床医学合集、英文人文合集与中文体育学合集）；深度包已从经管社科扩展到**人文与广义社科**（社会学、人类学、法学、地理学、政治学、公共管理、心理学、教育、人口、传播、语言学、历史、艺术、哲学、文学、宗教共 52 本旗舰刊）以及**环境 / 生态 / 农业** 6 本，补齐了营销与会计的剩余旗舰刊（JIM · JPP&M · AOS），并新增一批学科旗舰深度包——自然科学（Advanced Materials · Nature Geoscience · Molecular Cell · Earth and Planetary Science Letters）、中文重点刊（财贸经济 · 中国管理科学 · 系统工程学报），同时把地理学综述刊 Progress in Human Geography 重建为规范深度包，全仓库现共 **303 个 pack / 4202 个 skill**。路线图现在聚焦下一梯队的扩展。

### ✅ 已落地

- **九个广度合集** —— 每个 venue 一个“选刊/选会定位 + 写作风格”技能：
  - [Computer-Science-Conference-Skills](Computer-Science-Conference-Skills/) —— 155 个计算机科学会议 profile + `cs-ai-conference-workflow`，以 NeurIPS / ICML / ICLR / AAAI / IJCAI 开头
  - [Chinese-SocialScience-Journal-Skills](Chinese-SocialScience-Journal-Skills/) —— 102 个中文社科期刊 profile
  - [English-SocialScience-Journal-Skills](English-SocialScience-Journal-Skills/) —— 100 本英文经济 / 金融 / 管理 / 会计 / 营销 / 运营 / 信息系统期刊
  - [English-NaturalScience-Journal-Skills](English-NaturalScience-Journal-Skills/) —— 154 本英文自然科学 / 临床 / 物理 / 形式科学期刊
  - [Engineering-Technology-Journal-Skills](Engineering-Technology-Journal-Skills/) —— 40 本英文工程技术期刊
  - [Agriculture-Environment-Journal-Skills](Agriculture-Environment-Journal-Skills/) —— 30 本英文农业·环境·地球科学期刊
  - [Clinical-Medicine-Journal-Skills](Clinical-Medicine-Journal-Skills/) —— 30 本英文临床专科期刊
  - [English-Humanities-Journal-Skills](English-Humanities-Journal-Skills/) —— 36 本英文人文期刊
  - [Chinese-Sport-Science-Journal-Skills](Chinese-Sport-Science-Journal-Skills/) —— 12 本中文体育学（体育科学）期刊
- **每刊封面直达** 覆盖全部广度期刊，两份 README 内嵌默认展开的封面画廊，并提供 201 个根目录轻量入口文件夹便于首页浏览。
- **单刊/单会全流程深度包（约 12 步）** —— 293 个仓库内自有 venue 包，覆盖 11 个主流学科板块：综合·交叉、经管与商科、社会科学、人文学科、数学与物理科学、生命科学、医学与健康、工程与技术、计算机科学与 AI、农业·环境·地球科学、体育科学（AER 与 Nature 以第三方外链形式收录）：
  - **英文经济学：** AER（外链收录）· AER: Insights · AEJ Applied Economics · AEJ Economic Policy · AEJ Macroeconomics · AEJ Microeconomics · JEEA · IER · The Economic Journal · European Economic Review · Journal of Economic Literature · Journal of Economic Perspectives · Review of Economics and Statistics · QJE · JPE · Econometrica · REStud · Journal of Development Economics · Journal of Public Economics · Journal of Labor Economics · Journal of International Economics · Journal of Monetary Economics · JMCB · IMF Economic Review · Economic Policy · RAND Journal of Economics · Journal of Econometrics · Econometric Theory · Quantitative Economics · Journal of Applied Econometrics · JBES · The Econometrics Journal · Review of Economic Dynamics · Journal of Economic Growth · Journal of Economic Theory · Games and Economic Behavior · Journal of Human Resources · Journal of Health Economics · Journal of Urban Economics · JEEM · JEBO · Journal of Law and Economics · JLEO · World Development · World Bank Economic Review · Journal of Economic Geography · Journal of Risk and Uncertainty · Experimental Economics · Annual Review of Economics
  - **英文金融：** Journal of Finance · Journal of Financial Economics · Review of Financial Studies · Review of Finance · JFQA · JFI · Journal of Corporate Finance · Journal of Banking & Finance · Journal of Financial Markets · Journal of International Money and Finance · Financial Management · Mathematical Finance
  - **英文管理 / 运营 / 信息系统：** AMJ · AMR · Academy of Management Annals · ASQ · SMJ · Organization Science · Organization Studies · Journal of Management · Journal of Management Studies · Human Relations · Human Resource Management · ETP · Research Policy · JIBS · JBV · Management Science · Operations Research · INFORMS Journal on Computing · M&SOM · JOM · POM · MISQ · ISR · JMIS · JAIS
  - **英文营销 / 消费者研究：** JM · JMR · JAMS · Marketing Science · JCR · Journal of Consumer Psychology · Journal of International Marketing · Journal of Public Policy & Marketing
  - **英文会计：** TAR · JAR · JAE · CAR · Review of Accounting Studies · Accounting, Organizations and Society
  - **英文自然科学：** Science · Cell · PNAS · NEJM · The Lancet · JAMA · Cancer Cell · Physical Review Letters · JACS · Annals of Mathematics · PNAS Nexus · Advanced Materials · Nature Geoscience · Molecular Cell · Earth and Planetary Science Letters（另收录 Nature 包）
  - **英文环境 / 生态 / 农业：** Environmental Science & Technology · Conservation Biology · Global Change Biology · Global Environmental Change · Agricultural Systems · Field Crops Research
  - **人文与广义社科（52）：** 社会学 ASR · AJS · Social Forces · SPQ · JMF · Annual Review of Sociology · European Sociological Review · Sociological Methods & Research · Sociological Theory · Criminology；人口学 Demography · Population and Development Review；政治学/IR APSR · AJPS · JOP · British Journal of Political Science · Comparative Political Studies · World Politics · International Organization；公共管理/政策 PAR · JPART · Governance · JPAM；心理学 JPSP · Psychological Bulletin · Psychological Science · Psychological Review · Perspectives on Psychological Science · Annual Review of Psychology · Cognitive Psychology · Developmental Psychology · Journal of Applied Psychology · Journal of Educational Psychology；传播/舆论 Journal of Communication · Communication Research · New Media & Society · POQ；教育 AERJ · Review of Educational Research；法学 Harvard Law Review · Yale Law Journal；人类学 American Anthropologist · Current Anthropology；地理学 Progress in Human Geography · Annals of the AAG；语言学 Language；人文 The American Historical Review · The Art Bulletin · Mind · PMLA · Critical Inquiry · JAAR
  - **CS/AI 会议：** NeurIPS · ICML · ICLR · AAAI · IJCAI · AISTATS · UAI · COLT · MLSys · KDD · The Web Conference · WSDM · SIGIR · CVPR · ICCV · ACL · EMNLP · ICRA · CHI · SOSP · OSDI · IEEE S&P · ACM CCS · ICSE · NAACL · ECCV · PLDI · SIGMOD · STOC · NSDI · USENIX Security · NDSS · FOCS · SODA · POPL · OOPSLA · VLDB · CIKM · EuroSys · ASPLOS · UIST · CSCW · ISCA · MICRO · RSS · CoRL · INTERSPEECH · COLM · HPCA · IROS · ICDE · ICDM · RecSys · MobiCom · ACM MM · ICASSP · SIGCOMM · EACL · AAMAS · WACV · MobiSys · SenSys · ISSTA · FSE · ASE · PODS · CoNEXT · IMC · IPSN · VIS · ICSME · ECAI · ATC · FAST · PPoPP · CAV · ICALP · PODC · SIGMETRICS · PerCom · SIGGRAPH · INFOCOM · ITCS · HRI · SoCC · DAC · EDBT · TACAS · FAccT · ICDT
  - **中文重点刊（31）：** 经济研究 · 经济学（季刊）· 中国工业经济 · 世界经济 · 金融研究 · 数量经济技术经济研究 · 管理世界 · 管理科学学报 · 南开管理评论 · 会计研究 · 中国社会科学 · 社会学研究 · 中国农村经济 · 财经研究 · 中国行政管理 · 财贸经济 · 中国管理科学 · 系统工程学报 · 统计研究 · 计量经济学报 · 情报学报 · 计算机学报 · 软件学报 · 计算机研究与发展 · 自动化学报 · 中国科学：信息科学 · 电子学报 · 模式识别与人工智能 · 计算机辅助设计与图形学学报 · 通信学报 · 计算机科学

### 🚧 待办 —— 下一梯队扩展

上一版路线图的优先深度包候选、人文与广义社科 / 环境 / 农业首批扩展、以及剩余英文营销与会计深度包（JPP&M / JIM / Accounting, Organizations and Society）均已落地。下一梯队的待选项：

- **更多学科旗舰自然科学刊**（在现有基础上扩展：Cell Press / Nature 子刊家族，以及地球科学、材料领域的学科领头刊）。
- **更多人文与广义社科旗舰刊**（在现有 52 本之外，按学科补齐法学、人类学、地理学、语言学等领域的代表刊）。
- **更多中文重点刊**（在现有 31 本之外，按需求扩展 CSSCI / FMS 高质量期刊）。

希望优先把某本升级为深度包，请提 issue 或 PR 补充。

数据来源：[RePEc / IDEAS 经济学聚合排名](https://ideas.repec.org/top/top.journals.all.html)、[FT50](https://libguides.mcmaster.ca/ft-top50)（2026 年 4 月修订版） + [UTD24](https://jsom.utdallas.edu/the-utd-top-100-business-school-research-rankings/list-of-journals) + [ABS AJG 2024](https://charteredabs.org/academic-journal-guide/academic-journal-guide-2024)、[CSSCI 2025–2026 来源期刊目录（图书馆转载）](https://lib.sdx.js.cn/col/col2622/index.html) + [FMS 高质量期刊 2025 版](https://www.fms-journal.net/news/2720)。

### 收录期刊 —— 均已以广度合集形态落地

<details open>
<summary><b>英文 —— 经管主流 100 本</b>（点击展开）</summary>

#### 经济学 Economics (50)

1. American Economic Review (AER)
2. Quarterly Journal of Economics (QJE)
3. Journal of Political Economy (JPE)
4. Econometrica
5. Review of Economic Studies (REStud)
6. AER: Insights
7. AEJ: Applied Economics
8. AEJ: Macroeconomics
9. AEJ: Microeconomics
10. AEJ: Economic Policy
11. Journal of Economic Literature (JEL)
12. Journal of Economic Perspectives (JEP)
13. Review of Economics and Statistics (REStat)
14. Journal of Econometrics
15. Journal of Monetary Economics
16. Journal of Economic Growth
17. Journal of Labor Economics
18. Journal of the European Economic Association (JEEA)
19. The Economic Journal (EJ)
20. RAND Journal of Economics
21. Journal of International Economics
22. Journal of Public Economics
23. Journal of Development Economics (JDE)
24. Journal of Economic Theory (JET)
25. Journal of Money, Credit and Banking (JMCB)
26. Review of Economic Dynamics (RED)
27. European Economic Review (EER)
28. Journal of Human Resources (JHR)
29. International Economic Review (IER)
30. Experimental Economics
31. Journal of Applied Econometrics
32. Journal of Business & Economic Statistics (JBES)
33. Journal of Health Economics
34. Journal of Environmental Economics and Management (JEEM)
35. Journal of Urban Economics
36. Games and Economic Behavior (GEB)
37. Journal of Law and Economics
38. Journal of Law, Economics, and Organization (JLEO)
39. World Development
40. World Bank Economic Review
41. IMF Economic Review
42. Annual Review of Economics
43. Brookings Papers on Economic Activity (BPEA)
44. Economic Policy
45. Journal of Risk and Uncertainty (JRU)
46. Quantitative Economics
47. The Econometrics Journal
48. Econometric Theory
49. Journal of Economic Behavior & Organization (JEBO)
50. Journal of Economic Geography

#### 金融 Finance (13)

1. Journal of Finance (JF)
2. Journal of Financial Economics (JFE)
3. Review of Financial Studies (RFS)
4. Review of Finance
5. Journal of Financial and Quantitative Analysis (JFQA)
6. Journal of Financial Intermediation (JFI)
7. Journal of Financial Markets (JFM)
8. Journal of Banking & Finance (JBF)
9. Journal of Corporate Finance (JCF)
10. Journal of International Money and Finance (JIMF)
11. Mathematical Finance
12. Journal of Empirical Finance (JEF)
13. Financial Management

#### 管理 / 战略 / 组织 Management (15)

1. Academy of Management Journal (AMJ)
2. Academy of Management Review (AMR)
3. Academy of Management Annals (AMA)
4. Administrative Science Quarterly (ASQ)
5. Strategic Management Journal (SMJ)
6. Organization Science (OrgSci)
7. Journal of Management (JOM-mgmt)
8. Journal of Management Studies (JMS)
9. Organization Studies (OS)
10. Human Relations
11. Human Resource Management (HRM)
12. Journal of International Business Studies (JIBS)
13. Research Policy
14. Journal of Business Venturing (JBV)
15. Entrepreneurship Theory and Practice (ETP)

#### 营销 Marketing (6)

1. Journal of Marketing (JM)
2. Journal of Marketing Research (JMR)
3. Marketing Science
4. Journal of Consumer Research (JCR)
5. Journal of Consumer Psychology (JCP)
6. Journal of the Academy of Marketing Science (JAMS)

#### 会计 Accounting (6)

1. The Accounting Review (TAR)
2. Journal of Accounting Research (JAR)
3. Journal of Accounting and Economics (JAE)
4. Review of Accounting Studies (RAST)
5. Contemporary Accounting Research (CAR)
6. Accounting, Organizations and Society (AOS)

#### 运营管理与信息系统 OM & IS (10)

1. Management Science
2. Operations Research (OR)
3. Manufacturing and Service Operations Management (M&SOM)
4. Journal of Operations Management (JOM-ops)
5. Production and Operations Management (POM)
6. MIS Quarterly (MISQ)
7. Information Systems Research (ISR)
8. Journal of Management Information Systems (JMIS)
9. Journal of the Association for Information Systems (JAIS)
10. INFORMS Journal on Computing (IJOC)

</details>

<details open>
<summary><b>英文 —— 自然科学 / 临床 / 物理 / 形式科学 154 本</b>（点击展开）</summary>

#### 综合 General science (9)

1. Nature
2. Science
3. Proceedings of the National Academy of Sciences (PNAS)
4. Science Advances
5. Nature Communications
6. National Science Review
7. The Innovation
8. Science Signaling
9. Nature Reviews Methods Primers

#### 生命科学 Life sciences (17)

1. Cell
2. Molecular Cell
3. Developmental Cell
4. Cell Stem Cell
5. Current Biology
6. Nature Cell Biology
7. Nature Genetics
8. Nature Methods
9. Nature Biotechnology
10. Nature Structural & Molecular Biology
11. The EMBO Journal
12. Genome Biology
13. Nucleic Acids Research
14. The Plant Cell
15. PLOS Biology
16. eLife
17. Cell Metabolism

#### 生态与进化 Ecology & evolution (10)

1. Ecology Letters
2. Nature Ecology & Evolution
3. Molecular Biology and Evolution
4. Trends in Ecology & Evolution (TREE)
5. Global Ecology and Biogeography (GEB)
6. The ISME Journal
7. Annual Review of Ecology, Evolution, and Systematics (AREES)
8. Molecular Ecology
9. Journal of Ecology
10. Functional Ecology

#### 免疫与微生物 Immunology & microbiology (6)

1. Immunity
2. Nature Immunology
3. Nature Microbiology
4. Cell Host & Microbe
5. Journal of Experimental Medicine
6. Science Immunology

#### 神经与行为 Neuroscience & behaviour (5)

1. Neuron
2. Nature Neuroscience
3. Trends in Cognitive Sciences
4. Molecular Psychiatry
5. Nature Human Behaviour

#### 临床医学 Clinical medicine (21)

1. The New England Journal of Medicine (NEJM)
2. The Lancet
3. JAMA
4. The BMJ
5. Annals of Internal Medicine
6. PLOS Medicine
7. Nature Medicine
8. Science Translational Medicine
9. Circulation
10. European Heart Journal
11. Journal of the American College of Cardiology (JACC)
12. Gastroenterology
13. Gut
14. Blood
15. Diabetes Care
16. The Lancet Infectious Diseases
17. The Lancet Neurology
18. Journal of Clinical Investigation (JCI)
19. Cell Reports Medicine
20. Nature Reviews Drug Discovery
21. The Lancet Digital Health

#### 肿瘤 Oncology (5)

1. Cancer Cell
2. Cancer Discovery
3. Journal of Clinical Oncology (JCO)
4. CA: A Cancer Journal for Clinicians
5. The Lancet Oncology

#### 物理 Physics (17)

1. Physical Review Letters (PRL)
2. Physical Review B
3. Physical Review D
4. Physical Review X (PRX)
5. Reviews of Modern Physics (RMP)
6. Reports on Progress in Physics
7. Nature Physics
8. Nature Photonics
9. PRX Quantum
10. Journal of High Energy Physics (JHEP)
11. New Journal of Physics (NJP)
12. Physical Review E (PRE)
13. Physical Review Applied
14. Nature Reviews Physics
15. Physics Reports
16. Classical and Quantum Gravity (CQG)
17. Living Reviews in Relativity

#### 天文与天体物理 Astronomy & astrophysics (7)

1. The Astrophysical Journal (ApJ)
2. Monthly Notices of the Royal Astronomical Society (MNRAS)
3. Nature Astronomy
4. Astronomy & Astrophysics (A&A)
5. The Astronomical Journal (AJ)
6. The Astrophysical Journal Letters (ApJL)
7. Annual Review of Astronomy and Astrophysics (ARA&A)

#### 化学 Chemistry (15)

1. Journal of the American Chemical Society (JACS)
2. Angewandte Chemie International Edition
3. Chemical Reviews
4. Chemical Society Reviews
5. Accounts of Chemical Research
6. Nature Chemistry
7. Nature Catalysis
8. Chem
9. ACS Nano
10. Nature Reviews Chemistry
11. ACS Catalysis
12. Nature Synthesis
13. JACS Au
14. ACS Central Science
15. Coordination Chemistry Reviews

#### 材料与能源 Materials & energy (12)

1. Advanced Materials
2. Nature Materials
3. Nature Nanotechnology
4. Energy & Environmental Science
5. Joule
6. Nature Energy
7. Nature Reviews Materials
8. Matter
9. Advanced Energy Materials
10. Advanced Functional Materials
11. ACS Energy Letters
12. npj Computational Materials

#### 地球与环境 Earth & environment (14)

1. Nature Geoscience
2. Nature Climate Change
3. Nature Sustainability
4. One Earth
5. Environmental Science & Technology
6. Geophysical Research Letters (GRL)
7. Reviews of Geophysics
8. Nature Water
9. Water Research
10. Atmospheric Chemistry and Physics (ACP)
11. Journal of Geophysical Research: Atmospheres (JGR)
12. Nature Reviews Earth & Environment
13. Earth's Future
14. The Cryosphere

#### 计算机与人工智能 Computer science & AI (6)

1. IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI)
2. Journal of Machine Learning Research (JMLR)
3. Nature Machine Intelligence
4. Science Robotics
5. Journal of the ACM (JACM)
6. SIAM Journal on Computing (SICOMP)

#### 数学 Mathematics (10)

1. Annals of Mathematics
2. Inventiones Mathematicae
3. Journal of the American Mathematical Society (JAMS)
4. Communications on Pure and Applied Mathematics (CPAM)
5. Advances in Mathematics
6. Duke Mathematical Journal
7. SIAM Review
8. Acta Mathematica
9. Geometry & Topology
10. Foundations of Computational Mathematics (FoCM)

</details>

<details open>
<summary><b>中文 —— 社科期刊 profile 102 个</b>（点击展开）</summary>

#### 经济学 (50)

1. 《经济研究》
2. 《经济学（季刊）》
3. 《中国工业经济》
4. 《世界经济》
5. 《金融研究》
6. 《中国农村经济》
7. 《数量经济技术经济研究》
8. 《经济学动态》
9. 《财经研究》
10. 《财贸经济》
11. 《国际金融研究》
12. 《国际经济评论》
13. 《国际贸易问题》
14. 《经济科学》
15. 《南开经济研究》
16. 《经济理论与经济管理》
17. 《经济评论》
18. 《财经科学》
19. 《财政研究》
20. 《财经问题研究》
21. 《中国农村观察》
22. 《农业经济问题》
23. 《中央财经大学学报》
24. 《上海财经大学学报》
25. 《上海经济研究》
26. 《世界经济研究》
27. 《世界经济文汇》
28. 《当代财经》
29. 《当代经济科学》
30. 《政治经济学评论》
31. 《改革》
32. 《产业经济研究》
33. 《宏观经济研究》
34. 《金融经济学研究》
35. 《现代金融研究》（原《金融论坛》）
36. 《金融评论》
37. 《金融监管研究》
38. 《农业技术经济》
39. 《农村经济》
40. 《南方经济》
41. 《经济问题》
42. 《经济问题探索》
43. 《经济社会体制比较》
44. 《经济纵横》
45. 《经济学家》
46. 《经济与管理研究》
47. 《中国经济问题》
48. 《中南财经政法大学学报》
49. 《劳动经济研究》
50. 《国际经贸探索》

#### 管理学 / 战略 / 公共管理 (30)

1. 《管理世界》
2. 《管理科学学报》
3. 《南开管理评论》
4. 《中国管理科学》
5. 《管理评论》
6. 《管理学报》
7. 《系统工程理论与实践》
8. 《公共管理学报》
9. 《中国软科学》
10. 《科学学研究》
11. 《科研管理》
12. 《管理科学》
13. 《管理工程学报》
14. 《公共管理评论》
15. 《公共管理与政策评论》
16. 《工程管理科技前沿》
17. 《科学管理研究》
18. 《科学决策》
19. 《科学学与科学技术管理》
20. 《中国行政管理》
21. 《治理研究》
22. 《中国科技论坛》
23. 《中国科学院院刊》
24. 《软科学》
25. 《经济管理》
26. 《经济体制改革》
27. 《外国经济与管理》
28. 《科技进步与对策》
29. 《研究与发展管理》
30. 《管理学刊》

#### 会计 / 审计 / 其他经管交叉 (20)

1. 《会计研究》
2. 《中国会计评论》
3. 《审计研究》
4. 《审计与经济研究》
5. 《会计与经济研究》
6. 《社会保障评论》
7. 《华东经济管理》
8. 《宏观质量研究》
9. 《电子政务》
10. 《组织与管理》
11. 《税务研究》
12. 《现代日本经济》
13. 《亚太经济》
14. 《证券市场导报》
15. 《商业经济与管理》
16. 《现代经济探讨》
17. 《山西财经大学学报》
18. 《现代财经（天津财经大学学报）》
19. 《江西财经大学学报》
20. 《广东财经大学学报》

</details>

---

## 🤝 贡献

每个 pack 都在自己的仓库里。要为某个 pack 贡献内容，请到对应仓库提 PR。要提议新增 pack，请在本仓库提 issue。

多 agent 协作流程与验证检查见 [CONTRIBUTING.md](CONTRIBUTING.md)。
月度质量提升计划、score/source/clone/root-card 报告栈见 [tools/README.md](tools/README.md)。

如果 PR 会改根目录导航、manifest 或 pack 元数据，请先运行：

```bash
python3 tools/run_checks.py
```

GitHub Actions 会运行同一套硬门槛检查。它会检查 canonical skill 计数、精选 pack 计数、201 个根目录期刊入口及其 canonical skill 指向、pack README / license 是否齐全、中文深度包 source map、plugin / marketplace 漂移、`SKILL.md` frontmatter、README 内部链接、Python 工具语法、空白字符，以及严重技能克隆。CI 从 `tools/clone_audit.py --threshold 0.75` 开始报告相似对，仅在达到 `--fail-threshold 0.90` 时失败。

收录到本索引的质量门槛：

1. 必须按期刊定制（不是通用 pack）
2. 中英文双语 README（针对中国相关期刊）
3. 至少有一个 `*-workflow` 路由 skill
4. 含 plugin manifest（`.claude-plugin/plugin.json` + `marketplace.json`）
5. MIT 协议

---

## 🔗 相关项目

更宽口径的 agent skill 合集（与本索引互补）：

- [Auto-Empirical-Research-Skills](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills) — 精选 23,000+ agent skills，覆盖 8 大社科学科的实证研究（由 Stanford REAP × StatsPAI 团队维护）。
- [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) — 通用的 research → write → review → revise → finalize 科研流水线 skill 包。

以外链形式收录（不再 vendored 进本仓库；点击前往各自上游仓库）：

- [nature-skills](https://github.com/Yuan1z0825/nature-skills)
- [Nature-Paper-Skills](https://github.com/Boom5426/Nature-Paper-Skills)
- [claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar)
- [codex-claude-academic-skills](https://github.com/zLanqing/codex-claude-academic-skills)

通用的科研写作 skill 包（定位不同——非特定期刊，仅供参考）：

- [paper-writer-skill](https://github.com/kgraph57/paper-writer-skill) —— 全流程学术论文写作（IMRAD、文献管理、质量清单）。
- [academic-paper-skills](https://github.com/lishix520/academic-paper-skills) —— strategist（规划）+ composer（写作）双 skill，含质量检查点。
- [Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) —— ML/CV/NLP 论文写作，源自彭思达老师公开笔记。
- [academic-writing-agents](https://github.com/andrehuang/academic-writing-agents) —— 多 agent 编排，含审稿/检索/起草/润色等专家 agent。
- [claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer) / [scientific-agent-skills](https://github.com/k-dense-ai/scientific-agent-skills) —— 通用科学写作。
- [literature-review-skill](https://github.com/YANZHANLIN/literature-review-skill) —— 5 步文献综述流水线（检索/获取/精读/综述/章节）。
- [agent-research-skills](https://github.com/lingzhi227/agent-research-skills) —— deep-research 系统性文献综述。
- [qinyan-academic-skills](https://github.com/LeonChaoX/qinyan-academic-skills) —— 沁言学术，177+ skill，覆盖 17 个学科。

自然科学 / 生命科学 skill 库（覆盖广，非特定期刊，仅供参考）：

- [research-skills](https://github.com/neuromechanist/research-skills) —— 科研插件，带**多刊手稿与图件格式预设**（Nature / Science / PNAS / Cell / IEEE）、文献检索、基金写作。最接近"按刊定制包"的第三方方案——但它是面向多刊套格式，而非深度编码单一期刊的编辑文化。
- [SciAgent-Skills](https://github.com/jaechang-hits/SciAgent-Skills) —— 197 个生物信息与生命科学 skill（RNA-seq、单细胞、蛋白组、药物发现）。
- [claude-scientific-skills](https://github.com/K-Dense-AI/claude-scientific-skills)（K-Dense）—— 140+ 科学 skill + 100+ 科学数据库，覆盖生物/化学/医学，兼容开放 Agent Skills 标准。

---

## 👥 维护团队

本索引由 **[Stanford REAP](https://reap.fsi.stanford.edu/) × [StatsPAI](https://github.com/brycewang-stanford/StatsPAI)** 团队精选与维护。各 pack 中编码的单刊编委标准，源自 Stanford REAP 在实证经济学方法论与应用因果推断上的长期积累。

| 层次 | 依托 | 角色 |
|------|------|------|
| 🏛️ **学术血统** | **Stanford REAP** | 本仓库单刊识别标准与编委规范背后的实证经济学方法论与应用因果推断传统 |
| ⚙️ **开源引擎** | **[StatsPAI](https://github.com/brycewang-stanford/StatsPAI)** | 跑出估计、诊断和回归表的 Python 库（2,000 余个函数，MIT 许可，[JOSS 已发表](https://doi.org/10.21105/joss.10604)） |
| 🔧 **应用产品** | **[CoPaper.AI](https://copaper.ai)** | 以 StatsPAI 为计算引擎的实证研究 AI 助手，稿件由作者审阅定稿 |

> 💡 **想自己跑？** `pip install statspai`，从[一页一例的任务页](https://brycewang-stanford.github.io/StatsPAI/zh/tasks/)开始。**想开箱即用？** 试试 [copaper.ai](https://copaper.ai)。

---

## 📄 License

MIT

---

<div align="center">
  <table>
    <tr>
      <td align="center">
        <a href="https://github.com/brycewang-stanford/StatsPAI"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/statspai-logo-dark.png" /><img src="assets/statspai-logo.png" alt="StatsPAI" width="260" /></picture></a>
      </td>
      <td width="40"></td>
      <td align="center">
        <a href="https://reap.fsi.stanford.edu/"><img src="assets/stanford-reap-logo.png" alt="Stanford REAP" width="320" /></a>
      </td>
    </tr>
  </table>

  <sub><strong>Stanford REAP × StatsPAI</strong> · 面向实证研究的开源工具箱</sub>

  <br/><br/>

  <table>
    <tr>
      <td align="center">
        <a href="https://copaper.ai"><img src="assets/copaper-qrcode.png" alt="访问 copaper.ai" width="170" /></a><br/>
        <strong>访问 <a href="https://copaper.ai">copaper.ai</a></strong>
      </td>
      <td width="40"></td>
      <td align="center">
        <img src="assets/copaper-wechat.jpg" alt="CoPaper.AI 微信" width="170" /><br/>
        <strong>微信公众号：CoPaper.AI</strong>
      </td>
    </tr>
  </table>

  <br/>

  CoPaper.AI 是实证研究 AI 助手，计算引擎为 <a href="https://github.com/brycewang-stanford/StatsPAI"><strong>StatsPAI</strong></a>（2,000 余个函数，MIT 开源）。
</div>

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
