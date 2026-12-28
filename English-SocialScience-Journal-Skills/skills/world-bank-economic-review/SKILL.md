---
name: world-bank-economic-review
description: Use when targeting World Bank Economic Review (WBER) or deciding whether a development-economics manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# World Bank Economic Review (world-bank-economic-review)

## Journal positioning

The World Bank Economic Review is a World Bank development-economics journal, published by Oxford University Press, covering theoretical and empirical research on the forces that promote or impede development. Its guidelines state that consistency with World Bank policy plays no role in the selection of articles. It publishes micro and macro development research whose results inform real policy choices in low- and middle-income countries — the contribution is judged on both econometric credibility and policy salience. The readership is development economists and policy analysts, including inside the Bank and other development institutions, so the paper must be rigorous economics and clearly relevant to development practice.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Oxford University Press / journal site and the submission system.

## When to trigger

- The author names WBER as the target venue.
- A development-economics paper has credible empirics and a clear policy reading, and the author is choosing between WBER and a generalist or field venue.
- A general applied paper needs re-framing around a development-policy question and audience.
- The author needs WBER's desk-reject risks and a credible development / field alternative list.

## Scope & topic fit

- Empirical microeconomics of development: poverty, human capital, health, education, labor, firms, credit, and program evaluation in developing countries.
- Macro and trade questions for developing economies with policy relevance.
- Impact evaluations and policy-relevant causal estimates, including RCTs and quasi-experimental designs.
- Measurement and data contributions on development outcomes when they advance policy understanding.

## Method & evidence bar

- For empirical papers, credible identification comes first: RCTs, natural experiments, IV, DiD with modern estimators, and RDD with proper diagnostics; descriptive work must be exceptionally well-measured and policy-relevant.
- Inference must be current (clustering, multiple-hypothesis adjustment where relevant, pre-analysis plans for experiments).
- The policy mechanism and external validity should be discussed explicitly — what a policymaker can do with the result.
- Public release of data and code, where ethically possible, is a condition of publication.

## Structure & house style

- The introduction should state the development-policy question, the identification strategy, the headline magnitude, and the policy implication early.
- Frame the contribution as a policy-relevant causal or measurement advance, not as a generic empirical exercise.
- Use an abstract and JEL codes; put robustness and secondary results in a separate online appendix file, because in-paper appendices count toward the page limit.
- Exhibits should report economically and policy-meaningful magnitudes, legible to a policy-analyst reader.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://academic.oup.com/wber/pages/Author_Guidelines (verified 2026-12-28 in the `World-Bank-Economic-Review-Skills` source map, which compares an archive snapshot of 2025-09-16 with the current page; the live page refuses most automated reads).
- Verified essentials, as of that date:
  - Single-anonymized review with at least two referees: put author names and affiliations on the title page. Submit a PDF through ScholarOne.
  - Standard article: at most 40 pages in total, double-spaced, including tables, figures, references, footnotes, and appendices. Short Paper: main text under 7,000 words, abstract at most 150 words, up to 5 exhibits.
  - Provide JEL codes and name funding sources (or state none) at submission. If data or code cannot be released, say so in the cover letter at submission; published articles carry a "Data availability" section.
  - AI use: the WBER guidelines state no rule of their own, but [OUP's policy for its journals](https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors) (read 2026-12-28) asks authors to disclose generative-AI use at initial submission in both the cover letter and the Acknowledgements; spelling or grammar correction and reference formatting are exempt.
- Not found in the guidelines read: an abstract limit for standard articles, a submission fee, or a pre-registration rule. Check these on the live page.
- For the full workflow install `wber-skills`.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why this result matters for development policy, not only for the literature.
- [ ] The contribution is stated as identification / measurement / policy-relevant mechanism, not as statistical significance.
- [ ] The introduction positions the paper against recent development-economics work at this venue's tier.
- [ ] Identification, inference, and (for experiments) pre-analysis plans are state-of-the-art.
- [ ] Data and code are ready for the replication / availability workflow.

## Common desk-reject triggers

- A high-income-country paper with no development angle.
- Correlational policy claims with no credible source of variation.
- A general applied-micro paper with no policy reading for a development audience.
- Significance reported without economic magnitude, mechanism, or external-validity discussion.

## Re-routing decision

- Top development-economics frontier with broad methodological ambition → `journal-of-development-economics`; general top-5 interest → `american-economic-review`.
- Multidisciplinary, policy-engaged, or qualitative development work → `world-development`.
- Open-economy macro / crises / capital flows in developing economies → `imf-economic-review`.
- Public-finance-core policy questions → `journal-of-public-economics`; European policy framing → `economic-policy` (commissioned papers only).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] World Bank Economic Review
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the identification and policy relevance clear this venue's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / 40-page limit / JEL / funding / AI disclosure / data-code release>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
