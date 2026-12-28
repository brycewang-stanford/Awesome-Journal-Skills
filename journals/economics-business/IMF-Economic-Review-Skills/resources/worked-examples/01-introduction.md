# Worked Example: Opening a Cross-Country Paper for IMF Economic Review

The paper, the dataset and every number below are invented. No citation is given: `[refs]` marks where the authors would cite real work.

**The paper.** Does a stronger dollar cut imports more in countries that pay for their imports in dollars? The panel covers 36 emerging-market and low-income economies, quarterly, from 2005 to 2022. The exposure variable is the share of non-US imports invoiced in dollars, measured before 2005 and held fixed. Movements in the dollar are instrumented with US monetary policy surprises, taken from a narrow window around announcements. The regressions include country and quarter fixed effects, so the estimate compares more exposed with less exposed countries in the same quarter.

## Before

> The US dollar plays a dominant role in the international monetary system, and a large literature studies its effects on the global economy [refs]. This paper investigates the relationship between dollar invoicing and imports in emerging markets using a new and comprehensive dataset. We find that dollar appreciation has a statistically significant negative effect on imports, and the results are robust to a battery of tests. Our findings have important implications for policymakers, who should reduce their dependence on the dollar.

## Diagnosis

- **The answer has no size.** "Statistically significant negative effect" gives neither reader anything to quote. [`imfer-writing-style`](../../skills/imfer-writing-style/SKILL.md) asks for the magnitude in policy units on page one.
- **The rival explanation is not faced.** A strong dollar comes with tight global finance, and that alone cuts imports. [`imfer-identification`](../../skills/imfer-identification/SKILL.md) expects the global financial cycle to be named at the outset.
- **The claim is wrong for the design.** With quarter fixed effects the paper cannot say what a stronger dollar does to the average country, only how much more it hurts the more exposed.
- **"Reduce their dependence on the dollar" is not a decision** anyone at a central bank takes this year, and nothing in the estimates evaluates it.

## After

> When the dollar strengthens, a central bank in an emerging market has to decide what its reserves are for. It can sell them to hold up the currency, or lend them to banks and importers that have run short of dollars. The choice depends on why imports fall. If the reason is price, supporting the currency goes to the cause. If importers buy on credit in dollars and cannot finance the larger bill, part of the damage would remain even at a steadier exchange rate.
>
> We measure how much of the fall comes with dollar invoicing itself. In 36 emerging-market and low-income economies between 2005 and 2022, a 10 percent appreciation of the dollar lowers import volumes after four quarters by 2.4 percent more where the dollar share of invoicing is at the 75th percentile (84 percent) than where it is at the 25th (51 percent). The 95 percent interval, −4.3 to −0.8, is valid even if the instrument is weak and allows for errors correlated across countries. Quarter effects remove whatever hits all countries alike, including the common part of the global financial cycle; letting US surprises act separately through each country's external dollar debt, its financial openness and its commodity exports leaves the estimate at −2.2. Dropping one country at a time moves it between −2.0 and −2.7. About two-thirds of the gap comes from goods usually bought on supplier credit, which are 40 percent of imports. That points to importers' working capital, and so to dollar liquidity as an instrument to weigh beside intervention. It does not show that a lending facility would work, since we observe none, and our design is silent on how much the average country loses when the dollar rises.

## What changed and why

The paper now starts from a choice an official faces and says which fact would tip it. The number comes with its comparison (75th against 25th percentile), its horizon and its interval, and the two objections an IMFER referee raises first, the global cycle and one dominant country, are answered in the same paragraph. The policy sentence stops where the evidence stops: the credit result says where to look, and the text says that no facility was observed. What identification still rests on, that no other channel of a US surprise is stronger where dollar invoicing is higher, belongs in the first paragraph of the empirical section. So does a rival reading of the credit result: goods bought on supplier credit may also be the goods whose demand reacts most to price.

## Skill links

- [`../../skills/imfer-topic-selection/SKILL.md`](../../skills/imfer-topic-selection/SKILL.md)
- [`../../skills/imfer-identification/SKILL.md`](../../skills/imfer-identification/SKILL.md)
- [`../../skills/imfer-robustness/SKILL.md`](../../skills/imfer-robustness/SKILL.md)
- [`../../skills/imfer-writing-style/SKILL.md`](../../skills/imfer-writing-style/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
