---
name: journal-of-the-european-economic-association
description: Use when targeting Journal of the European Economic Association (JEEA) or deciding whether a general-interest economics manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Journal of the European Economic Association (journal-of-the-european-economic-association)

## Journal positioning

The Journal of the European Economic Association (JEEA) is the general-interest flagship of the European Economic Association, a broad, rigorous outlet outside the "top-5" that publishes theoretical and empirical work across all fields of economics. The paper that wins here has a first-order question, a clean method, and a result of interest beyond its subfield — the same general-interest bar as the top-5, with a strong European intellectual base and a global readership. The audience is the whole profession, so the contribution must read as important to economists outside your field.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the publisher's own site or submission system.

## When to trigger

- The author names JEEA (or a general-interest outlet outside the top-5) as the target venue.
- A paper has a clean design and general interest, and the author is choosing between JEEA and the top-5 or a top field journal.
- A strong field paper needs re-framing so the contribution reads as discipline-wide rather than niche.
- The author needs JEEA's desk-reject risks and a credible general-interest / top-field alternative list before submitting.

## Scope & topic fit

- First-order questions across all fields of economics — micro, macro, labor, public, IO, trade, development, theory — judged on general interest.
- Empirical papers with a transparent, defensible identification strategy and a result that travels beyond one context.
- Theory papers whose results are general and consequential, not a narrow extension.
- High-quality work where the contribution is clear and the execution is rigorous, regardless of field or geography.

## Method & evidence bar

- For papers making causal claims, treat identification as the first test: avoid naive TWFE on staggered treatment, weak instruments, and cosmetic RDD, and use modern estimators and correct inference. This is general advice; the guidelines set no estimator rules.
- Empirical work must pre-empt the obvious threats (selection, measurement, confounders) by design, with robustness and attention to external validity.
- Theory and structural papers need clearly stated assumptions, identified parameters, and results that generalize.
- Data and code transparency is expected; the standard is the same as the top general-interest journals.

## Structure & house style

- The introduction states the question, the contribution, the approach, and the headline result early, and says explicitly why a non-specialist should care.
- Make the marginal contribution non-overlapping and explicit against the current general-interest frontier; separate the method/identification advance from the empirical finding.
- The guidelines set no abstract format or JEL requirement; an online appendix carries robustness and secondary results, but nothing essential to understanding the article.
- Exhibits are publication-clean and self-contained; the headline result should be legible from one table or figure.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://academic.oup.com/jeea/pages/Author_Guidelines; submission and fee pages: https://eeassoc.org/submit-your-paper and https://eeassoc.org/jeea-submission-fee (all read 2026-11-23, as recorded in the depth pack's source map).
- Verified essentials, as of that date:
  - Single-blind review: reviewers know who the authors are.
  - The submitter must be an EEA member. Submission fee EUR 100, non-refundable even on desk rejection, waived when all authors are based in low- or middle-income countries.
  - Upload a disclosure statement or select "nothing to disclose"; disclose AI use beyond spelling and grammar; contribution statement for five or more coauthors.
  - The JEEA Data Editor checks the replication package before formal acceptance; data exemptions must be requested at first submission.
- For the full workflow install `jeea-skills`.
- The guidelines state no page, word or abstract limit and no JEL or keyword requirement; follow the prompts in the submission form.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why an economist outside your field should care about this result.
- [ ] The contribution is stated as identification / theory / measurement, not as statistical significance.
- [ ] The introduction positions the paper against the current general-interest / top-field frontier on this question.
- [ ] For causal empirical papers, identification threats are addressed by design; inference and DiD/IV/RDD choices are state-of-the-art.
- [ ] Data and code are ready for the availability and replication workflow.

## Common desk-reject triggers

- A well-executed but narrow field paper with no general-interest hook.
- Identification the profession no longer accepts (TWFE on staggered adoption, weak IV, cosmetic RDD).
- Contribution framed as "first to study X in context Y" without a methodological or conceptual advance.
- Significance treated as the finding, with mechanism and external validity left thin.

## Re-routing decision

- Top-5 ambition with a discipline-wide result → `american-economic-review`, `quarterly-journal-of-economics`, or `journal-of-political-economy`.
- Strong applied micro narrower than general interest → `aej-applied-economics` or `review-of-economics-and-statistics`.
- Field-leading specialist work → the relevant field journal (`journal-of-labor-economics`, `journal-of-public-economics`, `journal-of-international-economics`, `rand-journal-of-economics`).
- Broad applied or theory work for another general-interest society journal → `the-economic-journal`; pure theory → `journal-of-economic-theory`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of the European Economic Association
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the identification / theory clear JEEA's general-interest bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <EEA membership and fee / disclosure statement / AI disclosure / online appendix / replication>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
