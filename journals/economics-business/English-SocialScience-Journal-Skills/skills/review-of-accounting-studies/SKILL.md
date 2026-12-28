---
name: review-of-accounting-studies
description: Use when targeting Review of Accounting Studies (RAST) or deciding whether an accounting manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Review of Accounting Studies (review-of-accounting-studies)

## Journal positioning

RAST is a top-tier accounting journal known for rigorous analytical and empirical research, with particular depth in valuation, disclosure, and the information economics of accounting. The journal says it publishes theoretical, empirical, and experimental work and encourages all forms of research that contribute to accounting. Its taste sits close to the economics-based accounting tradition while remaining open across accounting topics. Readership is the research-active financial-accounting and accounting-finance community.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the RAST / Springer site and the submission system.

## When to trigger

- The author names RAST (or the analytical/empirical financial-accounting elite) as the venue.
- A valuation, disclosure, or information-economics accounting paper — analytical or empirical — needs positioning.
- An analytically grounded empirical paper whose strength is methods and modeling needs framing.
- The author needs RAST's desk-reject risks and a credible TAR / JAR / JAE / CAR alternative list.

## Scope & topic fit

- Equity valuation, fundamental analysis, forecasting, and the accounting–value link.
- Disclosure and information economics: voluntary disclosure, information asymmetry, analysts, and market consequences.
- Analytical accounting models with empirically relevant implications and the empirical tests that follow them.
- Earnings, reporting quality, and capital-markets questions with strong design.
- Experimental accounting research, which the journal names in its scope statement.

## Method & evidence bar

- Methodological rigor is central: empirical work needs credible identification and correct inference; analytical work needs clean, well-motivated models; experiments need theory-driven hypotheses and valid manipulations.
- Strong fit for papers that pair a model with an empirical test, or that make a careful methodological/measurement contribution to valuation or disclosure research.
- Causal claims require exogenous variation and confounder control; descriptive associations are not enough.
- Robustness, falsification, and economic interpretation of magnitudes are expected.

## Structure & house style

- The introduction states the valuation/disclosure/information question, the model or design, and the contribution, distinguishing it from the closest prior work.
- A strong RAST paper integrates theory and evidence and treats methodological choices as load-bearing, not incidental.
- Derivations, variable detail, and extra robustness are usually best kept out of the main argument. A data availability statement is required; sharing the data itself is strongly encouraged, not mandatory.
- Writing is precise and methods-aware; magnitudes and mechanisms lead over significance stars.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://link.springer.com/journal/11142/submission-guidelines; fee and format notice: https://link.springer.com/journal/11142/updates/27838442 (checked 2026-12-27, as recorded in the depth pack's source map, through archive snapshots of 2026-02-27 and 2026-02-28 because the live site did not respond).
- Verified essentials, as of those snapshots:
  - Double-blind review: a fully anonymized manuscript plus a separate title page with authors, acknowledgements, and funding.
  - Abstract of at most 150 words (the journal-specific line; a generic Springer line on the same page says 150 to 250); 4 to 6 keywords; no page or word limit stated; APA (7th ed.) references.
  - Submission fee US$500, due within 7 days of submitting or the paper is removed; refunded less US$75 if rejected without full review (fee and refund also on the London Business School editorial page, read 2026-12-27).
  - Data availability statement required; LLM use documented in the Methods section, except AI-assisted copy editing.
- For the full workflow install `review-of-accounting-studies-skills`.
- Submit through Editorial Manager (https://www.editorialmanager.com/rast/): the journal home's submit button (archive snapshot of 2026-03-18) and the [London Business School editorial page](https://www.london.edu/faculty-and-research/accounting/review-of-accounting-studies) (read 2026-12-28) both point there. The February 2026 guidelines page still links to Springer's SNAPP, so start from the submit button.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the valuation/disclosure/information-economics contribution.
- [ ] The contribution is stated as model / identification / measurement, not as a significant coefficient.
- [ ] Identification, inference, and robustness meet RAST's standards.
- [ ] The introduction positions the paper against recent RAST / top-accounting work.
- [ ] Derivations, the data availability statement, and the anonymized file are ready per the current guide.

## Common desk-reject triggers

- An empirical association with no identification and no information-economics mechanism.
- An analytical model with no empirically relevant or testable implications.
- A methodologically careless valuation/disclosure paper.
- A descriptive paper with no clear contribution to the literature.

## Re-routing decision

- Economics-based archival capital-markets with the highest design bar → `journal-of-accounting-research`; contracting/disclosure with positive-theory emphasis → `journal-of-accounting-and-economics`.
- Broad accounting across methods → `the-accounting-review`; methodologically pluralistic elite → `contemporary-accounting-research`.
- Interpretive/critical/behavioral-in-context → `accounting-organizations-and-society`.
- Valuation work that is really asset pricing → `journal-of-finance` / `journal-of-financial-economics`; economics-core → a field economics venue.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Review of Accounting Studies
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the model / identification / experiment clear RAST's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / fee / anonymization / data availability / LLM use>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
