---
name: cjoe-fit-positioning
description: "Use when an author is choosing whether 《计量经济学报》 (China Journal of Econometrics, CJoE) is the right venue for an existing theoretical, applied or survey contribution. Separate methodological leverage from a China data label and do not invent a new research question."
---

# CJoE 适配性：计量方法究竟改变了什么？

这是给作者自行判断的选刊工具。依据[期刊介绍与使用边界 S1、S3](../../resources/official-source-map.md)，本刊兼顾计量理论、应用和综述，重视从现实经济问题中提炼科学问题。该定位不能逆推出“必须有中国样本”或“必须同时有定理、模拟和实证”。不索取投稿内容，不替作者设计选题或重写核心贡献。

## 用删除试验判断主次

请作者在本地填写三栏：已经提出的经济问题；哪一个推断、测量或比较难点改变了回答；作者已有哪份证据排除了最接近的替代解释。这里只核对三栏能否互相指回，不用“采用最新算法”填补空格。

1. **删去地名。** 若仅剩“把通用工具又用了一次”，观察制度特征是否真的进入可识别条件、观测机制或指标定义。例如统计边界重划使某些企业在政策前后不能直接比较。这比把地名写进关键词更有辨识度。纯理论成果应问新结果解决了哪类可观察困难，不强加地区案例。
2. **删去方法名。** 回到能说清的比较：原方法在哪种条件下失效，作者现有证据能处理哪一部分？若换回简单基准仍可回答同一问题，可能是有价值的实证贡献，不能只因方法常见就判为不适合。再看测量、识别或解释是否有实质增量。
3. **删去最醒目的表。** 仅在换用一个口径后显著，究竟是同一对象的敏感性，还是换了目标总体？不先辨明，就不能用另一张显著表代替适配判断。

## 三种不同的可比对象

| 主轴 | 作者需要比对什么 | 一个暂停信号 |
|---|---|---|
| 理论 | 相同目标量、参数空间与信息条件下最近结果的适用范围 | 新定理放松矩条件，却另加了更强的独立性假设 |
| 应用 | 既有问题在当前制度和数据口径下的新证据 | 用未来发布的终值说明当时可以预测 |
| 综述 | 同一术语下方法、对象与结论的可比边界 | 用文献篇数代替对分歧来源的判断 |

参见[公开刊例卡](../../resources/exemplars/library.md)。例如同样研究数字经济，测算口径比较与政策效应估计并不回答相同的问题。卡片只说明本刊曾刊载的工作，不能据此声称编辑偏好或估算接受率。

## 给作者的可操作反馈

如果核心交付是管理决策、调度方案及求解性能，统计推断只服务于参数输入，建议与系统工程或管理科学方向对照；若是介绍某数据库且未讨论测量误差、抽样或可比性，先标“计量增量未能判断”。不要为追求期刊标签给论文硬加定理。

只给出 `适配依据｜反例或未决项｜最近公开参照｜建议先查的证据`。可用状态为“有直接参照”“待作者补证”“另比相邻刊”，不做伪精确评分。面对“新算法在中国样本表现更好”的合成说法，应先问改进来自算法还是新增数据；无同信息集基准，不判为方法优势。

## Borderline case: a new sample versus a new measurement problem

Consider two invented intake cards. Both mention the same industrial survey and both involve a commonly used estimator.

```text
Card 1   Replicate a published comparison in another province.
Unknown  What feature of the new setting would affect interpretation?
Action   Request a self-check of external validity; no fit verdict yet.

Card 2   Historical factory IDs split after a reporting reform.
Risk     An apparent exit may be a change in reporting unit.
Action   Compare the existing linkage evidence with cjoe-data-provenance.
```

Card 2 makes a measurement issue visible, not automatically novel. Ask the author to compare the affected observation unit, the correction already implemented and the remaining error with the closest documented solution. A new crosswalk can be valuable even when no new estimator is claimed. Conversely, an unexplained matching procedure is not evidence that selection has been resolved. If the research question survives the change of unit unchanged, redirect attention to what the institutional setting contributes rather than making the linkage procedure the centerpiece.
