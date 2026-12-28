# Awesome Journal Skills (AJS)

<p align="center">
  <a href="CATALOG.md"><img src="assets/banner-en.png" alt="Awesome Journal Skills: 740 journals and conferences, each with its own submission skill" width="100%"></a>
  <a href="https://github.com/brycewang-stanford/StatsPAI"><img src="assets/partners-en.png" alt="StatsPAI × Stanford REAP: built by the Stanford REAP team" width="100%"></a>
</p>

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://github.com/anthropics/claude-code)
[![StatsPAI from Stanford REAP](https://img.shields.io/badge/Maintained%20by-StatsPAI%20·%20Stanford%20REAP-2340F5)](https://github.com/brycewang-stanford/StatsPAI)
[![StatsPAI on PyPI](https://img.shields.io/pypi/v/StatsPAI.svg?label=StatsPAI%20on%20PyPI)](https://pypi.org/project/StatsPAI/)
[![JOSS](https://joss.theoj.org/papers/10.21105/joss.10604/status.svg)](https://doi.org/10.21105/joss.10604)

English | [简体中文](README.md)

Journals reject for different reasons: AER often over identification, 《管理世界》 (Management World) over missing institutional background, 《经济研究》 (Economic Research Journal) over a thin theoretical contribution. This repository has a separate submission skill for each journal and conference, for use with Claude Code and other AI agents.

## Get started in three steps

Install [Claude Code](https://github.com/anthropics/claude-code) first, then type these in its prompt (not in a terminal), one at a time. The example is QJE:

```text
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
/plugin install qje-skills
/reload-plugins
```

The first line adds this repository and is needed only once. Then hand over your draft:

```text
Use qje-workflow to tell me how far this draft is from QJE's bar and what to do next.
```

**[Search for your journal →](https://brycewang-stanford.github.io/Awesome-Journal-Skills/en/)** Type a name or acronym and get the install command. You can also browse the [full catalog](CATALOG.md) or the discipline pages below.

Compare before you submit: [submission fees and page charges](https://brycewang-stanford.github.io/Awesome-Journal-Skills/en/rules/fees/) · [length, abstract and keywords](https://brycewang-stanford.github.io/Awesome-Journal-Skills/en/rules/length/) · [peer review, AI and preprints](https://brycewang-stanford.github.io/Awesome-Journal-Skills/en/rules/review/). They cover the 293 venues with a full pack; each venue page gives the official source and the date it was checked.

## Find your journal

<!-- SECTIONS:START -->

| Discipline | Venues | Examples |
|---|---:|---|
| [**Economics & Business**](journals/economics-business/) | 197 | AER · QJE · JPE · Econometrica · JF · AMJ ·《经济研究》·《管理世界》 |
| [**Computer Science & AI**](journals/computer-science/) | 186 | NeurIPS · ICML · ICLR · CVPR · ACL · KDD · CHI · SOSP ·《计算机学报》 |
| [**Mathematics & Physical Sciences**](journals/math-physical-sciences/) | 61 | Annals of Mathematics · PRL · JACS · Advanced Materials · Nature Physics |
| [**Social Sciences**](journals/social-sciences/) | 55 | ASR · AJS · APSR · AJPS · Psychological Science · Demography ·《社会学研究》 |
| [**Medicine & Health**](journals/medicine/) | 54 | NEJM · The Lancet · JAMA · The BMJ · Nature Medicine · Circulation |
| [**Life Sciences**](journals/life-sciences/) | 44 | Cell · Cancer Cell · Molecular Cell · Neuron · Immunity · Nature Genetics |
| [**Agriculture, Environment & Earth**](journals/agriculture-environment-earth/) | 43 | ES&T · Nature Geoscience · Global Change Biology · Field Crops Research |
| [**Engineering & Technology**](journals/engineering/) | 40 | Proceedings of the IEEE · Automatica · Acta Materialia · Nature Electronics |
| [**Humanities**](journals/humanities/) | 37 | AHR · PMLA · Mind · Critical Inquiry · The Art Bulletin |
| [**Sport Science**](journals/sport-science/) | 12 | 《体育科学》·《中国体育科技》·《北京体育大学学报》 |
| [**Multidisciplinary**](journals/multidisciplinary/) | 11 | Science · Nature · PNAS · Nature Communications · Science Advances |

<!-- SECTIONS:END -->

## What you get

- **Full pack (293 venues)**: about 12 skills each, from topic choice, identification and writing to submission and referee response, with a record of the official sources used.
- **One-page guide (447 venues)**: one skill on fit, evidence bar, house style and common reasons for desk rejection. Useful for comparing venues.

A full pack, here the [Economic Research Journal](journals/economics-business/Economic-Research-Journal-Skills/), works through five stages:

| Stage | What it checks |
|---|---|
| Topic and positioning | Theoretical contribution, place in the literature, chain of hypotheses |
| Empirical design | Identification, data definitions, mechanisms, heterogeneity, robustness |
| Writing | Introduction, abstract, tables and figures, policy implications |
| Submission and revision | Referee's-eye review, replication package, pre-submission check, point-by-point response |
| Routing | `er-workflow` decides which skill to use next |

## Two more things it can do

Both are in the cross-journal toolkit: `/plugin install research-toolkit-skills`.

**Choose a venue.** Paste a title and abstract. It ranks the 740 venues into reach, match and safe, and gives a resubmission order.

```text
Use rt-journal-match: here is my abstract. Where should I submit, and in what order?
```

**Check a manuscript before submission.** Give it a `.tex`, `.md`, `.docx` or `.pdf`. It checks length, anonymity, statements, citations, exhibits, numbers and leftover markup, then simulates the referees. A venue with a full pack is checked against its own rules; the others get the general checks only.

```text
Use rt-submission-readiness on paper.pdf. I submit to the Journal of Finance next week.
```

<a id="statspai"></a>

## The numbers in your paper: run them with StatsPAI

The journal packs tell you what referees will ask. Answering them means running the analysis. [**StatsPAI**](https://github.com/brycewang-stanford/StatsPAI) is an open-source Python library for causal inference and econometrics from the same team at Stanford REAP (MIT license, [published in JOSS](https://doi.org/10.21105/joss.10604)). The empirical packs here call it when a number has to be computed, and it produced the [five executed cases](showcase/README.md). If your paper has no regressions or causal claims, skip this section.

After `pip install statspai`, this runs as is. It is a staggered DiD on real data for 50 U.S. states, and R's `did` package gives the same result.

```python
import statspai as sp

df = sp.datasets.castle_doctrine(event_time=True)
cs = sp.callaway_santanna(df, y="l_homicide", g="gvar", t="year", i="sid",
                          control_group="nevertreated", base_period="varying")
att = sp.aggte(cs, type="simple")
print(f"ATT {att.estimate:.4f}  SE {att.se:.4f}")     # ATT 0.1104  SE 0.0387
```

**Let an agent run it.** In Claude Code, the StatsPAI plugin checks every estimator call while the script runs. For Codex, Cursor and other clients, see the [agent and MCP guide](https://brycewang-stanford.github.io/StatsPAI/tasks/ai-agents-mcp/).

```text
/plugin marketplace add brycewang-stanford/statspai-plugin
/plugin install statspai@statspai
```

**Learn the methods first.** [*Causal Inference with AI Agents*](https://brycewang-stanford.github.io/statspai-book/) is a free online book in English and Chinese, with code in Python, Stata and R.

<details>
<summary><b>Common referee questions and the functions that answer them</b></summary>

| Referees often ask | Answer it with | Runnable example |
|---|---|---|
| Is TWFE biased under staggered timing? What if parallel trends fail? | `sp.callaway_santanna` · `sp.bacon_decomposition` · `sp.honest_did` | [Staggered DiD](https://brycewang-stanford.github.io/StatsPAI/tasks/staggered-did-python-packages/) |
| Is the instrument weak? | `sp.ivreg` · `sp.effective_f_test` · `sp.anderson_rubin_ci` | [IV / 2SLS](https://brycewang-stanford.github.io/StatsPAI/tasks/iv-2sls/) |
| Is there manipulation at the cutoff? | `sp.rdrobust` · `sp.rddensity` | [Regression discontinuity](https://brycewang-stanford.github.io/StatsPAI/tasks/regression-discontinuity/) |
| How do you do inference with one treated unit? | `sp.synth` · `sp.sdid` | [Synthetic control](https://brycewang-stanford.github.io/StatsPAI/tasks/synthetic-control/) |
| Do the results depend on functional form with many controls? | `sp.dml` · `sp.dml_sensitivity` | [Double machine learning](https://brycewang-stanford.github.io/StatsPAI/tasks/double-machine-learning/) |
| Regression tables in Word, Excel or LaTeX | `sp.regtable` | [Regression tables](https://brycewang-stanford.github.io/StatsPAI/tasks/regression-tables/) |
| You already have Stata do-files | `sp.stata("...", data=df)` | [Stata to Python](https://brycewang-stanford.github.io/StatsPAI/tasks/stata-to-python/) |

</details>

<sub>Not every function has been compared with R or Stata. Before a number goes into a paper, check its evidence with `sp.parity_status("function_name")`.</sub>

## How well it works

| Test | Result |
|---|---|
| [Venue matching](shared-resources/journal-selection/eval/RESULTS.md) | 403 published papers, title and abstract only: the true venue is in the top 10 for 72.0%. 625 Chinese papers, title only: 55.5% |
| [Pre-submission check](showcase/presubmission-benchmark/RESULTS.md) | Finds 45 of 47 planted mechanical defects; the misses are published |
| [Empirical cases](showcase/README.md) | Five real-data cases covering DiD, IV, RDD, synthetic control and DML, with full run logs |

Fees, length limits and deadlines change. Check the journal's own site before you submit.

<details>
<summary><b>Other ways to install</b></summary>

**Copy by hand:**

```bash
git clone https://github.com/brycewang-stanford/awesome-journal-skills.git
mkdir -p ~/.claude/skills
cp -R awesome-journal-skills/journals/economics-business/Economic-Research-Journal-Skills/skills/er-* ~/.claude/skills/
```

**The full AER pack** lives in its own repository. Type these in Claude Code too:

```text
/plugin marketplace add https://github.com/brycewang-stanford/AER-skills
/plugin install aer-skills
```

</details>

## Contribute and follow

- Latest version and changes: [CHANGELOG](CHANGELOG.md)
- To request a journal or report a wrong fact: [open an issue](https://github.com/brycewang-stanford/Awesome-Journal-Skills/issues/new/choose)
- To submit code or content: [contributing guide](CONTRIBUTING.md)
- Research skills by other authors: [related projects](shared-resources/related-projects.md)

MIT licensed.

<p align="center">
  <a href="https://github.com/brycewang-stanford/StatsPAI"><img src="assets/partners-en.png" alt="StatsPAI × Stanford REAP: built by the Stanford REAP team" width="720"></a><br>
  Maintained by the <a href="https://github.com/brycewang-stanford/StatsPAI"><strong>StatsPAI</strong></a> team at <a href="https://reap.fsi.stanford.edu/"><strong>Stanford REAP</strong></a> · Paper in <a href="https://doi.org/10.21105/joss.10604">JOSS</a><br>
  Product: <a href="https://copaper.ai">CoPaper.AI</a>, an AI assistant for empirical research that computes with StatsPAI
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
