# Journal of Quantitative & Technological Economics Skills

<p align="center">
  <img src="assets/cover.svg" alt="《数量经济技术经济研究》 journal cover" width="220">
</p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-JQTE-c0392b)](https://www.jqte.net/)
[![Index](https://img.shields.io/badge/index-CSSCI%20%7C%20EconLit-1f6feb)](https://www.jqte.net/)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://github.com/anthropics/claude-code)

English | [简体中文](README.zh-CN.md)

Agent skill stack for manuscripts targeted at **《数量经济技术经济研究》 (The Journal of Quantitative & Technological Economics, JQTE)** — the Chinese Academy of Social Sciences journal for quantitative economics and technical economics (monthly since 1984; ISSN 1000-3894; CN 11-1087/F; CSSCI / 北大核心 / EconLit).

This repository is opinionated. It is **not** a generic econometrics toolbox. It is a **JQTE-specific** stack built around the journal's defining bar: **measurement transparency, method-application value, and reproducibility, with no forced causal narrative.** Judging by its 2023–2026 titles, most papers evaluate the effects of policies and technology shocks (digitalization and AI, the unified national market, jobs and consumption, innovation, fiscal and green policy); measurement, forecasting, CGE and method papers are a smaller share. For those, the contribution is *how well you measure / forecast / decompose*; for effect evaluations, the identification has to hold as well.

Verified journal facts live in [`resources/journal-profile.md`](resources/journal-profile.md) with source links.

---

## Why a Separate Stack?

JQTE prints policy-effect evaluations, as 经济研究 / 经济学（季刊） / 中国工业经济 do, alongside measurement, forecasting and method papers that need different advice:

| Constraint | JQTE | Implication |
|------------|------|-------------|
| Contribution | Effect evaluation / measurement / method-application / forecasting | "We find X causes Y" is the most common shape in recent titles but not the only path — and a weak causal story hurts |
| Method node | The method section is the centerpiece | Construction must be transparent and reproducible |
| Robustness | Sensitivity to method/parameter choices | In measurement papers, "different DEA/SFA spec, same conclusion?" matters more than placebo tests; effect evaluations still need their identification checks |
| Forecasting | Out-of-sample evaluation | In-sample fit alone is a desk-reject risk |
| IO / CGE | Data source, calibration, closure, scenario | Black-box software runs without setup detail get rejected |
| Notes | Footnotes, renumbered per page (脚式编排) | Endnotes off-style; literature is cited author–year in the text |
| Policy section | ≥ 1000 characters per the 投稿须知, ≥ 1200 in numbered points per the official style sheet (except pure-method papers) | Implications must land on planning / forecasting / industry decisions |

> Do **not** force a causal story onto a measurement paper. If the paper evaluates a policy or technology shock and the identification is clean, keep the causal framing; compare with 经济研究 / 经济学（季刊） when a theoretical mechanism is the main selling point.

---

## The Thirteen Skills

| Skill | Role |
|-------|------|
| `jqte-workflow` | Router — which skill next; cross-journal routing |
| `jqte-fit-positioning` | Effect evaluation / measurement / forecasting / method-application — frame accordingly |
| `jqte-topic-selection` | Pick an effect-evaluation / measurement / forecasting question with real value |
| `jqte-literature-review` | Method lineage + Chinese-data application gap, not a citation pile |
| `jqte-measurement` | TFP / Malmquist / DEA / SFA / index construction — transparent + sensitivity |
| `jqte-econometric-methods` | Time series / cointegration / mixed-frequency / panel / macro-econometrics; execution bridge for DID / IV / RDD |
| `jqte-forecasting` | Out-of-sample evaluation (RMSE / directional accuracy) |
| `jqte-io-cge` | Input-output / CGE / structural decomposition (SDA) — reproducibility |
| `jqte-sensitivity` | Measurement & parameter sensitivity, robustness |
| `jqte-tables-figures` | Quantitative interpretation, not just significance stars |
| `jqte-implications` | Planning / forecasting / industrial / technology decisions |
| `jqte-submission` | Preflight: footnotes, policy-length, online system |
| `jqte-rebuttal` | R&R response letter |

---

## Quick Start

### Option A — Claude Code Plugin

```bash
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
/plugin install journal-of-quantitative-and-technological-economics-skills
/reload-plugins
```

### Option B — Manual Copy

```bash
mkdir -p ~/.claude/skills && cp -R skills/jqte-* ~/.claude/skills/
# or
mkdir -p ~/.codex/skills && cp -R skills/jqte-* ~/.codex/skills/
```

---

> Editorial policy evolves. Treat these skills as opinionated heuristics, not official policy — always confirm against the journal's latest 投稿须知 at [jqte.net](https://www.jqte.net/).
