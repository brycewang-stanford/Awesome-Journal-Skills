# A change of basis is not a growth rate / 换口径不等于增长

**Synthetic exercise.** All numbers and labels are invented. This is a check on an existing claim, not a paper or a suggested research hypothesis.

## 作者提供的材料

表 1 报告某行业产出由 100 增至 119，口径调整后可比增速为 19%。同时，附表给出了基期按新范围回算的数值 112。假设三个数都是同一计量单位、同一价格基础下可加总的水平量。并未给出可独立验证回算过程的微观资料。

| Question | Calculation | Interpretation |
|---|---|---|
| What happened to the published level? | 119 − 100 = 19 | Total difference across the break |
| What was added by reclassification? | 112 − 100 = 12 | Same period, different boundary |
| What changed on a common basis? | 119 − 112 = 7 | Same boundary, different period |
| What is comparable growth? | 100 × 7 / 112 = 6.25% | Denominator is the restated baseline |

**判定：**19% 是用旧口径的基期数计算出来的变动，不能标成同口径增速。差额能对上（12 + 7 = 19），但这不代表可以把 12% 和 6.25% 直接相加。需要作者复核基期重分类清单与计价口径，不能仅凭算术一致认定 112 正确。

## Replay from the pack root

```sh
python resources/code/check_bridge.py resources/worked-examples/wrong-base.csv
```

Expected: exit 1 and `MISMATCH T1: basis=12 change=7 total=19 expected_pct=6.25 reported_pct=19.00`.

```sh
python resources/code/check_bridge.py
```

Expected: exit 0. In the corrected [CSV](bridge.csv), T1 reports 6.25%. A second synthetic exhibit A1 checks a decline: 90 → 80 → 76, giving −5.00% on the common basis. A missing restated value is an input error, not a zero change. See the [script contract](../code/README.md).

## Editing and handoff

- **Measurement**: request the concordance or report that the comparable rate is conditional on the supplied restatement. Do not interpret current-price change as real growth without a price basis.
- **Display**: find every instance of the disputed quantity, including notes, an online exhibit and the English summary. Retain 19 where it denotes the cross-basis level difference.
- **Replication**: associate both IDs with a script, source version and log. Preserve a record of the mismatch and successful rerun. Do not publish the incorrect fixture as a real result.
- **Limitation**: the demonstration is arithmetic for additive levels. It says nothing about the validity of chain-linking, causal effects or authorization to share underlying data.

[Measurement checks](../../skills/tjyj-measurement/SKILL.md) · [Handoff example](handoff.md)
