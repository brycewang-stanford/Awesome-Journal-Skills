# Awesome Journal Skills (AJS)

<p align="center">
  <a href="CATALOG.md"><img src="assets/banner-en.png" alt="Awesome Journal Skills: 740 journals and conferences, each with its own submission skill" width="100%"></a>
  <a href="https://github.com/brycewang-stanford/StatsPAI"><img src="assets/partners-en.png" alt="StatsPAI × Stanford REAP: built by the Stanford REAP team" width="100%"></a>
</p>

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://github.com/anthropics/claude-code)
[![StatsPAI from Stanford REAP](https://img.shields.io/badge/Maintained%20by-StatsPAI%20·%20Stanford%20REAP-2340F5)](https://github.com/brycewang-stanford/StatsPAI)
[![JOSS](https://joss.theoj.org/papers/10.21105/joss.10604/status.svg)](https://doi.org/10.21105/joss.10604)

English | [简体中文](README.md)

Journals reject for different reasons: AER often over identification, 《管理世界》 (Management World) over missing institutional background, 《经济研究》 (Economic Research Journal) over thin theory. This repository has a separate submission skill for each journal and conference, for use with Claude Code and other AI agents.

## Get started in three steps

```bash
# 1. Add this repository (once)
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills

# 2. Install your target journal, e.g. QJE
/plugin install qje-skills
/reload-plugins
```

```text
3. Use qje-workflow to tell me how far this draft is from QJE's bar and what to do next.
```

Install names and starting skills are on the discipline pages below. To search by title, acronym or Chinese name, open the [**full catalog**](CATALOG.md).

## Find your journal

<!-- SECTIONS:START -->

| Discipline | Venues | Examples |
|---|---:|---|
| [**Economics & Business**](journals/economics-business/) | 197 | AER · QJE · JPE · Econometrica · JF · AMJ ·《经济研究》·《管理世界》 |
| [**Computer Science & AI**](journals/computer-science/) | 186 | NeurIPS · ICML · ICLR · CVPR · ACL · KDD · CHI · SOSP ·《计算机学报》 |
| [**Mathematics & Physical Sciences**](journals/math-physical-sciences/) | 61 | Annals of Mathematics · PRL · JACS · Advanced Materials · Nature Physics |
| [**Social Sciences**](journals/social-sciences/) | 55 | ASR · AJS · APSR · AJPS · Psychological Science · Demography ·《社会学研究》 |
| [**Medicine & Health**](journals/medicine/) | 54 | NEJM · The Lancet · JAMA · The BMJ · Nature Medicine · Circulation |
| [**Agriculture, Environment & Earth**](journals/agriculture-environment-earth/) | 47 | ES&T · Nature Geoscience · Global Change Biology · Field Crops Research |
| [**Life Sciences**](journals/life-sciences/) | 40 | Cell · Cancer Cell · Molecular Cell · Neuron · Immunity · Nature Genetics |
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

**Check a manuscript before submission.** Give it a `.tex`, `.md`, `.docx` or `.pdf`. It checks length, anonymity, statements, citations, exhibits, numbers and leftover markup against the target's rules, then simulates the referees.

```text
Use rt-submission-readiness on paper.pdf. I submit to the Journal of Finance next week.
```

## How well it works

| Test | Result |
|---|---|
| [Venue matching](shared-resources/journal-selection/eval/RESULTS.md) | 403 published papers, title and abstract only: the true venue is in the top 10 for 72.5% |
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

**The full AER pack** lives in its own repository:

```bash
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
  Maintained by the <a href="https://github.com/brycewang-stanford/StatsPAI"><strong>StatsPAI</strong></a> team at <a href="https://reap.fsi.stanford.edu/"><strong>Stanford REAP</strong></a> · Paper in <a href="https://doi.org/10.21105/joss.10604">JOSS</a>
</p>

## Star History

<a href="https://star-history.com/#brycewang-stanford/Awesome-Journal-Skills&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=brycewang-stanford/Awesome-Journal-Skills&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=brycewang-stanford/Awesome-Journal-Skills&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=brycewang-stanford/Awesome-Journal-Skills&type=Date" />
  </picture>
</a>
