---
name: journal-of-international-money-and-finance
description: Use when targeting Journal of International Money and Finance (JIMF) or deciding whether an international-finance manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Journal of International Money and Finance (journal-of-international-money-and-finance)

## Journal positioning

The Journal of International Money and Finance is an Elsevier journal and a leading specialist outlet for international finance and open-economy questions: exchange rates, capital flows, international monetary policy, currency markets, and cross-border financial linkages. The journal describes its fields as international monetary economics, international finance, and the overlap between the two. It sits in the strong field tier and is the natural home for serious open-economy finance work that need not have top-3 general-finance reach. The readership is international-finance and open-economy macro-finance researchers.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Elsevier / JIMF site and the editorial submission system.

## When to trigger

- The author names JIMF (or international-finance field venues) as the target venue.
- A paper studies exchange rates, capital flows, international monetary policy, or cross-border finance and the author wants a specialist home.
- A general finance or macro paper has an international/open-economy core that should be framed as such.
- The author needs JIMF's desk-reject risks and a credible international-finance / macro alternative list.

## Scope & topic fit

- Exchange-rate determination, currency markets, forward and carry-trade dynamics, and FX intervention.
- International capital flows, capital controls, sudden stops, and global financial cycles.
- International monetary and fiscal policy, spillovers, transmission, and central-bank interactions across borders.
- Open-economy finance: international portfolio choice, sovereign risk, cross-border banking, and global imbalances.

## Method & evidence bar

- The international/open-economy mechanism must be central, not incidental to an otherwise domestic study.
- Empirical claims need credible identification — policy shocks, instruments, cross-country or high-frequency variation — with attention to the endogeneity of policy and flows.
- Time-series and panel econometrics must be appropriate (non-stationarity, cross-sectional dependence, proper standard errors).
- Structural open-economy models should have identified parameters and be confronted with international data; a purely theoretical paper needs a clear open-economy mechanism and stated assumptions.

## Structure & house style

- The introduction states the international-finance question, the mechanism, the identification or model, and the headline magnitude early.
- Distinguish the contribution from the nearest international-finance papers explicitly; "no one has run this for country set Y" is not a contribution.
- JIMF caps the abstract at 250 words and requires highlights; no JEL-code rule was seen in the current guide, but the archived 2020 guide asked for up to 6. An online appendix carries robustness and secondary results.
- Exhibits report economic magnitudes (not only t-stats); the central result should be readable from one table or figure.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.sciencedirect.com/journal/journal-of-international-money-and-finance/publish/guide-for-authors (verified 2026-12-27 in the depth pack; the live page refuses automated reads, so it was read by search rendering).
- Verified essentials, as of 2026-12-27 unless noted:
  - Single-anonymized review, typically with at least two reviewers (read 2026-11-24).
  - Abstract of at most 250 words; 1-7 keywords; 3-5 highlights of at most 85 characters each, required. Main-text length limits were not verified.
  - Declare AI use, if any, in a section before the references.
  - Submission fee USD 250 per submission, nonrefundable even after a desk rejection; the paper is considered only once it is paid.
  - Optional open access USD 3,210 before tax ([Elsevier price list](https://legacyfileshare.elsevier.com/els_com_pricing/article-publishing-charge.xlsx), prices as of 2 December 2026); some journal pages still show an older USD 3,360.
  - Depositing data and stating its availability are encouraged, not required.
  - Revision deadlines from the journal home (archive snapshot of 2025-08-25): six months for a major revision, three for a minor one; later revisions count as resubmissions.
- For the full workflow install `jimf-skills`.
- Re-check the submission fee and the disclosure policy (data sources, conflicts, prior circulation) on the live guide.
- Re-check the current code and online-appendix requirements.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why this result matters for international finance or open-economy policy.
- [ ] The contribution is stated as mechanism / identification / model, not as a significant coefficient.
- [ ] The introduction positions the paper against the most recent international-finance work on this question.
- [ ] Time-series/panel econometrics and identification meet current standards.
- [ ] Disclosure, data sources, and the online appendix are ready.

## Common desk-reject triggers

- A domestic study with a thin "international" label and no open-economy mechanism.
- A multi-country regression with no identification and obvious policy endogeneity.
- Time-series work that ignores non-stationarity or cross-sectional dependence.
- A paper that is really general asset pricing, banking, or macro framed as international finance.

## Re-routing decision

- Top-3 international-finance importance → `journal-of-finance`, `journal-of-financial-economics`, `review-of-financial-studies`.
- Peer elite-field finance → `review-of-finance`, `journal-of-financial-and-quantitative-analysis`.
- Broad applied banking/finance, large volume → `journal-of-banking-and-finance`; markets/microstructure → `journal-of-financial-markets`; empirical-methods focus → `journal-of-empirical-finance`.
- International macro / trade core → `journal-of-international-economics`; monetary transmission → `journal-of-monetary-economics`, `journal-of-money-credit-and-banking`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of International Money and Finance
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the open-economy mechanism / identification clear the field bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / fee / disclosure / online appendix / data>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
