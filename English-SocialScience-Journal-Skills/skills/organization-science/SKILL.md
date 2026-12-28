---
name: organization-science
description: Use when targeting Organization Science (OrgSci) or deciding whether an organization theory / behavior / innovation manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Organization Science (organization-science)

## Journal positioning

Organization Science, published by INFORMS, is a leading multidisciplinary outlet for research on organizations — organization theory, organizational behavior, strategy, technology and innovation, and the science of how organizations are designed, behave, and change. Its hallmark is methodological pluralism in service of an overall contribution: it welcomes formal and computational modeling, simulation, qualitative and ethnographic work, lab and field experiments, and large-sample quantitative studies. The editorial statement puts overall contribution above theoretical novelty, "which is neither necessary nor sufficient for a paper to be important"; new theory, new data, methodological improvements, or mechanisms can each carry a paper. The audience spans disciplines, so a paper must speak to a broad organizational-science conversation, not a narrow applied niche.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the INFORMS / Organization Science site and the submission system.

## When to trigger

- The author names Organization Science (or the INFORMS organizational outlet / FT50 management elite) as the venue.
- A paper contributes to understanding organizations using computational, qualitative, experimental, or quantitative methods.
- A modeling or simulation study about organizations needs a home that values formal methods with a theoretical payoff.
- The author needs OrgSci's desk-reject risks and a credible `administrative-science-quarterly` / `academy-of-management-journal` / `management-science` alternative list.

## Scope & topic fit

- Organization theory and design, organizational learning, knowledge, and adaptation; coordination, structure, and routines.
- Organizational behavior, identity, culture, networks, and decision-making within and across organizations.
- Technology, innovation, and the organization of R&D and digital work — a long-standing OrgSci strength.
- Multidisciplinary lenses (economics, sociology, psychology, computer science) applied to organizational questions.

## Method & evidence bar

- A clearly communicated overall contribution is required, which need not be new theory; method is chosen to fit the question, and all rigorous methods are on the table.
- Computational/simulation papers must justify model assumptions, demonstrate robustness to parameters, and deliver theoretical insight, not just a working model.
- Qualitative work needs transparent analysis and a credible data-to-theory path; quantitative work needs sound measurement and a candid account of identification (causal inference is valued but not required).
- Experiments require clean design and appropriate inference; mechanism and generalizability matter.

## Structure & house style

- The front end frames an important problem in organization science and positions it across relevant disciplines.
- Method sections are detailed and transparent — for formal/computational work, assumptions and sensitivity analyses are expected up front.
- The discussion states the overall contribution, including what it means for theory, and connects it to the broader multidisciplinary conversation.
- OrgSci values clarity and rigor; exhibits should make the theoretical mechanism and results legible.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://pubsonline.informs.org/page/orsc/submission-guidelines (the live page refuses automated reads; checked 2026-11-24 through an archive snapshot of 2026-03-08 and a search rendering, as recorded in the depth pack's source map). Editorial statement: https://pubsonline.informs.org/page/orsc/editorial-statement (archive snapshot of 2026-02-17, read 2026-12-27).
- Verified essentials, as of those dates:
  - Double-blind review; submit a fully anonymized manuscript through ScholarOne.
  - Aim for under 50 double-spaced 12-point pages, or 40 in 11-point, everything included; excessive length can be desk-rejected. Abstract of at most 250 words; 3-10 keywords.
  - The Data and Methods Transparency checklist is uploaded at submission and covers data access, measures, sample choices, AI use and ethics review.
  - Conflicts of interest and overlapping use of the same data are disclosed in the cover letter.
- For the full workflow install `orgsci-skills`.
- Article categories are Original Manuscript, Perspectives, and Crossroads. No submission fee is stated on the pages read.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the overall contribution and its basis (theory, data, method, or mechanism).
- [ ] The chosen method (computational / qualitative / experimental / quantitative) is rigorous and fit to the question.
- [ ] For formal/computational work, assumptions, robustness, and the theoretical insight are explicit.
- [ ] The paper speaks to a broad, multidisciplinary organizational-science audience, not a narrow niche.
- [ ] Framing, references, and anonymization match the current OrgSci guide.

## Common desk-reject triggers

- A method or model with no clear contribution to understanding organizations (a working simulation or a clean effect is not enough).
- A narrow applied study with no broader theoretical or multidisciplinary relevance.
- Computational work without justified assumptions or sensitivity analysis; qualitative work without transparent analysis.
- An operations/optimization or pure-analytics paper with no organizational-theory payoff (belongs at an OM/OR venue).

## Re-routing decision

- Sociology-of-organizations work with a major theoretical contribution → `administrative-science-quarterly`; theory-driven management empirics → `academy-of-management-journal`.
- Pure conceptual theory, no data → `academy-of-management-review`; integrative review → `academy-of-management-annals` (proposals only).
- Strategy/firm-performance core → `strategic-management-journal`; European process/institutional/critical theory → `organization-studies` (empirical papers only since June 2025); interdisciplinary work-and-organization → `human-relations`.
- Optimization/analytics with no org-theory payoff → `management-science`; innovation/STI policy → `research-policy`; broad management empirics → `journal-of-management-en` or `journal-of-management-studies`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Organization Science
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the method deliver an overall contribution at OrgSci's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / length / transparency checklist / code-data / AI disclosure>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
