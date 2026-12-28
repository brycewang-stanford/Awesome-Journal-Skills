---
name: the-lancet
description: Use when targeting The Lancet or deciding whether a clinical medicine or global-health manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# The Lancet (the-lancet)

## Journal positioning

The Lancet is a long-established general medical journal, published by Elsevier. It publishes practice-changing and policy-changing clinical and global-health evidence, with an explicit commitment to health equity, global burden of disease, and the social determinants of health. The readership spans clinicians, public-health practitioners, policymakers, and health systems researchers worldwide. Papers that merely confirm existing practice without shifting guidelines or informing policy do not belong here.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the publisher's own site or submission system.

## When to trigger

- The author names The Lancet as the target venue for a clinical trial, systematic review, or global-health analysis.
- A manuscript has potential practice- or policy-changing implications but needs framing around equity, global-health burden, or health-systems impact.
- A clinical-medicine paper needs to distinguish The Lancet's editorial culture from NEJM or JAMA before deciding where to submit.
- The author needs The Lancet's desk-reject risks and credible alternatives before submitting.

## Scope & topic fit

- Large, well-powered randomised controlled trials with definitive superiority or non-inferiority results affecting clinical practice at scale. The journal invites trials of every phase; for phase 1 it especially wants a novel substance for a novel indication with a strong or unexpected response, or a novel mechanism of action (August 2026 author guide).
- Systematic reviews and meta-analyses (PRISMA-compliant) that resolve a contested clinical question or establish a new evidence base.
- Global-health burden analyses, disease modelling, and epidemiological surveillance with policy implications for low- and middle-income countries.
- Health equity research: interventions or analyses addressing disparities across geography, income, race, sex, or other social determinants.
- Public-health emergencies, outbreak investigations, and pandemic-response science that reaches a global clinical and policy audience.
- Landmark observational cohort studies with prospective design and precise, adequately adjusted effect estimates.

## Method & evidence bar

- Randomised trials must be pre-registered (ClinicalTrials.gov or WHO ICTRP equivalent), and follow CONSORT 2025 reporting in full; report any independent data-safety monitoring board.
- Systematic reviews and meta-analyses require PRISMA adherence. Give the review's registration number (for example PROSPERO) in the summary, as the Lancet family's formatting guidelines for reviews ask (archive snapshot of 2025-07-18). GRADE assessment of evidence quality is good practice that the guide does not name.
- Observational studies require STROBE reporting and explicit discussion of residual confounding; propensity-score or multivariable adjustment alone rarely settles doubts about confounding.
- The significance bar is definitiveness or paradigm-shift at population scale, not statistical significance in a convenience sample.
- Ethics approval and participant informed-consent documentation are mandatory; ICMJE authorship criteria must be satisfied and author contributions declared.
- Data sharing: a data-sharing statement is required; sharing individual participant data (IPD) for trials is strongly encouraged and increasingly expected.

## Structure & house style

- Original research is published as Articles. Other sections include Comment, Correspondence (letters), Viewpoints, and commissioned Seminars, Reviews, Therapeutics, and Series; choose the type that matches scope and length.
- The abstract for an Article is a semistructured summary of five paragraphs: Background, Methods, Findings, Interpretation, and Funding.
- The opening paragraph of an Article must situate the work in current practice and articulate the evidence gap the study fills.
- A "Research in context" panel is required for all research papers, including systematic reviews and meta-analyses. It has three parts: Evidence before this study, Added value of this study, and Implications of all the available evidence; it carries no references.
- Statistical reporting must include absolute as well as relative effect measures; confidence intervals are mandatory; p-values alone are insufficient.
- Figures should be colour-blind-friendly and publication-ready; maps suit global data.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.thelancet.com/pb-assets/Lancet/authors/tl-info-for-authors.pdf (August 2026 edition; verified 2026-12-27 by the Lancet depth pack).
- Verified essentials, as of that date:
  - Articles: up to 3,500 words of main text (4,500 for randomised controlled trials) with 30 references; summary not exceeding 300 words.
  - In-house assessment first, then single-anonymised review by at least two reviewers and a statistician.
  - Declaration of interests, funding source and its role, contributors, and data sharing statements are required; an AI declaration is needed if AI tools were used.
  - Submission is free. The Lancet is a hybrid journal: open access is offered for research Articles whose funders require it, at USD 9,550 / EUR 8,710 / GBP 7,650 before tax (Elsevier's price list, https://legacyfileshare.elsevier.com/els_com_pricing/article-publishing-charge.xlsx, prices as of 2026-12-02, read 2026-12-28); prices are revised during the year.
- For the full workflow install `lancet-skills`.
- Re-check article type definitions, figure limits, and the "Research in context" panel format.
- Confirm trial or review registration number, ethics approval reference, and informed-consent statement are included.
- Confirm the data-sharing statement specifies what data will be shared, when, how, and with whom.
- Re-check competing-interests declaration (all authors), funding disclosure, ICMJE author-contribution statement, and AI-use disclosure policy.
- Confirm CONSORT 2025 (trials, submitted with the full protocol and any statistical analysis plan), PRISMA (reviews), or STROBE (observational) reporting is followed and its checklist ready.
- Re-check open-access/APC options, licensing terms, and preprint policy (The Lancet permits preprints; confirm current guidance).
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why this finding changes clinical practice, public-health policy, or health-equity understanding at a population level.
- [ ] The contribution is framed as definitive evidence, practice shift, or policy insight—not as a "first-ever" claim or a p-value.
- [ ] The introduction positions the paper against the most relevant prior evidence, with an explicit statement of the remaining evidence gap.
- [ ] Reporting guideline checklist (CONSORT/PRISMA/STROBE) is complete and attached; registration number is cited in the methods.
- [ ] The "Research in context" panel is drafted and accurately distinguishes this study's contribution from the existing literature.
- [ ] Global-health or equity framing is authentic and data-supported, not appended as a rhetorical gesture.

## Common desk-reject triggers

- Trials that are not pre-registered, lack a CONSORT flow diagram, or have a sample size powered only for a surrogate endpoint with no clinical-outcome data.
- Systematic reviews without PRISMA adherence or a prespecified protocol, or meta-analyses dominated by high-risk-of-bias studies without sensitivity analysis.
- Single-centre or small-sample studies that do not establish a definitively new finding at scale.
- Observational studies framed as causal without credible identification strategy, or with STROBE-non-compliant reporting.
- Absence of a data-sharing statement or an ethics-approval reference; missing ICMJE authorship contributions.
- Global-health framing that is superficial—"this matters globally" asserted without burden-of-disease data or LMIC context.

## Re-routing decision

- Clinically definitive but more specialised in disease area → `the-lancet-oncology`, `the-lancet-infectious-diseases`, or `the-lancet-neurology` for condition-specific practice change.
- Practice-defining general-medicine trial without a global-health angle → `nejm`; clinically actionable trial for US practice → `jama`.
- Methodologically rigorous but emphasis on open data, EBM critique, or patient/public involvement → `the-bmj`.
- Translational mechanism-to-trial story with biological depth → `nature-medicine`.
- Clinical or public-health research that needs a fully open-access general medical journal → `plos-medicine`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] The Lancet
[Topic tags] <2–3 closest topics>
[Method/evidence] <does trial registration / CONSORT / scale clear The Lancet's practice-change bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type/length / structured abstract / Research in context panel / reporting checklist / data sharing / ethics / disclosure>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
