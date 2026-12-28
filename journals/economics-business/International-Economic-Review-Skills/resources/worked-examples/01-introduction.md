# Worked Example: Opening a Theory Paper for International Economic Review

The paper is invented, and so is the numerical illustration (normal demand, chosen parameters). No citation is given: `[refs]` marks where the authors would cite real work.

**The paper.** Two hospitals each choose a capacity before demand is known. Under a mutual-aid pact, a hospital with spare capacity must serve the other's overflow at a price *p* per unit. Serving a unit of one's own demand is worth *v*, and a unit of capacity costs *c* < *v*. Demands have a joint distribution that is symmetric between the two, has a positive density and allows any correlation. Does the pact raise or lower the capacity each hospital builds?

## Before

> Mutual-aid agreements between hospitals are of great policy importance, as recent health crises have shown. This paper develops a game-theoretic model of capacity choice under mutual aid. We assume that demand is normally distributed and independent across hospitals. Under standard conditions, an equilibrium exists. We solve the model numerically and find that mutual aid reduces capacity, which confirms that free-riding is a serious problem. Policymakers should therefore regulate mutual-aid agreements.

## Diagnosis

- **It leads with policy importance.** [`ier-writing-style`](../../skills/ier-writing-style/SKILL.md) puts the gap in understanding first; at IER, in this pack's reading, the case rests on the result.
- **"Under standard conditions, an equilibrium exists" proves nothing.** [`ier-theory-model`](../../skills/ier-theory-model/SKILL.md) wants the condition, the proof and what the condition means.
- **The result may be an accident of the numbers.** Normal, independent demand and one set of parameters cannot show that aid reduces capacity in general. In fact it does not: the sign depends on the price of aid, which the draft never mentions.
- **Only hospital economists would read on.** [`ier-topic-selection`](../../skills/ier-topic-selection/SKILL.md) asks for a second audience. Electricity networks and fire services also pool reserves.

## After

> When two organizations promise to cover each other's shortfalls, does each keep more in reserve or less? The usual answer is less, since the partner's reserve stands in for one's own [refs]. That answer looks at one side of the promise. Spare capacity also earns the aid price when the partner runs short. We study two symmetric members who choose capacity before demand is known and trade aid at a fixed price per unit, and we show that the sign of the effect turns on that price. The pact raises capacity if and only if the price exceeds a share *b*/(*a* + *b*) of the value of a served unit. Both terms are probabilities, evaluated at the capacity each member would choose alone: *b* that a member runs short while the pair together has enough, and *a* that a member has slack while the pair together is short.
>
> The result holds for any symmetric joint distribution of demand with a positive density, whatever the correlation, and for every price between zero and the value of a served unit the symmetric equilibrium is unique. The reason is simple. An extra unit is worth its full value when its owner and the pair are both short, the aid price when only the owner or only the pair is, and nothing when neither is, so its worth can only fall as capacity grows. The same argument gives the price that makes private capacity efficient, *a*/(*a* + *b*) of the value, now evaluated at efficient capacity. Free aid always leaves too little capacity, and aid priced at full value always too much. The threshold can be high. With normal, independent demands and members who alone would run short one time in ten, aid raises capacity only when its price is above 86 percent of the value of a served unit; with a correlation of one half the figure is 73 percent. The argument depends on there being two members. With three or more, the rule for rationing scarce aid enters as well and the formula changes, as we show by example. Hospitals are our running case, but the model fits any two members that pool reserves at a set price, such as electricity networks or fire services.

## What changed and why

The question is now general, and the answer, with its exact condition, arrives in the first paragraph. The assumption that carried the draft, normal independent demand, has become an illustration, and the claim holds without it. Existence and uniqueness are stated for a named class of distributions with the economics behind them, and the full proof goes to the appendix. The place where the result stops, a third member, is announced as part of the finding. The normal example can be checked in a few lines of code: with a 10 percent chance of running short and independent demands, *b* = 0.0775 and *a* = 0.0125, and 0.0775/0.0900 = 0.86.

One comparison is still missing. Operations research has models of two retailers who transfer stock to each other at a set price, and their structure is close to this one. [`ier-literature-positioning`](../../skills/ier-literature-positioning/SKILL.md) asks for one checkable sentence on what the closest paper could not do and this one can. A referee will want it before the model section.

## Skill links

- [`../../skills/ier-topic-selection/SKILL.md`](../../skills/ier-topic-selection/SKILL.md)
- [`../../skills/ier-theory-model/SKILL.md`](../../skills/ier-theory-model/SKILL.md)
- [`../../skills/ier-literature-positioning/SKILL.md`](../../skills/ier-literature-positioning/SKILL.md)
- [`../../skills/ier-writing-style/SKILL.md`](../../skills/ier-writing-style/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
