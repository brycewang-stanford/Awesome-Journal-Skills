# Worked Example: Reframing an Introduction for Review of Accounting Studies

Everything here is invented: the paper, the disclosure rule, the data and every number. `(citations)` marks places where a real paper would cite real work.

**The invented paper:** a model of the allowance for uncollectible receivables, tested on a rule that made listed firms publish a table matching write-offs to the year of the sale.

## Before

> Accounting estimates are pervasive in financial statements and require substantial managerial judgment (citations). Prior studies provide mixed evidence on whether additional disclosure improves the quality of accounting estimates (citations). This paper examines the association between a new disclosure requirement and the quality of the allowance for uncollectible receivables. Using a sample of 1,140 listed firms, we find that the coefficient on the disclosure indicator is negative and significant at the 1 percent level. Cross-sectional tests show that the effect is stronger for some firms. In addition, we present a stylized model in the appendix. Our results should be of interest to standard setters, investors and auditors.

## Diagnosis

- **The model and the test do not meet.** The model sits in an appendix and the cross-sectional test is "stronger for some firms". `revacc-contribution-framing` treats the link between theory and evidence as the best fit at RAST. This paper has both halves and leaves them apart.
- **No friction.** The manager has "judgment", but nothing says what the manager knows, what investors see and when (`revacc-theory-development`).
- **"Quality" is undefined.** `revacc-methods` treats the choice of proxy as part of the design. Here the direction matters: the worry is an allowance that is too low.
- **A star instead of a size.** "Significant at the 1 percent level" does not say how much of the understatement went away (`revacc-tables-figures`).
- **The ending names three audiences and no decision.**

## After

> A new table in the annual report is usually expected to help most where an estimate is hardest to check. For the allowance for uncollectible receivables, the hardest estimates to check are those on receivables that take long to collect, and we show that the table helps least there. In our model a manager who cares about the current share price knows privately how many customers will fail to pay, and chooses the allowance. Investors see the allowance now and the write-offs later. A rule that matches write-offs to the year of the sale exposes an allowance that was too low, but only once the customers default. When receivables are collected quickly, exposure comes while the manager still cares about the price, and the manager understates less. When they are collected slowly, it comes too late to matter. The benefit of the table therefore falls as the collection period grows.
>
> We test this prediction on a rule that listed firms above a revenue threshold had to follow from 2012 and smaller listed firms from 2015. Between 2008 and 2014 we compare 612 early firms with 528 later ones, before and after 2012, separately for fast and slow collectors, split at the median collection period before the rule. We measure understatement as later write-offs less the allowance, scaled by receivables, using write-off totals that every firm already reported, so the measure does not change with the rule. Among fast collectors, understatement falls by 0.5 percentage points of receivables from an average of 1.5 before the rule, a third (standard error 0.12). Among slow collectors it falls by 0.1 from an average of 1.9 (0.13). The difference is 0.4 points (0.18). A shock that hit all large firms alike would not produce it. Allowances rise and we detect no change in write-offs, so the result is unlikely to come from firms granting credit more carefully. This is the pattern the model predicts if the table works by exposing a low allowance while the manager still cares. A standard setter weighing such a rule should ask how soon the truth comes out, not only how uncertain the estimate is. We say nothing about firms near the threshold that may have managed their size, whom we exclude, or about estimates that take decades to settle.

## What changed and why

The first paragraph now carries the friction, the timing and a prediction that runs against intuition, so the reader knows what the data must show before seeing them. The second tests that prediction rather than "whether disclosure matters". Comparing fast with slow collectors is the design's main strength, because a difference between large and small firms alone could have many causes. The result is a size with a standard error, and the last lines give one decision and two limits.

The model goes in the body with intuition first and proofs in an appendix. The tables should show event-time effects for both groups, standard errors clustered by firm, and a second measure of understatement built from cash collected later, because a manager can also choose when to write a receivable off. RAST's abstract has room for 150 words: one sentence for the model, one for the rule, one for the 0.5 against 0.1, one for the standard setter.

## Skill links

- [`../../skills/revacc-topic-selection/SKILL.md`](../../skills/revacc-topic-selection/SKILL.md)
- [`../../skills/revacc-theory-development/SKILL.md`](../../skills/revacc-theory-development/SKILL.md)
- [`../../skills/revacc-methods/SKILL.md`](../../skills/revacc-methods/SKILL.md)
- [`../../skills/revacc-contribution-framing/SKILL.md`](../../skills/revacc-contribution-framing/SKILL.md)
- [`../../skills/revacc-tables-figures/SKILL.md`](../../skills/revacc-tables-figures/SKILL.md)
- [`../../skills/revacc-writing-style/SKILL.md`](../../skills/revacc-writing-style/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
