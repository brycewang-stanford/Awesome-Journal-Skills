---
name: cjoe-simulation-audit
description: "Use when comparing a Monte Carlo table with an author’s existing theory for 《计量经济学报》 (China Journal of Econometrics, CJoE). Check scope, replication counts, paired baselines, failures and simulation uncertainty. Audit author-supplied aggregates only; never manufacture empirical results."
---

# CJoE 模拟表：把理论内、边界和失效格子分开

在《计量经济学报》理论与应用交叉的稿件中，模拟能说明给定设计下的有限样本表现，不能替代证明，也不能代替真实预测检验。按[S3](../../resources/official-source-map.md)只提供作者可在本地运行的核对办法。不得将实际稿件、数据或计算日志上传公共 AI，也不代为产生核心结果。

## 为一张表建立设计键

先由作者从已有设计中标明 `定理号 / 目标量 / 场景号 / 样本维度 / 基准 / 统计量`。例如“偏差更小”必须明确真值、尺度和符号；一个基准对数化而另一个未变换，先统一衡量对象。将设计参数与已有条件对应，而不是只看样本量。

| 标签 | 判断问题 | 读数方式 |
|---|---|---|
| 范围内 | 识别条件、矩、抽样频率和增长比例是否与原命题匹配？ | 描述有限样本偏离及随信息量的变化 |
| 边界 | 设计是否逼近弱识别、稀疏极限或高持久性？ | 先查结论是否有一致性保证 |
| 范围外 | 是否有意打破某项条件？ | 标为压力测试，不作定理的反证 |

如两种方法共享随机样本，按相同重复编号配对检查损失差。甲乙各成功 990 次，不等于共同成功 990 次。按方法列失败原因，再给共同可比的重复数和选择偏差风险。若一方用真参数，标明不可行基准；不能把可行方法与理想基准的差距直接称为算法失效。

## 分母是结果的一部分

令 R 为尝试次数，V 为有效区间数，C 为其中覆盖真值的次数。核对 `0 ≤ C ≤ V ≤ R`。成功条件下覆盖率为 `C/V`，若 V 为零则无定义。把失败项按未覆盖计的比例为 `C/R`，只能作明确标注的压力读数。不能悄悄删掉不收敛的重复。若重复相互独立，条件覆盖率的近似蒙特卡罗标准误为 `sqrt(p(1-p)/V)`；相关重复、极端比例或小样本不能照搬此近似作精确区间。

以[合成例 A](../../resources/worked-examples/README.md)为例，950 个有效区间中 912 个覆盖，看似达到 96%；若共尝试 1000 次，还有 50 次失败。先报失败率与条件分母，再讨论与目标水平的差距。比较两列时还需确认目标覆盖水平、区间宽度和随机数流。

## 执行与停点

运行[本地计数核对](../../resources/code/README.md)，保存设计键、种子策略、版本、失败日志位置。参考[模拟复现清单](../../resources/shared/econometrics-methods/simulation-and-replication-checklist.md)；[执行手册](../../resources/shared/empirical-methods/execution-with-mcp.md)仅用于获准的非核心处理，若环境会外传则不使用。缺少失败记录时交付“分母未知”，即使图形平滑也不要给通过标记。

## Paired-method drill: successful draws are not interchangeable

Imagine two procedures applied to the same 1,000 generated panels. Method A fails on draws 1 through 10. Method B fails on draws 11 through 20. Their per-method counts are identical, yet the two success sets differ. Run these synthetic checks from the pack root:

```bash
python -B resources/code/audit.py counts --attempted 1000 --valid 990 --covered 935
python -B resources/code/audit.py counts --attempted 1000 --valid 990 --covered 938
```

Both should request inspection. The counts establish that each method has ten failures, but the common set contains only 980 panels. Neither output can identify the number of covers on that intersection. Ask the author to locate the existing replication identifiers before interpreting a paired difference. If only aggregates survive, mark the pairing unresolved. Do not invent a correlation between the two coverage indicators or subtract two independent standard errors.

If failures concentrate in panels with the weakest signal, comparisons conditional on joint success may describe a more favorable population than intended. Preserve the unconditional failure counts alongside any common-sample analysis. The diagnostic question for the author is whether dropping failures changes the range over which the method is claimed to work. This is an accounting exercise, not a journal-mandated minimum number of simulations.
