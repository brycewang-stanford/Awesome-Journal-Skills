---
name: journal-of-labor-economics
description: Use when targeting Journal of Labor Economics (JOLE) or deciding whether a labor-economics manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Journal of Labor Economics (journal-of-labor-economics)

## Journal positioning

The Journal of Labor Economics (JOLE), published by the University of Chicago Press for the Society of Labor Economists (SOLE), is a field flagship for labor economics, publishing the most consequential work on wages, employment, human capital, and the transition from education to work. The paper that wins here pairs a real labor question with microdata and a credible identification strategy that other labor economists will trust. The readership is labor economists, so the contribution must advance how the field understands a labor-market mechanism — not simply estimate a familiar parameter in a new dataset.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the publisher's own site or submission system.

## When to trigger

- The author names JOLE (or a top labor field outlet) as the target venue.
- A labor paper has microdata and an identification strategy and the author is choosing between JOLE and a general or applied-micro venue.
- An applied-micro or education paper needs re-framing so the labor-market mechanism, not the dataset, is the contribution.
- The author needs JOLE's desk-reject risks and a credible labor/applied-micro alternative list before submitting.

## Scope & topic fit

- Wage determination, returns to skill, the wage structure, and earnings dynamics.
- Employment, unemployment, labor supply and demand, job search and matching, and labor-market frictions.
- Human capital, education-to-work transitions, training, and the economics of education tied to labor outcomes.
- Personnel economics, the distribution of income, and unions and collective bargaining, all named in the journal's own scope statement.
- Discrimination, immigration, family and labor, firms and workers (matched employer-employee), and labor-market institutions, when the question is genuinely about the labor market.

## Method & evidence bar

- For empirical papers, credible identification on microdata comes first: quasi-experiments, policy variation, RDD, IV with a defensible exclusion, modern DiD estimators, or structural labor models with identified parameters.
- Avoid naive TWFE on staggered treatment, weak instruments, and unaddressed selection; inference must match current standards.
- Structural labor work needs clearly stated assumptions and identified structural parameters, with the economics of the mechanism made transparent. A theory paper needs a clear labor-economics payoff, not only a new model.
- Robustness, mechanism evidence, and attention to external validity are expected beyond a single headline coefficient.

## Structure & house style

- The introduction states the labor question, the identification strategy, the mechanism, and the headline magnitude, and says why it matters for labor economics broadly.
- Make the contribution explicit against the closest recent labor work; "first to study X with dataset Y" is not a contribution.
- The title page carries a 100-word abstract; the official pages read do not state a JEL-code requirement. An online appendix carries robustness, additional specifications, and data construction.
- Exhibits report economic magnitudes and the identifying variation clearly; the central result should be legible from one table or figure.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.journals.uchicago.edu/journals/jole/instruct (verified 2026-11-24 in the depth pack; the live page refuses automated reads, so it was read by search rendering and an archive snapshot of 2025-06-27).
- Verified essentials, as of those dates:
  - Single-blind review: the title page names all authors, and references are not anonymized.
  - 100-word abstract; articles do not normally exceed 20,000 words, counting each full-page table or figure as 500.
  - Fee USD 100 for SOLE members, USD 175 for non-members; nonrefundable, even on desk rejection. A cover letter is required.
  - Attach a statement of direct funding and conflicts of interest; disclose substantive LLM use. Papers reviewed only at top-5 journals may use the Prior Review Process: https://www.journals.uchicago.edu/journals/jole/prior-review.
- For the full workflow install `jole-skills`.
- Re-check the data policy (accepted papers deposit data and programs in the JOLE Dataverse; last read 2026-12-27 by search rendering and an archive snapshot of 2025-06-27): https://www.journals.uchicago.edu/journals/jole/data-policy.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why a labor economist should change their view of a labor-market mechanism because of this paper.
- [ ] The contribution is stated as identification / mechanism / measurement, not as a significant coefficient.
- [ ] The introduction positions the paper against the current labor frontier on this question.
- [ ] Empirical papers: identification is credible on microdata, DiD/IV/RDD/structural choices are state-of-the-art, and inference is correct. Theory papers: assumptions are explicit and the labor insight is clear.
- [ ] If empirical, data construction is documented and the replication package is ready.

## Common desk-reject triggers

- A familiar labor parameter re-estimated in a new dataset with no methodological or conceptual advance.
- Identification the field no longer accepts (naive TWFE on staggered adoption, weak IV, unaddressed selection).
- A correlation between labor outcomes with no source of exogenous variation and no mechanism.
- A paper that is really education, public, or development economics framed as labor.

## Re-routing decision

- General-interest labor at top-5 ambition → `american-economic-review`; strong applied micro below that bar → `aej-applied-economics`, `review-of-economics-and-statistics` or `journal-of-human-resources`.
- Taxation, transfers, and social insurance with labor outcomes → `journal-of-public-economics`.
- Labor in low/middle-income settings → `journal-of-development-economics`; general theory with labor only as an application → `journal-of-economic-theory`.
- Health-and-labor → `journal-of-health-economics`; macro-labor at the aggregate level → `journal-of-monetary-economics`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of Labor Economics
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the identification on microdata, or the theory, clear this venue's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / fee / word limit / online appendix / replication>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
