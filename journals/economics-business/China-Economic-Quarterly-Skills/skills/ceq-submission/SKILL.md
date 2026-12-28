---
name: ceq-submission
description: Use for the pre-submission preflight to 《经济学(季刊)》 (China Economic Quarterly, CEQ) — checking the online system (oaj.pku.edu.cn / ccj.pku.edu.cn), in-text author-date citation style (页内夹注, not footnotes), abstract limits (≤200字 中文 / ≤100词 英文), three keywords, three JEL codes, the 15,000-word length cap, reproducibility, and double-blind anonymity. Use right before submitting; verify every rule against the journal's current 投稿须知.
---

# 投稿前 preflight（ceq-submission）

## 触发时机

- 正文、识别、图表、英文摘要都定了，准备投稿
- 需要一份"投出去前最后核对"的清单

## 关键事实（详见 resources/journal-profile.md）

- 投稿/审稿系统：**https://www.oaj.pku.edu.cn/Journalx_jjx**（入口经 ccj.pku.edu.cn / oaj.pku.edu.cn）
- 主管：教育部；主办：北京大学（中国经济研究中心 CCER/NSD 创办，编辑部设在该中心）；北京大学出版社出版（2026 年第 2 期版权页）
- 主编：**姚洋**（北京大学国家发展研究院；2023–2027 届编委会，2026-06-22 联网复核一致；投前以官网当期编委会页复核）
- 费用（2023-10-17 起，官网「投稿须知」第 4 条，2026-11-24 复核）：作者中含非在校学生须交**投稿费 200 元**（投稿当日缴清，否则视为无效投稿）；通过初审、进入外审前交**评审费 1000 元**；均不退；**全员在校学生免交**。版面费官网未提及，勿断言（CEQI 国际版不收投稿费）
- 刊期：刊名为"季刊"，现为**双月刊**（1、3、5、7、9、11 月出版，2021 年起全年六期）
- AI 披露（2026-03-26）：须如实填写官网《人工智能（AI）工具使用情况说明表》，从未使用也有对应选项；说明表是独立的下载表格，编委会和审稿人可见，不随文发表，因此表内别写身份信息。提交时点与渠道官网没有写明（2026-12-28 读取），以系统提示或编辑部答复为准
- 引用体例：正文**作者—年份页内夹注**（官网体例如 "Black (1948：pp.66)"，2026 年第 2 期印刷版体例作 "Black (1948，p.66)"），**非脚注页下注**；脚注仅作内容性注释
- 篇幅：全文一般**不超过 15,000 字**
- 摘要：中文 **≤ 200 字**；英文 **≤ 100 词**；**三个**中英文关键词；**三个** JEL 号
- 评审：**双向匿名**

> 体例与字数以官网**最新《投稿须知》/《投稿体例》**为准。规则与刊期会变，投前务必复核，不要凭记忆。

## 体例 checklist

- [ ] 正文引用用**作者—年份夹注**，参考文献按作者姓名首字母排序
- [ ] **未**误用脚注当文献出处注（脚注仅内容性注释）
- [ ] 全文 ≤ 15,000 字；标题/表/图/等式/脚注分别连续编号
- [ ] 中文摘要 ≤ 200 字；英文摘要 ≤ 100 词（见 `ceq-abstract-english`）
- [ ] 三个中英文关键词；**三个 JEL 号选准**（与主结果领域一致）
- [ ] 结构：一般含引言 / 理论或实证分析 / 研究局限或展望 / 参考文献（具体形式由作者定）；在线附录放文档末尾
- [ ] 图表自洽、有出处（见 `ceq-figures`）

## 可复现 hygiene

- [ ] 数据来源、样本筛选、变量构造可复述
- [ ] 估计量与软件包版本可交代（如 csdid / did_multiplegt）
- [ ] 已知悉《关于代码可复制性和数据可及性的政策声明》（2023-09-01 起，投稿即须同意）：获「有条件接受」后 **30 天**内交数据说明文档、完整代码（不含数据）+ 日志、图表截图，说明文档与代码将公开；如需不公开，须**投稿前**书面申请

## AI 披露与计量表述

- [ ] 《AI 工具使用情况说明表》已填好备交（下载：https://nsd.pku.edu.cn/xzyj/cbw/jjxjk/xwsd/55aaa464e55a4b81861534f0cf0ddbd8.htm ）
- [ ] 小标题不用「平行趋势检验」「工具变量外生性检验」，改「事前趋势检验」「工具变量外生性讨论」；正文不写「通过了平行趋势检验」（编辑部 2025-06-27 说明：https://nsd.pku.edu.cn/xzyj/cbw/jjxjk/xwsd/541717.htm ）
- [ ] Hausman、Hansen J、Granger 检验写明具体名称，不笼统称外生性检验或因果检验

