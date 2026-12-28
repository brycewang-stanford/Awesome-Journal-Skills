---
name: nature-sustainability
description: Use when targeting Nature Sustainability (Nat Sustain) or deciding whether a sustainability-science manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Nature Sustainability (nature-sustainability)

## Journal positioning

Nature Sustainability is a Springer Nature journal publishing original research from natural, social, and engineering fields about sustainability, its policy dimensions, and possible solutions. It expects a demonstrable advance in understanding or actionable solutions for sustainability — not merely a well-executed study in a sustainability-adjacent field. The readership spans ecologists, social scientists, engineers, geographers, and policy researchers, so the framing must be accessible across disciplines while being methodologically rigorous within the author's home discipline.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Springer Nature site and the editorial submission system.

## When to trigger

- The author names Nature Sustainability or Nat Sustain as the target venue.
- A manuscript bridges natural and social dimensions of a sustainability problem and the author is unsure whether the significance level clears the Nature-family bar.
- A study generates actionable findings for policymakers, practitioners, or resource managers and needs reframing beyond a disciplinary audience.
- The author wants to assess desk-reject risks and credible alternative venues before submitting.

## Scope & topic fit

- Research that integrates biophysical and socio-economic dimensions of a sustainability challenge (food systems, water, land use, biodiversity, climate adaptation, energy transitions, ocean governance).
- Solutions-oriented work: assessing real-world interventions, quantifying co-benefits and trade-offs, or providing decision-relevant evidence at scale.
- Systems-level analyses that span local-to-global scales and reveal leverage points or tipping dynamics.
- Quantitative or mixed-method work on human–environment interactions, including earth observation, social surveys, policy analysis, or model-based scenario assessment.
- Governance, equity, justice, and behavioural or institutional barriers in sustainability transitions, grounded in empirical evidence; the aims page lists policy, poverty, environmental law, and environmental behaviour among its topics.

## Method & evidence bar

- Results must be broadly significant: the question is whether the finding shifts how researchers or practitioners think about a major sustainability challenge, not whether it adds an incremental point to a regional literature.
- Cross-disciplinary integration is a strength here, not a stated entry rule: the aims page (archive snapshot of 2026-03-17) invites original research from natural, social, and engineering fields, while also stressing integrated knowledge and cross-disciplinary dialogue. Where a paper does combine natural and social data or methods, synthesize them rather than presenting parallel appendices.
- Quantitative claims require appropriate uncertainty quantification and sensitivity analysis; model-based projections must define their scope conditions clearly.
- Data transparency: a data availability statement is required, plus a code availability statement when custom code is central; where possible, open data and reproducible workflows are valued.
- Reporting standards: for systematic evidence, follow relevant synthesis guidelines; for primary field data, demonstrate representativeness and sampling rigor.

## Structure & house style

- The opening paragraph must frame the global or systemic significance of the problem — why this matters beyond the study region or sector.
- Results should be structured around the core sustainability insight (mechanism, solution effectiveness, trade-off quantification) rather than around data-collection phases.
- Primary-research formats are Article, Analysis, Resource, and Brief Communication (there is no Letter format); Methods follow the main text and sit outside the word limit, with supplementary information carrying further detail.
- State the implications for practice and policy in the Discussion; narrowing the gap between research and policy making is part of the journal's stated mission.
- Figures should convey the core sustainability insight; where a paper integrates biophysical and social results, link them in one graphic, for example a map with overlaid social data.
- Extended Data and Supplementary Information carry sensitivity analyses, full methods, and ancillary results.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.nature.com/natsustain/content (content types) and https://www.nature.com/natsustain/submission-guidelines/preparing-your-submission (nature.com returned HTTP 503 on 2026-12-27; both read that day as archive snapshots of 2026-09-25).
- Verified essentials, as of the snapshot date:
  - Article, Analysis, Resource: up to 3,500 words excluding abstract, Methods, references, and figure legends; unreferenced abstract up to 150 words; up to 6 display items; about 50 references as a guideline; title up to 10 words or 90 characters.
  - Brief Communication: up to 1,500 words, 70-word abstract, normally 2 display items (flexible at the editor's discretion), Methods of 500 words at most, about 20 references.
  - Double-anonymized review is optional; if chosen, author details go in the cover letter, not the manuscript. A cover letter is part of the submission, and at most ten Extended Data items are allowed.
  - LLM use should be documented in the Methods (or another suitable part if there is no Methods section). Open access is optional. The publisher's 2026 hybrid price list (linked from https://www.springernature.com/gp/open-science/journals-books/journals; archive copy, "APCs correct as of April 2026") gives GBP 9,390 / USD 12,850 / EUR 10,850; a separate 2027 list exists but could not be opened.
- Re-check article type (Article, Analysis, Resource, or Brief Communication; Review for synthesis), length limits, abstract format (unstructured, ≤ current word limit), figure and display-item limits.
- Confirm data availability statement, code availability statement, and deposition requirements for datasets.
- Check reporting standards for the methods used (e.g., spatial analysis, modelling, survey, meta-analysis) and attach any required reporting summary.
- Complete the Nature Portfolio competing-interests declaration, AI-use disclosure, and author-contribution statement.
- Confirm preprint policy and open-access / licensing options.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why this sustainability finding matters at a scale or significance level worthy of a Nature-family journal.
- [ ] The contribution is framed as a conceptual advance, evidence-based solution, or revealed trade-off — not as "first study in region X."
- [ ] If the paper has both natural-system and social-system components, they are genuinely integrated, not sequential.
- [ ] Uncertainty, limitations, and generalizability of findings are explicitly addressed.
- [ ] Policy or practice implications are stated without overstating what the data support.
- [ ] Data/code availability, author contributions, and disclosures are complete.

## Common desk-reject triggers

- Regional environmental study with no broader sustainability insight.
- Framing "this region has not been studied" as the motivation rather than a systemic knowledge gap.
- Methods-heavy paper that demonstrates a technique but does not deliver a sustainability insight.
- Incremental advance on a well-mapped problem with no novel mechanism, solution evidence, or scale-up relevance.
- Missing data/code availability statement, or a missing reporting summary (needed at review for life, behavioural and social, and ecological, evolutionary and environmental science papers).

## Re-routing decision

Papers that are excellent but narrower should be routed by mismatch type: primarily biophysical earth-system advance with little bearing on sustainability → `nature-geoscience` or `nature-climate-change`; solutions-oriented, interdisciplinary sustainability science for a Cell Press audience → `one-earth`; strong climate-policy or impact focus → `nature-climate-change`; environmental engineering or mechanism-first work → `environmental-science-and-technology`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Nature Sustainability
[Topic tags] <2–3 closest topics>
[Method/evidence] <do the sustainability insight, its significance, and any cross-disciplinary integration clear the Nature-family bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type / length / abstract / reporting summary / data-code / disclosures>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
