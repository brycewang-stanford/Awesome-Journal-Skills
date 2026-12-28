# Worked Example: Reframing an Introduction for Journal of Financial Markets

The paper, the exchange and every number below are invented. No real market event is described, and no reference is given because none would be real. In your own introduction, name the three to five closest microstructure papers and what each left open.

**The paper.** Shortly before the close, an exchange publishes the closing auction's order imbalance: the shares waiting to be bought or sold with no order on the other side. It moved the first publication from five minutes before the close to ten. The change reached 412 stocks with an even last digit in their listing code first, and the other 398 six months later. The authors have order-book data for both groups.

## Before

> Information transparency plays a vital role in financial markets. This paper studies the impact of pre-trade transparency on market quality, using high-frequency data on 810 stocks and more than two billion messages. Employing a difference-in-differences approach, we find that earlier disclosure of order imbalances significantly improves liquidity. The effect is stronger for small stocks. Our results are robust to controlling for volatility, volume and market capitalization. This study has important implications for investors and regulators.

## Diagnosis

- **The trading rule never appears.** The reader learns about "transparency" and the size of the dataset, but not what was published, when, or for whom. [`jfm-writing-style`](../../skills/jfm-writing-style/SKILL.md) wants the mechanism and the exact institution in the first paragraph.
- **"Improves liquidity" names no measure and no unit.** Is it auction price pressure, depth or the effective spread? [`jfm-empirical-design`](../../skills/jfm-empirical-design/SKILL.md) asks for the construction and the horizon. Here two of the measures move in opposite directions, and the draft hides it.
- **The best feature of the design is missing.** Assignment by the last digit of a code is close to random. The draft offers controls in its place.
- **No mechanism is tested.** Liquidity suppliers could be moving into the auction, or informed demand could be showing up sooner. [`jfm-identification`](../../skills/jfm-identification/SKILL.md) asks for the evidence that tells the two apart.

## After

> Shortly before the close, an exchange tells traders how many shares are waiting to be bought or sold in the closing auction with nobody on the other side. Publishing this imbalance earlier gives the other side more time to arrive. It may also pull quotes out of the order book while continuous trading is still going on. We study an exchange that moved the first publication from five minutes before the close to ten, for stocks with an even last digit in their listing code (412) six months before the rest (398).
>
> In those six months, price pressure in the closing auction falls by 3.1 basis points in the early group (95% CI 2.0 to 4.2), from a mean of 9.4. We measure pressure as the reversal from the auction price to the mid-quote at 10:00 the next morning, signed by the imbalance. The book pays for part of this: over the last ten minutes of continuous trading, quoted depth falls by 8% and the effective spread widens by 0.6 basis points, from 6.2. Both changes fit liquidity suppliers moving from the book to the auction, and orders against the imbalance do rise by 21%, mostly in the five added minutes. If the earlier feed worked by revealing informed demand sooner, the lasting part of the auction's price move should change as well. It does not (0.2 basis points, 95% CI −0.7 to 1.1). A smaller reversal is a transfer as well as a saving: traders on the crowded side pay less, and those who used to take the other side earn less. We therefore make no claim about total welfare. Because the same firms supply liquidity to both groups of stocks, we also check that depth in the later group did not move when the early group switched; it did not. That check compares before with after, with no untouched group behind it, so it is weaker than the main result.

## What changed and why

A microstructure reader now learns the rule and the assignment in the first paragraph, and the measure and its horizon right after the first result. The cost in the book sits next to the gain in the auction, which makes the paper more interesting and harder to dismiss as a choice of measure. One result that could have gone the other way, the lasting price change, separates the two mechanisms, and the spillover to the control stocks is raised by the authors rather than by the referee.

The tables still have to show the reversal at a second horizon and at the opening price, flat pre-period differences, and standard errors clustered by stock and by day.

## Skill links

- [`../../skills/jfm-topic-selection/SKILL.md`](../../skills/jfm-topic-selection/SKILL.md)
- [`../../skills/jfm-writing-style/SKILL.md`](../../skills/jfm-writing-style/SKILL.md)
- [`../../skills/jfm-identification/SKILL.md`](../../skills/jfm-identification/SKILL.md)
- [`../../skills/jfm-empirical-design/SKILL.md`](../../skills/jfm-empirical-design/SKILL.md)
- [`../../skills/jfm-robustness/SKILL.md`](../../skills/jfm-robustness/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
