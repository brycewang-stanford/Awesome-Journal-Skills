---
name: cie-submission
description: Use for the pre-submission preflight to 《中国工业经济》 (China Industrial Economics) — checking length (~2.5万字/18+ pages), 450–500-char abstract + 3–5 keywords, the five abstract components, three-level headings, footnote (页下注) + 实引 reference conventions, the data/code requirement (after initial screening and again on acceptance), double-blind anonymity, and the online system. Verify every rule against the journal's current 投稿（修改）指南.
---

# 投稿前 preflight（cie-submission）

## 触发时机

- 正文、识别、稳健性、政策含义都定了，准备投稿
- 需要一份"投出去前最后核对"的清单

## 关键事实（详见 resources/journal-profile.md）

- 投稿系统：**https://ciejournal.ajcass.com/**（在线投稿，作者登录入口）
- 主办：中国社会科学院工业经济研究所；月刊；ISSN 1006-480X；CN 11-3536/F
- **篇幅**：全文约 **2.5 万字**（不含字符数），每页 39 行 ×42 字、五号宋体，**18 页以上**
- **中文摘要 450—500 字**（创新点占 70% 以上）；**关键词 3—5 个**；英文摘要对应并核对语法，含 **JEL Classification（填三个）**
- **双向匿名审稿**；重复率**控制在 5% 以内**
- 初审通过需提供**原始数据 + 处理过程 + 程序代码**；录用需提供数据/程序/完整结果以供学术监督

> 体例与字数以官网**最新《投稿（修改）指南》**为准。规则会变，投前务必复核，不要凭记忆。

## 体例 checklist

- [ ] 篇幅约 2.5 万字 / 18 页以上；模型公式篇幅 ≤ 全文 50%
- [ ] 中文摘要 450—500 字、明示创新点；关键词 3—5 个
- [ ] 中文摘要五构件齐全：**[摘要]、[关键词]、[中图分类号]、[文献标识码]（填 "A"）、[文章编号]（"1006-480X（年份）"）**
- [ ] 中英文标题/摘要/关键词齐全且对齐，英文摘要语法已核
- [ ] 英文摘要构件：Abstract、Key Words（首字母小写、「；」分隔）、**JEL Classification 三个**（空格分隔、无标点，如 `R12 M58 O18`）
- [ ] 三级标题 "一、1.（1）"，层级字体/缩进合规；论文题目不作一级标题重复
- [ ] 同一概念全文术语统一（如 TFP 不混用"全要素生产率/技术进步"；英文缩写用法正确，如只能写 "HHI" 不写 "HHI 指数"）
- [ ] **注释采用当页页下注（脚注）**，序号 "①②…" 每页单独排序
- [ ] **参考文献"实引"**：文中注与文后注一一对应；只引高质量学术文献，无新闻/网站
- [ ] 文中注格式："作者（年份）"/"（作者，年份）"；3+ 作者用"甲等（年份）"/"A et al."
- [ ] 图表三线表、编号连续、有数据来源；关键表后有经济量级解读
- [ ] 收稿日期 YYYY-MM-DD；基金最多 3 个不简写；作者单位到二级学院

## 数据与可复现（本刊硬性）

- [ ] 备好**原始数据 + 处理过程**，编程稿备好**程序代码**（初审后需提交）
- [ ] 录用后可提交数据/程序/完整结果以供学术监督

## 匿名评审 hygiene

- [ ] 正文/注释/致谢去除可识别作者身份的信息（指南要求列[作者简介]、致谢与全部作者联系方式，但未说明匿名稿如何处理——以投稿系统当次提示为准）
- [ ] 自引改第三人称或匿名占位
- [ ] 文件属性（作者名）已清除
- [ ] 重复率自查 ≤ 5%（含自引已发表内容）

## 提交前内容复核（调用其它 skill）

- [ ] 识别合规：平行趋势 + 安慰剂 + 异质性稳健估计（`cie-did-identification`）
- [ ] 机制走分渠道/调节（`cie-mechanism`）
- [ ] 稳健性四大块做满（`cie-robustness`）
- [ ] 政策含义可操作（`cie-policy-implication`）

## 反模式

- 凭记忆套体例，不查最新《投稿（修改）指南》
- 用尾注 / 文中夹注替代页下注；文中注与文后注对不上（违反"实引"）
- 摘要不到 450 字 / 关键词超 5 个 / 漏中图分类号 / 英文摘要漏 JEL Classification
- 投稿时没准备数据与代码
- 忘清匿名信息就投双盲

## 投前体例红黄绿三色检表

把体例项按"会不会被技术性退修"分色，红格先改再投。

| 项目 | 绿（可投） | 红（必退修） |
|------|-----------|--------------|
| 篇幅/摘要 | ~2.5 万字 18 页、摘要 450—500 字 | 公式 > 50% / 漏中图分类号 |
| 注释/实引 | 说明性注释用当页页下注、文中注与文后注对应 | 注释写成尾注 / 引非学术文献 |
| 三线表 | ≤6 列、无竖线、有来源 | 截图 Stata 输出 |
| 数据代码 | 原始数据+处理+程序齐备 | 完全未准备 |
| 匿名 | 正文/属性已去身份 | 残留作者名/可识别自引 |

> 上述篇幅、摘要字数、公式占比、注释与数据代码要求出自官方指南；"≤6 列"为经验锚点。正式体例以官网最新《投稿（修改）指南》为准，投前必查。

## 微型走查：智能制造试点 × TFP 稿件的 preflight

示意稿件投前自检：约 2.4 万字 20 页、公式占比 15%（绿）；中文摘要 480 字、五构件齐（绿）；三级标题"一、1.（1）"、术语统一、页下注每页①②单独排序、文中注与文后注逐条核对实引（待核个别注）；主表 5 列三线表、表后有量级解读（绿）；原始数据+脚本+程序已备（绿）；清属性、自引改第三人称、重复率 4.2%（绿）。结论：可投，仅复核个别文中注实引。

## 编辑部技术性退回 × 修法

- "注释格式不符" → 说明性注释全文改当页页下注、每页①②单独排序，不用尾注；文献引用仍用"作者（年份）"文中注，不要删。
- "文中引用与参考文献对不上（违反实引）" → 逐条比对文中注与文后注，删多删漏。
- "请提交可复现材料 / 双盲稿仍可识别作者" → 打包原始数据+处理+程序；清文件属性、改自引、删机构基金可识别信息。

## 校准锚点（除注明官网要求外，为本包经验归纳，未附统计依据）

- 投稿系统、ISSN/CN、字数与摘要字数等关键事实见 `resources/journal-profile.md`，并以官网最新《投稿（修改）指南》为准。
- 数据/代码提交时点、重复率阈值可能随政策调整，投前务必复核；走查稿件字数为示意。

## 输出格式

```
【篇幅】X 字 / X 页（约 2.5 万 / 18 页 ？）
【摘要】X 字（450—500 ？）/ 关键词 X 个 / 五构件齐 □
【体例】页下注 □ 实引 □ 三级标题 □ 术语统一 □
【数据代码】已备 □
【匿名】已清理 / 待清理 <点>；重复率 X%
【系统】ciejournal.ajcass.com 入口已确认
【结论】可投 / 待修 <清单>
```

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue china-industrial-economics-skills   # from a clone of the AJS repository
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
