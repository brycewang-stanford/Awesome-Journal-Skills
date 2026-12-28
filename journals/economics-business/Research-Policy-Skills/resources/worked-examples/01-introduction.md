# Worked Example: Reframing an Introduction for Research Policy

Everything here is invented: the paper, the national program, the data and every number. `(citations)` marks places where a real paper would cite real work.

**The invented paper:** an evaluation of a program that opened public testing laboratories to outside firms in stages.

## Before

> Innovation is a key driver of economic growth (citations). Small and medium-sized enterprises face many barriers to innovation, and governments around the world have introduced policies to support them (citations). This paper examines the impact of a policy that opened public laboratories to firms. Using a difference-in-differences model with firm and year fixed effects and the log of patents plus one as the dependent variable, we find that the policy has a positive and significant effect on innovation. The results are robust to a series of tests. We contribute to the literature by providing the first evidence from this country, and our findings have important implications for policymakers.

## Diagnosis

- **It reads as applied economics with "innovation" in the first line.** `respol-topic-selection` asks which debate in innovation studies the question joins. Here it could be absorptive capacity (what must a firm already know to use outside knowledge?) or the role of public research organizations. The paragraph names neither.
- **The contribution is a result plus a country.** `respol-contribution-framing` asks for a before and an after: what did scholars believe about these laboratories, and what should they believe now?
- **"Innovation" means patents, silently.** `respol-methods` asks what the indicator captures and misses.
- **The estimator does not fit.** Log of patents plus one mishandles the zeros, and two-way fixed effects can mislead when laboratories open in different years (`respol-data-analysis`).
- **The policy line could end any paper.** No lever is named.

## After

> A small manufacturer that cannot prove a part meets its tolerance cannot sell it, and has little reason to patent it. Many governments therefore open public testing laboratories to firms, and the usual argument is about cost: small firms cannot afford the equipment. If that is right, firms without equipment of their own should gain most. We find the reverse. The reason matters for innovation research, which has treated access to a public laboratory's machines and access to its staff as one service, and for the design of programs that sell the first without the second.
>
> We study a national program that opened 31 laboratories to outside firms in four waves between 2009 and 2016. The order followed the schedule of building renovations, not local demand. We follow 2,480 small manufacturers from 2005 to 2015, each within 40 kilometers of a laboratory in its own technical field, and compare firms near laboratories that had opened with firms near laboratories still waiting; firms near the last wave serve only as comparisons. Opening raises patent families by 0.05 per firm and year on a mean of 0.42, about 12 percent (95 percent confidence interval: 4 to 20). New products entered in the national trade directory, which do not depend on a firm's habit of patenting, rise by a similar share. Among the 60 percent of firms that owned test equipment before any laboratory opened the gain is 0.07 families, 15 percent of their mean of 0.46; among the rest it is 0.02, 6 percent of a mean of 0.36, and cannot be told apart from zero (difference 0.05; 95 percent confidence interval: 0.01 to 0.09). The order is the same within each size class, so it does not simply reflect larger firms. Saved equipment costs cannot easily explain this. It fits an account based on absorptive capacity (citations): laboratory staff teach firms how to measure, and a firm that already runs its own tests can use the lesson. If that channel is the main one, a program that rents out machine time alone would miss most of the gain. We observe patents and product entries, not the teaching itself. Firms that own test equipment may also have better engineers, so the channel is our interpretation, not a second estimate. The evidence covers small manufacturers in one country.

## What changed and why

The first paragraph states the standard argument, derives a prediction from it and says that the prediction fails, so the paper opens on a disagreement about mechanism, and the disagreement leads to absorptive capacity, a debate the journal's readers know. The second gives the source of variation, the comparison group, the size of the effect with its interval, and a second indicator that does not share the weakness of patents. The policy line names a lever, machine time versus staff time, and is worded as conditional because the design shows who gains, not why.

The methods section still owes the reader four things: count models estimated wave by wave, pre-opening trends, evidence that the renovation schedule was unrelated to local industry, and inference clustered by laboratory. With 31 laboratories that last item means a wild cluster bootstrap. The two subgroup estimates average to the headline (0.6 × 0.07 + 0.4 × 0.02 = 0.05), and so do the means (0.6 × 0.46 + 0.4 × 0.36 = 0.42); check this in your own paper before a referee does.

## Skill links

- [`../../skills/respol-topic-selection/SKILL.md`](../../skills/respol-topic-selection/SKILL.md)
- [`../../skills/respol-contribution-framing/SKILL.md`](../../skills/respol-contribution-framing/SKILL.md)
- [`../../skills/respol-methods/SKILL.md`](../../skills/respol-methods/SKILL.md)
- [`../../skills/respol-data-analysis/SKILL.md`](../../skills/respol-data-analysis/SKILL.md)
- [`../../skills/respol-writing-style/SKILL.md`](../../skills/respol-writing-style/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
