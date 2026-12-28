# Worked Example: Reframing an Introduction for Journal of Money, Credit and Banking

The paper, the reform, the data and every number below are invented. Text in square brackets marks a place where a real paper needs the country's name or a real citation.

**The invented paper.** A central bank starts to accept loans to small firms as collateral. The authors use a credit register to compare lending to the same firm by banks that gained more and less from the change.

## Before

> Monetary policy transmission is a central topic in economics. Since the global financial crisis, central banks around the world have introduced a range of unconventional measures, including changes to their collateral frameworks. However, the effects of collateral policy on bank lending are not well understood. In this paper we use a unique loan-level dataset to study how a change in eligibility rules affected lending to small firms. We estimate difference-in-differences regressions and find positive and statistically significant effects that are robust to a battery of checks. Our results have important policy implications for central banks.

## Diagnosis

- **The policy question arrives late and vague.** [`jmcb-topic-selection`](../../skills/jmcb-topic-selection/SKILL.md) wants the object, the channel and the lever in one sentence. The lever here is the list of eligible collateral, and it is never named as a choice.
- **Supply or demand?** A banking referee will ask this first, and the paragraph has no answer. [`jmcb-identification`](../../skills/jmcb-identification/SKILL.md) asks for fixed effects that absorb each firm's demand.
- **"Positive and statistically significant" has no size.** [`jmcb-writing-style`](../../skills/jmcb-writing-style/SKILL.md) puts the headline magnitude in the first paragraphs.
- **"Unique dataset" is offered as the contribution.** [`jmcb-literature-positioning`](../../skills/jmcb-literature-positioning/SKILL.md) asks what the data settle.
- **"Important policy implications" names none**, and nothing says what the design leaves open.

## After

> When a central bank accepts small-business loans as collateral, do small firms get more credit, or do banks simply borrow more cheaply against loans they would have made anyway? In March 2016 the central bank of [country] began to lend against loans to small and medium-sized firms, which banks could not pledge before. Banks differed widely in what they gained: at the end of 2015 the newly eligible loans were 4 percent of assets at the bank on the 25th percentile and 16 percent at the bank on the 75th. We use the credit register for 2013 to 2017 and 21,400 firms that borrow from at least two of the country's 48 banks, and we compare lending to the same firm in the same quarter by banks that gained more and less. Moving from the 25th to the 75th percentile raises credit to a given firm by 2.6 percent after four quarters (s.e. 0.9, clustered by bank, the level at which exposure varies) and lowers the loan spread by 11 basis points (s.e. 4).
>
> Because each comparison holds the firm and the quarter fixed, a general rise in the firm's demand for credit cannot produce this gap. A firm that wanted more from one bank in particular could, so we also compare only banks that specialize in the same industry; the estimate is then 2.4 percent (s.e. 1.0). We measure exposure before the reform was announced, and lending by more and less exposed banks moved together over the twelve quarters before it. The effect sits where a collateral channel would put it: 4.1 percent (s.e. 1.2) at banks that were short of eligible securities, and 0.7 percent (s.e. 0.8) at banks that had plenty. [Closest study] finds that lending rises after a reform of this kind, but works from bank totals, which mix supply with borrowers' demand. Our estimate isolates a shift in supply between banks. Whether total credit rose is a separate question, and here the evidence is weaker: across firms we can no longer hold demand fixed. When we add up each firm's borrowing from all its banks, the same difference in exposure goes with 0.9 percent more credit (s.e. 0.6). That is a third of the bank-level effect and not distinguishable from zero, which suggests that much of the new credit replaced loans from other banks. For a central bank, a wider collateral list relieves banks that lack securities. Our results do not show that it raises total lending to small firms.

## What changed and why

The first sentence is now a choice between two accounts of the same policy, and the design is built to tell them apart. The demand objection is answered before a referee can raise it, and the split by scarcity of securities shows the channel at work. The last sentences report the firm-level estimate that weakens the paper's own policy message, which is what [`jmcb-robustness`](../../skills/jmcb-robustness/SKILL.md) means by a transparent boundary.

## Skill links

- [`../../skills/jmcb-topic-selection/SKILL.md`](../../skills/jmcb-topic-selection/SKILL.md)
- [`../../skills/jmcb-literature-positioning/SKILL.md`](../../skills/jmcb-literature-positioning/SKILL.md)
- [`../../skills/jmcb-identification/SKILL.md`](../../skills/jmcb-identification/SKILL.md)
- [`../../skills/jmcb-robustness/SKILL.md`](../../skills/jmcb-robustness/SKILL.md)
- [`../../skills/jmcb-writing-style/SKILL.md`](../../skills/jmcb-writing-style/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
