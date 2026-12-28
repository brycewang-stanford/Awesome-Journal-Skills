# Worked Example: Reframing an Introduction for The World Bank Economic Review

Everything here is invented: the paper, the experiment, the markets and every number. It describes no real program in Zambia. `(citations)` marks places where a real paper would cite real work.

**The invented paper:** a randomized trial that placed verified public scales in maize markets.

## Before

> Agriculture is the backbone of many developing economies, and smallholder farmers face numerous market failures (citations). One important but understudied problem is the use of inaccurate scales by traders. This paper uses a randomized controlled trial in Zambia to study the effect of providing public scales in rural markets. To the best of our knowledge, this is the first randomized trial on this topic. We find that the intervention significantly reduces cheating at the 1 percent level and has a positive effect on farmers. The results are robust to controlling for baseline characteristics. Our findings suggest that governments should invest in public scales.

## Diagnosis

- **It reads as a project report.** `wber-topic-selection` asks for a mechanism that teaches something beyond the project. "First trial on this topic" is not one.
- **The policy advice skips a step.** Less cheating does not mean more income if buyers lower the price. `wber-identification` asks for market-level responses and cost before advice.
- **No size.** `wber-writing-style` asks for the number an official would quote. "Positive effect on farmers" is not a number.
- **The design's best feature is hidden.** The trial assigned whole markets, which is why it can see prices move. The paragraph does not say so.

## After

> Farmers who sell grain by the sack are paid for the weight that the buyer's scale shows. In maize markets in eastern Zambia we weighed sacks on a reference scale before each sale, without telling farmer or buyer the reading, and found that buyers' scales read 6 percent low on average. A government might hope to remove that loss cheaply by placing a verified scale in the market. Whether farmers keep the money depends on what buyers do next. A buyer who can no longer shade the weight can still lower the price.
>
> We placed a public scale with a paid attendant in 48 of 96 markets, drawn at random within groups defined by district and number of regular buyers, and recorded 120 sales in every market over one season, 11,520 in all. In treated markets the weight that farmers were paid for fell short by 2 percent instead of 6, a drop of 4.0 percentage points (standard error 0.6). The price per recorded kilogram fell too, by 2.5 percent (0.5). Farmers' receipts per true kilogram therefore rose by 1.6 percent (0.7), against the 4.3 percent they would have gained at an unchanged price. The price cut was 3.6 percent in the half of markets with one or two regular buyers and 1.4 percent in the rest (difference 2.2 points, standard error 1.0), a comparison we registered before the trial. We detect no change in the volume sold. For an average market the scale is worth about 1,550 dollars a season to farmers and costs 900, attendant included, but the gain is a transfer from buyers, not new income. Because we assigned whole markets, our estimates include the price response that a trial of individual farmers would miss. They do not include what traders would do if every market had a scale, such as giving up remote ones. For a ministry the lesson is that a public scale returns about a quarter of what short weights cost farmers, and probably less where few buyers compete for the grain.

## What changed and why

The paper is now about who gains when one way of underpaying is closed, a question that travels to other crops and other countries. The first paragraph sets up the doubt that an official would raise, and the second answers it in units that official can use. The design sentence tells the identification referee what was randomized, within what groups and how much was measured; keeping the reference weight secret matters because a farmer who knew it would already have been treated. The advice is narrower than "invest in public scales" and says what the trial cannot show about national scale.

The arithmetic is worth checking in the open. A treated farmer is paid 0.975 × 0.98 = 0.9555 of the true value, a control farmer 0.94, and 0.9555 / 0.94 is a gain of 1.6 percent. The dollar figure assumes 400 metric tons per market at 250 dollars, or 100,000 dollars of grain: 95,550 less 94,000 is 1,550, about a quarter of the 6,000 lost to short weights. The two price cuts average to 2.5 because each group holds half of the markets. The tables should cluster standard errors by market, report balance and any markets lost, and state the distance between treated and control markets, since traders move between them.

## Skill links

- [`../../skills/wber-topic-selection/SKILL.md`](../../skills/wber-topic-selection/SKILL.md)
- [`../../skills/wber-literature-positioning/SKILL.md`](../../skills/wber-literature-positioning/SKILL.md)
- [`../../skills/wber-identification/SKILL.md`](../../skills/wber-identification/SKILL.md)
- [`../../skills/wber-tables-figures/SKILL.md`](../../skills/wber-tables-figures/SKILL.md)
- [`../../skills/wber-writing-style/SKILL.md`](../../skills/wber-writing-style/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
