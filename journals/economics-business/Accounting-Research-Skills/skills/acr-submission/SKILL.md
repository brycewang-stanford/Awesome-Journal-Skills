---
name: acr-submission
description: Use for the pre-submission preflight to 《会计研究》 (Accounting Research) — checking footnote (当页下注) conventions, the 著者—出版年制 reference style, abstract/keyword limits, article length, the online-only submission system via the Accounting Society of China site, double-blind anonymity, and document hygiene. Use right before submitting; verify every rule against the journal's current 投稿指南.
---

# 投稿前 preflight（acr-submission）

## 触发时机

- 正文、度量、识别、机制都定了，准备投稿
- 需要一份"投出去前最后核对"的清单

## 关键事实（详见 resources/journal-profile.md）

- 主管/主办：财政部主管、中国会计学会主办；月刊；ISSN 1003-2886；CN 11-1078/F
- 投稿方式：**仅线上投稿**——经中国会计学会网站在线投稿系统（入口：www.asc.net.cn《会计研究》投稿指南页）；**不接收电子邮件、纸质邮寄**
- 摘要 **200–300 字**；关键词 **3–8 个**
- 注释体例：**当页下注（脚注）**，序号用「①，②……」标识，**每页单独排序**
- 参考文献：**著者—出版年制**；文末参考文献表**先中文后外文**，中文按姓名拼音首字母、英文按作者姓名首字母排列
- 篇幅：全文一般**不得低于 16000 字**（doc/pdf/wps）；官网**没有规定上限**（2026-12-28 读取），"约 22000 字"之说无官网依据
- 审稿：**三审终审制 + 双向匿名审稿制**；官网写初审一般两周、外审一般要求 30 天内审回（"约三个月"为经验说法）
- 费用：编辑部声明"**本刊不向作者收取任何费用**"（[2016-04-22 声明](https://www.asc.net.cn/News/NewsContent.aspx?NewsID=8A2294C8-A9A0-4B0C-A60C-CB7A93D5038A&PageCode=MENU_BK_AE)，2026-12-28 读取）；声明同时提醒"代理投稿"没有成功发表的先例
- 主编：**刘国强**（官网编委会页，2026-11-24 复核）
- 署名：作者 **≤ 4 位**；每人署名单位 **≤ 2 个**；资助课题 **≤ 3 个**；录用前署名信息只能变更一次
- 数据与代码：2024-03-01 起投稿者，**终审时**须交原始数据、程序代码及未刊附件，录用后公开

> 体例与字数以官网**最新《投稿指南》**为准。规则会变，投前务必复核，不要凭记忆。

## 体例 checklist

- [ ] 注释统一为**当页下注（脚注）**，每页序号「①②……」单独排序，非尾注、非文中夹注
- [ ] 参考文献用**著者—出版年制**，文末表先中文后外文，排序符合规则
- [ ] 正文引用与文末参考文献一一对应、可核查；直接引用标页码
- [ ] 中文摘要 200–300 字；关键词 3–8 个；文末附英文标题、英文摘要（投稿须知未列英文关键词）
- [ ] 全文字数 ≥ 16000 字（以最新指南为准）；文档为 doc/pdf/wps
- [ ] 图表规范、编号连续、有出处；变量定义表齐全
- [ ] 基金项目、作者信息按系统要求填写（正文匿名）；作者 ≤4 位、每人单位 ≤2 个、资助课题 ≤3 个
- [ ] 原始数据、程序代码、未刊附件已整理好，终审时可立即提交（2024-03-01 起）

## 双向匿名 hygiene

- [ ] 上载文档（初稿、修改稿、修改说明）中**去除可识别作者身份**的信息
- [ ] 自引改为第三人称或匿名占位
- [ ] 文件属性（作者名、单位）已清除
- [ ] 致谢、基金号等敏感信息按匿名要求处理

## 提交前内容复核（调用其它 skill）

- [ ] 落点是会计信息，或公司治理与财务行为，且贡献讲得清（`acr-fit-positioning`）
- [ ] 会计度量构造透明可复现（`acr-measurement`）
- [ ] 制度/准则背景准确、时点无误（`acr-institutional-standards`）
- [ ] 识别策略立得住（`acr-identification`）
- [ ] 机制与落点一致并直接检验（会计信息线：信息渠道）（`acr-mechanism`）
- [ ] 贡献兼顾理论与准则/监管实务（`acr-implications`）

## 反模式

- 凭记忆套体例，不查最新《投稿指南》
- 用尾注/文中夹注替代当页下注，或用编号 [1][2] 制替代著者—出版年制
- 想走邮箱投稿（本刊仅线上）
- 忘清匿名信息就投双盲

## 投稿前体例审稿期待（决策表）

《会计研究》由中国会计学会主办，是 CSSCI 来源期刊；体例与匿名问题与稿件质量无关，投稿前就能排除。下表把易错点与退稿模式对齐（具体数值一律以官网最新《投稿指南》为准）：

| 审查点 | 达标线（以最新指南为准） | 常见退稿/退修模式 |
|--------|--------------------------|--------------------|
| 注释体例 | 当页下注（脚注），每页「①②」单独排序 | 用尾注或文中夹注 [1][2] |
| 参考文献 | 著者—出版年制，文末先中文后外文 | 用顺序编码制 [1][2] |
| 摘要/关键词 | 摘要 200–300 字、关键词 3–8 个 | 摘要过短或关键词超限 |
| 篇幅 | 全文一般不低于 16000 字 | 不足字数下限 |
| 匿名 | 去除作者身份、清文件属性、自引第三人称化 | 正文/文件属性泄露身份 |
| 投稿渠道 | 仅线上（中国会计学会网站系统） | 走邮箱或纸质邮寄 |

## 微型走查：投前自检（数字示意）

虚构稿《关键审计事项披露与分析师预测准确性》准备投稿，自检（示意）：全文 18200 字（≥16000 达标）、中文摘要 248 字（200–300 达标）、关键词 5 个（3–8 达标）、注释为当页下注每页单独排序、参考文献著者—出版年制且中文在前。匿名核查发现一处自引写作"我们之前的研究（作者，2021）"——改为第三人称占位"已有研究（XXX，2021）"；文件属性中作者单位未清，已清除。结论：体例与匿名达标，可投。

> 上述字数为演示自检流程的示意值，实际限值以最新《投稿指南》为准。

## 审稿人/编辑追问与本刊语境修法

- 编辑退回"体例不符" → 逐项对照最新《投稿指南》改注释与参考文献制式，不凭记忆。
- 编辑提示"疑似泄露身份" → 全文搜索单位/项目号/自引，统一第三人称化并清文件属性。
- 系统提示"字数不足" → 在不灌水前提下补制度背景或稳健性细节至字数下限。

## 校准锚点（除注明官网要求外，为本包经验归纳，未附统计依据）

本刊为月刊、三审终审 + 双向匿名，初审一般两周、外审一般 30 天内审回（"约三个月"为经验说法）。摘要字数、篇幅上下限、关键词数、是否需结构化摘要等具体规则可能调整，投前务必以编辑部最新《投稿指南》为准，不要凭本文记忆。

## 输出格式

```
【体例】当页下注□ 著者—出版年制□ 中英摘要□ 引文对应□
【字数】全文 X 字（≥16000）/ 摘要 X 字 / 关键词 X 个
【匿名】已清理 / 待清理 <点>
【系统】asc.net.cn 在线投稿（仅线上）已确认入口
【内容复核】落点□ 度量□ 制度□ 识别□ 机制□ 启示□
【结论】可投 / 待修 <清单>
```

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue accounting-research-skills   # from a clone of the AJS repository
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
