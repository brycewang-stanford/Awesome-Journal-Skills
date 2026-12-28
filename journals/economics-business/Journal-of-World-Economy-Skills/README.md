# Journal of World Economy Skills

<p align="center">
  <img src="assets/cover.svg" alt="《世界经济》 journal cover" width="220">
</p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-The%20Journal%20of%20World%20Economy-c0392b)](https://www.jweonline.cn/)
[![Index](https://img.shields.io/badge/index-CSSCI-1f6feb)](https://www.jweonline.cn/)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://github.com/anthropics/claude-code)

English | [简体中文](README.zh-CN.md)

Agent skill stack for manuscripts targeted at **《世界经济》 (The Journal of World Economy)** — the Chinese Academy of Social Sciences journal centred on the world economy, jointly run by the Chinese Society of World Economy and the CASS Institute of World Economics and Politics (IWEP) (monthly; ISSN 1002-9621; CN 11-1138/F).

This repository is opinionated. It is **not** a generic empirical-economics writing toolbox. It is a **Journal-of-World-Economy-specific** stack that focuses on **the international / open-economy dimension and explicit transmission channels — not domestic policy evaluation dressed up with one "global" sentence.** That focus is this pack's choice: about three quarters of the 385 titles printed in 2022–2026 carry no trade, cross-border, exchange-rate or foreign-investment term, so a domestic topic is not off-fit in itself; argue it as a domestic paper.

Verified journal facts live in [`resources/journal-profile.md`](resources/journal-profile.md) with source links.

---

## Why a Separate Stack?

《世界经济》 imposes constraints that differ from the domestic empirical journals (经济研究 / 中国工业经济 / 金融研究 / 经济学季刊). Only the Notes and Abstract rows are official rules; the other rows are this pack's reading, and the Question to Policy rows describe papers argued as open-economy work:

| Constraint | Journal of World Economy | Implication |
|------------|--------------------------|-------------|
| Lens | International / open-economy papers alongside many domestic ones | Decide which one yours is; do not bolt a "global" label onto a domestic paper |
| Question | Causal questions in an open economy | A domestic policy evaluation framed as "globalization" reads off-target |
| Mechanism | Trade / investment / financial / expectation channel | "It promoted exports" without a channel is thin |
| Literature | Trade & international-finance classics + frontier | Citing only domestic empirics fails the dialogue |
| Data | Customs micro / cross-country panel / GVC / I-O | Generic provincial panels rarely carry an open-economy claim |
| Identification | External shocks + shift-share / gravity | Modern shift-share inference critiques must be met |
| Policy | Opening-up policy (trade, FX, capital account) | Operational to-do lists miss the level; domestic papers speak to the policy they study |
| Notes | Footnotes (页下注), references at the end | Endnotes / in-text-only citations off-style |
| Abstract | 内容提要 (no official length), 3–5 keywords, title ≤ 26 chars | Lead with the main finding |

---

## The Twelve Skills

| Skill | Role |
|-------|------|
| `jwe-workflow` | Router — which skill next |
| `jwe-fit-positioning` | Open-economy or domestic paper? Does the open-economy dimension hold up? |
| `jwe-topic-international` | Causal question seen through an international lens |
| `jwe-literature-review` | Dialogue with trade / international-finance classics & frontier |
| `jwe-data-sources` | Customs micro, cross-country panels, GVC / input-output (KWW, MRIO) |
| `jwe-identification` | External shocks + shift-share / gravity (with inference critiques) |
| `jwe-transmission-channel` | Trade / investment / financial / expectation channels |
| `jwe-heterogeneity` | Slice by exposure / firm / country / margin |
| `jwe-tables-figures` | Main tables and figures, house style |
| `jwe-policy-implication` | Opening-up policy level (domestic papers: the policy studied), not operational to-dos |
| `jwe-submission` | Preflight: footnotes, www.jweonline.cn, anonymity |
| `jwe-rebuttal` | R&R response letter |

---

## Quick Start

### Option A — Claude Code Plugin

```bash
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
/plugin install journal-of-world-economy-skills
/reload-plugins
```

### Option B — Manual Copy

```bash
git clone https://github.com/brycewang-stanford/awesome-journal-skills.git
cd awesome-journal-skills/journals/economics-business/Journal-of-World-Economy-Skills

mkdir -p ~/.claude/skills && cp -R skills/jwe-* ~/.claude/skills/
# or
mkdir -p ~/.codex/skills && cp -R skills/jwe-* ~/.codex/skills/
```

---

> Editorial policy evolves. Treat these skills as opinionated heuristics, not official policy — always confirm against the journal's latest 投稿须知 at the official editorial site [www.jweonline.cn](https://www.jweonline.cn/). The submission system has migrated before and third-party "agent submission" sites exist; use only the official entry.
