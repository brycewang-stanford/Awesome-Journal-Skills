# Worked Example: Opening an Economic Policy Paper

The paper, its data and every number below are invented. No real dataset or program result is described.

**The invented paper.** The subject is household grants for heat pumps in 11 European countries, 2021–2025. The data are 212,000 installer invoices, each showing the price before the grant. The countries changed their grants 14 times: 8 changes to grants that pay a percentage of the bill, 6 to grants that pay a fixed sum. The authors compare air-to-water systems, which qualified, with air-to-air units, which never did, in the same country and month. A percentage grant grows when the price grows, so the authors measure each change in the grant at the prices charged before it.

## Before

> Subsidies for low-carbon technologies are a key instrument of climate policy, and their incidence is an important question in public economics. This paper estimates the pass-through of heat pump subsidies using a staggered difference-in-differences design and a rich invoice-level dataset. We estimate log(p_ict) = α_ic + γ_ct + β·Grant_ict + ε_ict and find that β is positive and significant at the 1% level. The results are robust to a wide range of specifications. Our findings contribute to the literature on tax incidence and have important implications for policymakers.

## Diagnosis

- **No decision is named.** [`ecopol-topic-selection`](../../skills/ecopol-topic-selection/SKILL.md) asks what someone has to decide now. Here it is concrete: pay a share of the bill, or a fixed sum?
- **The regression comes before the finding, and stars stand in for size.** [`ecopol-writing-style`](../../skills/ecopol-writing-style/SKILL.md) wants the magnitude in units an official can repeat, and [`ecopol-tables-figures`](../../skills/ecopol-tables-figures/SKILL.md) wants a confidence interval, not asterisks.
- **The reader is not told why the estimate is credible.** [`ecopol-identification`](../../skills/ecopol-identification/SKILL.md) asks for one sentence without notation, and for inference suited to 11 countries.
- **"Important implications for policymakers" states none.** A policy discussant will ask what to do with the result.

## After

> Governments across Europe are renewing the grants they pay households to replace a boiler with a heat pump. Each has to choose between two designs: pay a share of the bill, or pay a fixed sum. We show that the choice affects who receives the money. Under grants that paid a share of the bill, each additional €1,000 raised the installer's price, before the grant, by €310 (95 percent confidence interval €180 to €440). Under fixed grants it raised the price by €90 (−€30 to €210). So households kept about €690 of each additional €1,000 under the first design and about €910 under the second. The rest went to higher prices. The price response to percentage grants was about twice as large where households waited more than three months for an installer (€420, interval €270 to €570) as elsewhere (€200, €80 to €320).
>
> The estimate rests on a simple comparison. When a country changed its grant, we look at how the price of heat pumps that qualified moved against the price of units from the same installers that did not qualify, in the same month. We value each change in the grant at the old prices, so that a price rise cannot pass for a bigger grant. Fourteen changes in 11 countries, compared in 212,000 invoices, give us our answer; the intervals allow for the small number of countries. Two cautions belong next to it. Installers fit both kinds of unit, so when grants fill their order books the price of the second kind may rise too, and we would then understate the effect; if households turn away from the second kind and its price falls, we would overstate it. And countries chose their own design. The gap of €220 between the two designs (€40 to €400) could partly reflect what kind of country picks which. Two countries did switch from a percentage to a fixed sum, and prices moved as our estimates predict, but two cases cannot settle it. Our advice is therefore limited: where installers are short of capacity, a fixed sum is the safer design; where they compete for work, the choice matters less.

## What changed and why

The decision opens the paper and returns, qualified, in the last sentence, so a policy discussant knows what is being recommended and to whom. Effects are in euros per €1,000 with intervals, and the design is explained without an equation; the estimator, the wild-cluster bootstrap ([`ecopol-robustness`](../../skills/ecopol-robustness/SKILL.md)) and the regression tables move to the appendix. The two cautions are the ones an academic discussant would raise first. Since the comments will be printed beside the paper, it is better to meet them on page one. The advice is limited to the case the evidence covers, markets where installers are scarce.

## Skill links

- [`../../skills/ecopol-topic-selection/SKILL.md`](../../skills/ecopol-topic-selection/SKILL.md)
- [`../../skills/ecopol-identification/SKILL.md`](../../skills/ecopol-identification/SKILL.md)
- [`../../skills/ecopol-robustness/SKILL.md`](../../skills/ecopol-robustness/SKILL.md)
- [`../../skills/ecopol-tables-figures/SKILL.md`](../../skills/ecopol-tables-figures/SKILL.md)
- [`../../skills/ecopol-writing-style/SKILL.md`](../../skills/ecopol-writing-style/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
