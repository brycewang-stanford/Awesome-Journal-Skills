---
name: review-of-financial-studies
description: Use when targeting Review of Financial Studies (RFS) or deciding whether a finance manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Review of Financial Studies (review-of-financial-studies)

## Journal positioning

The Review of Financial Studies is the journal of the Society for Financial Studies (SFS), published for it by Oxford University Press, and, with JF and JFE, one of the finance "top-3." It is the top-3 outlet most associated with methodological innovation — new methods, new theory, and new ways of looking at asset pricing and corporate finance — and it has run special calls for registered reports. No open registered-reports route was found on the RFS pages in late 2026, so do not plan around one. The readership is the whole finance profession, so a paper must matter beyond its niche and ideally push the methodological or conceptual frontier.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the SFS / RFS / Oxford site and the editorial submission system.

## When to trigger

- The author names RFS (or the finance top-3) as the target venue.
- A finance paper introduces a new method, a new theoretical angle, or a methodologically innovative empirical design, and the author is choosing among JF / JFE / RFS.
- The author hopes to submit a registered report and needs to know that RFS shows no open route for one.
- The author needs RFS's desk-reject risks and a credible top-3 / top-field alternative list.

## Scope & topic fit

- Asset pricing (empirical and theoretical) and corporate finance, with a premium on methodological or conceptual novelty rather than one more anomaly.
- Banking/intermediation, market microstructure, household and behavioral finance, FinTech and new-data settings.
- Theory that opens a new question or a new modeling approach, and empirical work that brings a new identification or estimation idea.
- Pre-registered, hypothesis-driven empirical studies, submitted as regular papers unless RFS announces a registered-reports call.

## Method & evidence bar

- RFS rewards methodological innovation, but the new method must be correct, well-motivated, and shown to matter — not novelty for its own sake.
- Asset-pricing empirics meet current inference standards (multiple-testing/p-hacking, proper standard errors, factor-zoo skepticism, out-of-sample and placebo evidence).
- Corporate-finance causal claims need a real source of variation with modern DiD/IV/RDD rigor and pre-empted confounders.
- Theory must deliver testable, economically interpretable implications.

## Structure & house style

- The introduction states the question, the methodological or conceptual advance, the identification or model, and the headline magnitude early, and says why it matters for finance broadly.
- Distinguish the contribution from the nearest JF/JFE/RFS papers explicitly; "no one has tested X" is not a contribution.
- RFS wants a very short abstract; an Internet Appendix, placed inside the manuscript PDF, carries robustness, derivations, and secondary results.
- Exhibits report economic magnitudes (not only t-stats); the central result should be legible from one table or figure.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://sfs.org/guidelines-for-submissions/ and https://sfs.org/review-of-financial-studies/submit-a-paper/ (both read 2026-12-27). SFS says the Oxford instructions apply only to accepted papers.
- Verified essentials, as of that date:
  - Upload an anonymous manuscript PDF and a separate cover page with author details; any Internet Appendix goes inside the manuscript PDF.
  - Abstract of at most 100 words; double-spaced, at most 28 lines per page, 11-point font or larger; alt text under figure captions; no endnotes. No page limit and no JEL requirement are stated.
  - Fee US$400 (SFS members) or US$460 for authors in high-income economies, US$260 / US$320 middle-income, waived low-income; revisions pay too. From January 1, 2027 invited dual submissions from conferences no longer have the first-round fee waived.
  - Confirm the disclosure policy and request any data/code exemption at submission; accepted papers deliver a replication package that the RFS Data Editors reproduce.
  - AI use: by submitting, authors take full responsibility for the contents under the AFA Code of Professional Conduct and Ethics, and AI assistance does not absolve them (SFS submit page, re-read 2026-12-28; it asks for no separate AI-use disclosure). [OUP's policy for its journals](https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors) (read 2026-12-28) does ask for generative-AI use to be disclosed at initial submission in the cover letter and the Acknowledgements; SFS does not mention it, so disclosing is the safe course. Keep the acknowledgments on the cover page.
- Registered reports: the current SFS pages offer them only at the sibling Review of Corporate Finance Studies, by invitation through its Winter Conference (read 2026-12-27).
- For the full workflow install `rfs-skills`.
- Re-check the fee table, the dual-submission policy, and the code and data sharing policy.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why this result matters to the broad finance profession.
- [ ] The contribution is stated as method / theory / identification / new measurement, not as a significant coefficient.
- [ ] The introduction positions the paper against the most recent JF/JFE/RFS work on this question.
- [ ] Inference is robust to current standards.
- [ ] Disclosure, data sources, and the Internet Appendix are ready.

## Common desk-reject triggers

- A "new method" that is unmotivated, incorrect, or shown not to change any substantive conclusion.
- A "new anomaly / new factor" paper that does not clear the multiple-testing and robustness bar.
- A corporate-finance regression with endogeneity and no credible source of variation.
- A paper that is really accounting (`the-accounting-review`, `journal-of-accounting-and-economics`) or economics (`journal-of-political-economy`) framed as finance.

## Re-routing decision

- Broad top-3 importance with less methodological novelty → `journal-of-finance`; quantitatively serious / structural empirics → `journal-of-financial-economics`.
- Second-tier-elite finance → `review-of-finance`, `journal-of-financial-and-quantitative-analysis`, `journal-of-corporate-finance`.
- Banking/intermediation, markets, or international → `journal-of-financial-intermediation`, `journal-of-financial-markets`, `journal-of-international-money-and-finance`.
- Pure quantitative/derivatives theory → `mathematical-finance`; econometrics-of-finance methods → `journal-of-empirical-finance`; large-volume applied → `journal-of-banking-and-finance`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Review of Financial Studies
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the method / identification / theory clear the finance top-3 bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / fee tier / anonymization / Internet Appendix / AI responsibility statement / code and data policy>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
