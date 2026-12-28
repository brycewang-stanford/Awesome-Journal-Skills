# Worked Example: Reframing an Introduction for Journal of Environmental Economics and Management

The paper, the aquifer and every number below are invented. No real place or policy is described, and no reference is given because none would be real. In your own introduction, name the two or three closest estimates and say what they could not do.

**The paper.** Twenty-four irrigation districts pump from one aquifer. Nine of them began to charge for pumping between 2012 and 2018. The authors have yearly readings from every well since 2008, when a state law required meters, and a hydrological model of the aquifer.

## Before

> Groundwater depletion is one of the most serious environmental crises of our time, and urgent action is needed. This paper examines whether groundwater pricing can reduce water use. Using a unique panel of wells from 2008 to 2019 and a two-way fixed effects model, we find that pricing significantly reduces extraction. The results hold in a battery of robustness checks. Our findings show that pricing is an effective tool for sustainable water management and should be adopted more widely.

## Diagnosis

- **It opens as advocacy.** "Urgent action is needed" tells an economist nothing. [`jeem-writing-style`](../../skills/jeem-writing-style/SKILL.md) wants the market failure: pumping lowers the water table for neighbours, and the pumper does not pay for that.
- **There is no number a regulator can use.** "Significantly reduces" gives neither the size nor the right fee. [`jeem-topic-selection`](../../skills/jeem-topic-selection/SKILL.md) makes that number the test of fit.
- **It ignores leakage, the first question from the field.** Wells just outside a priced district draw on the same water for free.
- **The estimator does not suit the design.** Districts adopted the fee in different years, and two-way fixed effects then compares late adopters with early ones. [`jeem-identification`](../../skills/jeem-identification/SKILL.md) asks for an estimator that allows effects to differ by cohort.
- **The policy conclusion outruns the result.** "Should be adopted more widely" needs the cost that pumping imposes on others, which only a model of the aquifer supplies ([`jeem-theory-model`](../../skills/jeem-theory-model/SKILL.md)).

## After

> When many farms pump from one aquifer, each cubic metre lifted lowers the water table for the neighbours, and the pump owner does not pay for it. Between 2012 and 2018, nine of the 24 irrigation districts above one aquifer began to charge for pumping, on average $30 per 1,000 cubic metres. A fee that stops at a district line has a weakness: wells on the other side draw on the same water for free. We ask how much of the saving is lost across the line, and what the fee should be once that loss is counted.
>
> Every well has been metered since 2008, so the fee changed the price of water and not how it was measured. We compare wells in priced districts with wells more than 15 km from any of them; pumping in the two groups had moved together for the four years before a fee began. The fee cuts pumping by 14% (95% CI 8 to 20). Unpriced wells within 3 km of the line pump 5% more (1 to 9); between 3 and 15 km we find no change. Because the wells near the line normally draw 40% as much water as the priced ones, about one-seventh of the saving leaks away. Our model of the aquifer puts the cost that 1,000 cubic metres pumped imposes on other users at $41, with a range of $33 to $52 as the discount rate goes from 5% to 2%. With leakage, the best fee these nine districts could set is then about $35 ($28 to $45 over the same range), not far from what they charge. In our calculations, raising it would add little; charging the strip along the line would add much more. Districts chose the fee by vote, so we also report how far the result survives if their pumping was already drifting apart. Our evidence covers fees of $18 to $45 on irrigated field crops and does not bear on closing wells.

## What changed and why

The rewrite states the externality, the design, the size of the response and a fee, in that order, and lets the numbers carry the policy point. Leakage moves from a likely referee objection to the centre of the paper: it is what turns $41 into $35 and shifts the advice from a higher fee to wider coverage. The arithmetic can be checked on the page: 5% of 40 is 2, which is one-seventh of 14, and $41 less one-seventh is about $35. The step from $41 to $35 assumes that a cubic metre pumped just outside the line does the same harm as one pumped inside it, which the model section has to show.

The main table has to support the paragraph with an estimator suited to staggered adoption, a wild cluster bootstrap over the 24 districts, Conley standard errors at several distances and bounds on the pre-trends. The discount rate should be varied in the text, because the fee depends on it.

## Skill links

- [`../../skills/jeem-topic-selection/SKILL.md`](../../skills/jeem-topic-selection/SKILL.md)
- [`../../skills/jeem-writing-style/SKILL.md`](../../skills/jeem-writing-style/SKILL.md)
- [`../../skills/jeem-identification/SKILL.md`](../../skills/jeem-identification/SKILL.md)
- [`../../skills/jeem-theory-model/SKILL.md`](../../skills/jeem-theory-model/SKILL.md)
- [`../../skills/jeem-robustness/SKILL.md`](../../skills/jeem-robustness/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
