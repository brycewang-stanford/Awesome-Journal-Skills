# Awesome Journal Skills (AJS)

<p align="center">
  <img src="assets/banner-en.png" alt="Awesome Journal Skills (AJS): 4202 agent skills, 303 packs, and 740 journal and conference venues" width="100%">
</p>

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://github.com/anthropics/claude-code)
[![Powered by StatsPAI](https://img.shields.io/badge/Powered%20by-StatsPAI-orange)](https://github.com/brycewang-stanford/StatsPAI)
[![StatsPAI on PyPI](https://img.shields.io/pypi/v/StatsPAI.svg?label=StatsPAI%20on%20PyPI)](https://pypi.org/project/StatsPAI/)
[![JOSS](https://joss.theoj.org/papers/10.21105/joss.10604/status.svg)](https://doi.org/10.21105/joss.10604)

English | [简体中文](README.md)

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
  <sub><strong>Stanford REAP × StatsPAI</strong> · Curated and maintained by Stanford's empirical-methodology team</sub>
</div>

## ✅ Pre-submission polishing: a mechanical preflight first, then the referees

Give it the **real manuscript file** (`.tex` / `.md` / `.docx` / `.pdf`). It checks the file against the target venue's rules, **re-verified against the official pages**, and then runs the full pre-submission pipeline:

```bash
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
/plugin install research-toolkit-skills      # the pipeline, with the preflight engine and the verified venue rules (see --list-venues)
/plugin install jf-skills                    # the target venue's depth pack (JF here) for its review bar
```

```text
Use rt-submission-readiness on paper.pdf — we submit to the Journal of Finance next week.
```

Stage 0 is a **deterministic preflight**. You can also run it from the repo with `python3 tools/preflight.py paper.pdf --venue "Journal of Finance"`. Every finding comes with a location and the skill that owns the fix. It checks:

- **Length:** abstract, word and page limits.
- **Anonymization (double-blind):** author block, self-citations, acknowledgments and grant numbers, non-anonymous code links, file metadata.
- **Statements:** every statement the venue requires.
- **References:** citations ↔ reference list (`--online` also confirms on Crossref and doi.org that each reference exists).
- **Exhibits:** numbering, cross-references and standard-error notes.
- **Numbers:** abstract and introduction numbers traced to the tables.
- **Leftovers:** placeholders and tracked changes.

Next come the nine-dimension scorecard and independent referees writing on the venue family's **actual review form**, with a verifier that drops unfair concerns. Then a claim-to-evidence polish, the cover letter and statements the venue's policy calls for, and a **re-run that shows what changed**. Measured on a **seeded-defect benchmark**, misses included: [showcase/presubmission-benchmark](showcase/presubmission-benchmark/README.md).

> **🆕 v1.3.0 (2026-12-28)**
> - **Facts checked:** every single-venue pack, breadth profile and root journal card was compared with official pages. All 2,628 exemplar papers listed in the depth packs were looked up, with 564 corrections.
> - **Machine-readable rules:** all 293 depth packs now carry them (over 4,400 rules; 163 packs before).
> - **Sharper preflight:** over 48 new test runs, FAILs fell from 392 to 116, of which 113 are true. It finds 199 of 233 planted errors (146 before).
> - **Venue search:** look a venue up by name or acronym.
> - **Code templates:** the Stata, Python and R templates were run on simulated data with a known effect, and fixed.
>
> Some publishers refuse automated reads; those facts come from archived pages or search results, and each pack's source map says so. Details are in the [CHANGELOG](CHANGELOG.md), and what is not covered is in the [acceptance record](.maintenance/ACCEPTANCE-2026-12.md).

<a id="statspai"></a>

## ⚙️ The numbers in your paper: run them with StatsPAI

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

| Referees often ask | Answer it with | Runnable example |
|---|---|---|
| Is TWFE biased under staggered timing? What if parallel trends fail? | `sp.callaway_santanna` · `sp.bacon_decomposition` · `sp.honest_did` | [Staggered DiD](https://brycewang-stanford.github.io/StatsPAI/tasks/staggered-did-python-packages/) |
| Is the instrument weak? | `sp.ivreg` · `sp.effective_f_test` · `sp.anderson_rubin_ci` | [IV / 2SLS](https://brycewang-stanford.github.io/StatsPAI/tasks/iv-2sls/) |
| Is there manipulation at the cutoff? | `sp.rdrobust` · `sp.rddensity` | [Regression discontinuity](https://brycewang-stanford.github.io/StatsPAI/tasks/regression-discontinuity/) |
| How do you do inference with one treated unit? | `sp.synth` · `sp.sdid` | [Synthetic control](https://brycewang-stanford.github.io/StatsPAI/tasks/synthetic-control/) |
| Do the results depend on functional form with many controls? | `sp.dml` · `sp.dml_sensitivity` | [Double machine learning](https://brycewang-stanford.github.io/StatsPAI/tasks/double-machine-learning/) |
| Regression tables in Word, Excel or LaTeX | `sp.regtable` | [Regression tables](https://brycewang-stanford.github.io/StatsPAI/tasks/regression-tables/) |
| You already have Stata do-files | `sp.stata("...", data=df)` | [Stata to Python](https://brycewang-stanford.github.io/StatsPAI/tasks/stata-to-python/) |

**Let an agent run it.** In Claude Code, the StatsPAI plugin checks every estimator call while the script runs. For Codex, Cursor and other clients, see the [agent and MCP guide](https://brycewang-stanford.github.io/StatsPAI/tasks/ai-agents-mcp/).

```text
/plugin marketplace add brycewang-stanford/statspai-plugin
/plugin install statspai@statspai
```

**Learn the methods first.** [*Causal Inference with AI Agents*](https://brycewang-stanford.github.io/statspai-book/) is a free online book in English and Chinese, with code in Python, Stata and R.

<sub>Not every function has been compared with R or Stata. Before a number goes into a paper, check its evidence with `sp.parity_status("function_name")`.</sub>

---

<p align="center"><b>Coverage by 11 mainstream discipline areas</b></p>

<ul>
  <li><h1><a href="#discipline-cross">Multidisciplinary and cross-field venues</a></h1></li>
  <li><h1><a href="#discipline-business">Economics and management</a></h1></li>
  <li><h1><a href="#discipline-social-sciences">Social sciences</a></h1></li>
  <li><h1><a href="#discipline-humanities">Humanities</a></h1></li>
  <li><h1><a href="#discipline-math-physical">Mathematics and physical sciences</a></h1></li>
  <li><h1><a href="#discipline-life-sciences">Life sciences</a></h1></li>
  <li><h1><a href="#discipline-medicine-health">Medicine and health</a></h1></li>
  <li><h1><a href="#discipline-engineering-tech">Engineering and technology</a></h1></li>
  <li><h1><a href="#discipline-cs-ai">Computer science and AI</a></h1></li>
  <li><h1><a href="#discipline-agri-env-earth">Agriculture / environment / earth science</a></h1></li>
  <li><h1><a href="#discipline-sport-science">Sport science</a></h1></li>
</ul>

<p align="center">
Click any discipline name to jump to its explanation. Representative subfields are expanded in the overview paragraph below; the cover walls browse by venue, and the full map is in <a href="#-coverage-at-a-glance">Coverage at a Glance</a>.
</p>
<p align="center">
  <sub>
    <a href="#-quick-browsing--layout-guide">🧭 Layout Guide</a> ·
    <a href="#-the-skill-packs">📚 The Skill Packs</a> ·
    <a href="#-how-to-use">⚡ How to Use</a> ·
    <a href="#statspai">⚙️ Run it with StatsPAI</a> ·
    <a href="showcase/README.md">🧪 Executed Empirical Showcase</a> ·
    <a href="shared-resources/journal-selection/venue-index.tsv">🔎 Venue Index (740 venues, machine-readable)</a> ·
    <a href="#-roadmap">🗺 Roadmap</a> ·
    <a href="README.md">🌐 简体中文</a>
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
  <sub>Flagship Chinese social-science venues — every cover opens a journal-specific skill pack.</sub>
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
  <sub>Flagship English econ &amp; business venues from the <a href="English-SocialScience-Journal-Skills/">English-SocialScience-Journal-Skills</a> breadth bundle (<b>100 journals + selection router</b>). Tier badges (Top-5 · Top-3 · FT50 · UTD24) indicate tiering.</sub>
</p>
<details open>
<summary><b>🔬 Expanded by default: Natural Science &amp; Medicine Flagships — 154-journal cover wall</b>　General · Life sciences · Clinical medicine · Nature research · Physics &amp; astronomy · Chemistry &amp; materials · Earth &amp; environment · Mathematics &amp; computation · Frontiers</summary>

<!-- STEM-WALL-START -->
<h3 align="center">Natural Science &amp; Medicine Flagships — 154 Top Journals Covered</h3>
<p align="center"><sub>Click any cover to open the corresponding skill pack. <b>Depth packs (12 skills)</b>: Science · Nature · Cell · Cancer Cell · PNAS · PNAS Nexus · NEJM · JAMA · The Lancet · PRL · JACS · ES&amp;T; other covers link to the <a href="English-NaturalScience-Journal-Skills/">English-NaturalScience-Journal-Skills</a> breadth bundle.</sub></p>

<p align="center"><b>Multidisciplinary</b></p>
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

<p align="center"><b>Life Sciences</b></p>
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

<p align="center"><b>Clinical Medicine</b></p>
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

<p align="center"><b>Nature Research</b></p>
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

<p align="center"><b>Physics &amp; Astronomy</b></p>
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

<p align="center"><b>Chemistry &amp; Materials</b></p>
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

<p align="center"><b>Earth, Environment &amp; Ecology</b></p>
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

<p align="center"><b>Mathematics &amp; Computation</b></p>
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

<p align="center"><b>Frontiers</b></p>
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

A curated index of **journal- and conference-specific agent skill packs** for manuscript work — every skill covers one stage of the paper lifecycle: selecting topics, framing the advance, identifying causal effects, formatting tables and figures, preparing replication / data-availability packages, and responding to reviewers. Coverage spans these **11 mainstream discipline areas**: **multidisciplinary and cross-field venues** (generalist journals, interdisciplinary science, computational social science, bioinformatics, network science), **economics and business** (economics, finance, accounting, management, marketing, operations, information systems, entrepreneurship), **social sciences** (sociology, anthropology, political science, law, public administration, demography, communication, geography, psychology), **humanities** (history, philosophy, literature, arts, religious studies), **mathematics and physical sciences** (mathematics, statistics, physics, astronomy, chemistry, materials, energy), **life sciences** (cell biology, molecular biology, genomics, immunology, microbiology, neuroscience, plant science, ecology and evolution), **medicine and health** (general medicine, oncology, cardiovascular medicine, neurology, infectious disease, internal medicine, public health, translational medicine), **engineering and technology** (control, communications, electronics, power systems, robotics, biomedical engineering, manufacturing, aerospace, civil and transportation engineering, chemical and process engineering), **computer science and AI** (machine learning, artificial intelligence, data mining, natural language processing, computer vision, robotics, human-computer interaction, systems, security, software engineering), **agriculture / environment / earth science** (agriculture, food, plants, soil, crops, environment, climate, earth science, atmospheric science, hydrology, ocean science), and **sport science** (exercise science, sports medicine, training science, sport humanities and social science).

Each pack is **journal-specific by design**: it encodes the editorial preferences, formatting conventions, identification standards, and review culture of a single target venue. Generic "scientific writing" skill packs miss these constraints.

---

> ### 🎯 In one line: turn "where to submit, how to write, and why it got rejected" into an installable, journal-specific AI workflow.
>
> Your manuscript stalls at **AER** over identification, at **Management World** over missing China institutional context, at **Economic Research** over missing classic theory — **same paper, completely different desk-reject triggers**. A one-size-fits-all "academic writing" assistant can never learn that difference. This repo encodes each journal's editorial preferences, formatting red lines, and review culture, one venue at a time.

### ⚡ 30-Second Start

```bash
# 1) Add this repository as a marketplace once
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
# 2) Install the target journal pack (QJE shown here; pack names are listed in each depth pack / breadth bundle)
/plugin install qje-skills
/reload-plugins
```

Then hand your target journal's manuscript to its workflow skill:

```text
Use qje-workflow to assess how far my draft is from QJE's bar and what to do next.
```

**Not sure where to submit yet?** Install the cross-journal toolkit instead and let it pick:

```bash
/plugin install research-toolkit-skills
```

```text
Use rt-journal-match: here is my abstract — which venues should I target, in what order?
```

It profiles the paper, shortlists from an index of **740 venues** into reach / match / safe, and pre-writes the resubmission ladder.

The shortlisting step is not an instruction to squint at a TSV — it is **a command you can run yourself**:

```bash
python3 tools/match_venues.py --title "..." --abstract "..." \
        --discipline economics/labor --lane empirical --top 15
python3 tools/match_venues.py --title 中国工业经济      # a name or acronym works too: AER, QJE, NeurIPS
```

The evaluation scores that same code path. On a 1,745-paper gold set split into a tuning half and a held-out half, a **bare title** — the most pessimistic way to ask — puts the true venue in the top 10 for **65.8%** of papers. Pasting the abstract, which is what an author actually does, gives **72.5%**, and supplying the discipline **77.8%** ([`eval/RESULTS.md`](shared-resources/journal-selection/eval/RESULTS.md)). Every venue carries **two vocabularies**: one from the prose this repository wrote about it, one from the titles of the articles it actually published. The second was added in August 2026 and moves the bare-title figure on its own from 45.7% to 65.8%, cutting the share of papers whose true venue is unreachable at any depth from 15% to 3.6%. Retrieval only says *which packs to read*; the recommendation still comes from opening each venue's own pack and source-map.

Once there is a ladder, `rt-ladder-ev` prices it: "top journal first, then descend" versus "start one rung down" becomes a difference in expected months and in the probability of ever placing. The **sequence** is what costs a year, not any single venue.

> **Looking for one specific journal?** [**CATALOG.md**](CATALOG.md) lists all 740 venues by discipline with the plugin name to install for each ([`catalog.json`](catalog.json) for tooling).

### 🧭 Contents

| 🧭 Start · Rationale | 📚 Browse · Index | 🚀 Use · Collaborate |
|---|---|---|
| [Quick Browsing & Layout Guide](#-quick-browsing--layout-guide) | [The Skill Packs](#-the-skill-packs) | [How to Use](#-how-to-use) |
| [Why journal-specific](#-why-journal-specific-skills) | [201 Root Journal Folders](#-201-root-journal-folders) | [Pack Picker](#-pack-selection-cheat-sheet) |
| [Roadmap](#-roadmap) | [Repository Layout](#-repository-layout) | [Contributing](#-contributing) |
| [Related Projects](#-related-projects) | [Maintainers](#-maintainers) | [🌐 中文 README](README.md) |
| [Run it with StatsPAI](#statspai) | [Executed Showcase](showcase/README.md) | [StatsPAI task examples](https://brycewang-stanford.github.io/StatsPAI/tasks/) |

### 📊 Coverage at a Glance

| Block | Subfields | Representative venues | Form |
|------|-----------|-----------------------|------|
| <a id="discipline-cross"></a>🌐 **Multidisciplinary & cross-field** | general flagships · cross-disciplinary science · computational social science · bioinformatics · network science | Science · PNAS · Nature Communications · Science Advances · PNAS Nexus · Nature Human Behaviour | depth packs + EN natural-science breadth bundle + imported Nature family |
| <a id="discipline-business"></a>💼 **Economics & management** | economics · finance · management · accounting · marketing · operations · information systems | AER · QJE · JPE · Econometrica · JF · AMJ · TAR · MISQ · Economic Research · Management World | depth packs + CN/EN breadth bundles |
| <a id="discipline-social-sciences"></a>🧭 **Social sciences** | sociology · anthropology · political science · psychology · education · demography · communication · public administration · law · geography | ASR · AJS · APSR · AJPS · JPSP · Demography · POQ · HLR · Progress in Human Geography | depth packs + CN/EN breadth bundles |
| <a id="discipline-humanities"></a>🏛 **Humanities** | history · art history · philosophy · literature · religion · critical theory | AHR · PMLA · Mind · Critical Inquiry · The Art Bulletin · JAAR | depth packs + English humanities breadth bundle |
| <a id="discipline-math-physical"></a>📐 **Mathematics & physical sciences** | mathematics · physics · astronomy · chemistry · materials · energy | Annals of Mathematics · PRL · Nature Physics · JACS · Nature Materials · Nature Energy | depth packs + EN natural-science breadth bundle |
| <a id="discipline-life-sciences"></a>🧬 **Life sciences** | cell · molecular · genomics · immunology · microbiology · neuroscience · plant science · ecology/evolution | Cell · Cancer Cell · Molecular Cell · Neuron · Immunity · The Plant Cell · eLife | depth packs + EN natural-science breadth bundle |
| <a id="discipline-medicine-health"></a>🩺 **Medicine & health** | general medicine · oncology · cardiology · neurology · infectious disease · internal medicine · public health · translational medicine | NEJM · The Lancet · JAMA · BMJ · JCO · Circulation · Blood · Gastroenterology | depth packs + clinical medicine breadth bundle + EN natural-science breadth bundle |
| <a id="discipline-engineering-tech"></a>⚙️ **Engineering & technology** | control · communications · signal processing · power · robotics · photonics · biomedical engineering · materials | Proceedings of the IEEE · TAC · Automatica · Optica · Nature Electronics · Acta Materialia | English engineering breadth bundle |
| <a id="discipline-cs-ai"></a>🤖 **Computer science & AI** | AI/ML · CV · NLP · data mining · systems · databases · security · HCI · theory | NeurIPS · ICML · ICLR · AAAI · IJCAI · AISTATS · UAI · COLT · MLSys · KDD · WebConf · WSDM · SIGIR · CVPR · ICCV · ACL · EMNLP · ICRA · CHI · SOSP · OSDI · IEEE S&P · ACM CCS · ICSE · NAACL · ECCV · PLDI · SIGMOD · STOC · NSDI · USENIX Security · NDSS · FOCS · SODA · POPL · OOPSLA · VLDB · CIKM · EuroSys · ASPLOS · UIST · CSCW · ISCA · MICRO · RSS · CoRL · INTERSPEECH · COLM · HPCA · IROS · ICDE · ICDM · RecSys · MobiCom · ACM MM · ICASSP · SIGCOMM · EACL · AAMAS · WACV · MobiSys · SenSys · ISSTA · FSE · ASE · PODS · CoNEXT · IMC · IPSN · VIS · ICSME · ECAI · ATC · FAST · PPoPP · CAV · ICALP · PODC · SIGMETRICS · PerCom · SIGGRAPH · INFOCOM · ITCS · HRI · SoCC · DAC · EDBT · TACAS · FAccT · ICDT + 155 venues | CS/AI depth packs + conference breadth bundle |
| <a id="discipline-agri-env-earth"></a>🌱 **Agriculture, environment & earth science** | agricultural systems · crops · environmental science · climate · conservation · earth systems | Field Crops Research · Agricultural Systems · ES&T · Global Environmental Change · Conservation Biology · Global Change Biology | depth packs + agriculture/environment breadth bundle |
| <a id="discipline-sport-science"></a>🏅 **Sport science** | training · physical education · kinesiology · sport social science | 体育科学 · Journal of Beijing Sport University · Journal of Shanghai University of Sport | Chinese sport-science breadth bundle |

<sub><b>303 packs / 4202 skills</b> total. A "depth pack" = one venue, end-to-end (~12 skills); a "breadth bundle" = one lightweight "venue-fit + house-style" skill per venue plus a router.</sub>

---

## 🧭 Quick Browsing & Layout Guide

Use the repo in three passes:

| What you see | What it means | Use it when |
|---|---|---|
| **Cover cards and root journal folders** like `American-Economic-Review/` or `Jingji-Yanjiu/` | Navigation entries only; they point to the canonical skill location and intentionally do not contain `SKILL.md`. | You are browsing by journal name from the GitHub root. |
| **Depth packs** like `Economic-Research-Journal-Skills/`, `Cell-Skills/`, or `Quarterly-Journal-of-Economics-Skills/` | Full per-venue workflows, usually 9-13 skills covering topic fit, framing, methods, tables, submission, and rebuttal. | You are targeting a flagship venue and need lifecycle help. |
| **Breadth bundles**: `Chinese-SocialScience-Journal-Skills/`, `English-SocialScience-Journal-Skills/`, `English-NaturalScience-Journal-Skills/`, `Engineering-Technology-Journal-Skills/`, `Agriculture-Environment-Journal-Skills/`, `Clinical-Medicine-Journal-Skills/`, `English-Humanities-Journal-Skills/`, `Chinese-Sport-Science-Journal-Skills/`, `Computer-Science-Conference-Skills/` | One lightweight fit-and-house-style skill per journal, plus a router skill for venue selection. | You need broad coverage across 100-journal roadmaps, or you are still comparing targets. |
| **Third-party listings (external links)** like [nature-skills](https://github.com/Yuan1z0825/nature-skills), [claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar), or [codex-claude-academic-skills](https://github.com/zLanqing/codex-claude-academic-skills) | Curated upstream packs or general academic tooling listed as external links, not vendored into this repository. | You need cross-journal research, writing, or workflow support. |

Rule of thumb: start from a root folder or cover card when browsing, use a breadth bundle when choosing between venues, and use a depth pack once the target journal is fixed.

<details open>
<summary><b>📂 Click to expand: the 201 root journal-entry folders</b> (100 Chinese pinyin folders + 100 English folders + 1 standalone depth-pack entry, for browsing by venue name on the GitHub home page)</summary>

<!-- ROOT-JOURNAL-FOLDERS:START -->

## 📂 201 Root Journal Folders

For visual browsing at the repository root, there are 201 lightweight entry folders: 100 Chinese roadmap journals in pinyin folder names, 100 English econ / finance / management / business journals in title-style folder names, and 1 standalone depth-pack entry. These folders are navigation entries only; the canonical installable `SKILL.md` files remain inside their bundle directories, so plugin paths and the audited skill count stay stable.

### Chinese Roadmap Journals · 100 Pinyin Folders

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

### English Econ & Business Journals · 100 Folders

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

### Standalone Depth-Pack Entry · 1 Folder

|  |
|---|
| [Xitong-Gongcheng-Xuebao/](Xitong-Gongcheng-Xuebao/)<br><sub>《系统工程学报》</sub> |

<!-- ROOT-JOURNAL-FOLDERS:END -->

</details>

---

## 🎯 Why "Journal-Specific" Skills?

Top journals impose constraints that differ materially across venues:

- **AER** desk-rejects on identification design (TWFE, weak IV, naive RDD).
- **《管理世界》** desk-rejects on missing China institutional context.
- **《经济研究》** desk-rejects on missing canonical theory citations.

A one-size-fits-all "economics writing" skill cannot encode these differences. Each pack here is opinionated by venue.

---

## 🔬 What's Inside a Depth Pack?

Take the most complete one — the **Economic Research depth pack** (18 skills) — as the model. A depth pack slices the **full lifecycle** of an empirical paper, from topic selection to reviewer rebuttal, into stages an agent can invoke one at a time. Each skill owns a single stage, and every one of them encodes **this one journal's** specific red lines — not generic "academic writing."

| Stage | Skills | What it gates for you |
|-------|--------|-----------------------|
| **① Topic & positioning** | `er-topic-selection` · `er-literature-review` · `er-theory-hypotheses` | theoretical contribution, literature positioning, hypothesis chain |
| **② Empirical design** | `er-identification` · `er-data-sample` · `er-mechanism` · `er-heterogeneity` · `er-robustness` | identification strategy, data construction, mechanism & heterogeneity, robustness |
| **③ Drafting** | `er-introduction` · `er-abstract` · `er-tables-figures` · `er-style` · `er-policy-implication` | intro narrative, abstract conventions, table/figure format, policy implications |
| **④ Submission & revision** | `er-reviewer-lens` · `er-reproducibility` · `er-submission` · `er-rebuttal` | reviewer-lens self-audit, replication package, pre-submission preflight, point-by-point rebuttal |
| **⑤ Orchestration** | `er-workflow` | runs across the whole flow, deciding which skill to call next |

> **Depth pack vs. breadth bundle:** a journal in a **breadth bundle** ships just one lightweight "fit + house-style" skill — ideal for the **selection stage** when comparing targets. Once you've picked, install the matching **depth pack** for the full ~18-step workflow. Stage counts vary slightly by journal (~11–18 steps).

---

## 📚 The Skill Packs

> **Scope.** This index targets **business & social-science flagships (Chinese + English)**, **humanities & broader social science** (sociology / anthropology / law / geography / political science / psychology / demography / communication / history / art / philosophy / literature / religion), **top natural-science / clinical / physical / environment / agriculture journals (English)**, **top engineering & technology journals (English)**, and **top computer-science conferences with AI first**. Each flagship venue ships as a **depth pack** (single-venue, end-to-end ~12-step workflow); nine **breadth bundles** add one fit-and-house-style skill per venue — [Computer-Science-Conference-Skills](Computer-Science-Conference-Skills/) for 155 CS conferences + router, [Chinese-SocialScience-Journal-Skills](Chinese-SocialScience-Journal-Skills/) for 103 Chinese social-science journal profiles (the 100 China econ/management roadmap journals plus 3 broader social-science flagships), [English-SocialScience-Journal-Skills](English-SocialScience-Journal-Skills/) for the 100 mainstream English econ/finance/management/accounting/marketing/OM/IS journals, [English-NaturalScience-Journal-Skills](English-NaturalScience-Journal-Skills/) for 154 mainstream English natural-science / clinical / physical / formal-science journals, [Engineering-Technology-Journal-Skills](Engineering-Technology-Journal-Skills/) for 40 flagship English engineering and technology journals, [Agriculture-Environment-Journal-Skills](Agriculture-Environment-Journal-Skills/) for 30 flagship English agriculture, environment and earth-science journals, [Clinical-Medicine-Journal-Skills](Clinical-Medicine-Journal-Skills/) for 30 flagship English specialty clinical-medicine journals, and [English-Humanities-Journal-Skills](English-Humanities-Journal-Skills/) for 36 flagship English humanities journals, and [Chinese-Sport-Science-Journal-Skills](Chinese-Sport-Science-Journal-Skills/) for 12 flagship Chinese sport-science (体育学) journals. The flagship Chinese venues, AER on the English side, and the five natural-science flagships (Science, Cell, PNAS, NEJM, The Lancet) are intentionally covered both ways. Natural sciences also ship as **first-party depth packs** alongside the curated third-party Nature packs.

### Computer science · AI-first conference breadth bundle

| Bundle | Pack | Coverage | Skills |
|--------|------|----------|-------:|
| **155 CS/AI conference profiles** | [Computer-Science-Conference-Skills/](Computer-Science-Conference-Skills/) | 155 conference skills + `cs-ai-conference-workflow` router | 156 |

### Computer science · AI-first conference depth packs

| Venue | Pack | Coverage | Skills |
|-------|------|----------|-------:|
| **NeurIPS** Conference on Neural Information Processing Systems | [NeurIPS-Skills/](NeurIPS-Skills/) | Main-track submission, OpenReview author response, camera-ready, artifacts, reproducibility, supplementary material, review process, writing style, related work, experiments, workflow, and topic selection | 12 |
| **ICML** International Conference on Machine Learning | [ICML-Skills/](ICML-Skills/) | Main-track submission, OpenReview rebuttal, PMLR camera-ready, artifacts, reproducibility, supplementary material, review process, writing style, related work, experiments, workflow, and topic selection | 12 |
| **ICLR** International Conference on Learning Representations | [ICLR-Skills/](ICLR-Skills/) | OpenReview submission, author discussion, camera-ready, artifacts, reproducibility, supplementary material, review process, writing style, related work, experiments, workflow, and topic selection | 12 |
| **AAAI** AAAI Conference on Artificial Intelligence | [AAAI-Skills/](AAAI-Skills/) | Main technical track submission, two-phase review, rebuttal, AI-assisted review handling, camera-ready, artifacts, reproducibility, supplementary material, writing style, experiments, workflow, and topic selection | 12 |
| **IJCAI** International Joint Conference on Artificial Intelligence | [IJCAI-Skills/](IJCAI-Skills/) | Chairing Tool submission, two-phase review, one-page author response, camera-ready, artifacts, reproducibility, supplementary material, related work, experiments, workflow, and topic selection | 12 |
| **AISTATS** International Conference on Artificial Intelligence and Statistics | [AISTATS-Skills/](AISTATS-Skills/) | OpenReview submission, text-only author-reviewer discussion, PMLR camera-ready, artifacts, reproducibility checklist, supplementary material, statistical writing, experiments, workflow, and topic selection | 12 |
| **UAI** Conference on Uncertainty in Artificial Intelligence | [UAI-Skills/](UAI-Skills/) | AUAI main-conference OpenReview submission, author response, PMLR camera-ready, artifacts, reproducibility, supplementary material, probabilistic-modeling writing, experiments, workflow, and topic selection | 12 |
| **COLT** Conference on Learning Theory | [COLT-Skills/](COLT-Skills/) | Learning-theory submission, proof organization and appendices, author response, PMLR camera-ready, theory-style reproducibility and code norms, review process, writing style, related work, workflow, and topic selection | 12 |
| **MLSys** Conference on Machine Learning and Systems | [MLSys-Skills/](MLSys-Skills/) | Research/Industrial dual-track submission, artifact-evaluation badges, performance-measurement methodology, reproducibility, supplementary material, review process, systems writing, experiments, workflow, and topic selection | 12 |
| **KDD** ACM SIGKDD Conference on Knowledge Discovery and Data Mining | [KDD-Skills/](KDD-Skills/) | Research/ADS track choice across two submission cycles, sigconf and ACM TAPS, rebuttal and Resubmit handling, deployment evidence, reproducibility, supplementary material, experiments, workflow, and topic selection | 12 |
| **The Web Conference** ACM Web Conference (WWW) | [The-Web-Conference-Skills/](The-Web-Conference-Skills/) | Ten-research-track selection, EasyChair submission, author-list freeze at the abstract deadline, single-PDF 12-page arithmetic, the 7-submission cap, rebuttal, camera-ready, reproducibility, experiments, workflow, and topic selection | 12 |
| **WSDM** ACM International Conference on Web Search and Data Mining | [WSDM-Skills/](WSDM-Skills/) | EasyChair submission, appendix-inclusive page budget, the required ethical-considerations section, desk-reject defense at a no-rebuttal venue, anonymization, review process, writing style, experiments, workflow, and topic selection | 12 |
| **SIGIR** ACM SIGIR Conference on Research and Development in Information Retrieval | [SIGIR-Skills/](SIGIR-Skills/) | Full/short dual-format page budgets (appendices counted inside), per-track OpenReview groups, PC-nomination duty, IR evaluation rigor (test collections, significance testing), ACM TAPS, reproducibility, workflow, and topic selection | 12 |
| **CVPR** IEEE/CVF Conference on Computer Vision and Pattern Recognition | [CVPR-Skills/](CVPR-Skills/) | Abstract-registration and OpenReview-profile duties, the 8-page figures-inclusive limit, the Compute Reporting Form, reviewer-duty enrollment, review at 10k+ scale, supplementary material, CVF open-access camera-ready, workflow, and topic selection | 12 |
| **ICCV** IEEE/CVF International Conference on Computer Vision | [ICCV-Skills/](ICCV-Skills/) | Biennial cadence and the CVPR/ECCV retargeting triangle, OpenReview registration, review process, rebuttal, supplementary material, reproducibility, CVF open-access camera-ready, experiments, workflow, and topic selection | 12 |
| **ACL** Annual Meeting of the Association for Computational Linguistics | [ACL-Skills/](ACL-Skills/) | ACL Rolling Review cycles plus the commitment step, long/short page rules, the Responsible NLP checklist, the Findings tier, meta-review handling, ACL Anthology camera-ready, workflow, and topic selection | 12 |
| **EMNLP** Conference on Empirical Methods in Natural Language Processing | [EMNLP-Skills/](EMNLP-Skills/) | ARR submission and EMNLP commitment, the empirical benchmark and error-analysis culture, long/short formats, the Findings tier, ethics review, demo/industry tracks, reproducibility, experiments, workflow, and topic selection | 12 |
| **ICRA** IEEE International Conference on Robotics and Automation | [ICRA-Skills/](ICRA-Skills/) | PaperPlaza submission, the 6+2 page rule, the RA-L versus direct-submission decision, video-attachment norms, real-robot experiment expectations, single-blind review, IEEE Xplore camera-ready, experiments, workflow, and topic selection | 12 |
| **CHI** ACM CHI Conference on Human Factors in Computing Systems | [CHI-Skills/](CHI-Skills/) | PCS submission, subcommittee selection strategy, contribution-type diversity, word-count norms (no fixed page limit), 1AC/2AC review with rebuttal, accessible camera-ready, video figures, workflow, and topic selection | 12 |
| **SOSP** ACM Symposium on Operating Systems Principles | [SOSP-Skills/](SOSP-Skills/) | HotCRP submission, the 12-page body rule, double-blind conflict discipline, author response, sysartifacts badges, the SIGOPS Hall of Fame lineage, the SOSP/OSDI both-annual retargeting calendar, workflow, and topic selection | 12 |
| **OSDI** USENIX Symposium on Operating Systems Design and Implementation | [OSDI-Skills/](OSDI-Skills/) | USENIX open access, HotCRP submission, the 12-page no-appendix rule, artifact badges (Available/Functional/Reproduced), the response process, systems measurement methodology, workflow, and topic selection | 12 |
| **IEEE S&P** IEEE Symposium on Security and Privacy | [IEEE-SP-Skills/](IEEE-SP-Skills/) | Multi-cycle submission with the Revise pathway, the compsoc 13+5 page format, mandatory ORCID matching, the Research Ethics Committee and responsible disclosure, the SoK paper type, artifact badges, workflow, and topic selection | 12 |
| **ACM CCS** ACM Conference on Computer and Communications Security | [ACM-CCS-Skills/](ACM-CCS-Skills/) | Dual-cycle HotCRP submission, the sigconf 12-page body, the ethics-considerations appendix, minor-revision mechanics, the ACM artifact badge ladder, the Big-Four security retargeting calendar, workflow, and topic selection | 12 |
| **ICSE** IEEE/ACM International Conference on Software Engineering | [ICSE-Skills/](ICSE-Skills/) | Dual-cycle research track, the 10+2 page IEEE format, double-anonymous review with the open-science policy, threats-to-validity culture, NIER/SEIP/Demo retargeting, artifact badges, workflow, and topic selection | 12 |
| **NAACL** Nations of the Americas Chapter of the ACL | [NAACL-Skills/](NAACL-Skills/) | ARR submission and commitment, the 2024 renaming and Americas identity, the skipped-year reality (no 2026 edition), the Findings tier, the Responsible NLP checklist, theme tracks, workflow, and topic selection | 12 |
| **ECCV** European Conference on Computer Vision | [ECCV-Skills/](ECCV-Skills/) | Even-year cadence and the CVPR/ICCV retargeting triangle, the 14-page single-column LNCS format (figures included), the one-page rebuttal, Springer + ECVA open access (not CVF), reviewer-duty enforcement, workflow, and topic selection | 12 |
| **PLDI** ACM SIGPLAN Conference on Programming Language Design and Implementation | [PLDI-Skills/](PLDI-Skills/) | PACMPL journal-style publication, HotCRP double-blind, the 20-page acmsmall format, SIGPLAN Empirical Evaluation Guidelines, Zenodo artifact badges, SIGPLAN-family retargeting, workflow, and topic selection | 12 |
| **SIGMOD** ACM SIGMOD International Conference on Management of Data | [SIGMOD-Skills/](SIGMOD-Skills/) | The PACMMOD multi-round model with revision outcomes, ARI reproducibility badges, cross-round anonymity, the industrial track, the VLDB/PVLDB retargeting decision, workflow, and topic selection | 12 |
| **STOC** ACM Symposium on Theory of Computing | [STOC-Skills/](STOC-Skills/) | The SIGACT flagship theory venue, the arXiv full-version culture, proof organization and re-derivability, the STOC/FOCS retargeting calendar, TheoryFest, workflow, and topic selection | 12 |
| **NSDI** USENIX Symposium on Networked Systems Design and Implementation | [NSDI-Skills/](NSDI-Skills/) | The two-deadline-per-year calendar, the networked-systems boundary versus OSDI/SOSP, USENIX open access, sysartifacts badges, deployment-evidence culture, workflow, and topic selection | 12 |
| **USENIX Security** USENIX Security Symposium | [USENIX-Security-Skills/](USENIX-Security-Skills/) | Dual cycles with the Shepherd-Approval mechanic (Major Revision retired for '26), 13 pages plus mandatory ethics and open-science appendices, two-phase artifact evaluation, Big-Four security retargeting, workflow, and topic selection | 12 |
| **NDSS** Network and Distributed System Security Symposium | [NDSS-Skills/](NDSS-Skills/) | Dual cycles with two-round review and early reject, Minor/Major Revision outcomes, the Ethics Review Board, Internet Society free open-access proceedings, secartifacts badges, workflow, and topic selection | 12 |
| **FOCS** IEEE Symposium on Foundations of Computer Science | [FOCS-Skills/](FOCS-Skills/) | The IEEE TCMF theory flagship, the STOC/FOCS spring-fall retargeting rhythm, the arXiv full-version culture, proof organization, the Machtey Award lineage, workflow, and topic selection | 12 |
| **SODA** ACM-SIAM Symposium on Discrete Algorithms | [SODA-Skills/](SODA-Skills/) | Joint ACM-SIAM machinery and the January slot, the theory-triangle calendar, SOSA/ALENEX/ANALCO satellite routing, SIAM format norms, workflow, and topic selection | 12 |
| **POPL** ACM SIGPLAN Symposium on Principles of Programming Languages | [POPL-Skills/](POPL-Skills/) | PACMPL publication, the 25-page text limit, full double-blind since 2023, conditional acceptance with mandatory revision, the mechanized-proof artifact culture (no admits), workflow, and topic selection | 12 |
| **OOPSLA** ACM SIGPLAN OOPSLA (SPLASH) | [OOPSLA-Skills/](OOPSLA-Skills/) | The two-round PACMPL model, four review outcomes with cross-round Major Revision, the 23/25-page acmsmall format, the Data-Availability Statement, the SPLASH umbrella, workflow, and topic selection | 12 |
| **VLDB** International Conference on Very Large Data Bases | [VLDB-Skills/](VLDB-Skills/) | PVLDB monthly rolling submission with revision windows, month-picking strategy, reproducibility badges, the scalable-data-science and industrial tracks, the SIGMOD/PVLDB retargeting decision, workflow, and topic selection | 12 |
| **CIKM** ACM International Conference on Information and Knowledge Management | [CIKM-Skills/](CIKM-Skills/) | The tri-community IR+DM+KM identity, full/short/resource tracks, the fall retargeting role versus SIGIR/WSDM/KDD, knowledge-graph and enterprise flavor, workflow, and topic selection | 12 |
| **EuroSys** European Conference on Computer Systems | [EuroSys-Skills/](EuroSys-Skills/) | The European SIGOPS flagship, the dual-deadline calendar, the systems retargeting matrix, sysartifacts badges, HotCRP double-blind, workflow, and topic selection | 12 |
| **ASPLOS** ACM ASPLOS | [ASPLOS-Skills/](ASPLOS-Skills/) | The architecture+PL+OS intersection identity, the multi-deadline cycle with revisions, hardware-evaluation methodology (simulators, silicon, FPGA), ACM artifact badges, workflow, and topic selection | 12 |
| **UIST** ACM Symposium on User Interface Software and Technology | [UIST-Skills/](UIST-Skills/) | The interface-systems contribution bar (techniques, hardware, toolkits), PCS submission, the video-figure demo culture, CHI-vs-UIST routing, the single-track community, workflow, and topic selection | 12 |
| **CSCW** ACM CSCW / PACMHCI | [CSCW-Skills/](CSCW-Skills/) | PACMHCI journal mechanics and the 2027 rolling-submission transition (both regimes taught), R&R culture, qualitative+quantitative methods pluralism, sensitive-community anonymization, workflow, and topic selection | 12 |
| **ISCA** ACM/IEEE International Symposium on Computer Architecture | [ISCA-Skills/](ISCA-Skills/) | The June architecture flagship, rebuttal and revision mechanics, simulation-methodology rigor (gem5, workload selection), artifact evaluation, the ISCA/MICRO/ASPLOS/HPCA retargeting calendar, workflow, and topic selection | 12 |
| **MICRO** IEEE/ACM International Symposium on Microarchitecture | [MICRO-Skills/](MICRO-Skills/) | The October microarchitecture flagship, double-blind with rebuttal, pipeline-level simulation and power-modeling evidence, the Test-of-Time lineage, workflow, and topic selection | 12 |
| **RSS** Robotics: Science and Systems | [RSS-Skills/](RSS-Skills/) | The single-track selective identity and science-claim bar, free open access at roboticsproceedings, the ICRA/IROS/RSS/CoRL retargeting calendar, real-robot evidence, workflow, and topic selection | 12 |
| **CoRL** Conference on Robot Learning | [CoRL-Skills/](CoRL-Skills/) | The robot-learning intersection (routing vs ICRA/RSS/NeurIPS/ICLR), OpenReview rebuttal, PMLR proceedings, sim-to-real and evaluation-episode rigor, workflow, and topic selection | 12 |
| **INTERSPEECH** Annual Conference of ISCA | [INTERSPEECH-Skills/](INTERSPEECH-Skills/) | The speech flagship's 4-page-plus-references format, ISCA archive open access, WER/MOS evaluation with significance testing, corpus-license hygiene, workflow, and topic selection | 12 |
| **COLM** Conference on Language Modeling | [COLM-Skills/](COLM-Skills/) | The young LM-focused venue (routing vs ACL/EMNLP/ICLR/NeurIPS), OpenReview rebuttal, evaluation contamination and compute disclosure, API-model reproducibility caveats, workflow, and topic selection | 12 |
| **HPCA** IEEE International Symposium on High-Performance Computer Architecture | [HPCA-Skills/](HPCA-Skills/) | The winter-conference/July-deadline slot, IEEE-CS TCCA sponsorship with IEEE reproducibility badging (not ACM), the 11-page body with all-author references, the single rebuttal/revision window, ISCA/MICRO/ASPLOS/HPCA retargeting, workflow, and topic selection | 12 |
| **IROS** IEEE/RSJ International Conference on Intelligent Robots and Systems | [IROS-Skills/](IROS-Skills/) | The fall IEEE/RSJ mega-venue, PaperPlaza submission, the 6+2 page budget with references counted, the 60s/10MB video, the 2026 move to double-anonymous, the ICRA/IROS/RSS/CoRL calendar, workflow, and topic selection | 12 |
| **ICDE** IEEE International Conference on Data Engineering | [ICDE-Skills/](ICDE-Skills/) | Two-round submission with revision outcomes, Microsoft CMT, the IEEE 12-page format, the SIGMOD/VLDB/ICDE triangle routing, the TKDE relationship, the 10-Year Influential Paper lineage, workflow, and topic selection | 12 |
| **ICDM** IEEE International Conference on Data Mining | [ICDM-Skills/](ICDM-Skills/) | The IEEE data-mining flagship (routing vs KDD/CIKM/WSDM/SDM), strict anonymization, the no-rebuttal tradition, the regular-to-short demotion mechanic at acceptance, the 10-Year Highest-Impact lineage, workflow, and topic selection | 12 |
| **RecSys** ACM Conference on Recommender Systems | [RecSys-Skills/](RecSys-Skills/) | Single-community routing, the dedicated Reproducibility track, offline/online and off-policy evaluation, industry density, the ACM two-column 8-page format, the 2026 LBR-to-R&P-Notes change, workflow, and topic selection | 12 |
| **MobiCom** ACM International Conference on Mobile Computing and Networking | [MobiCom-Skills/](MobiCom-Skills/) | The SIGMOBILE flagship (routing vs MobiSys/SenSys/NSDI), the two-deadline calendar with revisions, real-device testbeds and RF/energy-measurement rigor, artifact badges, workflow, and topic selection | 12 |
| **ACM MM** ACM International Conference on Multimedia | [ACM-MM-Skills/](ACM-MM-Skills/) | The SIGMM flagship and the multimedia-vs-pure-CV boundary (routing vs CVPR/ICCV), the thematic-area submission structure, sigconf format with rebuttal, the Brave New Ideas/Grand Challenges tracks, workflow, and topic selection | 12 |
| **ICASSP** IEEE International Conference on Acoustics, Speech and Signal Processing | [ICASSP-Skills/](ICASSP-Skills/) | The IEEE SPS full-signal-processing flagship (routing vs INTERSPEECH), the 4+1 page format, single-blind review with an optional rebuttal (read by the chairs, not the original reviewers), the CMS portal (not CMT), the September slot, SPL/TASLP journal continuity, workflow, and topic selection | 12 |
| **SIGCOMM** ACM SIGCOMM Conference | [SIGCOMM-Skills/](SIGCOMM-Skills/) | The single annual deadline, research/experience tracks, early-reject + rebuttal + shepherd-run one-shot revision, TAPS publication, ACM artifact badges, SIGCOMM/NSDI/MobiCom routing, workflow, and topic selection | 12 |
| **EACL** European Chapter of the ACL | [EACL-Skills/](EACL-Skills/) | The European *ACL chapter, ARR single-cycle and commitment, long/short plus Findings, the Responsible NLP checklist, regional-chapter routing (vs ACL/EMNLP/NAACL), workflow, and topic selection | 12 |
| **AAMAS** Autonomous Agents and Multiagent Systems | [AAMAS-Skills/](AAMAS-Skills/) | The IFAAMAS multiagent flagship, OpenReview double-blind, the Main/AAAI/JAAMAS/Blue-Sky tracks, the 8-page-plus-references limit, the JAAMAS journal relationship, workflow, and topic selection | 12 |
| **WACV** IEEE/CVF Winter Conference on Applications of Computer Vision | [WACV-Skills/](WACV-Skills/) | The two-round Revise-and-Resubmit model, the Applications/Algorithms tracks, CVF open access + IEEE Xplore, the CVPR/ICCV/ECCV/WACV winter routing, the 8-page format, workflow, and topic selection | 12 |
| **MobiSys** ACM Conference on Mobile Systems, Applications, and Services | [MobiSys-Skills/](MobiSys-Skills/) | The SIGMOBILE mobile-systems-and-apps flagship, on-device evaluation rigor (energy/latency/deployment), artifact badges, routing vs MobiCom/SenSys/NSDI, workflow, and topic selection | 12 |
| **SenSys** ACM Conference on Embedded Networked Sensor Systems | [SenSys-Skills/](SenSys-Skills/) | The SIGMOBILE sensor/embedded/IoT flagship, real-deployment and low-power measurement rigor, the strong artifact culture, routing vs MobiCom/MobiSys/IPSN, workflow, and topic selection | 12 |
| **ISSTA** ACM SIGSOFT International Symposium on Software Testing and Analysis | [ISSTA-Skills/](ISSTA-Skills/) | The testing-and-analysis flagship, the 18-page rule, the Major-Revision two-phase process, ACM badges + Zenodo culture, Defects4J-style benchmark rigor, routing vs ICSE/FSE/ASE, workflow, and topic selection | 12 |
| **ESEC/FSE** ACM Conference on the Foundations of Software Engineering | [FSE-Skills/](FSE-Skills/) | The SIGSOFT foundations-of-SE flagship, the PACMSE journal-style multi-cycle model, double-blind + open science, threats-to-validity culture (independent of ICSE), routing vs ICSE/ASE/ISSTA, workflow, and topic selection | 12 |
| **ASE** IEEE/ACM International Conference on Automated Software Engineering | [ASE-Skills/](ASE-Skills/) | The automated-SE flagship, IEEE/ACM dual sponsorship + dual proceedings, 10+2 pages (IEEE format in 2027, acmart in 2026), double-anonymous + early rejection, Available/Reusable badges, the "automation-as-contribution" topic test, routing vs ICSE/FSE/ISSTA, workflow, and topic selection | 12 |
| **ICSME** IEEE International Conference on Software Maintenance and Evolution | [ICSME-Skills/](ICSME-Skills/) | The maintenance-and-evolution flagship, the IEEE single-round early-decision model, IEEEtran 10+2, the Journal-First/Registered-Reports/RENE tracks, mining-software-repositories evidence culture, the ROSE research-object badges, routing vs ICSE/FSE/ASE, workflow, and topic selection | 12 |
| **PODS** ACM Symposium on Principles of Database Systems | [PODS-Skills/](PODS-Skills/) | The database-theory flagship co-located with SIGMOD, multiple submission cycles, lightweight double-anonymous EasyChair review, the acmsmall 15-page-plus-appendix budget, proof-appendix/arXiv-full-version in place of artifacts, the shepherded revision round, routing vs SIGMOD/VLDB/ICDE, workflow, and topic selection | 12 |
| **CoNEXT** ACM Conference on emerging Networking EXperiments and Technologies | [CoNEXT-Skills/](CoNEXT-Skills/) | The networking-experiments flagship, two submission cycles per year feeding one annual program, the PACMNET journal-style model, one-shot major revision + shepherd, the reproducibility-committee badge, routing vs SIGCOMM/NSDI/IMC, workflow, and topic selection | 12 |
| **IMC** ACM Internet Measurement Conference | [IMC-Skills/](IMC-Skills/) | The internet-measurement flagship, vantage-point representativeness and dataset release, the mandatory Ethics gate with IRB/responsible disclosure, the two-deadline One-Shot-Revision model, the Replicability Track, the Community Contribution Award, routing vs SIGCOMM/NSDI/CoNEXT, workflow, and topic selection | 12 |
| **IPSN** ACM/IEEE Conference on Information Processing in Sensor Networks | [IPSN-Skills/](IPSN-Skills/) | The sensor-networks flagship, the IP/SPOTS dual-track model, CPS-IoT Week co-location, the ACM primary template ≤12pp, hardware-artifact reproducibility, TinyML/compressive-sensing/localization, submission routing to the merged new SenSys, routing vs SenSys/MobiSys/MobiCom, workflow, and topic selection | 12 |
| **VIS** IEEE Visualization Conference | [VIS-Skills/](VIS-Skills/) | The data-visualization flagship, papers published as IEEE TVCG journal articles, the two-phase review with conditional-accept, PCS/VGTC 9+2, the six-area model, the Graphics Replicability Stamp, the task-justified-encoding evaluation culture, workflow, and topic selection | 12 |
| **ECAI** European Conference on Artificial Intelligence | [ECAI-Skills/](ECAI-Skills/) | The European general-AI flagship (EurAI), the dual-identity format (standalone + PAIS: IOS Press FAIA 7+1 in 2024/2025, 7+2 with the publisher still unnamed in 2027; the joint IJCAI-ECAI 2026: `ijcai.sty` 7+2), abstract-then-paper two-deadline flow, summary-reject + single rebuttal, no artifact-badge track, routing vs AAMAS/KDD/UAI, workflow, and topic selection | 12 |
| **ATC** USENIX / ACM SIGOPS Annual Technical Conference | [ATC-Skills/](ATC-Skills/) | The broad practical-systems flagship, the 2026 USENIX→ACM SIGOPS handover, the two-round extended-abstract gate, the Deployed Systems / experience-paper lane, shepherded conditional acceptance, USENIX-lineage artifact badges, routing vs OSDI/NSDI/EuroSys/SOSP, workflow, and topic selection | 12 |
| **FAST** USENIX Conference on File and Storage Technologies | [FAST-Skills/](FAST-Skills/) | The storage-specialized flagship, real-device measurement and write-amplification/tail-latency/endurance/crash-consistency evidence, two deadlines + one-shot revision, the USENIX three badges, SNIA/YCSB trace culture, routing vs OSDI/ATC/EuroSys, workflow, and topic selection | 12 |
| **PPoPP** ACM SIGPLAN Symposium on Principles and Practice of Parallel Programming | [PPoPP-Skills/](PPoPP-Skills/) | The parallel-programming flagship, the "is the parallelism the point?" topic test, the twin correctness + scalability evidence bar, acmart sigplan two-column 10 pages, double-blind + rebuttal, the CGO-shared badge policy, routing vs PLDI/ASPLOS/POPL, workflow, and topic selection | 12 |
| **CAV** International Conference on Computer Aided Verification | [CAV-Skills/](CAV-Skills/) | The formal-verification flagship, Springer LNCS open access, Regular/Tool/Application/Industrial tracks with partial anonymity, two-stage early-reject review, the AEC three badges, SV-COMP/SMT-COMP benchmark and proof-certificate culture, routing vs POPL/PLDI, workflow, and topic selection | 12 |
| **ICALP** EATCS International Colloquium on Automata, Languages, and Programming | [ICALP-Skills/](ICALP-Skills/) | Europe's TCS flagship, the Track A/B two-committee split, a single February deadline, LIPIcs open access (15 pages + full version), lightweight double-blind, no artifact evaluation (proof rigor / checkable certificates instead), routing vs STOC/FOCS/SODA, workflow, and topic selection | 12 |
| **PODC** ACM Symposium on Principles of Distributed Computing | [PODC-Skills/](PODC-Skills/) | The distributed-computing-theory flagship co-located with SPAA, the 10-page-merits rule + Brief Announcements, acmart lightweight double-blind, message-passing/shared-memory + failure-model proof culture (no artifacts), the PODC-vs-PODS distinction, routing vs STOC/SODA/DISC, workflow, and topic selection | 12 |
| **SIGMETRICS** ACM SIGMETRICS Conference (Measurement & Modeling of Systems) | [SIGMETRICS-Skills/](SIGMETRICS-Skills/) | The systems-performance flagship, the POMACS three-cycle rolling journal model, one-shot revision + mandatory shepherding, the proven-bound + measurement-validation twin culture, acmsmall 20 pages, routing vs IMC/SIGCOMM/NSDI, workflow, and topic selection | 12 |
| **PerCom** IEEE International Conference on Pervasive Computing and Communications | [PerCom-Skills/](PerCom-Skills/) | The human-centric ubicomp flagship, IEEEtran 9+1, the early-rejection-gated single-round rebuttal, leave-one-subject-out/F1/human-subjects-ethics evidence, the Mark Weiser Best Paper award, the UbiComp/IMWUT contrast, routing vs MobiSys/SenSys/IPSN, workflow, and topic selection | 12 |
| **SIGGRAPH** ACM SIGGRAPH (Technical Papers) | [SIGGRAPH-Skills/](SIGGRAPH-Skills/) | The computer-graphics flagship, papers published as ACM TOG, Journal/Conference single-round co-review, two cycles per year, ≤1000-word plain-text rebuttal + conditional-accept second stage, results-video as primary evidence, the GRSI/CRCG replicability stamp, workflow, and topic selection | 12 |
| **INFOCOM** IEEE International Conference on Computer Communications | [INFOCOM-Skills/](INFOCOM-Skills/) | IEEE's large networking flagship, EDAS double-blind + automated reviewer assignment, an early-reject phase, no author rebuttal (defensive writing), IEEEtran two-column 10 pages, a five-papers-per-author cap, the analytical/optimization tradition (scheduling/queueing/AoI/game theory), routing vs SIGCOMM/NSDI/CoNEXT, workflow, and topic selection | 12 |
| **ITCS** Innovations in Theoretical Computer Science | [ITCS-Skills/](ITCS-Skills/) | The conceptual-novelty theory flagship, the "is this a new question worth asking?" topic test, LIPIcs open access, a single September deadline, lightweight double-blind, no rebuttal / no artifacts (proof rigor + conceptual contribution instead), the Graduating Bits culture, routing vs STOC/FOCS/SODA/ICALP, workflow, and topic selection | 12 |
| **HRI** ACM/IEEE International Conference on Human-Robot Interaction | [HRI-Skills/](HRI-Skills/) | The interdisciplinary HRI flagship, mandatory embodied-robot human-subjects studies, five contribution-typed tracks, IRB ethics + Wizard-of-Oz, between/within-subjects design + effect sizes + qualitative rigor, two-phase double-blind + rebuttal, the video figure as first-class, routing vs CHI/ICRA/IROS/CoRL, workflow, and topic selection | 12 |
| **SoCC** ACM Symposium on Cloud Computing | [SoCC-Skills/](SoCC-Skills/) | The cloud-computing flagship, the only SIGMOD+SIGOPS-jointly-sponsored venue, the systems-and-data intersection, two review rounds per year (no cross-round resubmission), acmart double-blind + per-round rebuttal, tail latency and cost as first-class, routing vs OSDI/NSDI/EuroSys/ATC, workflow, and topic selection | 12 |
| **DAC** Design Automation Conference | [DAC-Skills/](DAC-Skills/) | The EDA/chip-design flagship, QoR/PPA on ISPD/EPFL benchmark suites, the Research-vs-Engineering track choice, single-round TPC review with no rebuttal, no artifact badges, the 6+1-page ACM double-column budget, ML-for-EDA/hardware security, routing vs ISCA/MICRO/HPCA, workflow, and topic selection | 12 |
| **EDBT** International Conference on Extending Database Technology | [EDBT-Skills/](EDBT-Skills/) | The European database-systems flagship, OpenProceedings open access (CC-BY-NC-ND, no APC), a three-cycle rolling model with in-cycle revise-and-resubmit, ICDT theory co-location, Experiments-&-Analysis papers and reproducibility, routing vs SIGMOD/VLDB/ICDE/PODS, workflow, and topic selection | 12 |
| **TACAS** International Conference on Tools and Algorithms for the Construction and Analysis of Systems | [TACAS-Skills/](TACAS-Skills/) | The ETAPS tools-and-algorithms verification flagship, four paper categories (research/tool/tool-demo/case-study) with per-category limits, per-category blinding, mandatory artifact evaluation running in parallel with the PC (gating tool papers), Springer LNCS gold open access, hosting SV-COMP, hard differentiation from CAV, routing vs POPL/PLDI, workflow, and topic selection | 12 |
| **FAccT** ACM Conference on Fairness, Accountability, and Transparency | [FAccT-Skills/](FAccT-Skills/) | The interdisciplinary responsible-AI flagship, fairness/accountability/transparency as first-class contributions, a mixed CS+law+social-science reviewer pool, the 2026 firsts (OpenReview + Accept/Revise/Reject + Generative-AI-usage statement), Positionality/endmatter anonymity, datasheet/model-card documentation culture, routing vs NeurIPS/ICML/CHI, workflow, and topic selection | 12 |
| **ICDT** International Conference on Database Theory | [ICDT-Skills/](ICDT-Skills/) | The European database-theory flagship co-located with EDBT, LIPIcs open access (vs PODS's ACM PACMMOD), two rounds per year (a Cycle-1 revision), anonymous review since 2024, complete-proofs / arXiv-full-version culture, routing vs PODS/SIGMOD/VLDB, workflow, and topic selection | 12 |

This bundle puts AI conferences first: NeurIPS, ICML, ICLR, AAAI, IJCAI, AISTATS, UAI, COLT, MLSys, KDD, CVPR, ACL, EMNLP, SIGIR, ICRA, CHI, SOSP, IEEE S&P, ICSE, PLDI, SIGMOD, STOC, and 130+ more. Each profile is a conference-fit and current-cycle submission checklist; volatile facts such as deadlines, page limits, templates, AI-use policies, artifact rules, rebuttal formats, and camera-ready requirements must be re-checked on the live official CFP or author kit before submission.

### Computer science · Chinese-journal depth packs

Depth packs for the CCF-recommended **Chinese-language journals** (distinct from the English conferences above): the Chinese submission→review flow (first review → external review → re-review → editor-in-chief decision), GB/T 7714 references, bilingual abstracts with a TP subject code, special topics/issues, and honoraria-or-page-charge norms — **journals, not conferences**.

| Venue | Pack | Coverage | Skills |
|-------|------|----------|-------:|
| **《计算机学报》** Chinese Journal of Computers (CJC) | [Chinese-Journal-of-Computers-Skills/](Chinese-Journal-of-Computers-Skills/) | The CCF-A whole-discipline flagship monthly, the original-long-paper tradition, three-stage review with multiple revisions, cjc.ict.ac.cn online submission, GB/T 7714, TP subject code, workflow, and topic selection | 12 |
| **《软件学报》** Journal of Software (JOS) | [Journal-of-Software-Skills/](Journal-of-Software-Skills/) | The CCF-A software-discipline flagship (SE/systems/PL/DB/networking/security), ChinaSoft special issues, first→external→re-review→editor-in-chief chain, bilingual elements + GB/T 7714, workflow, and topic selection | 12 |
| **《计算机研究与发展》** Journal of Computer Research and Development (JCRD) | [Journal-of-Computer-Research-and-Development-Skills/](Journal-of-Computer-Research-and-Development-Skills/) | The CCF-A whole-discipline journal, special-topic (guest-editor) organization with reviews + original work, double-blind review, crad.ict.ac.cn, workflow, and topic selection | 12 |
| **《自动化学报》** Acta Automatica Sinica (AAS) | [Acta-Automatica-Sinica-Skills/](Acta-Automatica-Sinica-Skills/) | The control/pattern-recognition/robotics/intelligent-systems flagship, double-blind three-stage review, author-commitment gating, bilingual, honoraria (not page charges), aas-cn (ScholarOne), workflow, and topic selection | 12 |
| **《中国科学：信息科学》** Scientia Sinica Informationis (SSI) | [Scientia-Sinica-Informationis-Skills/](Scientia-Sinica-Informationis-Skills/) | The national broad-information flagship (CS+control+comms+microelectronics), review/paper/letter four-column model, choose-one submission vs the English sister Science China Information Sciences, LaTeX, workflow, and topic selection | 12 |
| **《电子学报》** Acta Electronica Sinica (AES) | [Acta-Electronica-Sinica-Skills/](Acta-Electronica-Sinica-Skills/) | The electronics-and-information flagship (electronics/signal/circuits/EM/ICs), double-blind multi-level review, the six-month reply deadline, split vs the English Chinese Journal of Electronics, workflow, and topic selection | 12 |
| **《模式识别与人工智能》** Pattern Recognition and Artificial Intelligence (PR&AI) | [Pattern-Recognition-and-Artificial-Intelligence-Skills/](Pattern-Recognition-and-Artificial-Intelligence-Skills/) | The AI-focused specialty journal (pattern recognition/ML/CV/NLP/intelligent systems), Magtech submission, 18,000–44,000-character long papers, the official six-month review, workflow, and topic selection | 12 |
| **《计算机辅助设计与图形学学报》** Journal of Computer-Aided Design & Computer Graphics (JCAD&CG) | [Journal-of-CAD-and-Computer-Graphics-Skills/](Journal-of-CAD-and-Computer-Graphics-Skills/) | The CCF-A graphics/geometry venue (graphics/CAD/geometric design/visualization/VR/imaging), geometric-accuracy and rendering-quality evidence, jcad.cn, workflow, and topic selection | 12 |
| **《通信学报》** Journal on Communications (JOC) | [Journal-on-Communications-Skills/](Journal-on-Communications-Skills/) | The communications flagship (theory/wireless-mobile/networking/security-crypto/signal processing), link- and system-level simulation evidence, CBPT three-stage review, workflow, and topic selection | 12 |
| **《计算机科学》** Computer Science journal (JSJKX) | [Computer-Science-Journal-Skills/](Computer-Science-Journal-Skills/) | The broad Chinese CS journal, active columns/special topics, single-blind review, long-paper friendly, jsjkx.com, explicitly a journal not a conference, workflow, and topic selection | 12 |

### Engineering & technology · Chinese journals — depth packs

| Cover | Journal | Pack | Field | Skills |
|:----:|------|------|------|-------:|
| — | **《系统工程学报》** Journal of Systems Engineering | [Journal-of-Systems-Engineering-Skills/](Journal-of-Systems-Engineering-Skills/) | Systems engineering | 12 |
| — | **《计量经济学报》** China Journal of Econometrics | [China-Journal-of-Econometrics-Skills/](China-Journal-of-Econometrics-Skills/) | Econometrics | 12 |
| — | **《统计研究》** Statistical Research | [Statistical-Research-Skills/](Statistical-Research-Skills/) | Statistics | 12 |
| — | **《情报学报》** Journal of the China Society for Scientific and Technical Information | [Journal-of-the-China-Society-for-Scientific-and-Technical-Information-Skills/](Journal-of-the-China-Society-for-Scientific-and-Technical-Information-Skills/) | Information science | 12 |

### Social science · Chinese top journals — depth packs

| Icon | Venue | Pack | Discipline | Skills |
|:----:|-------|------|------------|-------:|
| <a href="Economic-Research-Journal-Skills/"><img src="assets/covers/economic-research.png" alt="《经济研究》" width="56"></a> | **《经济研究》** Economic Research | [Economic-Research-Journal-Skills/](Economic-Research-Journal-Skills/) | Economics (CSSCI source journal, 2025–2026) | 18 |
| <a href="Journal-of-Management-World-Skills/"><img src="assets/covers/management-world.png" alt="《管理世界》" width="56"></a> | **《管理世界》** Management World | [Journal-of-Management-World-Skills/](Journal-of-Management-World-Skills/) | Management + applied economics | 11 |
| <a href="Social-Sciences-in-China-Skills/"><img src="assets/covers/social-sciences-in-china.png" alt="《中国社会科学》" width="56"></a> | **《中国社会科学》** Social Sciences in China | [Social-Sciences-in-China-Skills/](Social-Sciences-in-China-Skills/) | General social science | 11 |
| <a href="China-Industrial-Economics-Skills/"><img src="assets/covers/china-industrial-economics.png" alt="《中国工业经济》" width="56"></a> | **《中国工业经济》** China Industrial Economics | [China-Industrial-Economics-Skills/](China-Industrial-Economics-Skills/) | Industrial economics | 13 |
| <a href="Journal-of-Quantitative-and-Technological-Economics-Skills/"><img src="assets/covers/journal-of-quantitative-technological-economics.png" alt="《数量经济技术经济研究》" width="56"></a> | **《数量经济技术经济研究》** Quantitative & Technological Economics | [Journal-of-Quantitative-and-Technological-Economics-Skills/](Journal-of-Quantitative-and-Technological-Economics-Skills/) | Quantitative economics | 13 |
| <a href="Accounting-Research-Skills/"><img src="assets/covers/accounting-research.png" alt="《会计研究》" width="56"></a> | **《会计研究》** Accounting Research | [Accounting-Research-Skills/](Accounting-Research-Skills/) | Accounting | 13 |
| <a href="China-Economic-Quarterly-Skills/"><img src="assets/covers/china-economic-quarterly.png" alt="《经济学(季刊)》" width="56"></a> | **《经济学(季刊)》** China Economic Quarterly | [China-Economic-Quarterly-Skills/](China-Economic-Quarterly-Skills/) | Economics | 12 |
| <a href="Journal-of-Financial-Research-Skills/"><img src="assets/covers/journal-of-financial-research.png" alt="《金融研究》" width="56"></a> | **《金融研究》** Journal of Financial Research | [Journal-of-Financial-Research-Skills/](Journal-of-Financial-Research-Skills/) | Finance | 12 |
| <a href="Journal-of-World-Economy-Skills/"><img src="assets/covers/journal-of-world-economy.png" alt="《世界经济》" width="56"></a> | **《世界经济》** The Journal of World Economy | [Journal-of-World-Economy-Skills/](Journal-of-World-Economy-Skills/) | International economics | 12 |
| <a href="Journal-of-Management-Sciences-in-China-Skills/"><img src="assets/covers/journal-of-management-sciences-china.png" alt="《管理科学学报》" width="56"></a> | **《管理科学学报》** J. of Management Sciences in China | [Journal-of-Management-Sciences-in-China-Skills/](Journal-of-Management-Sciences-in-China-Skills/) | Management science | 12 |
| <a href="Nankai-Business-Review-Skills/"><img src="assets/covers/nankai-business-review.png" alt="《南开管理评论》" width="56"></a> | **《南开管理评论》** Nankai Business Review | [Nankai-Business-Review-Skills/](Nankai-Business-Review-Skills/) | Management | 12 |
| <a href="Sociological-Studies-Skills/"><img src="assets/covers/sociological-studies.png" alt="《社会学研究》" width="56"></a> | **《社会学研究》** Sociological Studies | [Sociological-Studies-Skills/](Sociological-Studies-Skills/) | Sociology | 12 |
| <a href="China-Rural-Economy-Skills/"><img src="assets/covers/china-rural-economy.png" alt="《中国农村经济》" width="56"></a> | **《中国农村经济》** Chinese Rural Economy | [China-Rural-Economy-Skills/](China-Rural-Economy-Skills/) | Agricultural & rural economics | 12 |
| <a href="Journal-of-Finance-and-Economics-Skills/"><img src="assets/covers/journal-of-finance-and-economics.png" alt="《财经研究》" width="56"></a> | **《财经研究》** Journal of Finance and Economics | [Journal-of-Finance-and-Economics-Skills/](Journal-of-Finance-and-Economics-Skills/) | Economics & finance (comprehensive) | 12 |
| <a href="Chinese-Public-Administration-Skills/"><img src="assets/covers/chinese-public-administration.png" alt="《中国行政管理》" width="56"></a> | **《中国行政管理》** Chinese Public Administration | [Chinese-Public-Administration-Skills/](Chinese-Public-Administration-Skills/) | Public administration & governance | 12 |
| <a href="Finance-and-Trade-Economics-Skills/"><img src="Finance-and-Trade-Economics-Skills/assets/cover.svg" alt="《财贸经济》" width="56"></a> | **《财贸经济》** Finance & Trade Economics | [Finance-and-Trade-Economics-Skills/](Finance-and-Trade-Economics-Skills/) | Public finance · finance · trade | 12 |
| <a href="Chinese-Journal-of-Management-Science-Skills/"><img src="Chinese-Journal-of-Management-Science-Skills/assets/cover.svg" alt="《中国管理科学》" width="56"></a> | **《中国管理科学》** Chinese Journal of Management Science | [Chinese-Journal-of-Management-Science-Skills/](Chinese-Journal-of-Management-Science-Skills/) | Management science & engineering | 12 |

### Social science · Chinese top journals — breadth bundle

| Bundle | Pack | Coverage | Skills |
|--------|------|----------|-------:|
| **102 Chinese social-science journal profiles** | [Chinese-SocialScience-Journal-Skills/](Chinese-SocialScience-Journal-Skills/) | 102 journal skills + 1 router | 103 |

<details open>
<summary><b>🖼️ Click to expand: all 102 Chinese social-science journal covers</b> (grouped by discipline)</summary>

<!-- COVER-GALLERY:cn-soc:START -->
<p align="center"><sub>📚 <b>All 102 Chinese social-science journal covers</b> &mdash; grouped by discipline</sub></p>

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

### Social science · English top journals — depth packs

| Icon | Venue | Pack | Discipline | Skills |
|:----:|-------|------|------------|-------:|
| <a href="https://github.com/brycewang-stanford/AER-skills"><img src="assets/covers/aer.png" alt="American Economic Review" width="56"></a> | **American Economic Review** + AER:Insights + AEJ family | [AER-skills](https://github.com/brycewang-stanford/AER-skills) | Economics (top-5) | 9 |
| <a href="Quarterly-Journal-of-Economics-Skills/"><img src="assets/covers/quarterly-journal-of-economics.png" alt="Quarterly Journal of Economics" width="56"></a> | **Quarterly Journal of Economics** (QJE) | [Quarterly-Journal-of-Economics-Skills/](Quarterly-Journal-of-Economics-Skills/) | Economics (top-5) | 12 |
| <a href="Journal-of-Political-Economy-Skills/"><img src="assets/covers/journal-of-political-economy.png" alt="Journal of Political Economy" width="56"></a> | **Journal of Political Economy** (JPE) | [Journal-of-Political-Economy-Skills/](Journal-of-Political-Economy-Skills/) | Economics (top-5) | 12 |
| <a href="Econometrica-Skills/"><img src="assets/covers/econometrica.png" alt="Econometrica" width="56"></a> | **Econometrica** | [Econometrica-Skills/](Econometrica-Skills/) | Econometric & economic theory (top-5) | 12 |
| <a href="Review-of-Economic-Studies-Skills/"><img src="assets/covers/review-of-economic-studies.png" alt="The Review of Economic Studies" width="56"></a> | **The Review of Economic Studies** (REStud) | [Review-of-Economic-Studies-Skills/](Review-of-Economic-Studies-Skills/) | Economics (top-5) | 12 |
| <a href="Journal-of-Development-Economics-Skills/"><img src="assets/covers/journal-of-development-economics.png" alt="Journal of Development Economics" width="56"></a> | **Journal of Development Economics** (JDE) | [Journal-of-Development-Economics-Skills/](Journal-of-Development-Economics-Skills/) | Development economics | 12 |
| <a href="Journal-of-Public-Economics-Skills/"><img src="assets/covers/journal-of-public-economics.png" alt="Journal of Public Economics" width="56"></a> | **Journal of Public Economics** (JPubE) | [Journal-of-Public-Economics-Skills/](Journal-of-Public-Economics-Skills/) | Public economics | 12 |
| <a href="Journal-of-Labor-Economics-Skills/"><img src="assets/covers/journal-of-labor-economics.png" alt="Journal of Labor Economics" width="56"></a> | **Journal of Labor Economics** (JOLE) | [Journal-of-Labor-Economics-Skills/](Journal-of-Labor-Economics-Skills/) | Labor economics | 12 |
| <a href="Journal-of-International-Economics-Skills/"><img src="assets/covers/journal-of-international-economics.png" alt="Journal of International Economics" width="56"></a> | **Journal of International Economics** (JIE) | [Journal-of-International-Economics-Skills/](Journal-of-International-Economics-Skills/) | International economics | 12 |
| <a href="Journal-of-Monetary-Economics-Skills/"><img src="assets/covers/journal-of-monetary-economics.png" alt="Journal of Monetary Economics" width="56"></a> | **Journal of Monetary Economics** (JME) | [Journal-of-Monetary-Economics-Skills/](Journal-of-Monetary-Economics-Skills/) | Monetary economics and macroeconomics | 12 |
| <a href="RAND-Journal-of-Economics-Skills/"><img src="assets/covers/rand-journal-of-economics.png" alt="RAND Journal of Economics" width="56"></a> | **RAND Journal of Economics** (RJE) | [RAND-Journal-of-Economics-Skills/](RAND-Journal-of-Economics-Skills/) | Industrial organization | 12 |
| <a href="Journal-of-Econometrics-Skills/"><img src="assets/covers/journal-of-econometrics.png" alt="Journal of Econometrics" width="56"></a> | **Journal of Econometrics** (JoE) | [Journal-of-Econometrics-Skills/](Journal-of-Econometrics-Skills/) | Econometric methodology | 12 |
| <a href="Econometric-Theory-Skills/"><img src="assets/covers/econometric-theory.png" alt="Econometric Theory" width="56"></a> | **Econometric Theory** (ET) | [Econometric-Theory-Skills/](Econometric-Theory-Skills/) | Econometric theory | 12 |
| <a href="Quantitative-Economics-Skills/"><img src="assets/covers/quantitative-economics.png" alt="Quantitative Economics" width="56"></a> | **Quantitative Economics** (QE) | [Quantitative-Economics-Skills/](Quantitative-Economics-Skills/) | Quantitative economics | 12 |
| <a href="Journal-of-Applied-Econometrics-Skills/"><img src="assets/covers/journal-of-applied-econometrics.png" alt="Journal of Applied Econometrics" width="56"></a> | **Journal of Applied Econometrics** (JAE) | [Journal-of-Applied-Econometrics-Skills/](Journal-of-Applied-Econometrics-Skills/) | Applied econometrics | 12 |
| <a href="Journal-of-Business-and-Economic-Statistics-Skills/"><img src="assets/covers/journal-of-business-and-economic-statistics.png" alt="Journal of Business & Economic Statistics" width="56"></a> | **Journal of Business & Economic Statistics** (JBES) | [Journal-of-Business-and-Economic-Statistics-Skills/](Journal-of-Business-and-Economic-Statistics-Skills/) | Business and economic statistics | 12 |
| <a href="The-Econometrics-Journal-Skills/"><img src="assets/covers/the-econometrics-journal.png" alt="The Econometrics Journal" width="56"></a> | **The Econometrics Journal** (EctJ) | [The-Econometrics-Journal-Skills/](The-Econometrics-Journal-Skills/) | Econometrics (RES/OUP) | 12 |
| <a href="Review-of-Economic-Dynamics-Skills/"><img src="assets/covers/review-of-economic-dynamics.png" alt="Review of Economic Dynamics" width="56"></a> | **Review of Economic Dynamics** (RED) | [Review-of-Economic-Dynamics-Skills/](Review-of-Economic-Dynamics-Skills/) | Dynamic economics | 12 |
| <a href="Journal-of-Economic-Growth-Skills/"><img src="assets/covers/journal-of-economic-growth.png" alt="Journal of Economic Growth" width="56"></a> | **Journal of Economic Growth** (JEG) | [Journal-of-Economic-Growth-Skills/](Journal-of-Economic-Growth-Skills/) | Growth and dynamic macroeconomics | 12 |
| <a href="Journal-of-Economic-Theory-Skills/"><img src="assets/covers/journal-of-economic-theory.png" alt="Journal of Economic Theory" width="56"></a> | **Journal of Economic Theory** (JET) | [Journal-of-Economic-Theory-Skills/](Journal-of-Economic-Theory-Skills/) | Economic theory | 12 |
| <a href="Games-and-Economic-Behavior-Skills/"><img src="assets/covers/games-and-economic-behavior.png" alt="Games and Economic Behavior" width="56"></a> | **Games and Economic Behavior** (GEB) | [Games-and-Economic-Behavior-Skills/](Games-and-Economic-Behavior-Skills/) | Game theory | 12 |
| <a href="Journal-of-Human-Resources-Skills/"><img src="assets/covers/journal-of-human-resources.png" alt="Journal of Human Resources" width="56"></a> | **Journal of Human Resources** (JHR) | [Journal-of-Human-Resources-Skills/](Journal-of-Human-Resources-Skills/) | Empirical microeconomics | 12 |
| <a href="Journal-of-Finance-Skills/"><img src="assets/covers/journal-of-finance.png" alt="The Journal of Finance" width="56"></a> | **The Journal of Finance** (JF) | [Journal-of-Finance-Skills/](Journal-of-Finance-Skills/) | Finance (top-3) | 12 |
| <a href="Journal-of-Financial-Economics-Skills/"><img src="assets/covers/journal-of-financial-economics.png" alt="Journal of Financial Economics" width="56"></a> | **Journal of Financial Economics** (JFE) | [Journal-of-Financial-Economics-Skills/](Journal-of-Financial-Economics-Skills/) | Finance (top-3) | 12 |
| <a href="Review-of-Financial-Studies-Skills/"><img src="assets/covers/review-of-financial-studies.png" alt="The Review of Financial Studies" width="56"></a> | **The Review of Financial Studies** (RFS) | [Review-of-Financial-Studies-Skills/](Review-of-Financial-Studies-Skills/) | Finance (top-3) | 12 |
| <a href="Review-of-Finance-Skills/"><img src="assets/covers/review-of-finance.png" alt="Review of Finance" width="56"></a> | **Review of Finance** (RoF) | [Review-of-Finance-Skills/](Review-of-Finance-Skills/) | Finance | 12 |
| <a href="Journal-of-Financial-and-Quantitative-Analysis-Skills/"><img src="assets/covers/journal-of-financial-and-quantitative-analysis.png" alt="Journal of Financial and Quantitative Analysis" width="56"></a> | **Journal of Financial and Quantitative Analysis** (JFQA) | [Journal-of-Financial-and-Quantitative-Analysis-Skills/](Journal-of-Financial-and-Quantitative-Analysis-Skills/) | Quantitative finance | 12 |
| <a href="Journal-of-Financial-Intermediation-Skills/"><img src="assets/covers/journal-of-financial-intermediation.png" alt="Journal of Financial Intermediation" width="56"></a> | **Journal of Financial Intermediation** (JFI) | [Journal-of-Financial-Intermediation-Skills/](Journal-of-Financial-Intermediation-Skills/) | Banking and intermediation | 12 |
| <a href="Journal-of-Corporate-Finance-Skills/"><img src="assets/covers/journal-of-corporate-finance.png" alt="Journal of Corporate Finance" width="56"></a> | **Journal of Corporate Finance** (JCF) | [Journal-of-Corporate-Finance-Skills/](Journal-of-Corporate-Finance-Skills/) | Corporate finance | 12 |
| <a href="Journal-of-Banking-and-Finance-Skills/"><img src="assets/covers/journal-of-banking-and-finance.png" alt="Journal of Banking and Finance" width="56"></a> | **Journal of Banking & Finance** (JBF) | [Journal-of-Banking-and-Finance-Skills/](Journal-of-Banking-and-Finance-Skills/) | Banking and finance | 12 |
| <a href="Mathematical-Finance-Skills/"><img src="assets/covers/mathematical-finance.png" alt="Mathematical Finance" width="56"></a> | **Mathematical Finance** | [Mathematical-Finance-Skills/](Mathematical-Finance-Skills/) | Financial mathematics | 12 |
| <a href="Academy-of-Management-Journal-Skills/"><img src="assets/covers/academy-of-management-journal.png" alt="Academy of Management Journal" width="56"></a> | **Academy of Management Journal** (AMJ) | [Academy-of-Management-Journal-Skills/](Academy-of-Management-Journal-Skills/) | Management (empirical) | 12 |
| <a href="Academy-of-Management-Review-Skills/"><img src="assets/covers/academy-of-management-review.png" alt="Academy of Management Review" width="56"></a> | **Academy of Management Review** (AMR) | [Academy-of-Management-Review-Skills/](Academy-of-Management-Review-Skills/) | Management theory | 12 |
| <a href="Administrative-Science-Quarterly-Skills/"><img src="assets/covers/administrative-science-quarterly.png" alt="Administrative Science Quarterly" width="56"></a> | **Administrative Science Quarterly** (ASQ) | [Administrative-Science-Quarterly-Skills/](Administrative-Science-Quarterly-Skills/) | Organization theory | 12 |
| <a href="Strategic-Management-Journal-Skills/"><img src="assets/covers/strategic-management-journal.png" alt="Strategic Management Journal" width="56"></a> | **Strategic Management Journal** (SMJ) | [Strategic-Management-Journal-Skills/](Strategic-Management-Journal-Skills/) | Strategy | 12 |
| <a href="Management-Science-Skills/"><img src="assets/covers/management-science.png" alt="Management Science" width="56"></a> | **Management Science** | [Management-Science-Skills/](Management-Science-Skills/) | Management science / INFORMS | 12 |
| <a href="Operations-Research-Skills/"><img src="assets/covers/operations-research.png" alt="Operations Research" width="56"></a> | **Operations Research** (OR) | [Operations-Research-Skills/](Operations-Research-Skills/) | Operations research | 12 |
| <a href="Manufacturing-and-Service-Operations-Management-Skills/"><img src="assets/covers/manufacturing-and-service-operations-management.png" alt="Manufacturing & Service Operations Management" width="56"></a> | **Manufacturing & Service Operations Management** (M&SOM) | [Manufacturing-and-Service-Operations-Management-Skills/](Manufacturing-and-Service-Operations-Management-Skills/) | Operations management | 12 |
| <a href="Journal-of-Operations-Management-Skills/"><img src="assets/covers/journal-of-operations-management.png" alt="Journal of Operations Management" width="56"></a> | **Journal of Operations Management** (JOM) | [Journal-of-Operations-Management-Skills/](Journal-of-Operations-Management-Skills/) | Empirical operations management | 12 |
| <a href="Production-and-Operations-Management-Skills/"><img src="assets/covers/production-and-operations-management.png" alt="Production and Operations Management" width="56"></a> | **Production and Operations Management** (POM) | [Production-and-Operations-Management-Skills/](Production-and-Operations-Management-Skills/) | Operations management | 12 |
| <a href="Journal-of-Marketing-Skills/"><img src="assets/covers/journal-of-marketing.png" alt="Journal of Marketing" width="56"></a> | **Journal of Marketing** (JM) | [Journal-of-Marketing-Skills/](Journal-of-Marketing-Skills/) | Marketing | 12 |
| <a href="Journal-of-Marketing-Research-Skills/"><img src="assets/covers/journal-of-marketing-research.png" alt="Journal of Marketing Research" width="56"></a> | **Journal of Marketing Research** (JMR) | [Journal-of-Marketing-Research-Skills/](Journal-of-Marketing-Research-Skills/) | Marketing research | 12 |
| <a href="Marketing-Science-Skills/"><img src="assets/covers/marketing-science.png" alt="Marketing Science" width="56"></a> | **Marketing Science** | [Marketing-Science-Skills/](Marketing-Science-Skills/) | Quantitative marketing | 12 |
| <a href="Journal-of-Consumer-Research-Skills/"><img src="assets/covers/journal-of-consumer-research.png" alt="Journal of Consumer Research" width="56"></a> | **Journal of Consumer Research** (JCR) | [Journal-of-Consumer-Research-Skills/](Journal-of-Consumer-Research-Skills/) | Consumer research | 12 |
| <a href="MIS-Quarterly-Skills/"><img src="assets/covers/mis-quarterly.png" alt="MIS Quarterly" width="56"></a> | **MIS Quarterly** (MISQ) | [MIS-Quarterly-Skills/](MIS-Quarterly-Skills/) | Information systems | 12 |
| <a href="Information-Systems-Research-Skills/"><img src="assets/covers/information-systems-research.png" alt="Information Systems Research" width="56"></a> | **Information Systems Research** (ISR) | [Information-Systems-Research-Skills/](Information-Systems-Research-Skills/) | Information systems | 12 |
| <a href="The-Accounting-Review-Skills/"><img src="assets/covers/the-accounting-review.png" alt="The Accounting Review" width="56"></a> | **The Accounting Review** (TAR) | [The-Accounting-Review-Skills/](The-Accounting-Review-Skills/) | Accounting | 12 |
| <a href="Journal-of-Accounting-Research-Skills/"><img src="assets/covers/journal-of-accounting-research.png" alt="Journal of Accounting Research" width="56"></a> | **Journal of Accounting Research** (JAR) | [Journal-of-Accounting-Research-Skills/](Journal-of-Accounting-Research-Skills/) | Accounting | 12 |
| <a href="Journal-of-Accounting-and-Economics-Skills/"><img src="assets/covers/journal-of-accounting-and-economics.png" alt="Journal of Accounting and Economics" width="56"></a> | **Journal of Accounting and Economics** (JAE) | [Journal-of-Accounting-and-Economics-Skills/](Journal-of-Accounting-and-Economics-Skills/) | Accounting | 12 |
| <a href="Contemporary-Accounting-Research-Skills/"><img src="assets/covers/contemporary-accounting-research.png" alt="Contemporary Accounting Research" width="56"></a> | **Contemporary Accounting Research** (CAR) | [Contemporary-Accounting-Research-Skills/](Contemporary-Accounting-Research-Skills/) | Accounting | 12 |
| <a href="Organization-Science-Skills/"><img src="assets/covers/organization-science.png" alt="Organization Science" width="56"></a> | **Organization Science** | [Organization-Science-Skills/](Organization-Science-Skills/) | Organization theory | 12 |
| <a href="Journal-of-International-Business-Studies-Skills/"><img src="assets/covers/journal-of-international-business-studies.png" alt="Journal of International Business Studies" width="56"></a> | **Journal of International Business Studies** (JIBS) | [Journal-of-International-Business-Studies-Skills/](Journal-of-International-Business-Studies-Skills/) | International business | 12 |
| <a href="Journal-of-Business-Venturing-Skills/"><img src="assets/covers/journal-of-business-venturing.png" alt="Journal of Business Venturing" width="56"></a> | **Journal of Business Venturing** (JBV) | [Journal-of-Business-Venturing-Skills/](Journal-of-Business-Venturing-Skills/) | Entrepreneurship | 12 |
| <a href="AEJ-Applied-Economics-Skills/"><img src="assets/covers/aej-applied-economics.png" alt="American Economic Journal: Applied Economics" width="56"></a> | **American Economic Journal: Applied Economics** (AEJ: Applied) | [AEJ-Applied-Economics-Skills/](AEJ-Applied-Economics-Skills/) | Applied microeconomics | 12 |
| <a href="AEJ-Macroeconomics-Skills/"><img src="assets/covers/aej-macroeconomics.png" alt="American Economic Journal: Macroeconomics" width="56"></a> | **American Economic Journal: Macroeconomics** (AEJ: Macro) | [AEJ-Macroeconomics-Skills/](AEJ-Macroeconomics-Skills/) | Macroeconomics | 12 |
| <a href="AEJ-Microeconomics-Skills/"><img src="assets/covers/aej-microeconomics.png" alt="American Economic Journal: Microeconomics" width="56"></a> | **American Economic Journal: Microeconomics** (AEJ: Micro) | [AEJ-Microeconomics-Skills/](AEJ-Microeconomics-Skills/) | Microeconomic theory | 12 |
| <a href="AEJ-Economic-Policy-Skills/"><img src="assets/covers/aej-economic-policy.png" alt="American Economic Journal: Economic Policy" width="56"></a> | **American Economic Journal: Economic Policy** (AEJ: Policy) | [AEJ-Economic-Policy-Skills/](AEJ-Economic-Policy-Skills/) | Economic policy | 12 |
| <a href="AER-Insights-Skills/"><img src="assets/covers/aer-insights.png" alt="American Economic Review: Insights" width="56"></a> | **American Economic Review: Insights** (AER: Insights) | [AER-Insights-Skills/](AER-Insights-Skills/) | Economics (short-format) | 12 |
| <a href="Journal-of-the-European-Economic-Association-Skills/"><img src="assets/covers/journal-of-the-european-economic-association.png" alt="Journal of the European Economic Association" width="56"></a> | **Journal of the European Economic Association** (JEEA) | [Journal-of-the-European-Economic-Association-Skills/](Journal-of-the-European-Economic-Association-Skills/) | Economics (general interest) | 12 |
| <a href="The-Economic-Journal-Skills/"><img src="assets/covers/the-economic-journal.png" alt="The Economic Journal" width="56"></a> | **The Economic Journal** (EJ) | [The-Economic-Journal-Skills/](The-Economic-Journal-Skills/) | Economics (general interest) | 12 |
| <a href="International-Economic-Review-Skills/"><img src="assets/covers/international-economic-review.png" alt="International Economic Review" width="56"></a> | **International Economic Review** (IER) | [International-Economic-Review-Skills/](International-Economic-Review-Skills/) | Economics (theory/quant) | 12 |
| <a href="Review-of-Economics-and-Statistics-Skills/"><img src="assets/covers/review-of-economics-and-statistics.png" alt="The Review of Economics and Statistics" width="56"></a> | **The Review of Economics and Statistics** (REStat) | [Review-of-Economics-and-Statistics-Skills/](Review-of-Economics-and-Statistics-Skills/) | Applied economics | 12 |
| <a href="European-Economic-Review-Skills/"><img src="assets/covers/european-economic-review.png" alt="European Economic Review" width="56"></a> | **European Economic Review** (EER) | [European-Economic-Review-Skills/](European-Economic-Review-Skills/) | Economics (general interest) | 12 |
| <a href="Journal-of-Economic-Literature-Skills/"><img src="assets/covers/journal-of-economic-literature.png" alt="Journal of Economic Literature" width="56"></a> | **Journal of Economic Literature** (JEL) | [Journal-of-Economic-Literature-Skills/](Journal-of-Economic-Literature-Skills/) | Economics surveys | 12 |
| <a href="Journal-of-Economic-Perspectives-Skills/"><img src="assets/covers/journal-of-economic-perspectives.png" alt="Journal of Economic Perspectives" width="56"></a> | **Journal of Economic Perspectives** (JEP) | [Journal-of-Economic-Perspectives-Skills/](Journal-of-Economic-Perspectives-Skills/) | Economics (non-technical) | 12 |
| <a href="Journal-of-Money-Credit-and-Banking-Skills/"><img src="assets/covers/journal-of-money-credit-and-banking.png" alt="Journal of Money, Credit and Banking" width="56"></a> | **Journal of Money, Credit and Banking** (JMCB) | [Journal-of-Money-Credit-and-Banking-Skills/](Journal-of-Money-Credit-and-Banking-Skills/) | Money & banking | 12 |
| <a href="Journal-of-Financial-Markets-Skills/"><img src="assets/covers/journal-of-financial-markets.png" alt="Journal of Financial Markets" width="56"></a> | **Journal of Financial Markets** (JFM) | [Journal-of-Financial-Markets-Skills/](Journal-of-Financial-Markets-Skills/) | Financial markets | 12 |
| <a href="Journal-of-International-Money-and-Finance-Skills/"><img src="assets/covers/journal-of-international-money-and-finance.png" alt="Journal of International Money and Finance" width="56"></a> | **Journal of International Money and Finance** (JIMF) | [Journal-of-International-Money-and-Finance-Skills/](Journal-of-International-Money-and-Finance-Skills/) | International finance | 12 |
| <a href="Financial-Management-Skills/"><img src="assets/covers/financial-management.png" alt="Financial Management" width="56"></a> | **Financial Management** (FM) | [Financial-Management-Skills/](Financial-Management-Skills/) | Financial management | 12 |
| <a href="Journal-of-Health-Economics-Skills/"><img src="assets/covers/journal-of-health-economics.png" alt="Journal of Health Economics" width="56"></a> | **Journal of Health Economics** (JHE) | [Journal-of-Health-Economics-Skills/](Journal-of-Health-Economics-Skills/) | Health economics | 12 |
| <a href="Journal-of-Urban-Economics-Skills/"><img src="assets/covers/journal-of-urban-economics.png" alt="Journal of Urban Economics" width="56"></a> | **Journal of Urban Economics** (JUE) | [Journal-of-Urban-Economics-Skills/](Journal-of-Urban-Economics-Skills/) | Urban economics | 12 |
| <a href="Journal-of-Environmental-Economics-and-Management-Skills/"><img src="assets/covers/journal-of-environmental-economics-and-management.png" alt="Journal of Environmental Economics and Management" width="56"></a> | **Journal of Environmental Economics and Management** (JEEM) | [Journal-of-Environmental-Economics-and-Management-Skills/](Journal-of-Environmental-Economics-and-Management-Skills/) | Environmental economics | 12 |
| <a href="Journal-of-Economic-Behavior-and-Organization-Skills/"><img src="assets/covers/journal-of-economic-behavior-and-organization.png" alt="Journal of Economic Behavior & Organization" width="56"></a> | **Journal of Economic Behavior & Organization** (JEBO) | [Journal-of-Economic-Behavior-and-Organization-Skills/](Journal-of-Economic-Behavior-and-Organization-Skills/) | Behavioral & org. economics | 12 |
| <a href="Journal-of-Law-and-Economics-Skills/"><img src="assets/covers/journal-of-law-and-economics.png" alt="The Journal of Law and Economics" width="56"></a> | **The Journal of Law and Economics** (JLE) | [Journal-of-Law-and-Economics-Skills/](Journal-of-Law-and-Economics-Skills/) | Law & economics | 12 |
| <a href="World-Development-Skills/"><img src="assets/covers/world-development.png" alt="World Development" width="56"></a> | **World Development** (WD) | [World-Development-Skills/](World-Development-Skills/) | Development studies | 12 |
| <a href="World-Bank-Economic-Review-Skills/"><img src="assets/covers/world-bank-economic-review.png" alt="The World Bank Economic Review" width="56"></a> | **The World Bank Economic Review** (WBER) | [World-Bank-Economic-Review-Skills/](World-Bank-Economic-Review-Skills/) | Development economics | 12 |
| <a href="Journal-of-Economic-Geography-Skills/"><img src="assets/covers/journal-of-economic-geography.png" alt="Journal of Economic Geography" width="56"></a> | **Journal of Economic Geography** (JEG) | [Journal-of-Economic-Geography-Skills/](Journal-of-Economic-Geography-Skills/) | Economic geography | 12 |
| <a href="Journal-of-Risk-and-Uncertainty-Skills/"><img src="assets/covers/journal-of-risk-and-uncertainty.png" alt="Journal of Risk and Uncertainty" width="56"></a> | **Journal of Risk and Uncertainty** (JRU) | [Journal-of-Risk-and-Uncertainty-Skills/](Journal-of-Risk-and-Uncertainty-Skills/) | Risk & uncertainty | 12 |
| <a href="Experimental-Economics-Skills/"><img src="assets/covers/experimental-economics.png" alt="Experimental Economics" width="56"></a> | **Experimental Economics** (Exp. Econ.) | [Experimental-Economics-Skills/](Experimental-Economics-Skills/) | Experimental economics | 12 |
| <a href="Journal-of-Management-Skills/"><img src="assets/covers/journal-of-management.png" alt="Journal of Management" width="56"></a> | **Journal of Management** (JOM) | [Journal-of-Management-Skills/](Journal-of-Management-Skills/) | Management | 12 |
| <a href="Journal-of-Management-Studies-Skills/"><img src="assets/covers/journal-of-management-studies.png" alt="Journal of Management Studies" width="56"></a> | **Journal of Management Studies** (JMS) | [Journal-of-Management-Studies-Skills/](Journal-of-Management-Studies-Skills/) | Management | 12 |
| <a href="Research-Policy-Skills/"><img src="assets/covers/research-policy.png" alt="Research Policy" width="56"></a> | **Research Policy** (RP) | [Research-Policy-Skills/](Research-Policy-Skills/) | Innovation studies | 12 |
| <a href="Organization-Studies-Skills/"><img src="assets/covers/organization-studies.png" alt="Organization Studies" width="56"></a> | **Organization Studies** (OS) | [Organization-Studies-Skills/](Organization-Studies-Skills/) | Organization studies | 12 |
| <a href="Academy-of-Management-Annals-Skills/"><img src="assets/covers/academy-of-management-annals.png" alt="Academy of Management Annals" width="56"></a> | **Academy of Management Annals** (AMA) | [Academy-of-Management-Annals-Skills/](Academy-of-Management-Annals-Skills/) | Management reviews | 12 |
| <a href="Review-of-Accounting-Studies-Skills/"><img src="assets/covers/review-of-accounting-studies.png" alt="Review of Accounting Studies" width="56"></a> | **Review of Accounting Studies** (RAST) | [Review-of-Accounting-Studies-Skills/](Review-of-Accounting-Studies-Skills/) | Accounting | 12 |
| <a href="Accounting-Organizations-and-Society-Skills/"><img src="assets/covers/accounting-organizations-and-society.png" alt="Accounting, Organizations and Society" width="56"></a> | **Accounting, Organizations and Society** (AOS) | [Accounting-Organizations-and-Society-Skills/](Accounting-Organizations-and-Society-Skills/) | Interdisciplinary accounting | 12 |
| <a href="Journal-of-the-Academy-of-Marketing-Science-Skills/"><img src="assets/covers/journal-of-the-academy-of-marketing-science.png" alt="Journal of the Academy of Marketing Science" width="56"></a> | **Journal of the Academy of Marketing Science** (JAMS) | [Journal-of-the-Academy-of-Marketing-Science-Skills/](Journal-of-the-Academy-of-Marketing-Science-Skills/) | Marketing | 12 |
| <a href="Journal-of-Consumer-Psychology-Skills/"><img src="assets/covers/journal-of-consumer-psychology.png" alt="Journal of Consumer Psychology" width="56"></a> | **Journal of Consumer Psychology** (JCP) | [Journal-of-Consumer-Psychology-Skills/](Journal-of-Consumer-Psychology-Skills/) | Consumer psychology | 12 |
| <a href="Journal-of-International-Marketing-Skills/"><img src="Journal-of-International-Marketing-Skills/assets/cover.svg" alt="Journal of International Marketing" width="56"></a> | **Journal of International Marketing** (JIM) | [Journal-of-International-Marketing-Skills/](Journal-of-International-Marketing-Skills/) | International marketing | 12 |
| <a href="Journal-of-Public-Policy-and-Marketing-Skills/"><img src="Journal-of-Public-Policy-and-Marketing-Skills/assets/cover.svg" alt="Journal of Public Policy &amp; Marketing" width="56"></a> | **Journal of Public Policy & Marketing** (JPP&M) | [Journal-of-Public-Policy-and-Marketing-Skills/](Journal-of-Public-Policy-and-Marketing-Skills/) | Marketing & public policy | 12 |
| <a href="Human-Resource-Management-Skills/"><img src="assets/covers/human-resource-management.png" alt="Human Resource Management" width="56"></a> | **Human Resource Management** (HRM) | [Human-Resource-Management-Skills/](Human-Resource-Management-Skills/) | Human resource management | 12 |
| <a href="Human-Relations-Skills/"><img src="assets/covers/human-relations.png" alt="Human Relations" width="56"></a> | **Human Relations** | [Human-Relations-Skills/](Human-Relations-Skills/) | Org. & management | 12 |
| <a href="Entrepreneurship-Theory-and-Practice-Skills/"><img src="assets/covers/entrepreneurship-theory-and-practice.png" alt="Entrepreneurship Theory and Practice" width="56"></a> | **Entrepreneurship Theory and Practice** (ETP) | [Entrepreneurship-Theory-and-Practice-Skills/](Entrepreneurship-Theory-and-Practice-Skills/) | Entrepreneurship | 12 |
| <a href="Journal-of-Management-Information-Systems-Skills/"><img src="assets/covers/journal-of-management-information-systems.png" alt="Journal of Management Information Systems" width="56"></a> | **Journal of Management Information Systems** (JMIS) | [Journal-of-Management-Information-Systems-Skills/](Journal-of-Management-Information-Systems-Skills/) | Information systems | 12 |
| <a href="Journal-of-the-Association-for-Information-Systems-Skills/"><img src="assets/covers/journal-of-the-association-for-information-systems.png" alt="Journal of the Association for Information Systems" width="56"></a> | **Journal of the Association for Information Systems** (JAIS) | [Journal-of-the-Association-for-Information-Systems-Skills/](Journal-of-the-Association-for-Information-Systems-Skills/) | Information systems | 12 |
| <a href="INFORMS-Journal-on-Computing-Skills/"><img src="assets/covers/informs-journal-on-computing.png" alt="INFORMS Journal on Computing" width="56"></a> | **INFORMS Journal on Computing** (IJOC) | [INFORMS-Journal-on-Computing-Skills/](INFORMS-Journal-on-Computing-Skills/) | Computing & OR | 12 |
| <a href="IMF-Economic-Review-Skills/"><img src="assets/covers/imf-economic-review.png" alt="IMF Economic Review" width="56"></a> | **IMF Economic Review** (IMFER) | [IMF-Economic-Review-Skills/](IMF-Economic-Review-Skills/) | International macro | 12 |
| <a href="Economic-Policy-Skills/"><img src="assets/covers/economic-policy.png" alt="Economic Policy" width="56"></a> | **Economic Policy** (EP) | [Economic-Policy-Skills/](Economic-Policy-Skills/) | Economic policy | 12 |
| <a href="Journal-of-Law-Economics-and-Organization-Skills/"><img src="assets/covers/journal-of-law-economics-and-organization.png" alt="Journal of Law, Economics, and Organization" width="56"></a> | **Journal of Law, Economics, and Organization** (JLEO) | [Journal-of-Law-Economics-and-Organization-Skills/](Journal-of-Law-Economics-and-Organization-Skills/) | Law, economics & organization | 12 |
| <a href="Annual-Review-of-Economics-Skills/"><img src="assets/covers/annual-review-of-economics.png" alt="Annual Review of Economics" width="56"></a> | **Annual Review of Economics** (ARE) | [Annual-Review-of-Economics-Skills/](Annual-Review-of-Economics-Skills/) | Economics reviews | 12 |
| <a href="Comparative-Political-Studies-Skills/"><img src="Comparative-Political-Studies-Skills/assets/cover.svg" alt="Comparative Political Studies" width="56"></a> | **Comparative Political Studies** (CPS) | [Comparative-Political-Studies-Skills/](Comparative-Political-Studies-Skills/) | Comparative politics | 12 |
| <a href="British-Journal-of-Political-Science-Skills/"><img src="British-Journal-of-Political-Science-Skills/assets/cover.svg" alt="British Journal of Political Science" width="56"></a> | **British Journal of Political Science** (BJPS) | [British-Journal-of-Political-Science-Skills/](British-Journal-of-Political-Science-Skills/) | Political science (general) | 12 |
| <a href="European-Sociological-Review-Skills/"><img src="European-Sociological-Review-Skills/assets/cover.svg" alt="European Sociological Review" width="56"></a> | **European Sociological Review** (ESR) | [European-Sociological-Review-Skills/](European-Sociological-Review-Skills/) | Sociology (quantitative) | 12 |
| <a href="Public-Administration-Review-Skills/"><img src="Public-Administration-Review-Skills/assets/cover.svg" alt="Public Administration Review" width="56"></a> | **Public Administration Review** (PAR) | [Public-Administration-Review-Skills/](Public-Administration-Review-Skills/) | Public administration | 12 |
| <a href="Journal-of-Public-Administration-Research-and-Theory-Skills/"><img src="Journal-of-Public-Administration-Research-and-Theory-Skills/assets/cover.svg" alt="Journal of Public Administration Research and Theory" width="56"></a> | **Journal of Public Administration Research and Theory** (JPART) | [Journal-of-Public-Administration-Research-and-Theory-Skills/](Journal-of-Public-Administration-Research-and-Theory-Skills/) | Public management theory | 12 |
| <a href="Journal-of-Policy-Analysis-and-Management-Skills/"><img src="Journal-of-Policy-Analysis-and-Management-Skills/assets/cover.svg" alt="Journal of Policy Analysis and Management" width="56"></a> | **Journal of Policy Analysis and Management** (JPAM) | [Journal-of-Policy-Analysis-and-Management-Skills/](Journal-of-Policy-Analysis-and-Management-Skills/) | Public policy analysis | 12 |
| <a href="Governance-Journal-Skills/"><img src="Governance-Journal-Skills/assets/cover.svg" alt="Governance" width="56"></a> | **Governance** | [Governance-Journal-Skills/](Governance-Journal-Skills/) | Governance & institutions | 12 |
| <a href="Population-and-Development-Review-Skills/"><img src="Population-and-Development-Review-Skills/assets/cover.svg" alt="Population and Development Review" width="56"></a> | **Population and Development Review** (PDR) | [Population-and-Development-Review-Skills/](Population-and-Development-Review-Skills/) | Demography & development | 12 |
| <a href="Communication-Research-Skills/"><img src="Communication-Research-Skills/assets/cover.svg" alt="Communication Research" width="56"></a> | **Communication Research** (CR) | [Communication-Research-Skills/](Communication-Research-Skills/) | Communication science | 12 |
| <a href="New-Media-and-Society-Skills/"><img src="New-Media-and-Society-Skills/assets/cover.svg" alt="New Media & Society" width="56"></a> | **New Media & Society** | [New-Media-and-Society-Skills/](New-Media-and-Society-Skills/) | Digital media & society | 12 |
| <a href="Annals-of-the-American-Association-of-Geographers-Skills/"><img src="Annals-of-the-American-Association-of-Geographers-Skills/assets/cover.svg" alt="Annals of the American Association of Geographers" width="56"></a> | **Annals of the American Association of Geographers** (Annals of the AAG) | [Annals-of-the-American-Association-of-Geographers-Skills/](Annals-of-the-American-Association-of-Geographers-Skills/) | Geography | 12 |
| <a href="American-Anthropologist-Skills/"><img src="American-Anthropologist-Skills/assets/cover.svg" alt="American Anthropologist" width="56"></a> | **American Anthropologist** (AA) | [American-Anthropologist-Skills/](American-Anthropologist-Skills/) | Anthropology | 12 |

### Social science · English top journals — breadth bundle

| Bundle | Pack | Coverage | Skills |
|--------|------|----------|-------:|
| **100 English econ/management roadmap journals** | [English-SocialScience-Journal-Skills/](English-SocialScience-Journal-Skills/) | one fit-and-house-style skill per journal + `en-journal-workflow` router | 101 |

This bundle covers the full English roadmap below: Economics 50 · Finance 13 · Management/Strategy/Org 15 · Marketing 6 · Accounting 6 · Operations & Information Systems 10. Like the Chinese breadth bundle, each profile is a venue-selection / re-framing tool that defers volatile facts (impact factors, fees, word limits) to a per-journal official-submission re-check.

<details open>
<summary><b>🖼️ Click to expand: all 100 English social-science journal covers</b> (grouped by discipline)</summary>

<!-- COVER-GALLERY:en-soc:START -->
<p align="center"><sub>📚 <b>All 100 English social-science journal covers</b> &mdash; grouped by discipline</sub></p>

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

### Social science · Humanities & broader social science — depth packs

Beyond business and economics, depth packs now extend to **sociology, political science & IR, psychology, communication, education, demography, law, anthropology, geography, and linguistics**, plus the humanities — **history, art, philosophy, literature, religion**. Each is a single-venue, end-to-end pack (~12 skills) encoding that journal's theoretical tradition, methodological preferences, formatting, and review culture — e.g. the theory-mechanism narrative of ASR/AJS, the formal-plus-causal-identification balance of APSR, the multi-study + preregistration norms of JPSP, the historiographic positioning of AHR, and MLA style at PMLA.

| Discipline | Venue | Pack | Skills |
|------------|-------|------|-------:|
| Sociology / criminology | American Sociological Review (ASR) | [American-Sociological-Review-Skills/](American-Sociological-Review-Skills/) | 12 |
| Sociology | American Journal of Sociology (AJS) | [American-Journal-of-Sociology-Skills/](American-Journal-of-Sociology-Skills/) | 12 |
| Sociology | Social Forces | [Social-Forces-Skills/](Social-Forces-Skills/) | 12 |
| Social psychology | Social Psychology Quarterly (SPQ) | [Social-Psychology-Quarterly-Skills/](Social-Psychology-Quarterly-Skills/) | 12 |
| Family sociology | Journal of Marriage and Family (JMF) | [Journal-of-Marriage-and-Family-Skills/](Journal-of-Marriage-and-Family-Skills/) | 12 |
| Criminology | Criminology | [Criminology-Skills/](Criminology-Skills/) | 12 |
| Demography | Demography | [Demography-Skills/](Demography-Skills/) | 12 |
| Political science | American Political Science Review (APSR) | [American-Political-Science-Review-Skills/](American-Political-Science-Review-Skills/) | 12 |
| Political science | American Journal of Political Science (AJPS) | [American-Journal-of-Political-Science-Skills/](American-Journal-of-Political-Science-Skills/) | 12 |
| Political science | The Journal of Politics (JOP) | [Journal-of-Politics-Skills/](Journal-of-Politics-Skills/) | 12 |
| International relations | World Politics | [World-Politics-Skills/](World-Politics-Skills/) | 12 |
| International relations | International Organization (IO) | [International-Organization-Skills/](International-Organization-Skills/) | 12 |
| Psychology | Journal of Personality and Social Psychology (JPSP) | [Journal-of-Personality-and-Social-Psychology-Skills/](Journal-of-Personality-and-Social-Psychology-Skills/) | 12 |
| Psychology | Psychological Bulletin | [Psychological-Bulletin-Skills/](Psychological-Bulletin-Skills/) | 12 |
| Psychology | Psychological Science | [Psychological-Science-Skills/](Psychological-Science-Skills/) | 12 |
| Communication | Journal of Communication | [Journal-of-Communication-Skills/](Journal-of-Communication-Skills/) | 12 |
| Public opinion / survey | Public Opinion Quarterly (POQ) | [Public-Opinion-Quarterly-Skills/](Public-Opinion-Quarterly-Skills/) | 12 |
| Education | American Educational Research Journal (AERJ) | [American-Educational-Research-Journal-Skills/](American-Educational-Research-Journal-Skills/) | 12 |
| History | The American Historical Review (AHR) | [American-Historical-Review-Skills/](American-Historical-Review-Skills/) | 12 |
| Art history | The Art Bulletin | [The-Art-Bulletin-Skills/](The-Art-Bulletin-Skills/) | 12 |
| Philosophy | Mind | [Mind-Skills/](Mind-Skills/) | 12 |
| Literature / language | PMLA | [PMLA-Skills/](PMLA-Skills/) | 12 |
| Linguistics | Language (Linguistic Society of America) | [Language-Linguistic-Society-Skills/](Language-Linguistic-Society-Skills/) | 12 |
| Geography | Progress in Human Geography (PiHG) | [Progress-in-Human-Geography-Skills/](Progress-in-Human-Geography-Skills/) | 12 |
| Critical theory | Critical Inquiry | [Critical-Inquiry-Skills/](Critical-Inquiry-Skills/) | 12 |
| Religion | Journal of the American Academy of Religion (JAAR) | [Journal-of-the-American-Academy-of-Religion-Skills/](Journal-of-the-American-Academy-of-Religion-Skills/) | 12 |
| Sociology | Annual Review of Sociology | [Annual-Review-of-Sociology-Skills/](Annual-Review-of-Sociology-Skills/) | 12 |
| Sociological methods | Sociological Methods & Research (SMR) | [Sociological-Methods-and-Research-Skills/](Sociological-Methods-and-Research-Skills/) | 12 |
| Sociological theory | Sociological Theory | [Sociological-Theory-Skills/](Sociological-Theory-Skills/) | 12 |
| Psychology | Psychological Review | [Psychological-Review-Skills/](Psychological-Review-Skills/) | 12 |
| Psychology | Perspectives on Psychological Science | [Perspectives-on-Psychological-Science-Skills/](Perspectives-on-Psychological-Science-Skills/) | 12 |
| Psychology | Annual Review of Psychology | [Annual-Review-of-Psychology-Skills/](Annual-Review-of-Psychology-Skills/) | 12 |
| Cognitive psychology | Cognitive Psychology | [Cognitive-Psychology-Skills/](Cognitive-Psychology-Skills/) | 12 |
| Developmental psychology | Developmental Psychology | [Developmental-Psychology-Skills/](Developmental-Psychology-Skills/) | 12 |
| Applied / organizational psychology | Journal of Applied Psychology | [Journal-of-Applied-Psychology-Skills/](Journal-of-Applied-Psychology-Skills/) | 12 |
| Educational psychology | Journal of Educational Psychology | [Journal-of-Educational-Psychology-Skills/](Journal-of-Educational-Psychology-Skills/) | 12 |
| Education | Review of Educational Research | [Review-of-Educational-Research-Skills/](Review-of-Educational-Research-Skills/) | 12 |
| Law | Harvard Law Review (HLR) | [Harvard-Law-Review-Skills/](Harvard-Law-Review-Skills/) | 12 |
| Law | The Yale Law Journal | [Yale-Law-Journal-Skills/](Yale-Law-Journal-Skills/) | 12 |
| Anthropology | Current Anthropology | [Current-Anthropology-Skills/](Current-Anthropology-Skills/) | 12 |

<details open>
<summary><b>🖼️ Click to expand: the 24 humanities & broader-social-science covers</b> (sociology · political science · psychology · communication · education · history · art · philosophy · literature · religion)</summary>

<p align="center"><sub>📚 24 humanities / broader-social-science flagship venues · one dedicated depth pack each</sub></p>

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

### Natural sciences · English top journals — depth packs

| Icon | Venue | Pack | Discipline | Skills |
|:----:|-------|------|------------|-------:|
| <a href="Science-Skills/"><img src="assets/covers/science.png" alt="Science (AAAS)" width="56"></a> | **Science** (AAAS) | [Science-Skills/](Science-Skills/) | Multidisciplinary (natural sciences) | 12 |
| <a href="Cell-Skills/"><img src="assets/covers/cell.png" alt="Cell (Cell Press)" width="56"></a> | **Cell** (Cell Press) | [Cell-Skills/](Cell-Skills/) | Life sciences / molecular biology | 12 |
| <a href="PNAS-Skills/"><img src="assets/covers/pnas.png" alt="PNAS" width="56"></a> | **PNAS** | [PNAS-Skills/](PNAS-Skills/) | Multidisciplinary (bio / phys / social) | 12 |
| <a href="PNAS-Nexus-Skills/"><img src="assets/covers/pnas-nexus.svg" alt="PNAS Nexus" width="56"></a> | **PNAS Nexus** (OUP, gold OA) | [PNAS-Nexus-Skills/](PNAS-Nexus-Skills/) | Multidisciplinary · cross-field (open access) | 12 |
| <a href="NEJM-Skills/"><img src="assets/covers/nejm.png" alt="NEJM — New England Journal of Medicine" width="56"></a> | **NEJM** New England Journal of Medicine | [NEJM-Skills/](NEJM-Skills/) | Clinical medicine | 12 |
| <a href="Lancet-Skills/"><img src="assets/covers/lancet.png" alt="The Lancet" width="56"></a> | **The Lancet** | [Lancet-Skills/](Lancet-Skills/) | Clinical medicine / global health | 12 |
| <a href="JAMA-Skills/"><img src="assets/covers/jama.png" alt="JAMA" width="56"></a> | **JAMA** (J. of the American Medical Association) | [JAMA-Skills/](JAMA-Skills/) | Clinical medicine | 12 |
| <a href="Cancer-Cell-Skills/"><img src="assets/covers/cancer-cell.png" alt="Cancer Cell" width="56"></a> | **Cancer Cell** (Cell Press) | [Cancer-Cell-Skills/](Cancer-Cell-Skills/) | Oncology / molecular biology | 12 |
| <a href="Physical-Review-Letters-Skills/"><img src="assets/covers/physical-review-letters.png" alt="Physical Review Letters" width="56"></a> | **Physical Review Letters** (PRL) | [Physical-Review-Letters-Skills/](Physical-Review-Letters-Skills/) | Physics (letters) | 12 |
| <a href="Journal-of-the-American-Chemical-Society-Skills/"><img src="assets/covers/journal-of-the-american-chemical-society.png" alt="Journal of the American Chemical Society" width="56"></a> | **J. of the American Chemical Society** (JACS) | [Journal-of-the-American-Chemical-Society-Skills/](Journal-of-the-American-Chemical-Society-Skills/) | Chemistry | 12 |
| <a href="Annals-of-Mathematics-Skills/"><img src="assets/covers/annals-of-mathematics.png" alt="Annals of Mathematics" width="56"></a> | **Annals of Mathematics** | [Annals-of-Mathematics-Skills/](Annals-of-Mathematics-Skills/) | Pure mathematics | 12 |
| <a href="Advanced-Materials-Skills/"><img src="Advanced-Materials-Skills/assets/cover.svg" alt="Advanced Materials" width="56"></a> | **Advanced Materials** (Adv. Mater.) | [Advanced-Materials-Skills/](Advanced-Materials-Skills/) | Materials science | 12 |
| <a href="Molecular-Cell-Skills/"><img src="Molecular-Cell-Skills/assets/cover.svg" alt="Molecular Cell" width="56"></a> | **Molecular Cell** (Cell Press) | [Molecular-Cell-Skills/](Molecular-Cell-Skills/) | Molecular biology (mechanism) | 12 |
| <a href="Nature-Geoscience-Skills/"><img src="Nature-Geoscience-Skills/assets/cover.svg" alt="Nature Geoscience" width="56"></a> | **Nature Geoscience** (Nat. Geosci.) | [Nature-Geoscience-Skills/](Nature-Geoscience-Skills/) | Earth science | 12 |
| <a href="Earth-and-Planetary-Science-Letters-Skills/"><img src="Earth-and-Planetary-Science-Letters-Skills/assets/cover.svg" alt="Earth and Planetary Science Letters" width="56"></a> | **Earth and Planetary Science Letters** (EPSL) | [Earth-and-Planetary-Science-Letters-Skills/](Earth-and-Planetary-Science-Letters-Skills/) | Earth & planetary science | 12 |

Each natural-science pack is opinionated by venue: Science encodes the one-sentence summary and broad-significance desk filter; Cell encodes STAR Methods + the Key Resources Table and the Highlights/eTOC/graphical-abstract trio; PNAS encodes the ≤120-word Significance Statement and the Direct/Contributed submission tracks; **PNAS Nexus (PNAS's gold open-access sibling, published by OUP) encodes an entirely different set: gold OA + APC + CC BY/CC BY-NC license choice, no Direct/Contributed track, the transfer route from PNAS, a 50–120-word Significance Statement, page-based length with article types (incl. Registered Reports), mandatory data/code deposition, and references that are format-neutral at submission**; NEJM and The Lancet encode trial registration, CONSORT/STROBE/PRISMA reporting, structured clinical abstracts, ICMJE ethics/disclosures, and (for The Lancet) the *Research in context* panel.

### Natural sciences · Environment / ecology / agriculture — depth packs

Single-venue depth packs (~12 skills each) for environmental science, conservation, and agricultural-systems researchers, encoding each journal's methodological red lines and data / reporting conventions — e.g. ES&T's environmental-relevance and analytical-method reproducibility, Conservation Biology's conservation-implications framing, Global Change Biology's cross-scale mechanistic evidence, and Field Crops Research's multi-site / multi-season field-trial design.

| Discipline | Venue | Pack | Skills |
|------------|-------|------|-------:|
| Environmental science & technology | Environmental Science & Technology (ES&T) | [Environmental-Science-and-Technology-Skills/](Environmental-Science-and-Technology-Skills/) | 12 |
| Conservation biology | Conservation Biology | [Conservation-Biology-Skills/](Conservation-Biology-Skills/) | 12 |
| Global-change ecology | Global Change Biology | [Global-Change-Biology-Skills/](Global-Change-Biology-Skills/) | 12 |
| Global environmental change | Global Environmental Change | [Global-Environmental-Change-Skills/](Global-Environmental-Change-Skills/) | 12 |
| Agricultural systems | Agricultural Systems | [Agricultural-Systems-Skills/](Agricultural-Systems-Skills/) | 12 |
| Crop science | Field Crops Research | [Field-Crops-Research-Skills/](Field-Crops-Research-Skills/) | 12 |

<details open>
<summary><b>🖼️ Click to expand: the 6 environment / ecology / agriculture covers</b></summary>

<p align="center"><sub>📚 6 environment / ecology / agriculture flagship venues · one dedicated depth pack each</sub></p>

<p align="center">
  <a href="Environmental-Science-and-Technology-Skills/"><img src="assets/covers/environmental-science-and-technology.png" alt="Environmental Science &amp; Technology" width="100"></a>
  <a href="Conservation-Biology-Skills/"><img src="assets/covers/conservation-biology.png" alt="Conservation Biology" width="100"></a>
  <a href="Global-Change-Biology-Skills/"><img src="assets/covers/global-change-biology.png" alt="Global Change Biology" width="100"></a>
  <a href="Global-Environmental-Change-Skills/"><img src="assets/covers/global-environmental-change.png" alt="Global Environmental Change" width="100"></a>
  <a href="Agricultural-Systems-Skills/"><img src="assets/covers/agricultural-systems.png" alt="Agricultural Systems" width="100"></a>
  <a href="Field-Crops-Research-Skills/"><img src="assets/covers/field-crops-research.png" alt="Field Crops Research" width="100"></a>
</p>

</details>

### Natural sciences · English top journals — breadth bundle

| Bundle | Pack | Coverage | Skills |
|--------|------|----------|-------:|
| **154 English natural-science / clinical / physical / formal-science journals** | [English-NaturalScience-Journal-Skills/](English-NaturalScience-Journal-Skills/) | one fit-and-house-style skill per journal + `en-natsci-journal-workflow` router | 155 |

This bundle is the natural-science sibling of the English social-science breadth bundle — the "other 100", now grown to 154: General & multidisciplinary 9 · Cell/molecular/genome biology 16 · Ecology/evolution/plant 12 · Immunology/microbiology/experimental medicine 4 · Open-access & genomics 3 · Neuroscience & behaviour 4 · Clinical general 9 · Clinical specialty 11 · Translational & cancer 5 · Physics 17 · Astronomy 7 · Chemistry 16 · Materials & energy 11 · Earth/environment/climate 14 · CS/AI/engineering 6 · Mathematics 10. Like the other breadth bundles, each profile defers volatile facts (impact factors, fees, word/figure limits) to a per-journal official-submission re-check, and for clinical venues to the applicable reporting guideline (CONSORT/PRISMA/STROBE/ARRIVE).

<details open>
<summary><b>🖼️ Click to expand: all 154 English natural-science journal covers</b> (grouped by discipline)</summary>

<!-- COVER-GALLERY:en-nat:START -->
<p align="center"><sub>📚 <b>All 154 English natural-science journal covers</b> &mdash; grouped by discipline</sub></p>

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

### Natural sciences · English top journals — third-party, curated

| Venue | Repository | Discipline | Status |
|-------|------------|------------|--------|
| **Nature** (academic writing + scientific figures) | [nature-skills](https://github.com/Yuan1z0825/nature-skills) | Natural sciences (Nature family) | upstream |
| **Nature-style manuscripts** (draft · revise · audit · resubmit) | [Nature-Paper-Skills](https://github.com/Boom5426/Nature-Paper-Skills) | Natural sciences (Nature family) | upstream |

### General research toolkits — third-party, curated

| Pack | Repository | Scope | Status |
|------|------------|-------|--------|
| **Claude Scholar** | [claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar) | Ideation → writing → publication (Claude Code / OpenCode / Codex) | upstream |
| **Codex/Claude Academic Skills** | [codex-claude-academic-skills](https://github.com/zLanqing/codex-claude-academic-skills) | Reading · writing · scientific computing | upstream |
| **Econ Writing Skill** | [econ-writing-skill](https://github.com/hanlulong/econ-writing-skill) | Economics paper writing distilled from 50+ authoritative guides (Claude Code / Codex) | upstream |
| **Econ Paper Review Skill** | [econ-paper-review-skill](https://github.com/hanlulong/econ-paper-review-skill) | AI referee report for economics papers: verified comments + revision plan (Claude Code / Codex) | upstream |
| **Econ Slides Skill** | [econ-slides-skill](https://github.com/hanlulong/econ-slides-skill) | Paper → Beamer talk + timed speaker script (Claude Code / Codex) | upstream |

<sub><b>Count methodology.</b> The homepage <b>4202</b> = every in-repository <code>SKILL.md</code>, spread across <b>303 packs</b>. All nine breadth bundles and the standalone depth packs are counted, so venues covered both ways (as a breadth profile and a depth pack) are counted in both forms. Reconciliation (three parts): <b>3523</b> (293 in-repo depth packs, single venue end-to-end, ~12 skills each) + <b>668</b> (9 breadth bundles: CN social science 103 + EN social science 101 + EN natural science 155 + engineering technology 41 + agriculture environment 31 + clinical medicine 31 + English humanities 37 + Chinese sport science 13 + CS conferences 156) + <b>11</b> (1 cross-journal toolkit, Research-Toolkit-Skills) = <b>4202</b>. AER and Nature-family third-party packs are listed as external links, not vendored, so they are no longer included in this repository's <code>SKILL.md</code> count. The figure is enforced in CI by <code>python3 tools/audit_repo.py</code>; the README and the actual file count are not allowed to drift.</sub>

---

## 🗂 Repository Layout

All installable packs in this repo are **in-repo folder packs** (authored and maintained here) and are aggregated by the root [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json). Add this marketplace once with `/plugin marketplace add`, then install any in-repo pack by name. AER and third-party packs such as the Nature family, claude-scholar, and codex-claude-academic-skills are listed as external links instead of vendored git submodules, so `/plugin marketplace add` no longer recurses into upstream submodules.

The root also includes **201 lightweight journal entry folders** for visual browsing: 100 Chinese roadmap journals in pinyin (`Jingji-Yanjiu/`, `Guanli-Shijie/`, …), 100 English econ/business journals (`American-Economic-Review/`, `Journal-of-Finance/`, …), and 1 standalone depth-pack entry. These folders contain only navigation READMEs; installable `SKILL.md` files remain in the canonical bundle paths below.

```text
awesome-journal-skills/
│   # Root-level journal entry folders (navigation aliases, no SKILL.md)
├── Jingji-Yanjiu/                 → 《经济研究》 root entry
├── Guanli-Shijie/                 → 《管理世界》 root entry
├── American-Economic-Review/      → American Economic Review root entry
├── Journal-of-Finance/            → Journal of Finance root entry
├── Xitong-Gongcheng-Xuebao/       → 《系统工程学报》 root entry
├── ...                            → 196 more root journal entry folders
│   # In-repo folder packs (first-party, authored / maintained here)
├── Economic-Research-Journal-Skills/      → 《经济研究》 (18 skills)
├── Journal-of-Management-World-Skills/    → 《管理世界》 (11 skills)
├── Social-Sciences-in-China-Skills/       → 《中国社会科学》 (11 skills)
├── China-Economic-Quarterly-Skills/       → 《经济学(季刊)》 (12 skills)
├── Journal-of-World-Economy-Skills/       → 《世界经济》 (12 skills)
├── Journal-of-Financial-Research-Skills/  → 《金融研究》 (12 skills)
├── China-Industrial-Economics-Skills/     → 《中国工业经济》 (13 skills)
├── Journal-of-Management-Sciences-in-China-Skills/  → 《管理科学学报》 (12 skills)
├── Journal-of-Systems-Engineering-Skills/           → 《系统工程学报》 (12 skills)
├── Nankai-Business-Review-Skills/         → 《南开管理评论》 (12 skills)
├── Accounting-Research-Skills/            → 《会计研究》 (13 skills)
├── Sociological-Studies-Skills/           → 《社会学研究》 (12 skills)
├── Journal-of-Quantitative-and-Technological-Economics-Skills/  → 《数量经济技术经济研究》 (13 skills)
├── China-Rural-Economy-Skills/            → 《中国农村经济》 (12 skills)
├── Journal-of-Finance-and-Economics-Skills/  → 《财经研究》 (12 skills)
├── Chinese-Public-Administration-Skills/  → 《中国行政管理》 (12 skills)
│   # English social-science depth packs (first-party, authored / maintained here)
├── Quarterly-Journal-of-Economics-Skills/ → Quarterly Journal of Economics (12 skills)
├── Journal-of-Political-Economy-Skills/   → Journal of Political Economy (12 skills)
├── Econometrica-Skills/                   → Econometrica (12 skills)
├── Review-of-Economic-Studies-Skills/     → Review of Economic Studies (12 skills)
├── Journal-of-Econometrics-Skills/        → Journal of Econometrics (12 skills)
├── Econometric-Theory-Skills/             → Econometric Theory (12 skills)
├── Quantitative-Economics-Skills/         → Quantitative Economics (12 skills)
├── Journal-of-Applied-Econometrics-Skills/  → Journal of Applied Econometrics (12 skills)
├── Journal-of-Business-and-Economic-Statistics-Skills/  → JBES (12 skills)
├── The-Econometrics-Journal-Skills/       → The Econometrics Journal (12 skills)
├── Review-of-Economic-Dynamics-Skills/    → Review of Economic Dynamics (12 skills)
├── Journal-of-Finance-Skills/             → The Journal of Finance (12 skills)
├── Journal-of-Financial-Economics-Skills/ → Journal of Financial Economics (12 skills)
├── Review-of-Financial-Studies-Skills/    → The Review of Financial Studies (12 skills)
├── Review-of-Finance-Skills/              → Review of Finance (12 skills)
├── Journal-of-Financial-and-Quantitative-Analysis-Skills/  → JFQA (12 skills)
├── Journal-of-Financial-Intermediation-Skills/  → Journal of Financial Intermediation (12 skills)
├── Journal-of-Corporate-Finance-Skills/   → Journal of Corporate Finance (12 skills)
├── Academy-of-Management-Journal-Skills/  → Academy of Management Journal (12 skills)
├── Academy-of-Management-Review-Skills/   → Academy of Management Review (12 skills)
├── Administrative-Science-Quarterly-Skills/  → Administrative Science Quarterly (12 skills)
├── Strategic-Management-Journal-Skills/   → Strategic Management Journal (12 skills)
├── Management-Science-Skills/             → Management Science (12 skills)
├── Operations-Research-Skills/            → Operations Research (12 skills)
├── Manufacturing-and-Service-Operations-Management-Skills/  → M&SOM (12 skills)
├── Journal-of-Operations-Management-Skills/  → Journal of Operations Management (12 skills)
├── Production-and-Operations-Management-Skills/  → Production and Operations Management (12 skills)
├── Journal-of-Marketing-Skills/           → Journal of Marketing (12 skills)
├── Journal-of-Marketing-Research-Skills/  → Journal of Marketing Research (12 skills)
├── Marketing-Science-Skills/              → Marketing Science (12 skills)
├── Journal-of-Consumer-Research-Skills/   → Journal of Consumer Research (12 skills)
├── MIS-Quarterly-Skills/                  → MIS Quarterly (12 skills)
├── Information-Systems-Research-Skills/   → Information Systems Research (12 skills)
├── The-Accounting-Review-Skills/          → The Accounting Review (12 skills)
├── Journal-of-Accounting-Research-Skills/ → Journal of Accounting Research (12 skills)
├── Journal-of-Accounting-and-Economics-Skills/  → Journal of Accounting and Economics (12 skills)
├── Contemporary-Accounting-Research-Skills/  → Contemporary Accounting Research (12 skills)
├── Organization-Science-Skills/           → Organization Science (12 skills)
├── Journal-of-International-Business-Studies-Skills/  → JIBS (12 skills)
├── Journal-of-Business-Venturing-Skills/  → Journal of Business Venturing (12 skills)
│   # Humanities & broader social-science depth packs (sociology / poli-sci / psych / demography / comms / history / art / philosophy / literature / religion)
├── American-Sociological-Review-Skills/   → American Sociological Review (12 skills)
├── American-Journal-of-Sociology-Skills/  → American Journal of Sociology (12 skills)
├── Social-Forces-Skills/                  → Social Forces (12 skills)
├── Social-Psychology-Quarterly-Skills/    → Social Psychology Quarterly (12 skills)
├── Journal-of-Marriage-and-Family-Skills/ → Journal of Marriage and Family (12 skills)
├── Criminology-Skills/                    → Criminology (12 skills)
├── Demography-Skills/                     → Demography (12 skills)
├── American-Political-Science-Review-Skills/ → American Political Science Review (12 skills)
├── American-Journal-of-Political-Science-Skills/ → American Journal of Political Science (12 skills)
├── Journal-of-Politics-Skills/            → The Journal of Politics (12 skills)
├── World-Politics-Skills/                 → World Politics (12 skills)
├── International-Organization-Skills/      → International Organization (12 skills)
├── Journal-of-Personality-and-Social-Psychology-Skills/ → JPSP (12 skills)
├── Psychological-Bulletin-Skills/         → Psychological Bulletin (12 skills)
├── Psychological-Science-Skills/          → Psychological Science (12 skills)
├── Journal-of-Communication-Skills/       → Journal of Communication (12 skills)
├── Public-Opinion-Quarterly-Skills/       → Public Opinion Quarterly (12 skills)
├── American-Educational-Research-Journal-Skills/ → American Educational Research Journal (12 skills)
├── American-Historical-Review-Skills/     → The American Historical Review (12 skills)
├── The-Art-Bulletin-Skills/               → The Art Bulletin (12 skills)
├── Mind-Skills/                           → Mind (philosophy) (12 skills)
├── PMLA-Skills/                           → PMLA (literature / language) (12 skills)
├── Critical-Inquiry-Skills/               → Critical Inquiry (12 skills)
├── Journal-of-the-American-Academy-of-Religion-Skills/ → JAAR (12 skills)
├── Chinese-SocialScience-Journal-Skills/  → CN breadth bundle, 102 journal profiles + router (103 skills)
├── Chinese-Sport-Science-Journal-Skills/  → CN sport-science breadth bundle, 12 journal profiles + router (13 skills)
├── English-SocialScience-Journal-Skills/  → EN econ/business breadth bundle, 100-journal fit skills + router (101 skills)
├── English-NaturalScience-Journal-Skills/ → EN natural-science breadth bundle, 154-journal fit skills + router (155 skills)
├── Engineering-Technology-Journal-Skills/ → EN engineering breadth bundle, 40-journal fit skills + router (41 skills)
├── Agriculture-Environment-Journal-Skills/ → EN agriculture/environment/earth breadth bundle, 30-journal fit skills + router (31 skills)
├── Clinical-Medicine-Journal-Skills/      → EN specialty clinical-medicine breadth bundle, 30-journal fit skills + router (31 skills)
├── English-Humanities-Journal-Skills/     → EN humanities breadth bundle, 36-journal fit skills + router (37 skills)
│   # CS/AI conference depth packs (first-party, authored / maintained here)
├── AAAI-Skills/                   → AAAI main technical track (12 skills)
├── AISTATS-Skills/                → AISTATS main conference (12 skills)
├── IJCAI-Skills/                  → IJCAI main track (12 skills)
├── NeurIPS-Skills/                → NeurIPS main track (12 skills)
├── ICML-Skills/                   → ICML main track (12 skills)
├── ICLR-Skills/                   → ICLR main conference (12 skills)
├── UAI-Skills/                    → UAI main conference (12 skills)
├── COLT-Skills/                   → COLT main conference (12 skills)
├── MLSys-Skills/                  → MLSys main conference (12 skills)
├── KDD-Skills/                    → KDD main conference (12 skills)
├── The-Web-Conference-Skills/     → The Web Conference main tracks (12 skills)
├── WSDM-Skills/                   → WSDM main conference (12 skills)
├── SIGIR-Skills/                  → SIGIR main conference (12 skills)
├── CVPR-Skills/                   → CVPR main conference (12 skills)
├── ICCV-Skills/                   → ICCV main conference (12 skills)
├── ACL-Skills/                    → ACL main conference (12 skills)
├── EMNLP-Skills/                  → EMNLP main conference (12 skills)
├── ICRA-Skills/                   → ICRA main conference (12 skills)
├── CHI-Skills/                    → CHI main conference (12 skills)
├── SOSP-Skills/                   → SOSP main conference (12 skills)
├── OSDI-Skills/                   → OSDI main conference (12 skills)
├── IEEE-SP-Skills/                → IEEE S&P main conference (12 skills)
├── ACM-CCS-Skills/                → ACM CCS main conference (12 skills)
├── ICSE-Skills/                   → ICSE main conference (12 skills)
├── NAACL-Skills/                  → NAACL main conference (12 skills)
├── ECCV-Skills/                   → ECCV main conference (12 skills)
├── PLDI-Skills/                   → PLDI main conference (12 skills)
├── SIGMOD-Skills/                 → SIGMOD main conference (12 skills)
├── STOC-Skills/                   → STOC main conference (12 skills)
├── NSDI-Skills/                   → NSDI main conference (12 skills)
├── USENIX-Security-Skills/        → USENIX Security main conference (12 skills)
├── NDSS-Skills/                   → NDSS main conference (12 skills)
├── FOCS-Skills/                   → FOCS main conference (12 skills)
├── SODA-Skills/                   → SODA main conference (12 skills)
├── POPL-Skills/                   → POPL main conference (12 skills)
├── OOPSLA-Skills/                 → OOPSLA / SPLASH (12 skills)
├── VLDB-Skills/                   → VLDB / PVLDB (12 skills)
├── CIKM-Skills/                   → CIKM main conference (12 skills)
├── EuroSys-Skills/                → EuroSys main conference (12 skills)
├── ASPLOS-Skills/                 → ASPLOS main conference (12 skills)
├── UIST-Skills/                   → UIST main conference (12 skills)
├── CSCW-Skills/                   → CSCW / PACMHCI (12 skills)
├── ISCA-Skills/                   → ISCA main conference (12 skills)
├── MICRO-Skills/                  → MICRO main conference (12 skills)
├── RSS-Skills/                    → RSS main conference (12 skills)
├── CoRL-Skills/                   → CoRL main conference (12 skills)
├── INTERSPEECH-Skills/            → INTERSPEECH main conference (12 skills)
├── COLM-Skills/                   → COLM main conference (12 skills)
├── HPCA-Skills/                   → HPCA main conference (12 skills)
├── IROS-Skills/                   → IROS main conference (12 skills)
├── ICDE-Skills/                   → ICDE main conference (12 skills)
├── ICDM-Skills/                   → ICDM main conference (12 skills)
├── RecSys-Skills/                 → RecSys main conference (12 skills)
├── MobiCom-Skills/                → MobiCom main conference (12 skills)
├── ACM-MM-Skills/                 → ACM MM main conference (12 skills)
├── ICASSP-Skills/                 → ICASSP main conference (12 skills)
├── SIGCOMM-Skills/                → SIGCOMM main conference (12 skills)
├── EACL-Skills/                   → EACL main conference (12 skills)
├── AAMAS-Skills/                  → AAMAS main conference (12 skills)
├── WACV-Skills/                   → WACV main conference (12 skills)
├── MobiSys-Skills/                → MobiSys main conference (12 skills)
├── SenSys-Skills/                 → SenSys main conference (12 skills)
├── ISSTA-Skills/                  → ISSTA main conference (12 skills)
├── FSE-Skills/                    → ESEC/FSE main conference (12 skills)
├── ASE-Skills/                    → ASE main conference (12 skills)
├── ICSME-Skills/                  → ICSME main conference (12 skills)
├── PODS-Skills/                   → PODS main conference (12 skills)
├── CoNEXT-Skills/                 → CoNEXT main conference (12 skills)
├── IMC-Skills/                    → IMC main conference (12 skills)
├── IPSN-Skills/                   → IPSN main conference (12 skills)
├── VIS-Skills/                    → IEEE VIS main conference (12 skills)
├── ECAI-Skills/                   → ECAI main conference (12 skills)
├── ATC-Skills/                    → USENIX/ACM SIGOPS ATC main conference (12 skills)
├── FAST-Skills/                   → USENIX FAST main conference (12 skills)
├── PPoPP-Skills/                  → PPoPP main conference (12 skills)
├── CAV-Skills/                    → CAV main conference (12 skills)
├── ICALP-Skills/                  → ICALP main conference (12 skills)
├── PODC-Skills/                   → PODC main conference (12 skills)
├── SIGMETRICS-Skills/             → SIGMETRICS main conference (12 skills)
├── PerCom-Skills/                 → PerCom main conference (12 skills)
├── SIGGRAPH-Skills/               → SIGGRAPH main conference (12 skills)
├── INFOCOM-Skills/                → INFOCOM main conference (12 skills)
├── ITCS-Skills/                   → ITCS main conference (12 skills)
├── HRI-Skills/                    → HRI main conference (12 skills)
├── SoCC-Skills/                   → ACM SoCC main conference (12 skills)
├── DAC-Skills/                    → DAC main conference (12 skills)
├── EDBT-Skills/                   → EDBT main conference (12 skills)
├── TACAS-Skills/                  → TACAS main conference (12 skills)
├── FAccT-Skills/                  → FAccT main conference (12 skills)
├── ICDT-Skills/                   → ICDT main conference (12 skills)
│   # Computer-science Chinese-journal depth packs (first-party)
├── Chinese-Journal-of-Computers-Skills/ → Chinese Journal of Computers (CJC) (12 skills)
├── Journal-of-Software-Skills/    → Journal of Software (JOS) (12 skills)
├── Journal-of-Computer-Research-and-Development-Skills/ → Journal of Computer Research and Development (JCRD) (12 skills)
├── Acta-Automatica-Sinica-Skills/ → Acta Automatica Sinica (AAS) (12 skills)
├── Scientia-Sinica-Informationis-Skills/ → Scientia Sinica Informationis (SSI) (12 skills)
├── Acta-Electronica-Sinica-Skills/ → Acta Electronica Sinica (AES) (12 skills)
├── Pattern-Recognition-and-Artificial-Intelligence-Skills/ → Pattern Recognition and AI (PR&AI) (12 skills)
├── Journal-of-CAD-and-Computer-Graphics-Skills/ → J. of CAD & Computer Graphics (JCAD&CG) (12 skills)
├── Journal-on-Communications-Skills/ → Journal on Communications (JOC) (12 skills)
├── Computer-Science-Journal-Skills/ → Computer Science journal (JSJKX) (12 skills)
│   # Natural-science & clinical depth packs (first-party, authored / maintained here)
├── Science-Skills/                → Science (AAAS) (12 skills)
├── Cell-Skills/                   → Cell (Cell Press) (12 skills)
├── PNAS-Skills/                   → PNAS (12 skills)
├── PNAS-Nexus-Skills/             → PNAS Nexus (gold-OA sibling) (12 skills)
├── NEJM-Skills/                   → New England Journal of Medicine (12 skills)
├── Lancet-Skills/                 → The Lancet (12 skills)
├── JAMA-Skills/                   → JAMA (12 skills)
├── Cancer-Cell-Skills/            → Cancer Cell (12 skills)
├── Physical-Review-Letters-Skills/  → Physical Review Letters (12 skills)
├── Journal-of-the-American-Chemical-Society-Skills/  → JACS (12 skills)
├── Annals-of-Mathematics-Skills/  → Annals of Mathematics (12 skills)
│   # Environment / ecology / agriculture depth packs (first-party, authored / maintained here)
├── Environmental-Science-and-Technology-Skills/ → Environmental Science & Technology (12 skills)
├── Conservation-Biology-Skills/   → Conservation Biology (12 skills)
├── Global-Change-Biology-Skills/  → Global Change Biology (12 skills)
├── Global-Environmental-Change-Skills/ → Global Environmental Change (12 skills)
├── Agricultural-Systems-Skills/   → Agricultural Systems (12 skills)
├── Field-Crops-Research-Skills/   → Field Crops Research (12 skills)
│   # Root marketplace manifest (aggregates all 300 in-repo packs)
└── .claude-plugin/marketplace.json
```

Clone this repository normally; it has no git submodules:

```bash
git clone https://github.com/brycewang-stanford/awesome-journal-skills.git
cd awesome-journal-skills
```

---

## 🧪 Executed Empirical Showcase (Real Run Evidence)

The "automated empirical research" claim in this repository has a verifiable evidence layer: [`showcase/`](showcase/README.md) contains five **actually executed** end-to-end empirical cases (research question → design identification → estimation → robustness audit → paper-grade conclusion). Every number is quoted **verbatim** from real StatsPAI MCP tool calls, with the full call log and robustness checks attached. The five cases cover all five design families of the shared execution playbook ([`shared-resources/empirical-methods/execution-with-mcp.md`](shared-resources/empirical-methods/execution-with-mcp.md)) — they show users the real pipeline and give skill authors an acceptance benchmark.

| Design | Case | Headline result |
|---|---|---|
| Synthetic control (SCM) | [California Prop 99 tobacco law](showcase/scm-california-prop99/README.md) | ATT −18.19 (placebo p=0.026) |
| Staggered DiD (CS-DiD) | [Castle Doctrine laws & homicide](showcase/did-castle-doctrine/README.md) | ATT +0.110 (p=0.004, Honest-DiD robust) |
| Instrumental variables (IV) | [Card 1995 college proximity & returns to schooling](showcase/iv-card-college-proximity/README.md) | 0.132, with AR/CLR/tF weak-IV panel |
| Regression discontinuity (RDD) | [Close elections & legislator voting](showcase/rdd-close-elections/README.md) | RD effect 43.85 ADA points (density test p=0.72) |
| Double machine learning (DML) | [DML returns to schooling](showcase/dml-returns-to-schooling/README.md) | 0.074 (flexible-controls benchmark) |

**Use your own data.** All five cases were run with [StatsPAI](https://github.com/brycewang-stanford/StatsPAI), available through `pip install statspai`. DiD, IV, RD, synthetic control and DML each have [one page with runnable code](https://brycewang-stanford.github.io/StatsPAI/tasks/), or you can [let an agent run it](#statspai).

**Pre-submission polishing has an evidence layer too** (2026-11-23, extended 2026-12-28):
- [Seeded-defect benchmark](showcase/presubmission-benchmark/RESULTS.md): across six venue families, the deterministic preflight catches 45/47 mechanical defects with zero false alarms on six synthetic clean controls (on 12 unseen real preprints, 3 of its 45 FAILs were false; over 48 further runs on 2026-12-28, 113 of 116 FAILs were true). The referee panel keeps 23/24 planted substantive flaws as major concerns and catches both of preflight's known blind spots.
- [Real-preprint end-to-end run](showcase/presubmission-real-preprint/README.md): arXiv:2611.21070 run through the full pipeline against AER: Insights, with every preflight problem the run exposed fixed in this release.

---

## 🚀 How to Use

### Option A — Claude Code Plugin (recommended)

Recommended: add this repository as a marketplace, then install any in-repo pack. Pack names are listed in each depth pack or breadth bundle page.

```bash
# Add this repository once
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
/plugin install qje-skills                    # QJE depth pack example
/plugin install english-natsci-journal-skills # English natural-science breadth bundle example
/reload-plugins
```

You can still add standalone repositories directly when a pack is maintained outside this index:

```bash
# AER standalone repository
/plugin marketplace add https://github.com/brycewang-stanford/AER-skills
/plugin install aer-skills

# Management World / Economic Research live in this repository's marketplace (added above)
/plugin install management-world-skills
/plugin install economic-research-skills

/reload-plugins
```

### Option B — Manual Copy

```bash
git clone https://github.com/brycewang-stanford/AER-skills.git
git clone https://github.com/brycewang-stanford/awesome-journal-skills.git

mkdir -p ~/.claude/skills
cp -R AER-skills/skills/aer-* ~/.claude/skills/
cp -R awesome-journal-skills/Journal-of-Management-World-Skills/skills/mw-* ~/.claude/skills/
cp -R awesome-journal-skills/Economic-Research-Journal-Skills/skills/er-* ~/.claude/skills/
```

### First Prompt

```
Use aer-workflow (or mw-workflow / er-workflow) to tell me which skill I should
use next for my manuscript targeted at <journal>.
```

---

## 🧩 Pack-Selection Cheat Sheet

| Your manuscript looks like…                            | Use this pack                |
|--------------------------------------------------------|------------------------------|
| Causal-identification empirical paper aimed at top-5 econ | `AER-skills`                |
| AI / ML / CS conference paper needing venue routing    | `Computer-Science-Conference-Skills` |
| China-context empirical paper with policy actionability   | `management-world-skills`   |
| China-context paper with theoretical grounding            | `Economic-Research-Journal-Skills`  |
| Regressions to rerun, robustness checks to add, or tables to export | [StatsPAI plugin](#statspai) |

---

## 🗺 Roadmap

**Status:** the nine breadth bundles are fully shipped (including the AI-first CS conference bundle, the engineering-technology bundle, the agriculture-environment bundle, the clinical-medicine bundle, the English-humanities bundle, and the Chinese sport-science bundle); depth packs now extend beyond business & economics into **humanities & broader social science** (52 flagship venues across sociology, anthropology, law, geography, political science, public administration, psychology, education, demography, communication, linguistics, history, art, philosophy, literature, religion) and **environment / ecology / agriculture** (6 venues), the remaining flagship marketing & accounting venues (JIM · JPP&M · AOS), and a further batch of discipline flagships — natural science (Advanced Materials · Nature Geoscience · Molecular Cell · Earth and Planetary Science Letters), and Chinese key journals (Finance & Trade Economics · Chinese Journal of Management Science · Journal of Systems Engineering), with the geography review journal Progress in Human Geography rebuilt to the standard depth-pack spec, for a repo-wide total of **303 packs / 4202 skills**. The Roadmap now tracks the next tier of expansion.

### ✅ Shipped

- **Nine breadth bundles** — one fit-and-house-style ("venue selection + house style") skill per venue:
  - [Computer-Science-Conference-Skills](Computer-Science-Conference-Skills/) — 155 computer-science conference profiles + `cs-ai-conference-workflow`, starting with NeurIPS / ICML / ICLR / AAAI / IJCAI
  - [Chinese-SocialScience-Journal-Skills](Chinese-SocialScience-Journal-Skills/) — 102 Chinese social-science journal profiles
  - [English-SocialScience-Journal-Skills](English-SocialScience-Journal-Skills/) — 100 English econ / finance / management / accounting / marketing / OM / IS journals
  - [English-NaturalScience-Journal-Skills](English-NaturalScience-Journal-Skills/) — 154 English natural-science / clinical / physical / formal-science journals
  - [Engineering-Technology-Journal-Skills](Engineering-Technology-Journal-Skills/) — 40 English engineering and technology journals
  - [Agriculture-Environment-Journal-Skills](Agriculture-Environment-Journal-Skills/) — 30 English agriculture, environment and earth-science journals
  - [Clinical-Medicine-Journal-Skills](Clinical-Medicine-Journal-Skills/) — 30 English specialty clinical-medicine journals
  - [English-Humanities-Journal-Skills](English-Humanities-Journal-Skills/) — 36 English humanities journals
  - [Chinese-Sport-Science-Journal-Skills](Chinese-Sport-Science-Journal-Skills/) — 12 Chinese sport-science (体育学) journals
- **Per-journal cover wall** for breadth journals, always-expanded cover galleries in both READMEs, and 201 lightweight root entry folders for repo-front browsing.
- **Full end-to-end depth packs (~12 steps)** — 293 first-party venue packs across the full discipline map (AER and Nature are listed as external third-party resources):
  - **English economics:** AER (external listing) · AER: Insights · AEJ Applied Economics · AEJ Economic Policy · AEJ Macroeconomics · AEJ Microeconomics · JEEA · IER · The Economic Journal · European Economic Review · Journal of Economic Literature · Journal of Economic Perspectives · Review of Economics and Statistics · QJE · JPE · Econometrica · REStud · Journal of Development Economics · Journal of Public Economics · Journal of Labor Economics · Journal of International Economics · Journal of Monetary Economics · JMCB · IMF Economic Review · Economic Policy · RAND Journal of Economics · Journal of Econometrics · Econometric Theory · Quantitative Economics · Journal of Applied Econometrics · JBES · The Econometrics Journal · Review of Economic Dynamics · Journal of Economic Growth · Journal of Economic Theory · Games and Economic Behavior · Journal of Human Resources · Journal of Health Economics · Journal of Urban Economics · JEEM · JEBO · Journal of Law and Economics · JLEO · World Development · World Bank Economic Review · Journal of Economic Geography · Journal of Risk and Uncertainty · Experimental Economics · Annual Review of Economics
  - **English finance:** Journal of Finance · Journal of Financial Economics · Review of Financial Studies · Review of Finance · JFQA · JFI · Journal of Corporate Finance · Journal of Banking & Finance · Journal of Financial Markets · Journal of International Money and Finance · Financial Management · Mathematical Finance
  - **English management / OM / IS:** AMJ · AMR · Academy of Management Annals · ASQ · SMJ · Organization Science · Organization Studies · Journal of Management · Journal of Management Studies · Human Relations · Human Resource Management · ETP · Research Policy · JIBS · JBV · Management Science · Operations Research · INFORMS Journal on Computing · M&SOM · JOM · POM · MISQ · ISR · JMIS · JAIS
  - **English marketing / consumer research:** JM · JMR · JAMS · Marketing Science · JCR · Journal of Consumer Psychology · Journal of International Marketing · Journal of Public Policy & Marketing
  - **English accounting:** TAR · JAR · JAE · CAR · Review of Accounting Studies · Accounting, Organizations and Society
  - **English natural science:** Science · Cell · PNAS · NEJM · The Lancet · JAMA · Cancer Cell · Physical Review Letters · JACS · Annals of Mathematics · PNAS Nexus · Advanced Materials · Nature Geoscience · Molecular Cell · Earth and Planetary Science Letters (plus Nature as a curated pack)
  - **English environment / ecology / agriculture:** Environmental Science & Technology · Conservation Biology · Global Change Biology · Global Environmental Change · Agricultural Systems · Field Crops Research
  - **Humanities & broader social science (52):** Sociology ASR · AJS · Social Forces · SPQ · JMF · Annual Review of Sociology · European Sociological Review · Sociological Methods & Research · Sociological Theory · Criminology; Demography Demography · Population and Development Review; Political science / IR APSR · AJPS · JOP · British Journal of Political Science · Comparative Political Studies · World Politics · International Organization; Public administration / policy PAR · JPART · Governance · JPAM; Psychology JPSP · Psychological Bulletin · Psychological Science · Psychological Review · Perspectives on Psychological Science · Annual Review of Psychology · Cognitive Psychology · Developmental Psychology · Journal of Applied Psychology · Journal of Educational Psychology; Communication / opinion Journal of Communication · Communication Research · New Media & Society · POQ; Education AERJ · Review of Educational Research; Law Harvard Law Review · Yale Law Journal; Anthropology American Anthropologist · Current Anthropology; Geography Progress in Human Geography · Annals of the AAG; Linguistics Language; Humanities The American Historical Review · The Art Bulletin · Mind · PMLA · Critical Inquiry · JAAR
  - **CS/AI conferences:** NeurIPS · ICML · ICLR · AAAI · IJCAI · AISTATS · UAI · COLT · MLSys · KDD · The Web Conference · WSDM · SIGIR · CVPR · ICCV · ACL · EMNLP · ICRA · CHI · SOSP · OSDI · IEEE S&P · ACM CCS · ICSE · NAACL · ECCV · PLDI · SIGMOD · STOC · NSDI · USENIX Security · NDSS · FOCS · SODA · POPL · OOPSLA · VLDB · CIKM · EuroSys · ASPLOS · UIST · CSCW · ISCA · MICRO · RSS · CoRL · INTERSPEECH · COLM · HPCA · IROS · ICDE · ICDM · RecSys · MobiCom · ACM MM · ICASSP · SIGCOMM · EACL · AAMAS · WACV · MobiSys · SenSys · ISSTA · FSE · ASE · PODS · CoNEXT · IMC · IPSN · VIS · ICSME · ECAI · ATC · FAST · PPoPP · CAV · ICALP · PODC · SIGMETRICS · PerCom · SIGGRAPH · INFOCOM · ITCS · HRI · SoCC · DAC · EDBT · TACAS · FAccT · ICDT
  - **Chinese flagships (31):** 经济研究 · 经济学（季刊）· 中国工业经济 · 世界经济 · 金融研究 · 数量经济技术经济研究 · 管理世界 · 管理科学学报 · 南开管理评论 · 会计研究 · 中国社会科学 · 社会学研究 · 中国农村经济 · 财经研究 · 中国行政管理 · 财贸经济 · 中国管理科学 · 系统工程学报 · 统计研究 · 计量经济学报 · 情报学报 · 计算机学报 · 软件学报 · 计算机研究与发展 · 自动化学报 · 中国科学：信息科学 · 电子学报 · 模式识别与人工智能 · 计算机辅助设计与图形学学报 · 通信学报 · 计算机科学

### 🚧 Pending — next expansion

The previous roadmap's prioritized depth-pack candidates, the first wave of humanities / broader-social-science / environment / agriculture expansion, and the remaining English marketing & accounting depth packs (JPP&M / JIM / Accounting, Organizations and Society) have all shipped. Open candidates for the next tier:
- **More subject-flagship natural science** beyond the current set (additional Cell Press / Nature Portfolio sub-journals; discipline leaders in earth science and materials).
- **More humanities & broader-social-science flagships** beyond the current 52 (representative venues in law, anthropology, geography, linguistics, and more).
- **More Chinese flagships** beyond the current 31 (additional CSSCI / FMS high-quality venues, by demand).

Open an issue to upvote a venue for depth-pack treatment, or PR to add one.

Sources: [RePEc / IDEAS aggregate ranking](https://ideas.repec.org/top/top.journals.all.html) (econ), [FT50](https://libguides.mcmaster.ca/ft-top50) (April 2026 revision) + [UTD24](https://jsom.utdallas.edu/the-utd-top-100-business-school-research-rankings/list-of-journals) + [ABS AJG 2024](https://charteredabs.org/academic-journal-guide/academic-journal-guide-2024) (business); [CSSCI 2025–2026 来源期刊目录 (library reprint)](https://lib.sdx.js.cn/col/col2622/index.html) + [FMS 高质量期刊 2025 版](https://www.fms-journal.net/news/2720) (中文).

### Covered venues — all shipped as breadth profiles

<details open>
<summary><b>English — 100 econ &amp; management journals</b> &mdash; click to expand</summary>

#### Economics (50)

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

#### Finance (13)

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

#### Management / Strategy / Organization (15)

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

#### Marketing & Consumer (6)

1. Journal of Marketing (JM)
2. Journal of Marketing Research (JMR)
3. Marketing Science
4. Journal of Consumer Research (JCR)
5. Journal of Consumer Psychology (JCP)
6. Journal of the Academy of Marketing Science (JAMS)

#### Accounting (6)

1. The Accounting Review (TAR)
2. Journal of Accounting Research (JAR)
3. Journal of Accounting and Economics (JAE)
4. Review of Accounting Studies (RAST)
5. Contemporary Accounting Research (CAR)
6. Accounting, Organizations and Society (AOS)

#### Operations Management & Information Systems (10)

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
<summary><b>English — 154 natural-science / clinical / physical / formal-science journals</b> &mdash; click to expand</summary>

#### General science (9)

1. Nature
2. Science
3. Proceedings of the National Academy of Sciences (PNAS)
4. Science Advances
5. Nature Communications
6. National Science Review
7. The Innovation
8. Science Signaling
9. Nature Reviews Methods Primers

#### Life sciences (17)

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

#### Ecology & evolution (10)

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

#### Immunology & microbiology (6)

1. Immunity
2. Nature Immunology
3. Nature Microbiology
4. Cell Host & Microbe
5. Journal of Experimental Medicine
6. Science Immunology

#### Neuroscience & behaviour (5)

1. Neuron
2. Nature Neuroscience
3. Trends in Cognitive Sciences
4. Molecular Psychiatry
5. Nature Human Behaviour

#### Clinical medicine (21)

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

#### Oncology (5)

1. Cancer Cell
2. Cancer Discovery
3. Journal of Clinical Oncology (JCO)
4. CA: A Cancer Journal for Clinicians
5. The Lancet Oncology

#### Physics (17)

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

#### Astronomy & astrophysics (7)

1. The Astrophysical Journal (ApJ)
2. Monthly Notices of the Royal Astronomical Society (MNRAS)
3. Nature Astronomy
4. Astronomy & Astrophysics (A&A)
5. The Astronomical Journal (AJ)
6. The Astrophysical Journal Letters (ApJL)
7. Annual Review of Astronomy and Astrophysics (ARA&A)

#### Chemistry (15)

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

#### Materials & energy (12)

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

#### Earth & environment (14)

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

#### Computer science & AI (6)

1. IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI)
2. Journal of Machine Learning Research (JMLR)
3. Nature Machine Intelligence
4. Science Robotics
5. Journal of the ACM (JACM)
6. SIAM Journal on Computing (SICOMP)

#### Mathematics (10)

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
<summary><b>Chinese — 102 social-science journal profiles</b> &mdash; click to expand</summary>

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

## 🤝 Contributing

Each pack lives in its own repository. To contribute to a pack, open a PR on that pack's repo. To propose a new pack, open an issue here.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the multi-agent workflow and verification checks.
For the monthly quality-uplift lane and score/source/clone/root-card report stack, see [tools/README.md](tools/README.md).

Before opening a PR that changes root navigation, manifests, or pack metadata, run:

```bash
python3 tools/run_checks.py
```

The same hard checks run in GitHub Actions. They check the canonical skill count, curated-pack count, 201 root journal entries and their canonical skill targets, pack README / license presence, Chinese depth-pack source maps, plugin / marketplace drift, `SKILL.md` frontmatter, local README links, Python tool syntax, whitespace, and severe skill clones. CI reports clone pairs from `tools/clone_audit.py --threshold 0.75` and fails only at `--fail-threshold 0.90`.

Quality bar for inclusion in this index:

1. Opinionated by venue (not generic)
2. Bilingual zh-CN / en README (for China-relevant venues)
3. At least one `*-workflow` router skill
4. Plugin manifests (`.claude-plugin/plugin.json` + `marketplace.json`)
5. MIT-licensed

---

## 🔗 Related Projects

Broader-scope agent skill collections (complementary to this journal-specific index):

- [Auto-Empirical-Research-Skills](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills) — curated 23,000+ agent skills across 8 social-science disciplines (maintained by the Stanford REAP × StatsPAI team).
- [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) — generic research → write → review → revise → finalize skill pipeline for Claude Code.

Listed as external resources, no longer vendored into this repository:

- [nature-skills](https://github.com/Yuan1z0825/nature-skills)
- [Nature-Paper-Skills](https://github.com/Boom5426/Nature-Paper-Skills)
- [claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar)
- [codex-claude-academic-skills](https://github.com/zLanqing/codex-claude-academic-skills)

Generic scientific-writing skill packs (different scope — not journal-specific, listed for reference):

- [paper-writer-skill](https://github.com/kgraph57/paper-writer-skill) — full-pipeline academic paper writing (IMRAD, literature management, quality checklists).
- [academic-paper-skills](https://github.com/lishix520/academic-paper-skills) — strategist (planning) + composer (writing) skills with quality checkpoints.
- [Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) — ML/CV/NLP paper writing, adapted from Prof. Peng Sida's open notes.
- [academic-writing-agents](https://github.com/andrehuang/academic-writing-agents) — multi-agent orchestrator with specialist agents for review, research, drafting, polishing.
- [claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer) / [scientific-agent-skills](https://github.com/k-dense-ai/scientific-agent-skills) — general-purpose scientific writing.
- [literature-review-skill](https://github.com/YANZHANLIN/literature-review-skill) — 5-step literature-review pipeline (search/fetch/read/synthesize/chapter).
- [agent-research-skills](https://github.com/lingzhi227/agent-research-skills) — deep-research systematic literature review.
- [qinyan-academic-skills](https://github.com/LeonChaoX/qinyan-academic-skills) — 177+ academic skills across 17 disciplines.

Natural-science / life-science skill libraries (broad, not journal-specific — listed for reference):

- [research-skills](https://github.com/neuromechanist/research-skills) — academic research plugin with **multi-journal manuscript & figure formatting presets** (Nature / Science / PNAS / Cell / IEEE), literature search, grant writing. The closest third-party analog to a per-journal pack — it formats to multiple venues rather than encoding one venue's editorial culture in depth.
- [SciAgent-Skills](https://github.com/jaechang-hits/SciAgent-Skills) — 197 bioinformatics & life-science skills (RNA-seq, single-cell, proteomics, drug discovery) for Claude Code and AI agents.
- [claude-scientific-skills](https://github.com/K-Dense-AI/claude-scientific-skills) (K-Dense) — 140+ ready-to-use science skills plus 100+ scientific databases across biology, chemistry, and medicine; compatible with the open Agent Skills standard.

---

## 👥 Maintainers

This index is curated and maintained by the **[Stanford REAP](https://reap.fsi.stanford.edu/) × [StatsPAI](https://github.com/brycewang-stanford/StatsPAI)** team. The venue-specific editorial standards encoded across these packs come out of Stanford REAP's empirical-economics methodology and applied causal-inference tradition.

| Layer | Anchor | Role |
|-------|--------|------|
| 🏛️ **Academic lineage** | **Stanford REAP** | The empirical-economics methodology and applied causal-inference tradition behind the venue-specific identification and editorial standards encoded here |
| ⚙️ **Open-source engine** | **[StatsPAI](https://github.com/brycewang-stanford/StatsPAI)** | The Python library that runs the estimates, diagnostics and regression tables (2,000+ functions, MIT license, [published in JOSS](https://doi.org/10.21105/joss.10604)) |
| 🔧 **Application** | **[CoPaper.AI](https://copaper.ai)** | An empirical-research AI assistant that uses StatsPAI as its engine, with the author reviewing and finalizing the paper |

> 💡 **Want to run it yourself?** `pip install statspai`, then start from the [one-page task examples](https://brycewang-stanford.github.io/StatsPAI/tasks/). **Want it out of the box?** Try [copaper.ai](https://copaper.ai).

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

  <sub><strong>Stanford REAP × StatsPAI</strong> · An open-source toolkit for empirical research</sub>

  <br/><br/>

  <table>
    <tr>
      <td align="center">
        <a href="https://copaper.ai"><img src="assets/copaper-qrcode.png" alt="Visit copaper.ai" width="170" /></a><br/>
        <strong>Visit <a href="https://copaper.ai">copaper.ai</a></strong>
      </td>
      <td width="40"></td>
      <td align="center">
        <img src="assets/copaper-wechat.jpg" alt="CoPaper.AI WeChat" width="170" /><br/>
        <strong>WeChat: CoPaper.AI</strong>
      </td>
    </tr>
  </table>

  <br/>

  CoPaper.AI is an empirical-research AI assistant. Its engine is <a href="https://github.com/brycewang-stanford/StatsPAI"><strong>StatsPAI</strong></a> (2,000+ functions, MIT license).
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
