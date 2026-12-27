---
name: journal-of-financial-markets
description: Use when targeting Journal of Financial Markets (JFM) or deciding whether a securities-trading, pricing, or market-microstructure manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Journal of Financial Markets (journal-of-financial-markets)

## Journal positioning

The Journal of Financial Markets is an Elsevier journal on securities trading and pricing. Market microstructure is its core: liquidity, price discovery, trading mechanisms, order placement, and the role of information. Its official scope also covers financial intermediation as it relates to securities investments (for example, brokerage and mutual fund industries) and short- and long-horizon price behaviour, and it aims to balance theoretical and empirical work.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Elsevier / JFM site and the editorial submission system.

## When to trigger

- The author names JFM (or microstructure field venues) as the target venue.
- A paper studies liquidity, price discovery, trading, order flow, market design, or high-frequency dynamics and the author wants a specialist home.
- An asset-pricing or empirical paper needs re-framing around securities trading or price behaviour.
- The author needs JFM's desk-reject risks and a credible microstructure / top-finance alternative list.

## Scope & topic fit

- Market microstructure theory and empirics: liquidity, bid-ask spreads, price impact, adverse selection.
- Price discovery, information aggregation, and the speed and quality of information incorporation.
- Market design and regulation: tick size, fragmentation, dark pools, market structure, circuit breakers.
- Intermediation tied to securities investments (brokerage, mutual funds), and short- and long-horizon price behaviour.
- High-frequency trading, order-flow and limit-order-book dynamics, and microstructure of specific asset classes.

## Method & evidence bar

- The trading or pricing mechanism must be central; for microstructure papers, show how information, inventory, or market design shapes prices and liquidity.
- Empirical claims need credible identification — natural experiments in market rules, exogenous shocks to trading, discontinuities — and careful high-frequency data handling.
- Theory must deliver testable implications about trading, liquidity, or price formation.
- Inference meets current standards, including the microstructure-specific care that high-frequency data demand (microstructure noise, clock conventions, clustering).

## Structure & house style

- The introduction states the microstructure question, the mechanism, the identification or model, and the headline magnitude early.
- Distinguish the contribution from the nearest microstructure papers explicitly; "no one has looked at this market" is not a contribution.
- The abstract limit and any JEL-code rule could not be verified (see the checklist). An online appendix carries robustness, derivations, and secondary results.
- Exhibits report economic magnitudes (not only t-stats); the central result should be readable from one table or figure.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.sciencedirect.com/journal/journal-of-financial-markets/publish/guide-for-authors (checked 2026-11-24 in the depth pack and again 2026-12-27; the live page refuses automated reads and no recent snapshot exists, so **length, abstract, review-model, and JEL rules are not verified**).
- Verified on the journal home (archive snapshot of 2026-10-17): submit through the "Submit your article" link, https://submit.elsevier.com/JFM; optional open access USD 3,230 before tax; no publication fee on the subscription route.
- A submission fee applies, but the amount is unconfirmed: search renderings of the guide showed USD 170 in June 2026 and USD 275, half refunded on desk rejection, in November and December 2026 (undated or older-dated copies), while an Elsevier journal list calls the fee nonrefundable. Confirm it on the live page before you budget.
- For the full workflow install `jfm-skills`.
- Read on the live guide before formatting: fee, abstract limit, highlights, whether the manuscript must be anonymized, and the disclosure policy.
- Re-check the current data/code and online-appendix requirements and any replication expectations.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why this result matters for securities trading or pricing.
- [ ] The contribution is stated as a trading or pricing mechanism / identification / model, not as a significant coefficient.
- [ ] The introduction positions the paper against the most recent market-microstructure or pricing work on this question.
- [ ] High-frequency data handling and inference meet current standards.
- [ ] Disclosure, data sources, and the online appendix are ready.

## Common desk-reject triggers

- A paper that uses trade or quote data but says nothing new about trading or price formation.
- A high-frequency analysis that mishandles microstructure noise or timing conventions.
- A descriptive study of one market with no mechanism or design question.
- A corporate-finance or macro paper with no link to securities trading or pricing.

## Re-routing decision

- Top-3 microstructure work → `journal-of-finance`, `journal-of-financial-economics`, `review-of-financial-studies`.
- Peer elite-field venues → `review-of-finance`, `journal-of-financial-and-quantitative-analysis`.
- Liquidity in intermediaries → `journal-of-financial-intermediation`; broad applied markets, large volume → `journal-of-banking-and-finance`.
- Volatility / return-predictability econometrics → `journal-of-empirical-finance`; quantitative/derivatives theory → `mathematical-finance`; international markets → `journal-of-international-money-and-finance`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of Financial Markets
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the trading or pricing mechanism / identification clear the field bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / fee / disclosure / online appendix / data>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
