---
name: the-economic-journal
description: Use when targeting The Economic Journal (EJ) or deciding whether a general-interest economics manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# The Economic Journal (the-economic-journal)

## Journal positioning

The Economic Journal (EJ) is the long-established general-interest journal of the Royal Economic Society, publishing broad applied and theoretical economics just below the top-5 tier. The paper that wins here has a clear question, a sound method, and a result of general interest — accessible and consequential to a wide economics readership rather than only to one subfield. The audience is the broad profession, so the contribution should read as something an economist outside your field would want to know.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the publisher's own site or submission system.

## When to trigger

- The author names EJ (or a strong general-interest journal just below the top-5) as the target venue.
- A paper has a sound design and broad interest, and the author is choosing between EJ and a top field or general-interest venue.
- A solid field paper needs re-framing so the contribution reads as broadly interesting rather than niche.
- The author needs EJ's desk-reject risks and a credible general-interest / field-journal alternative list before submitting.

## Scope & topic fit

- Broad applied economics across fields — labor, public, development, macro, IO, micro — judged on general interest and sound execution.
- Theory papers whose results are interpretable and of wide interest, not narrow technical extensions.
- Policy-relevant applied work where the question matters to a general economics audience.
- Empirical regularities and well-identified effects that travel beyond a single context.

## Method & evidence bar

- Credible identification is expected: modern DiD estimators, defensible IV, transparent RDD, with correct inference; weak designs are rejected.
- Empirical work should pre-empt the obvious threats (selection, measurement, confounders) by design, with robustness and attention to generalizability.
- Theory needs clearly stated assumptions and results that are interpretable and consequential.
- The bar is rigorous and current but the premium is on broad interest and clean execution rather than only frontier-pushing novelty.

## Structure & house style

- The introduction states the question, the contribution, the approach, and the headline result, and explains why a general economics reader should care.
- Make the contribution explicit against the relevant literature; "first to study X in context Y" is not enough on its own.
- JEL codes are entered in Editorial Express; appendices carrying robustness, derivations, and secondary results go in the same single PDF as the main text at submission (say whether each is meant for online or print; accepted appendices are published online by default).
- Exhibits are clean and self-contained; the central result should be legible from one table or figure.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://academic.oup.com/ej/pages/general_instructions, with the [RES submission-fee policy](https://res.org.uk/submission-fee-policy/) and the [EJ Data Editor site](https://ejdataeditor.github.io/before.html) (all read 2026-12-27).
- Verified essentials, as of that date:
  - Single-blind review, so do not anonymize; an editor screens first, then usually two independent reviewers. Submit one PDF, appendices included but cover letter separate, through Editorial Express.
  - No length limit is stated for full papers; the short-paper route is under 6,000 words with 5 exhibits. The 100-word abstract cap comes from the guide for accepted authors, not the submission instructions.
  - Acknowledge research funding, and declare conflicts of interest or state that there are none. Human- or animal-subject research needs the IRB approval date and number in the acknowledgments. Empirical, experimental, and numerical papers pass reproducibility checks before acceptance; request data exemptions at first submission.
  - Fee per new submission, before 20% VAT: GBP 248 for non-members, GBP 113 for RES Tier B-D members and Fellows, GBP 50 for student, Tier A, and unemployed members. No refund on desk rejection; resubmissions are free.
  - AI use: the EJ instructions state no rule of their own, but [OUP's policy for its journals](https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors) (read 2026-12-28) asks authors to disclose generative-AI use at initial submission in both the cover letter and the Acknowledgements; spelling or grammar correction and reference formatting are exempt.
- For the full workflow install `economic-journal-skills`.
- Re-check fees and the data policy on the live pages just before submitting.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why a general economics reader should care about this result.
- [ ] The contribution is stated as identification / theory / measurement, not as statistical significance.
- [ ] The introduction positions the paper against the relevant literature and general-interest frontier.
- [ ] Identification is credible and inference is current; robustness and generalizability are addressed.
- [ ] Data and code are ready for the availability and replication workflow.

## Common desk-reject triggers

- A narrow field paper with no broad-interest hook, better suited to a specialist outlet.
- Weak identification (naive TWFE, weak IV, cosmetic RDD) or unaddressed selection.
- Contribution framed as "first to study X in context Y" without a conceptual or methodological advance.
- Significance treated as the finding, with mechanism and generalizability left thin.

## Re-routing decision

- General-interest at near-top-5 / top-5 ambition → `journal-of-the-european-economic-association`, `american-economic-review`, or `journal-of-political-economy`.
- Strong applied micro → `aej-applied-economics` or `review-of-economics-and-statistics`.
- Field-leading specialist work → the relevant field journal (`journal-of-labor-economics`, `journal-of-public-economics`, `journal-of-development-economics`, `rand-journal-of-economics`).
- Macro mechanism → `journal-of-monetary-economics`; pure theory → `journal-of-economic-theory`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] The Economic Journal
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the identification / theory clear EJ's general-interest bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / fee / JEL / single PDF with appendices / AI disclosure / replication>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
