---
name: rand-journal-of-economics
description: Use when targeting RAND Journal of Economics or deciding whether an industrial-organization manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# RAND Journal of Economics (rand-journal-of-economics)

## Journal positioning

The RAND Journal of Economics, published by RAND in conjunction with Wiley, is the field flagship for industrial organization, publishing the most consequential theoretical and empirical work on firm behavior, market structure, regulation, and antitrust. The paper that wins here advances how we understand strategic interaction among firms or the economics of a market or regulatory regime — through a game-theoretic IO model, a structural demand-and-supply estimation, or a credibly identified empirical study. The readership is IO economists and applied microeconomists who care about markets, competition, and policy.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the publisher's own site or submission system.

## When to trigger

- The author names RAND Journal of Economics (or a top IO outlet) as the target venue.
- A paper studies firm strategy, market structure, or regulation and the author is choosing among IO and applied-micro venues.
- An applied or theory paper needs re-framing so the IO mechanism — competition, entry, pricing, regulation — is the contribution.
- The author needs this venue's desk-reject risks and a credible IO / applied-micro alternative list before submitting.

## Scope & topic fit

- IO theory: oligopoly, pricing, entry and exit, product differentiation, contracts, vertical relations, auctions, and strategic interaction.
- Empirical and structural IO: demand estimation, merger and market-power analysis, dynamic games, and counterfactual policy simulation.
- Regulation, antitrust, and competition policy, including network industries, platforms, and regulated markets.
- Organizational economics, innovation/patents, and the economics of information when framed around firms and markets.

## Method & evidence bar

- IO theory must deliver a clear model, transparent assumptions, and economically interpretable, testable implications — not existence results without bite.
- Structural empirical IO is held to current standards: identification of demand/supply primitives, defensible instruments, and credible counterfactuals.
- Reduced-form IO empirics need a real source of variation and the usual DiD/IV/RDD rigor, with confounders pre-empted.
- Robustness, mechanism evidence, and a tight link between model and estimation are expected.

## Structure & house style

- The introduction states the market/strategic question, the model or identification, the mechanism, and the headline, and says why it matters for IO and policy.
- Make the contribution explicit against the closest IO theory or structural work; connect the model to the empirical or counterfactual design.
- The abstract is short, and the paper has to be close to self-contained: online supporting information is discouraged as a general rule, so essential proofs, estimation detail, and robustness must fit in the text or the published appendix.
- Exhibits report economic magnitudes, elasticities, and counterfactual effects; the central result should be legible from a key table or figure.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.rje.org/submissions.html (read 2026-12-27).
- Verified essentials, as of that date:
  - Main text of at most 40 double-spaced pages, excluding appendices and references; appendices for publication plus references of at most 10 pages; 50 pages in total. Abstract of at most 100 words.
  - An Editor screens the paper; if not returned, it goes to two anonymous referees. Review is single-anonymized (https://www.wiley.com/en-gb/journal-finder/journal/rand, read 2026-12-28): referees see the authors' names.
  - Submission fee US$200, paid before submitting (amount seen only in a search rendering of the Wiley author page); non-refundable since January 1, 2026.
  - Declare at submission any financial support or relationships that may pose a conflict of interest.
  - Data sharing is encouraged (Wiley Journal Finder page above); no data or code deposit requirement is stated.
  - AI use is disclosed at submission under Wiley's guidelines (https://www.wiley.com/publishing/article/ai-guidelines, read 2026-12-28); simple grammar correction and formatting are typically exempt. rje.org states no AI rule of its own.
- For the full workflow install `rje-skills`.
- Not stated on the pages read: JEL codes and keywords. Confirm on the submission system (Wiley Research Exchange).
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why an IO economist should change their view of a market or competition mechanism because of this paper.
- [ ] The contribution is stated as mechanism / identification / structural advance, not as statistical significance.
- [ ] The introduction positions the paper against the current IO theory / structural frontier on this question.
- [ ] Identification of structural primitives or causal effects is credible, and the model–estimation link is tight.
- [ ] Data, code, and counterfactual detail are documented, and the paper meets the 40 / 10 / 50-page caps without relying on online supporting information.

## Common desk-reject triggers

- An IO model with no testable implication or no new strategic insight.
- Structural estimation with non-credible identification of demand/supply primitives or hand-waved counterfactuals.
- A reduced-form market regression with endogeneity and no credible source of variation.
- A paper that is really general micro theory, trade, or regulation-as-law framed as IO.

## Re-routing decision

- General-interest IO at top-5 ambition → `american-economic-review`; strong IO theory, or empirical IO built on a theoretical framework → `aej-microeconomics`.
- Pure micro theory / mechanism design / games → `journal-of-economic-theory` or `games-and-economic-behavior` (its editors resigned in August and left in November 2026; check who handles papers first).
- Auctions and market design with a theory core → `journal-of-economic-theory`; law, legal institutions, or crime → `journal-of-law-and-economics`; tax or public-spending policy → `journal-of-public-economics`.
- IO methods that are really econometric advances → `journal-of-econometrics`; trade/firm-level export structure → `journal-of-international-economics`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] RAND Journal of Economics
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the IO theory / structural identification clear this venue's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / fee / page caps / supporting information / conflict disclosure>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
