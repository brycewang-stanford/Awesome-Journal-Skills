---
name: jse-tju-submission
description: Use when running the final submission preflight for 《系统工程学报》 (Journal of Systems Engineering, Tianjin University), including the official submission domain, account registration, initial screening, manuscript files, template, originality, verified fees, copyright, revised-file upload, contact verification, and fraud prevention without overstating what the site says about anonymity or review time.
---

# 《系统工程学报》投稿预检（jse-tju-submission）

## 触发时机

当稿件内容和体例已定稿，准备注册、上传、缴纳官网明确费用或提交修改稿时使用。投稿流程、费用、
联系方式和文件要求可能变化，所有事实必须逐项回查
[`official-source-map.md`](../../resources/official-source-map.md)，不得引用代投网站或凭旧经验操作。

## 关键事实

以 source map 为准，当前官方入口明确提供在线投稿、账号注册与邮箱激活、初审、模板/排版下载、
原创性要求、版权协议下载、审稿费和录用后版面费说明。2026-12-27 复核得到、容易漏掉的几条：

- **评审方式**：2026 年两份专辑/专题征稿启事都写明，稿件“按照《系统工程学报》审稿标准进行严格的双盲同行评议”
  （O13、O14）。但投稿须知要求来稿注明作者真实姓名、单位和简介，LaTeX 模板首页也有作者栏（O2、O6），
  官网**没有要求另交匿名稿**。按投稿须知写作者信息；正文避免“笔者前期研究”一类自我暴露的写法。
- **一作限额**：同一位第一作者每年只发表 1 篇，非第一作者不限（O2）。
- **文件**：建议用 LaTeX 排版并提交生成的 PDF；录用后再交 LaTeX 源文件和同目录 EPS 图（O6、O15）。
- **流程参考**：FAQ 写编辑部初审约一周，外审送两位专家、一般三个月左右，意见不一再送第三位，录用一般需一年左右
  （O15）。该页无日期且仍写旧审稿费 150 元，只当参考，不当承诺。
- **数据库收录**：不同意被知网、万方、超星全文上网的，要在投稿时声明，否则视为同意（O2）。
- **投专辑**：标题前加注专辑名称，并在系统里选对应栏目（O13、O14）。

以下事项已于 2026-12-27 通读官网公开页面，官网没有说明，写“官网未说明”，不能补猜：

- 录用率、查重阈值，以及带日期、可引用的审稿周期承诺；
- 是否需要单独的匿名稿（没有要求）；
- 版面费的计费版式、税务与付款方式（只写每版 500 元），以及审稿费、版面费之外的其他费用；
- 生成式 AI、数据代码公开与预印本政策。

以下一项仍**待核实**：登录后系统要求的上传项。

目录收录（用前重查）：本刊在 CSCD 2025—2026 核心库和《中文核心期刊要目总览》2023 年版中；不在 CSSCI 2025—2026
来源期刊与扩展版中，也不在 EI Compendex 2026 年 8 月来源表中，别与《系统工程理论与实践》混淆。来源见 source map 台账。

## 投稿文件 checklist

- [ ] 主文档按官网下载区当前模板和排版要求生成（现行 LaTeX 包 2024-03-14 用 pdfLaTeX + CJK/GBK 编译）。
- [ ] 已核对模板正文里的内容要求：引言写明与从业者等相关人员的访谈、结束语前有假设扩展一节、证明放附录。
- [ ] 第一作者本年度未在本刊发表过第一作者论文。
- [ ] 中英文题名、作者、单位、摘要和关键词对应。
- [ ] 公式、符号、图表、参考文献和附录已通过 `writing-tables-figures`。
- [ ] 图件格式、清晰度、图题和表题按官网要求复核。
- [ ] 基金、作者简介、通讯信息与系统字段一致。
- [ ] 稿件未一稿多投，重复率和已发表内容风险已自查。
- [ ] 数据、代码、许可和利益冲突/伦理事项按研究实际说明。
- [ ] 版权协议不随投稿提交：FAQ 说明录用并准备刊发时由编辑部主动寄送。
- [ ] 本地文件名、版本号和最终 PDF/编译结果一致。

