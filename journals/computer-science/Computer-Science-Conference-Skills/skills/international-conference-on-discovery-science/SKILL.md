---
name: international-conference-on-discovery-science
description: Use when targeting International Conference on Discovery Science (Discovery Science) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for discovery science.
---

# International Conference on Discovery Science (Discovery Science)

## Conference positioning

Discovery Science is an annual conference on AI and data-science methods for discovering scientific knowledge, published in Springer LNCS. It covers automated discovery, data-driven scientific inference, explainable patterns, and knowledge discovery workflows. It rewards a paper about scientific discovery process, not just another predictive model. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names Discovery Science / International Conference on Discovery Science as the target venue.
- A manuscript in automated discovery needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, author-identification (single-blind), track-choice, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: automated discovery, data-driven scientific inference, explainable patterns, and knowledge discovery workflows. The 2026 call put its emphasis there but also welcomed general machine-learning, data-mining, and AI papers.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to Discovery Science's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: a methodological point is the safer case. Applications in the sciences are in scope, but the 2026 call suggested the co-located, non-archival AI4Sci tracks (abstracts only) for work that mainly applies existing techniques to one field.
- Contribution hook to foreground: a methodological contribution to "the automation or partial automation of discovery" in the natural or human sciences, which the 2026 call particularly invited.
- Scope vocabulary to use naturally in the abstract and introduction: automated discovery, data-driven scientific inference, explainable patterns, and knowledge discovery workflows.
- Official anchor domain: discovery-science.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to Discovery Science when the contribution is knowledge discovery, scientific discovery
  support, interpretable discovery processes, or methodology for extracting insight from data.
- Compare K-CAP for knowledge acquisition/capture and ICDM/SDM/KDD for mainstream data-mining
  claims.

## What distinguishes this venue from its closest siblings

- **What Discovery Science is.** The conference on **algorithmic discovery of knowledge** — co-located with ALT (Algorithmic Learning Theory) in earlier years, for example 2017; the 2026 edition was co-located with AI4Sci 2026 instead.
- **vs ECML-PKDD / KDD.** Those are the large ML+data-mining venues; Discovery Science is a smaller venue centered on methods for discovering scientific knowledge.
- **vs K-CAP.** K-CAP centers on capturing knowledge from people and sources; Discovery Science on finding it in data.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- For Discovery Science, the evidence must support the venue-specific signature: a paper about scientific discovery process, not just another predictive model.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call, newest edition: https://discovery-science.org/main-research-track/ (Discovery Science 2026, the 29th, Mainz, Germany, October 5-9, 2026; read 2026-12-27). That edition has met and no 2027 call was found.
- Verified for the Discovery Science 2026 main track, a baseline only:
  - 15 pages in Springer LNCS format, including title page, figures, references, and appendices; submissions not in LNCS format are rejected without review.
  - Single-blind: authors include names and affiliations. Preprints are allowed.
  - Proceedings in Springer LNCS, with a follow-up special issue of the Machine Learning journal; late-breaking abstracts (2 pages plus references) are not in the proceedings.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, and camera-ready requirements. The 2026 page describes no rebuttal and no artifact review.
- Confirm the review workflow and portal: Discovery Science 2026 used Microsoft CMT; confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at Discovery Science, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle discovery science papers and explains the technical delta.
- [ ] The paper is in LNCS format, names its authors, and fits the page limit with references and appendices included.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- A paper not in LNCS format (rejected without review in 2026), over the page limit, or under review elsewhere.
- A contribution framed for a neighboring field while giving Discovery Science reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: general data-mining or ML methods go to `european-conference-on-machine-learning-and-principles-and-practice-of-knowledge-discovery` or `ieee-international-conference-on-data-mining`, and knowledge acquisition to `international-conference-on-knowledge-capture`. The two data-mining venues are larger and more competitive, so they are not fallbacks. For work that is not ready, the 2026 edition offered 2-page late-breaking abstracts with a poster slot; a workshop at a larger venue is the other option.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Discovery Science (Discovery Science)
[Contribution type] discovery method / causal or equation discovery / benchmark for discovery / general ML or data mining / application in a science
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / track / deadline / LNCS format / author block / preprint rule / AI-use / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