## 双向匿名 hygiene

- [ ] 正文/致谢/脚注去除可识别作者身份信息
- [ ] 自引改第三人称或匿名占位
- [ ] 文件属性（作者名）已清除
- [ ] 感谢语（含基金致谢）只放在单独的封面页，不进正文文件

## 提交前内容复核（调用其它 skill）

- [ ] 识别假设显式且有支持（`ceq-identification`）
- [ ] 交错 DID 已过现代合规（`ceq-modern-did`）
- [ ] 推断细节经得起技术审稿（`ceq-inference`）
- [ ] 机制可证伪、能区分竞争渠道（`ceq-mechanism`）
- [ ] 主结果有自洽主图（`ceq-figures`）
- [ ] 英文摘要无套话、对标文献（`ceq-abstract-english`）

## 反模式

- 凭记忆套体例，不查最新《投稿须知》
- 用脚注/尾注替代作者—年份夹注
- JEL 号随便选，与主结果领域不符
- 超 15,000 字硬投
- 忘清匿名信息就投双盲

## CEQ 体例退修触发表

下表把投稿前最易触发"格式退修/打回补正"的体例项，映射到合规标准与自查动作。所有数字（字数、关键词数、JEL 数）以编辑部最新《投稿须知》/《投稿体例》为准，规则与刊期会变。

| 体例项 | 合规标准（现行） | 自查动作 |
|--------|------------------|----------|
| 引用体例 | 作者—年份页内夹注，非脚注出处 | 全文搜脚注，确认仅内容性注释 |
| 篇幅 | 一般 ≤ 15,000 字 | 字数统计，超则删冗 |
| 中文摘要 | ≤ 200 字 | 计字、压缩 |
| 英文摘要 | ≤ 100 词（见 `ceq-abstract-english`） | 词数核对 |
| 关键词/JEL | 三个关键词、三个 JEL | JEL 与主结果领域一致 |
| 参考文献 | 按作者首字母排序、连续编号 | 排序与编号复核 |
| 匿名 | 正文/致谢/属性去身份 | 清文件属性与自引 |

## 微型走查：投前 preflight 跑一遍

虚构稿件《耕地保护红线与农业全要素生产率》定稿，作者准备投 CEQ。按本 skill 走一遍 preflight（示意状态）：

```
体例：
  夹注体例 ✓（全文无脚注出处，脚注仅 3 处内容性注释）
  篇幅 14,200 字 ✓（< 15,000）
  中文摘要 196 字 ✓；英文摘要 98 词 ✓
  关键词 3 ✓；JEL：Q15, Q18, O13 ✓（与农业/发展主题一致）
  参考文献按首字母排序 ✓；图表连续编号 ✓
可复现：
  数据来源（县级统计年鉴 + 遥感耕地图斑）可复述 ✓
  估计量与包版本（csdid）可交代 ✓
  主结果脚本待整理 △（「有条件接受」后 30 天内须交，先备齐）
匿名：
  正文自引改第三人称 ✓；致谢基金信息只在单独封面页 ✓
  Word 文件属性作者名 △ 待清
内容复核：识别 ✓ 现代DID ✓ 推断 ✓ 机制 ✓ 主图 ✓ 英文摘要 ✓
结论：待修两点（脚本整理、清文件属性）后可投
```

走查要点：preflight 的价值在于把"体例+可复现+匿名+内容"四类一次性核完，避免格式退修空耗一轮。两个 △ 是典型的"投前最后五分钟"漏项。

## 审稿/编务会怎么打回

- "正文出处用了脚注，请改夹注"——预防：投前全文搜脚注，确认无文献出处藏在脚注。
- "JEL 与稿件主题不符"——预防：按主结果学科选三个 JEL，别凑数。
- "文件可识别作者身份"——预防：清 Word/PDF 属性、自引改匿名占位，再上传双盲系统。

## 输出格式

```
【体例】夹注□ 参考文献排序□ 编号连续□ 篇幅≤15000□
【摘要/关键词/JEL】中文≤200□ 英文≤100词□ 3关键词□ 3JEL□
【可复现】数据□ 估计量版本□ 脚本□
【AI 说明表】已填 / 待填
【匿名】已清理 / 待清理 <点>
【系统】oaj.pku.edu.cn/Journalx_jjx 入口已确认
【内容复核】识别□ DID□ 推断□ 机制□ 图□ 英文摘要□
【结论】可投 / 待修 <清单>
```

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue china-economic-quarterly-skills   # from a clone of the AJS repository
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
