# Worked Example: Reframing an Introduction for Journal of the Association for Information Systems

Everything here is invented: the paper, the company in its opening, the construct and its name. The example is a conceptual paper for the **Theory** category, so there is no dataset and no estimate. `(citations)` marks places where a real paper would cite real work.

**The invented paper:** a theory of what happens to settings in enterprise software after the people who chose them have left.

## Before

> Enterprise systems are critical to the digital transformation of organizations (citations). As organizations grow, their systems become increasingly complex, and configuration management has emerged as an important challenge for both researchers and practitioners (citations). Although prior research has examined system implementation, use and workarounds, little attention has been paid to configuration settings after implementation. To address this gap, we draw on institutional theory and the technical debt literature to develop a conceptual framework of configuration persistence. We present four propositions and discuss implications for theory and practice.

## Diagnosis

- **The topic could be swapped out.** Replace "configuration settings" with "office rules" and nothing in the paragraph changes. `jais-topic-selection` asks for the opposite: say what the technology does that a rule on paper could not.
- **It names a gap, not a debate.** "Little attention has been paid" does not tell the editor whose account is incomplete. `jais-literature-positioning` asks which claim the paper contests.
- **It imports without giving back.** Institutional theory is "drawn on", but the paragraph does not say what the software setting changes in that theory. `jais-theory-development` calls this a one-way import.
- **There is no construct yet.** "Configuration persistence" is a label. A Theory paper needs a definition, a line between it and its nearest neighbors, and a statement of where it stops applying.
- **The payoff is a count.** "Four propositions" is what the authors made, not what readers will know.

## After

> Consider a company in which every purchase above 500 euros waits for a second signature. A treasurer entered the rule in the purchasing system eleven years ago, during a cash shortage that lasted one winter. She has since left. The setting still holds up orders every week, buyers split purchases to stay under it, and a new manager who asks why it exists is told that it is company policy. Nobody decided that it should be. The best-known answer to why rules outlive their reasons comes from institutional theory: people take them for granted and go on applying them (citations). In that account a rule survives because nobody thinks to question it. This rule does not depend on what anyone thinks. The software applies it whether or not anyone remembers it, and the belief comes afterwards: because the rule is enforced every day, people conclude that someone must want it.
>
> This paper develops the construct of an *orphaned setting*: a configured value that goes on directing work after its reason has lapsed and the people who knew the reason have gone. It differs from three things it resembles. A routine fades unless people keep performing it; a setting performs itself. A default leaves the user free to choose otherwise; an orphaned setting binds people who never saw a choice. Technical debt is a weakness in how the software was built, and its cost falls on those who later change the code; an orphaned setting sits in sound software that does exactly what it was told. The construct reverses the order that the institutional account assumes. Where software enforces the rule, being taken for granted is the result of persistence, not its cause. From this we derive four propositions: how a setting loses its owner, how workarounds hide its cost from those who could change it, how system upgrades carry it forward, and what brings it to light. The argument covers settings that the software enforces without asking anyone whether the rule should still apply, and whose costs fall on people who cannot change them. Where every setting lapses unless a named owner renews it, orphaned settings should be rare.

## What changed and why

The opening is now a case in which the software does something a paper rule could not: a paper rule has to be applied by a person, who may notice that it no longer makes sense. The contribution is stated as a reversal of a claim in institutional theory, so the borrowed theory gets something back, and a reviewer from another tradition can repeat it in one sentence. The last two sentences give the scope and a prediction that could fail: if orphaned settings were just as common under forced renewal, because owners renew without looking, the theory would be wrong. The opening case is marked as an illustration ("Consider"), not offered as evidence.

In the cover letter, name the Theory category and propose its Senior Editor. The same idea sent as a Research Article that mainly develops and tests a scale for "orphaned settings" would not be considered.

## Skill links

- [`../../skills/jais-topic-selection/SKILL.md`](../../skills/jais-topic-selection/SKILL.md)
- [`../../skills/jais-theory-development/SKILL.md`](../../skills/jais-theory-development/SKILL.md)
- [`../../skills/jais-literature-positioning/SKILL.md`](../../skills/jais-literature-positioning/SKILL.md)
- [`../../skills/jais-writing-style/SKILL.md`](../../skills/jais-writing-style/SKILL.md)
- [`../../skills/jais-submission/SKILL.md`](../../skills/jais-submission/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md) (for empirical JAIS papers; this example has no estimates)
