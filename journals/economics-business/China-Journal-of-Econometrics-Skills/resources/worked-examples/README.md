# 两张合成诊断卡 / Two synthetic audits

The fragments below are invented for testing; they are not excerpts from submissions or results of published studies. Begin at [cjoe-workflow](../../skills/cjoe-workflow/SKILL.md), then run commands from [resources/code](../code/README.md). Both examples test an author's existing evidence, without creating a core result.

## A · 理论附模拟：95% 的目标覆盖是否达到了？

**作者手中的虚构摘记**：“在独立、固定识别强度的情形下研究区间覆盖。表 A 的有效重复中覆盖率为 96%，故弱识别下也可靠。”已知尝试 1000 次，有效区间 950 个，覆盖 912 个；弱识别单元格来自随样本量下降的识别强度。这里给的是教学记录，不是可直接使用的论文措辞。

**路由：** [理论范围](../../skills/cjoe-theory-audit/SKILL.md) → [模拟分母](../../skills/cjoe-simulation-audit/SKILL.md)。先问定理能否沿变化的参数序列使用。只有固定强度保证时，即便表格数值完美也不能自动把结论推广到弱识别。

```bash
python -B audit.py counts --attempted 1000 --valid 950 --covered 912
python -B audit.py counts --attempted 950 --valid 950 --covered 912
```

| 虚构输入 | 状态 | 有效条件下覆盖率 | 每次尝试产生覆盖区间的比例 | 失败次数 |
|---|---|---:|---:|---:|
| A1 原始记录 | `inspect_failures` (1) | 96% | 91.2% | 50 |
| A2 独立构造的无失败对照 | `counts_consistent` (0) | 96% | 96% | 0 |

The two cases have the same conditional rate. A2 is **not** a repair of A1: deleting 50 attempts would hide the problem. In A1 the conditional Monte Carlo SE is about 0.00636 under independent repetitions. It cannot explain failures away. Check the failure log, the scope of the theorem and the paired comparison set before drawing any conclusion.

## B · 应用预测：四月末可用的究竟是哪一版？

**虚构记录**：“四月末用三月工业指标做下一期预测，训练集最后一个标签已于四月十五日发布。”同一指标的首发日是四月十五日，修订日是五月八日。作者的历史库默认导出最新版。

**路由：** [预测时间轴](../../skills/cjoe-forecast-validation/SKILL.md) → [来源追踪](../../skills/cjoe-data-provenance/SKILL.md)。在同一预测原点只切换输入版本，其他字段保持不变。

```bash
python -B audit.py vintage --origin 2025-04-30T09:30:00+08:00 --first-release 2025-04-15T09:00:00+08:00 --used-release 2025-05-08T09:00:00+08:00 --last-label 2025-04-15T09:00:00+08:00
python -B audit.py vintage --origin 2025-04-30T09:30:00+08:00 --first-release 2025-04-15T09:00:00+08:00 --used-release 2025-04-15T09:00:00+08:00 --last-label 2025-04-15T09:00:00+08:00
```

B1 returns `look_ahead` (1), identifying `used_release`. B2 returns `timestamps_consistent` (0). A first release that existed does not establish that it was actually used. The author must trace the archived input and inspect preprocessing, tuning and every origin. If only a revised series survives, the real-time comparison is unresolved. This is a timing check, not a test of forecast superiority or causality.

**对照问题：** 如果最后一个标签在预测时刻恰好发布，状态为 `verify_order`，需确认先后顺序；只有日期时不要人为补一个午夜时间。

## 不应发生的路由

请求代写审稿意见、把真实修订稿发到公开平台或生成核心假说时，不进入 A 或 B，转到[使用边界](../../skills/cjoe-ai-disclosure/SKILL.md)并停止相应操作。
