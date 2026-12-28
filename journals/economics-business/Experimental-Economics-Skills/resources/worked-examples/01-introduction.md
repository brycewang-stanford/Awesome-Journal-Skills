# Worked Example: Opening an Experimental Economics Paper

The experiment and every number below are invented. No real paper, author or dataset is described.

**The invented paper.** A repeated public-goods game in the laboratory. Groups of 4 stay together for 20 rounds. In each round every member divides 20 tokens between a private and a group account. There are 3 treatments with 36 groups each, 432 participants in all. Each of the 18 sessions had 24 participants and ran all three treatments, two groups of each.

| Treatment | Shown to the group after every round | Mean contribution (tokens) |
|-----------|--------------------------------------|----------------------------|
| Neither | the group total | 8.1 |
| Lowest | the group total and the lowest individual contribution | 7.6 |
| Highest | the group total and the highest individual contribution | 10.4 |

## Before

> Cooperation is essential to the functioning of societies, from climate agreements to the workplace. A large literature has examined the determinants of cooperation. This paper studies the role of information in public goods games. We conduct a laboratory experiment with 432 subjects and three treatments. Using 8,640 observations, we find that information about others has a highly significant effect on contributions (p < 0.001). Our results have important implications for the design of institutions that promote cooperation in the real world.

## Diagnosis

- **The reader never learns what was changed.** "The role of information" is a topic. [`expecon-topic-selection`](../../skills/expecon-topic-selection/SKILL.md) asks for two conditions that differ in one thing.
- **No theory is at stake.** [`expecon-theory-model`](../../skills/expecon-theory-model/SKILL.md) wants a signed prediction from each account, chosen so that they disagree.
- **8,640 observations is the wrong count.** That is 432 people times 20 rounds. Members of a group react to each other, so there are 108 independent observations. [`expecon-robustness`](../../skills/expecon-robustness/SKILL.md) treats this as a first-order fault.
- **It does not say that the feedback was true.** In an experiment about feedback, a referee will wonder. [`expecon-identification`](../../skills/expecon-identification/SKILL.md) puts the no-deception rule first.
- **The last sentence claims too much** for students playing for tokens.

## After

> When members of a group hear what others gave, do they follow the average or the example? In most public-goods experiments the two cannot be told apart, because feedback changes both. We always show the average and change only the example. After every round, all groups see their true total. In one treatment they also see the highest individual contribution, in a second the lowest, and in a third neither. If people match what others give on average, the added number carries no weight and the three treatments should look alike. If they follow the example they are shown, contributions should rise when it is the highest and fall when it is the lowest.
>
> Groups of four played 20 rounds, 36 groups in each treatment, with all three treatments run in every session. Every number shown to participants was true, and one randomly drawn round was paid in cash. Our pre-registered comparison is Highest against Lowest, tested on group means. Contributions are 2.8 tokens higher when the highest is shown, 14 percent of the endowment (95 percent confidence interval 1.1 to 4.5; permutation test, p = 0.002). So people do not respond to the average alone. Whether a good and a bad example pull equally hard is an open question. Against the treatment that shows neither, the highest contribution adds 2.3 tokens (p = 0.02 after correction for two secondary tests), while the lowest takes away only 0.5 (p = 0.56). It is tempting to conclude that people follow a good example more readily than a bad one. Our data do not establish it: the two responses differ by 1.8 tokens, with an interval from −1.1 to 4.7. With 36 groups in each treatment we had 80 percent power to detect a difference of 2.4 tokens between any two of them, so a modest harmful effect of showing the lowest contribution remains possible.

## What changed and why

The paper now rests on one manipulated line of feedback, and each theory has something to lose. The primary test, its unit and its size come before the secondary ones, which are corrected and labelled. True feedback and paid rounds are stated in the text, where a referee looks for them. The null for Lowest is reported with the power behind it and is not presented as proof of no effect. One effect being significant and the other not does not make them different, so the text tests the gap between them and says that the test is inconclusive. The claim about real-world institutions is gone; the discussion can say what a student sample does and does not support.

## Skill links

- [`../../skills/expecon-topic-selection/SKILL.md`](../../skills/expecon-topic-selection/SKILL.md)
- [`../../skills/expecon-theory-model/SKILL.md`](../../skills/expecon-theory-model/SKILL.md)
- [`../../skills/expecon-identification/SKILL.md`](../../skills/expecon-identification/SKILL.md)
- [`../../skills/expecon-robustness/SKILL.md`](../../skills/expecon-robustness/SKILL.md)
- [`../../skills/expecon-writing-style/SKILL.md`](../../skills/expecon-writing-style/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
