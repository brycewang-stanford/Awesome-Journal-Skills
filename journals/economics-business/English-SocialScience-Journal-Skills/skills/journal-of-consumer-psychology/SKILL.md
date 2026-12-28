---
name: journal-of-consumer-psychology
description: Use when targeting Journal of Consumer Psychology (JCP) or deciding whether a consumer-psychology manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Journal of Consumer Psychology (journal-of-consumer-psychology)

## Journal positioning

JCP is the official journal of the Society for Consumer Psychology, published by Wiley, and a leading outlet for the psychology of the consumer. It publishes mainly experimental work grounded in psychological theory, along with conceptual reviews, that explains the mechanisms behind consumer judgment, affect, motivation, and behavior. Its taste is more squarely psychological than JCR's broad interdisciplinarity: a JCP paper advances psychological theory and demonstrates the underlying process with clean experiments. Readership is the consumer-psychology community across marketing and psychology.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the SCP / Wiley site and the submission system.

## When to trigger

- The author names JCP (or the Society for Consumer Psychology venue) as the target.
- An experimental consumer-psychology paper with a psychological-theory contribution and process evidence needs positioning.
- A behavioral paper whose strength is mechanism and psychological process (rather than broad managerial reach) needs framing.
- The author needs JCP's desk-reject risks and a credible JCR / JMR / JM alternative list.

## Scope & topic fit

- Psychology of consumption: judgment and decision-making, affect and emotion, motivation, goals, self and identity, social cognition applied to consumers.
- Process-oriented experimental work that tests psychological theory in consumption contexts.
- Theory-extending and theory-testing contributions. The guidelines list four article types: Research Articles, Research Reports, Conceptual Reviews, and Research Dialogues (by invitation).
- Phenomena explained through cognitive, affective, and social-psychological mechanisms.

## Method & evidence bar

- Psychological theory and mechanism are central: the contribution is a process account, not just an effect.
- Multi-study experimental designs are the norm, with mediation evidence for the proposed process and moderation evidence for boundary conditions. Survey, correlational, and other methods are also welcomed when they extend knowledge of consumer judgment and behavior (https://myscp.org/journals/jcp/, read 2026-12-28).
- Internal validity, adequate power, and ruled-out alternative explanations are scrutinized; experiments need clean control.
- Transparency and replicability (materials, data, pre-registration where relevant) are taken seriously.

## Structure & house style

- The front end develops the psychological theory and the proposed mechanism before the studies.
- A strong JCP paper reports a coherent experiment chain (effect → process → boundary) and a general discussion centered on the theoretical contribution to consumer psychology.
- JCP requires a Methodological Details Appendix (full scales, scenarios, stimuli, procedure, extra statistics) for empirical papers; Research Reports have their own word limit.
- Writing is psychological and process-focused; managerial implications are secondary to the theoretical advance.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://myscp.onlinelibrary.wiley.com/hub/journal/15327663/forauthors.html (verified 2026-12-27 from an archive snapshot of 2024-03-16 and a search rendering of the current page; the live page blocks automated reads).
- Verified essentials, as of that date:
  - Review is double-blind. Remove author identifiers and the place where the data were collected.
  - Research Articles and Conceptual Reviews: at most 50 double-spaced pages including references, tables, and figures. Research Reports: under 4,000 words excluding abstract, title page, references, tables, and figures. Abstract: at most 175 words.
  - Empirical papers need a Methodological Details Appendix. Revisions must link to the data online. Rejected manuscripts are not considered again, even if revised.
  - Papers submitted 2027-01-01 to 2027-01-31 are not assigned or reviewed until 2027-02-01 (https://myscp.org/news/30903/).
  - AI use is disclosed at submission under Wiley's general rule, in the Acknowledgments, Methods, or figure captions by type of use; AI tools cannot be authors (https://www.wiley.com/en-us/publish/article/ai-guidelines/, read 2026-12-28). No JCP-specific rule was found, but the live JCP page could not be opened.
- For the full workflow install `jcp-skills`.
- Re-check the available article types and their formats, abstract conventions, length, anonymization, reference style, and the supplementary-materials requirement.
- Re-check current open-data/materials, ethics/IRB, and AI-use disclosure policies; pre-registration was optional in the 2024 guidelines.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the psychological-theory contribution and the mechanism it explains.
- [ ] The experiment chain establishes the effect, evidences the process, and bounds it with moderators.
- [ ] Power, internal validity, and ruled-out alternatives meet current standards.
- [ ] The introduction positions the paper against recent JCP / consumer-psychology theory.
- [ ] Article type, supplementary materials, pre-registration, and transparency disclosures match the current JCP guide.

## Common desk-reject triggers

- An effect with no psychological-process account or mechanism evidence. (A Research Report needs only a preliminary explanation; inconclusive process evidence alone is normally not a reason to reject it.)
- Single-study or underpowered designs offered as theory tests.
- Mediation asserted without adequate evidence; alternative explanations left open.
- An applied or modeling paper with no psychological-theory contribution.

## Re-routing decision

- Broader interdisciplinary consumer theory (sociology/anthropology lenses, CCT) → `journal-of-consumer-research`.
- Behavioral or measurement rigor framed for the methods-broad marketing audience → `journal-of-marketing-research`.
- Analytical/structural modeling → `marketing-science`; broad substantive/managerial reach → `journal-of-marketing`; marketing-strategy / relationship work → `journal-of-the-academy-of-marketing-science`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of Consumer Psychology
[Topic tags] <2–3 closest topics>
[Method/evidence] <is the psychological theory + process at JCP's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / article type / supplementary materials / pre-registration / transparency>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