官方要求稿件注明作者信息、未要求单独匿名稿，不擅自删除作者信息；若投稿系统字段或当次通知另有要求，以当次官方
界面为准并记录。

## 账号与在线流程 checklist

1. 只从 `jse.tju.edu.cn` 官网进入作者登录/注册页面。
2. 注册后完成官方页面要求的邮箱激活，并核对账户邮箱。
3. 在新投稿前阅读投稿须知、下载区和系统提示的当前版本。
4. 完整填写题名、摘要、关键词、作者、单位、基金和联系方式。
5. 上传后下载/预览系统生成文件，检查中文、公式、图表和附件。
6. 保存稿号、提交时间、文件版本和系统回执。
7. 初审后仅按官网系统或可由官网核验的编辑部联系方式操作。
8. 修改稿上传前逐条核对回复信、清洁稿/标记稿与系统要求。

## 费用、原创性与版权

官网投稿须知已给出审稿费和录用后版面费的具体标准；金额属于动态事实，不在此 skill 固化，
提交或缴费当日回查 source map O2 指向的官网页面。未经初审通知不提前付款，不向个人账户付款。
相似性较高稿件存在退稿风险；引用、自引、会议稿、预印本和既有成果重合应如实处理。版权协议从
官网当前下载区取得，不使用来源不明版本。

## 防诈骗核验

- 域名是否为官方 `jse.tju.edu.cn`。
- 通知中的稿号、题名和作者是否与系统记录一致。
- 收款主体、金额和流程是否可在官网/投稿系统或官方联系方式复核。
- 是否出现“保证录用”“快速通道”“代改包发”等非官方承诺。
- 可疑邮件不点附件/链接，先从官网独立进入系统查状态。
- 使用官网公布的电话、邮箱或地址反向核实，不使用可疑消息提供的新联系方式。

官网已有防诈骗提醒，证据入口见 source map O10。

## 提交前内容复核

```text
fit-positioning → 选刊成立
system-modeling / theory / algorithm → 主张与方法闭合
validation → 每条主张有相称证据
robustness-reproducibility → 边界与复现信息完整
writing-tables-figures → 当前模板和体例通过
submission → 仅核对官方流程、文件和身份
```

## 修改稿上传

先完成正文修订，再生成逐条回复；保证回复中的页码/行号与最终上传版本一致。系统若要求清洁稿、
标记稿、回复信或其他附件，按当次界面逐项命名。官网投稿须知对返修期间作者、顺序和单位变更有
明确限制，提交前按 source map O2 复核，不能到返修阶段临时调整。

## 反模式

- 从搜索广告或代投链接进入“投稿系统”。
- 把二手网站的周期、录用率、费用或收录信息写入稿件包。
- 使用旧模板或旧版权协议，不看官网下载区。
- 未预览上传文件就提交，导致公式、图件或中文乱码。
- 先交费再核对稿号、通知和官方流程。
- 把官网未说明的匿名或附件要求当成确定规则。

## 本刊投稿体例审稿期待与退稿模式

投稿须知明确要求在线投稿并进行初审，内容与格式均需满足官网材料。高风险包括一稿多投、相似性
问题、图表/参考文献不合规范、作者信息前后不一致，以及把未经核验的非官方通知当成编辑部要求。
本 skill 不推测这些风险对应的处理时长或录用概率。

## 微型走查

```text
入口：从期刊首页进入作者登录，域名核对通过
模板：当次重新下载并与源文件比对
元数据：中英文信息与稿件一致
文件：主稿、图件、附录、声明按系统当次要求
费用：仅在初审后按官网标准和正式通知核验
回执：保存稿号、最终文件和系统状态
评审：征稿启事写双盲，投稿须知要求写作者信息——不另造匿名稿
官网未说明：录用率、单独匿名稿——不写成确定事实
```

## 输出格式

```text
【官方入口与账号状态】
【当前 source-map 复核项】
【稿件文件】通过 / 待改
【元数据与作者信息】通过 / 待改
【原创性、数据、版权】通过 / 待核实
【费用】官网核验状态
【上传预览与回执】
【防诈骗核验】
【未核实事项】
【结论】可提交 / 暂缓
```

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jse-tju-skills   # from a clone of the AJS repository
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
