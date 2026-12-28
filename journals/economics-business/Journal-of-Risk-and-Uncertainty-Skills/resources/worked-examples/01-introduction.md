# Worked Example: Reframing an Introduction for Journal of Risk and Uncertainty

The paper, the experiment and every number below are invented. Text in square brackets marks a place where a real paper needs its primary citations.

**The invented paper.** An incentivized experiment on the premium people pay to bring a risk to zero. It asks whether probability weighting explains that premium.

## Before

> Risk is an unavoidable part of everyday life, and understanding how people respond to it is important for policy. It is well known that people like certainty. In this paper we run an online experiment with 486 participants to study preferences for eliminating risk. We find that participants are willing to pay significantly more to eliminate a risk than to reduce it (p < 0.01). We also find a significant effect of framing. Our results show that people are irrational and that policy makers should take zero-risk bias into account.

## Diagnosis

- **No primitive is named.** [`jru-topic-selection`](../../skills/jru-topic-selection/SKILL.md) wants a claim about a parameter or a function. "People like certainty" is a behavior that several models can produce.
- **No model is put at risk.** [`jru-theory-model`](../../skills/jru-theory-model/SKILL.md) asks which choice a model forbids. The best result in the paper, hidden behind the word "framing", is one that expected utility and cumulative prospect theory both forbid.
- **The elicitation is invisible.** [`jru-identification`](../../skills/jru-identification/SKILL.md) asks how choices were paid and which assumption makes the answers truthful.
- **Stars replace amounts.** [`jru-writing-style`](../../skills/jru-writing-style/SKILL.md) wants a signed magnitude with its precision, in money.
- **"Irrational" overreaches.** The design rejects a class of models for one task and one stake.

## After

> People pay extra to bring a risk to zero. Probability weighting offers a ready explanation: the last few percentage points before zero carry more weight than the same points elsewhere on the scale. That explanation also makes a second prediction. If people weight the total probability of a loss, then removing one cause of the loss while another remains should be worth no more than any other cut of the same size from the same starting risk. If this prediction fails, the premium for zero is not evidence about the weighting function alone. Nor can the value people place on a program that eliminates one hazard be carried over to a program that trims the total risk by the same amount.
>
> We test it with 486 participants. Each holds €40 earned in an earlier session and faces a known chance of losing €20. Using price lists, with one randomly chosen decision paid, we elicit what they would pay to cut that chance by five percentage points, a cut worth €1.00 in expectation. Going from 5 percent to zero is worth €1.94 on average (s.e. 0.07). To test the prediction we divide the participants at random. Half see a bag of 100 balls in which 15 red balls lose, and pay €1.22 (s.e. 0.06) to have five of them replaced by safe balls. The other half see 5 red and 10 blue losing balls, and pay €1.71 (s.e. 0.08) to have the red ones replaced. Probabilities and payoffs are the same in both bags, yet the second price is €0.49 higher (s.e. 0.10). Expected utility, rank-dependent utility and cumulative prospect theory all predict no difference, because each depends only on the probability of each outcome. Of the €0.72 premium for reaching zero, about two thirds therefore appears when a named hazard disappears and the total risk does not. A model that weights each losing color separately does allow a gap, and studies of event splitting have shown that dividing an outcome can change choices [primary papers]; we put a price on that division and set it against the premium for zero. Our estimates assume that participants treat each decision in isolation. They concern known probabilities and a €20 loss, and say nothing about hazards whose probabilities are unknown.

## What changed and why

The paper now opens on a prediction that a familiar model makes and that the data can refute, so a decision theorist has a reason to continue. The treatment that the draft called "framing" becomes the test: same probabilities, same payoffs, different price. The final sentences state the isolation assumption behind the payment rule and keep known risk apart from ambiguity, two points a JRU referee would otherwise raise.

## Skill links

- [`../../skills/jru-topic-selection/SKILL.md`](../../skills/jru-topic-selection/SKILL.md)
- [`../../skills/jru-theory-model/SKILL.md`](../../skills/jru-theory-model/SKILL.md)
- [`../../skills/jru-identification/SKILL.md`](../../skills/jru-identification/SKILL.md)
- [`../../skills/jru-literature-positioning/SKILL.md`](../../skills/jru-literature-positioning/SKILL.md)
- [`../../skills/jru-writing-style/SKILL.md`](../../skills/jru-writing-style/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
