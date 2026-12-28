---
name: production-and-operations-management
description: Use when targeting Production and Operations Management (POM) or deciding whether a broad operations-management analytical or empirical manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Production and Operations Management (production-and-operations-management)

## Journal positioning

Production and Operations Management (POM) is the journal of the Production and Operations Management Society (POMS), published by SAGE since January 2024 (previously Wiley-Blackwell), and one of OM's broad-tent flagships. It publishes the full range of OM scholarship — analytical models and empirical studies alike — across supply chain, operations strategy, sustainability operations, healthcare operations, service operations, and the operations–marketing and operations–finance interfaces. Where M&SOM leans analytical and JOM leans empirical, POM is deliberately methods-broad and welcomes both, judged on the importance of the operations problem and the rigor of the contribution. The readership is the broad POMS community.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the POMS / publisher site and the editorial submission system.

## When to trigger

- The author names POM / POMS (or the broad OM elite) as the target venue.
- An analytical or empirical OM paper — including sustainability, healthcare, or interface operations — needs a broad OM flagship.
- A paper at the operations–marketing or operations–finance interface needs an OM home.
- The author needs POM's desk-reject risks and a credible OM / MS / OR alternative list before submitting.

## Scope & topic fit

- Supply chain management, operations strategy, and global operations.
- Sustainability and socially responsible operations; closed-loop and green supply chains.
- Healthcare operations and service operations.
- Operations interfaces with marketing, finance, and information systems; behavioral and empirical OM.

## Method & evidence bar

- Analytical papers need a correct, non-trivial model with proofs and a clear operations insight; assumptions must be defensible.
- Empirical papers need credible identification (DiD/IV/RDD/experiments) or a defensible structural model, with appropriate data.
- Behavioral OM needs adequate power, sound design, and replicability.
- Whatever the method, the operations problem must be important and the contribution generalizable.

## Structure & house style

- The introduction frames the operations problem, states the contribution and method early, and situates the paper in the OM literature.
- Analytical papers lead with structure and intuition; proofs and extensions that do not fit the page limit go to a separate file titled "E-Companion".
- Empirical papers report and interpret operational magnitudes, not only significance.
- POM is run by departments: the paper goes to a Department Editor, so frame it for the right one. Papers sent to the department for topics not covered elsewhere must explain in the cover letter why they fit the journal but no other department.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.poms.org/journal/author_instructions (read 2026-12-27). Departments: https://www.poms.org/journal/review_board/.
- Verified essentials, as of that date:
  - Double-blind review; submit through ScholarOne to an appropriate Department Editor.
  - At most 32 pages for original and revised manuscripts, including abstract, tables, figures, appendices, and references (1.5 spacing, 11-point font, 1-inch margins); the E-Companion is a separate file, uploaded under the "Supplementary File" designation, with no page limit.
  - Title of at most 25 words; abstract of at most 350 words with no formulas, references, or abbreviations; 1 to 6 keywords.
  - The cover letter must outline closely related prior work, including papers on the same data, and disclose any prior rejection by a POM department; a rejected paper may not be resubmitted to any department unless the decision letter allowed it. No submission fee is stated on the POMS pages.
  - From January 1, 2027, no author may be on more than 3 original submissions in a calendar year, and every author needs an institutional email address (exceptions through the Editor-in-Chief).
  - Subscription publication is free; optional open access costs US$4,170 on Sage's [2026 price list](https://www.sagepub.com/docs/default-source/rp-pages/info-for-authors/hybrid-oa-sage-choice/sage-choice-price-list-2026---external.xlsx) (archive snapshot of 2026-01-06).
- For the full workflow install `pom-skills`.
- The SAGE [author-instructions page](https://journals.sagepub.com/author-instructions/pao) only links to the POMS instructions (archive snapshot of 2025-05-20). Not verified: any data/code policy.
- Re-check the department list, the page limit, the ethics policy, and the shared AI policy linked from the author instructions.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the operations contribution and why it matters to the POMS community.
- [ ] The contribution is stated as a model result / identification / operational mechanism, not as significance.
- [ ] Modeling assumptions are defensible, or the empirical identification is credible and robust.
- [ ] Results report operational magnitudes; the discussion states theory and practice contributions.
- [ ] Length, abstract, anonymization, references, cover-letter disclosures, and AI-use disclosure match the current POMS author instructions.

## Common desk-reject triggers

- A model with no operations insight or with implausible assumptions; an empirical study with no identification.
- A descriptive or atheoretical study with no contribution to OM understanding.
- A pure OR methodology paper with no OM payoff, or a non-OM paper framed as operations.
- Significant coefficients without operational magnitude or mechanism.

## Re-routing decision

- Analytical OM theory and models with an INFORMS audience → `manufacturing-and-service-operations-management`.
- Survey-based, behavioral, or theory-testing empirical OM → `journal-of-operations-management`.
- Broad management insight or empirics across subfields → `management-science` (choose the right department).
- OR methodology / optimization for its own sake → `operations-research`; computational → `informs-journal-on-computing`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Production and Operations Management
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the operations contribution + rigor clear POM's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <department / page limit / blinding / cover-letter disclosures / data-code>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
