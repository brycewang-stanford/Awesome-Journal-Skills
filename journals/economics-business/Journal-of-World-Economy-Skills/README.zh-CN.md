# 《世界经济》Skills

<p align="center">
  <img src="assets/cover.svg" alt="《世界经济》期刊封面" width="220">
</p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-世界经济-c0392b)](https://www.jweonline.cn/)
[![Index](https://img.shields.io/badge/index-CSSCI-1f6feb)](https://www.jweonline.cn/)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://github.com/anthropics/claude-code)

[English](README.md) | 简体中文

面向 **《世界经济》(The Journal of World Economy)** 投稿的 agent skill 集合——中国社会科学院主管，中国世界经济学会与中国社会科学院世界经济与政治研究所（IWEP）共同主办，侧重世界经济的经济学期刊（月刊；ISSN 1002-9621；CN 11-1138/F）。

本包**有观点**：不是通用实证经济学写作工具箱，而是侧重**国际 / 开放维度与明确的传导渠道，而非"贴一句全球化"的国内政策评估**。这是本包的取舍：2022–2026 年刊出的 385 篇标题中，约四分之三不含贸易、跨境、汇率、外资一类词，国内题本身并非不对口，按国内问题立论即可。

已联网核实的期刊事实见 [`resources/journal-profile.md`](resources/journal-profile.md)（附来源链接）。

---

## 为什么要单独一套？

《世界经济》的约束与国内学科刊（经济研究 / 中国工业经济 / 金融研究 / 经济学季刊）显著不同。表中只有"注释""摘要"两行是官网规定，其余为本包的经验判断，其中"问题"至"政策"各行针对以开放经济立论的稿件：

| 约束 | 世界经济 | 含义 |
|------|----------|------|
| 视角 | 既有国际 / 开放题，也有大量国内题 | 先定立论方式，国内稿不要硬贴"全球化" |
| 问题 | 开放经济中的因果问题 | 国内政策评估却以"全球化"立论，会显得偏题 |
| 机制 | 贸易 / 投资 / 金融 / 预期渠道 | "促进了出口"不说渠道太薄 |
| 文献 | 国际贸易 / 国际金融经典 + 前沿 | 只引国内实证不算对话 |
| 数据 | 海关微观 / 跨国面板 / GVC / 投入产出 | 一般省级面板多半撑不起开放经济立论 |
| 识别 | 外部冲击 + shift-share / 引力 | 须回应现代 shift-share 推断批评 |
| 政策 | 对外开放政策（贸易 / 汇率 / 资本账户） | 操作清单错了层级；国内题落在所评估的政策上 |
| 注释 | 脚注（页下注），参考文献置文末 | 尾注 / 纯文中夹注不合体例 |
| 摘要 | 内容提要（官网未定字数），3~5 关键词，标题 ≤ 26 字 | 摘要前置主要发现 |

---

## 十二个 Skill

| Skill | 作用 |
|-------|------|
| `jwe-workflow` | 路由器——下一步用哪个 |
| `jwe-fit-positioning` | 按开放经济还是国内问题立论？开放维度立得住吗？ |
| `jwe-topic-international` | 用国际视角看的因果问题 |
| `jwe-literature-review` | 与国际贸易 / 国际金融经典与前沿对话 |
| `jwe-data-sources` | 海关微观、跨国面板、GVC / 投入产出（KWW、MRIO） |
| `jwe-identification` | 外部冲击 + shift-share / 引力（含推断批评） |
| `jwe-transmission-channel` | 贸易 / 投资 / 金融 / 预期渠道 |
| `jwe-heterogeneity` | 按暴露度 / 企业 / 国别 / 边际切分 |
| `jwe-tables-figures` | 主表主图与体例 |
| `jwe-policy-implication` | 落在开放政策层（国内题：所评估的政策），不写操作清单 |
| `jwe-submission` | 投稿前：页下注、www.jweonline.cn、匿名 |
| `jwe-rebuttal` | R&R 回复信 |

---

## 快速开始

### 方式 A — Claude Code 插件

```bash
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
/plugin install journal-of-world-economy-skills
/reload-plugins
```

### 方式 B — 手动复制

```bash
git clone https://github.com/brycewang-stanford/awesome-journal-skills.git
cd awesome-journal-skills/journals/economics-business/Journal-of-World-Economy-Skills

mkdir -p ~/.claude/skills && cp -R skills/jwe-* ~/.claude/skills/
# 或 Codex
mkdir -p ~/.codex/skills && cp -R skills/jwe-* ~/.codex/skills/
```

---

> 编辑政策会变。请把这些 skill 当作有观点的启发式，而非官方政策——投稿前务必对照官方编辑部网站 [www.jweonline.cn](https://www.jweonline.cn/) 最新《投稿须知》核实。该刊投稿系统曾迁移，网络上存在第三方"代投"站点，请只认官方入口。
