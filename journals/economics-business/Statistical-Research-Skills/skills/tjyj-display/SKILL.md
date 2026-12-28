---
name: tjyj-display
description: "Use when preparing figures, tables or online exhibits for 《统计研究》 (Statistical Research). Check units, rounding, labels and black-and-white line styles against the journal’s layout file and map every displayed result back to an auditable computation."
---

# 《统计研究》 · 图表与附件 | Exhibits and supplements

Use this on the author’s own exhibits, table notes and online supplements. The [layout file, sections II–IV](../../resources/official-source-map.md) gives journal-specific presentation rules; [the data specification](../../resources/official-source-map.md) extends reproduction to online exhibits. An attractive chart is not evidence that the right statistic was plotted. Keep the input unchanged and prepare an itemized audit.

## Match each display to an output

Record `ID | data vintage | script/output | population | unit | transformation | precision | location`. Include appendix tables referred to only in footnotes. Compare the underlying unrounded result, display conversion and printed value in that order. If a discrepancy first appears in a unit conversion, do not rerun an estimator to make a number agree.

A synthetic rate rises from 0.040 to 0.050. In a table marked (%) the entries should be 4.0 and 5.0 at one decimal place. The increase is 1 percentage point, or 25% relative to the original rate. If the English abstract says “one percent”, ask which quantity was intended. Do not silently choose. For growth rates distinguish year-on-year, annualized quarterly and cumulative measures.

## Apply the journal's format without changing the result

- Check the table title above the table, notes below, unit toward the upper right and decimal alignment within comparable columns. The layout generally calls for three-line tables, with permitted separators. Avoid converting a useful statistical distinction into decoration.
- Check the layout’s limits on integer and fractional digits. If a monetary value has six integer digits in yuan, rescale the **entire** column to a stated unit. Example: 123456 yuan is 12.3456 万元, or 12.35 万元 at two places. Reconcile totals using unrounded values. Label any rounding residual instead of changing one row by hand.
- A tiny positive estimate rounded to zero is not an exact zero. Distinguish zero, missing, suppressed and not applicable. Never back-solve confidential cells from totals. For a quantity too small to display, ask whether a different unit or an explicit bound would preserve its meaning.
- Check figures at intended print size in monochrome. The layout specifies a boxed plot, inward ticks, no ticks on the upper edge, units inside the axes and a borderless legend in unused plot space. Distinguish curves by black line patterns rather than by color or markers. Verify the same observations and scale survive export.
- Do not remove points, smooth away deviations or introduce visual features that change interpretation. The journal’s AI policy protects original figure information. Ask the author to regenerate a problematic graph from its checked output rather than altering a raster image.

## Keep attachments synchronized

Check references in reading order. A table displaced to an online file still needs a body callout, an unambiguous attachment label and a reproduction path. Distinguish the first website-attachment footnote from later short references. Check a single attachment separately; do not leave an orphaned “下同”. Verify anonymous filenames and embedded properties with [anonymity](../tjyj-anonymity/SKILL.md).

Return an exhibit register with **verified**, **mismatch** or **not inspected** per item. Use [execution-with-mcp](../../resources/shared/empirical-methods/execution-with-mcp.md) for permitted numerical comparisons. If only a PDF is available, report checks of the visible marks separately from reconstruction: a legible image cannot establish the data vintage, clean-room reproducibility or editability of the original.

## Worked check: an apparent inconsistency due to rounding

```text
Synthetic inputs in yuan: 12,349 + 12,349 = 24,698.
Printed column in 万元 to two places: 1.23 + 1.23, total 2.47.
Recompute: 24,698 / 10,000 = 2.4698, which rounds to 2.47.
Diagnosis: the total uses unrounded inputs. Displayed components add
to 2.46 only because each cell was rounded separately.
Next step: retain the calculated total, verify the unit heading and
flag the rounding discrepancy for the table note. Do not change
one component to 1.24 simply to force the printed sum.
```
