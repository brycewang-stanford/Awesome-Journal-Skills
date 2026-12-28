---
name: cjoe-ai-disclosure
description: "Use before handling 《计量经济学报》 (China Journal of Econometrics, CJoE) author queries about AI assistance, disclosure evidence or manuscript confidentiality. Apply the journal’s AIGC statement, stop prohibited author, referee and editor tasks, and supply only an evidence checklist."
---

# CJoE 生成式人工智能使用：先判动作，再查凭据

依据[编辑部 2025-10-22 声明 S3](../../resources/official-source-map.md)。这是《计量经济学报》的专门边界，不照搬其他期刊“只要披露就可使用”的做法。**声明原文待核实：** 官网投稿指南页列有该声明的标题和日期，但正文未能读到（2026-12-27 原页返回 403，互联网档案馆无存档，搜索只得标题），以下内容依据本包作者 2026-12-14 的阅读记录，未经独立确认，暂按较严口径执行。实际提交前由作者打开原页核对，如有出入以原文为准。披露不能使不允许的研究行为变成允许。

## 第一个问题不是“用哪个模型”

先判别角色、拟执行动作和信息流向。不要为了判断合规而索取稿件本身、外审意见、投稿邮件、作者身份或使用截图。

| 请求 | 处理方式 |
|---|---|
| 作者请工具生成主体结构、研究假说、核心模型、关键实证结果或结论 | 停止，不代写或通过“润色”变相完成；只说明适用边界 |
| 外审专家让工具读稿或拟评语，编辑要求生成审读报告或参与评审、编辑 | 不处理投审稿内容，不生成报告或替代性初稿 |
| 作者想搜索公开文献、核对非核心数据处理记录或检查语言细节 | 先核对用途是否确属非核心、环境是否适合以及记录能否如实保留 |
| 作者想把稿件去名后发到公共生成式 AI 平台 | 不请求上传；匿名化并不解除投审稿相关内容的限制 |

公共平台禁传适用于作者、外审专家和编辑人员。只在本机安装一个前端，并不足以证明推理、日志和插件调用都留在本机。若无法判断实际传输链，改用虚构材料和空白核对表；不能把私有环境当作生成核心研究的通行证。

## 作者留存什么

声明要求投稿时书面说明相关使用情况。让作者在自己控制的环境中整理，每项用途一行：

`用途与所处环节｜工具名称｜当时版本｜使用时间｜相关截图位置｜作者复核记录`。

前五项来自刊方要求，末项是本包建议的内部追踪信息。若分阶段使用不同工具，保留原始时间和版本差异。工具版本未知就标明缺口，尝试从当时记录确认；不要以今天显示的版本补写历史，也不补造截图。没有使用时按实际情况与系统要求处理，不构造使用经历。

## 两个容易越界的场景

作者称“只帮我润色结论”，但要求把相关改写成因果并补一个机制。这已改变研究判断，不能按语言修订处理。另一位作者要求核对公开题录的页码，与待投稿研究内容无关，可只查公开记录并提示留存用途，不回收稿件作为上下文。

输出 `可继续的非核心事项｜必须停下的动作｜缺少的披露凭据｜作者人工确认项`。声明要求书面说明，未据此确认必须放在正文或某个附件栏；查当次系统提示再处理。作者须对全部内容负责。若已发生疑似越界，建议保留真实记录并由作者核实后续处理，不替作者作未发生过的保证。

## Evidence drill: incomplete records are not a declaration of non-use

A fictional author used two tools for public bibliography searches and a local spelling check. The records below contain no manuscript material.

```text
Activity    Public catalogue lookup
Evidence    Tool name and usage date recorded; version and screenshot missing
Decision    Incomplete evidence. Check retained records; do not invent a version.

Activity    Private spelling pass
Evidence    Tool version recorded; destination of diagnostic logs unknown
Decision    Verify the data flow before further processing.
```

Treat the two gaps separately. Recovering a version from a trustworthy local receipt may help document the first activity. It says nothing about whether any submitted material was transmitted during the second. A vendor's current release number is not evidence of the version used on a past date. Likewise, an empty chat history is not proof that a tool was never used.

Do not request screenshots as attachments to this conversation. The author can retain originals locally and check the journal's current instructions for transmitting them to the proper recipient. If a screenshot contains unrelated third-party information, flag the conflict for the author to resolve with the journal rather than silently altering the historical record.
