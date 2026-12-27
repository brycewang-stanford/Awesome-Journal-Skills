---
name: jfr-submission
description: Use for the pre-submission preflight to 《金融研究》 (Journal of Financial Research) — checking word count (~20k chars), ~200-char abstract, 3–5 keywords, three JEL codes, note conventions (①②③, restarting on each page), the online submission system (jryj.org.cn), double-blind anonymity, and document hygiene. Verify every rule against the journal's current 投稿指南.
---

# 投稿前 preflight（jfr-submission）

## 触发时机

- 正文、识别、机制、文风都定了，准备投稿
- 需要一份"投出去前最后核对"的清单

## 关键事实（详见 resources/journal-profile.md）

- 投稿系统：**http://www.jryj.org.cn/** 在线办公系统"作者在线投稿"（HTTPS 证书可能告警，以官方入口为准）
- 篇幅：**论文以 2 万字左右为宜**（官网未说明是否含图表、注释）
- 摘要 **二百字左右**；中文关键词 **3–5 个**；须给 **3 个 JEL 分类号**
- 脚注：用 **①②③……** 编号、**每页单独编号**（不全文编号）；英文标题/拼音署名/单位英文名 + **两百词左右**英文摘要 + 英文关键词；正文行距 20 磅、宋体小 4 号；标题/表/图/等式**分别连续编号**
- 标题编号：一级"一、二、三"，二级"（一）（二）（三）"，三级"1. 2. 3."，四级"(1)(2)(3)"
- 主管：中国人民银行；主办：中国金融学会；月刊

> 体例与字数以官网**最新《投稿指南》**为准。规则会变，投前务必复核，不要凭记忆。

## 体例 checklist

- [ ] 全文约 2 万字，篇幅与版面相称
- [ ] 中文摘要约 200 字、关键词 3–5 个、JEL 分类号 3 个
- [ ] 脚注①②③规范、每页单独编号；英文标题、英文摘要（约 200 词）、英文关键词齐备
- [ ] 标题/表/图/等式分别连续编号，层级编号合规
- [ ] 参考文献体例统一、可核查；直接引用标页码
- [ ] 图表规范、编号连续、单位口径一致、有出处
- [ ] 基金项目、作者信息按系统要求填写

## 双盲匿名 hygiene

- [ ] 上传全文**隐去全部作者信息**（正文/注释/致谢/基金号）
- [ ] 自引改为第三人称或匿名占位
- [ ] 文件属性（作者名）已清除

## 提交前内容复核（调用其它 skill）

- [ ] 线别一致、匹配度够（`jfr-fit-positioning`）
- [ ] 识别策略可信、检验齐全（`jfr-identification`）
- [ ] 机制落到金融渠道（`jfr-mechanism`）
- [ ] 制度背景准确（`jfr-institutional-background`）
- [ ] 政策含义对象明确、不空转（`jfr-policy-implication`）

## 微型走查：一篇稿子的 preflight 实跑

示意稿《资管新规与银行表外扩张》，投前自检（数字为虚构演示）：

- **字数**：正文约 2.1 万字（含图表注释），落在"2 万字左右"区间 → 通过。
- **摘要/关键词/JEL**：摘要 198 字、关键词 4 个（资管新规、表外扩张、影子银行、银行风险）、JEL=G21/G28/E58 三个 → 通过。
- **注释与编号**：脚注①②③每页单独编号；表、图、等式分别连续编号，无跳号 → 通过。
- **匿名**：正文删去作者单位与基金号，自引改第三人称，清除文件属性作者名 → 通过。
- **内容复核**：线别（宏观）一致、识别（连续 DID + 事件研究）齐、机制落表外风险渠道、制度（五部委发布口径）准、政策对接宏观审慎 → 通过。

## 常见退稿/退修触发模式速查

| 触发模式 | 阶段 | 规避 |
|----------|------|------|
| 制度口径写错（发布主体/时点） | 初审即可能出局 | 投前核对官方文件 |
| 只有 OLS、无识别策略 | 外审重灾区 | 先过 jfr-identification |
| 机制停在"促进/抑制" | 外审退修 | 先过 jfr-mechanism |
| JEL/关键词/字数不合体例 | 形式审查 | 本清单逐项核 |
| 未隐去作者信息 | 双盲违规 | 上传前清理 hygiene |
| 政策建议四件套空转 | 评审印象分 | 先过 jfr-policy-implication |

> 上述为常见模式归纳，非编辑部公布的统计数据；具体审稿流程与形式要求以编辑部最新《投稿指南》为准。

## 审稿人/编辑追问模式与修法

| 追问 | 背后判断 | 修法 |
|------|----------|------|
| "JEL 给了几个、关键词超数没？" | 形式不合 | 严格 3 个 JEL、3–5 关键词 |
| "脚注编号规范吗？" | 体例混乱 | ①②③ 每页单独编号、不全文连编 |
| "上传稿里还有作者痕迹吗？" | 双盲风险 | 清正文/注释/致谢/属性 |

## 反模式

- 凭记忆套体例，不查最新《投稿指南》
- 忘给 JEL 分类号 / 关键词超 5 个
- 脚注①②③全文连编（应每页单独编号）、编号跳号
- 忘隐去作者信息就投双盲
- 内容未过线别/识别/机制复核就先抠格式

## 输出格式

```
【字数】正文约 X 万字
【摘要/关键词/JEL】X 字 / X 个 / X 个
【体例】脚注①②③每页单独编号□ 标题/表/图/等式连续编号□ 标题层级□ 参考文献□
【匿名】已清理 / 待清理 <点>
【系统】jryj.org.cn 在线投稿入口已确认
【内容复核】线别□ 识别□ 机制□ 制度□ 政策□
【结论】可投 / 待修 <清单>
```

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue journal-of-financial-research-skills   # from a clone of the AJS repository
```

It reports, with a location for each finding:

- this venue's machine-readable limits, review mode and required statements, when the venue has a
  rules block (`--list-venues`);
- citations ↔ references;
- table and figure numbering, cross-references and standard-error notes;
- abstract numbers traced to the tables;
- placeholders and tracked changes.

With the Research Toolkit pack installed, `rt-submission-readiness` runs the same check as stage 0
of the full pre-submission pipeline (scorecard → referee panel → polish → cover letter). Anything
it lists as *not checked* still needs the manual items below.
