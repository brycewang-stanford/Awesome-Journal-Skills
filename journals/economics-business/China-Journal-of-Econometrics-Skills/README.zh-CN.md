# 《计量经济学报》作者自查技能包

[English](README.md) | 简体中文 · [MIT 许可](LICENSE) · [期刊官网](https://cjoe.cjoe.ac.cn/)

面向中国科学院数学与系统科学研究院主办的 **《计量经济学报》**（China Journal of Econometrics，CJoE），不是英文 *Journal of Econometrics*。12 项技能以中文自查步骤和英文诊断小例为主，覆盖理论、应用和综述三类研究。

**先确认使用边界。** 按[编辑部声明](https://cjoe.cjoe.ac.cn/CN/column/item361.shtml)，不得向公共生成式 AI 平台上传投审稿相关内容（该声明页 2026-12-27 未能独立复核，细则请以原页为准）。不要在公共对话中粘贴稿件、外审意见或披露截图。本机安装插件不等于模型在本机运行。作者应独立完成核心研究并如实书面说明合规的非核心工具使用情况。本包不代写论文，不生成主体结构、研究假说、核心模型、关键实证结果、结论或审稿意见。

## 从一个虚构问题开始

可以使用仓库的插件市场，或从仓库根目录加载完整插件：

```bash
claude --plugin-dir ./journals/economics-business/China-Journal-of-Econometrics-Skills
```

其他支持技能的客户端可从 [cjoe-workflow](skills/cjoe-workflow/SKILL.md) 开始，保持 `skills/` 与 `resources/` 的相对位置。试问：“一份虚构记录中，作者既有渐近方差比较，又做月度预测。我只想知道四月末有没有用到五月才公布的修订数据。”首选 `cjoe-forecast-validation`，不需要上传正文或核查证明。

| 技能 | 要核对什么 |
|---|---|
| [cjoe-workflow](skills/cjoe-workflow/SKILL.md) | 先判角色和允许的动作，再选首要检查。 |
| [cjoe-fit-positioning](skills/cjoe-fit-positioning/SKILL.md) | 区分实际计量难点与简单换样本。 |
| [cjoe-theory-audit](skills/cjoe-theory-audit/SKILL.md) | 追踪条件、渐近序列与可行替代量。 |
| [cjoe-simulation-audit](skills/cjoe-simulation-audit/SKILL.md) | 分清尝试次数、有效重复与共同成功集合。 |
| [cjoe-identification](skills/cjoe-identification/SKILL.md) | 核查政策暴露时点、可比对照和估计对象。 |
| [cjoe-forecast-validation](skills/cjoe-forecast-validation/SKILL.md) | 核对历史版本、训练标签和对照的时间边界。 |
| [cjoe-review-synthesis](skills/cjoe-review-synthesis/SKILL.md) | 先分清测量口径与估计对象，再比较文献。 |
| [cjoe-data-provenance](skills/cjoe-data-provenance/SKILL.md) | 从表中一格追溯合并键、修订和样本流失。 |
| [cjoe-references](skills/cjoe-references/SKILL.md) | 核查著者与出版年、文末排序和引文版本。 |
| [cjoe-ai-disclosure](skills/cjoe-ai-disclosure/SKILL.md) | 识别禁止的操作，核对允许使用情形的披露凭据。 |
| [cjoe-submission](skills/cjoe-submission/SKILL.md) | 分开核对正文、书面说明和系统字段。 |
| [cjoe-revision](skills/cjoe-revision/SKILL.md) | 追踪条件、日期或数据版本变更所影响的证据。 |

## 可以直接运行的两组对照

- **理论与模拟：** 尝试 1000 次，有效区间 950 个，其中 912 个覆盖真值。应怎样区分覆盖率和失败率？
- **应用与预测：** 三月指标在四月首次发布，五月又做了修订。四月末预测用的是哪个版本？

[合成案例](resources/worked-examples/README.md)给出正反输入与预期结果；[离线核对工具及测试](resources/code/README.md)只使用 Python 标准库。[公开刊例](resources/exemplars/library.md)单独列明出处，不与合成数据混用。

[官方来源表](resources/official-source-map.md)区分刊方要求、方法建议和人工确认项，并提供机器可读的投稿规则。详见[资源说明](resources/README.md)。本包是独立贡献，不代表期刊或编辑部。
