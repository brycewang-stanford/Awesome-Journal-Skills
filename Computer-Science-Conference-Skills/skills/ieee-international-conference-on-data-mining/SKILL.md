---
name: ieee-international-conference-on-data-mining
description: Use when targeting IEEE International Conference on Data Mining (ICDM) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for data mining.
---

# IEEE International Conference on Data Mining (ICDM)

## Conference positioning

ICDM is the annual IEEE conference on data mining. It covers algorithms, pattern discovery, graph mining, anomaly detection, and applied analytics. It rewards a data-mining methods paper with careful baselines and defensible discovery claims. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ICDM / IEEE International Conference on Data Mining as the target venue.
- A manuscript in data mining algorithms needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, track-choice, anonymity, reproducibility, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: data mining algorithms, pattern discovery, graph mining, anomaly detection, and applied analytics.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ICDM's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: reviewers assess how reproducible the reported results are, and that assessment is weighed in the final decision (2026 call). Tuning, protocol, and public-dataset results therefore belong in the paper.
- Contribution hook to foreground: a novel finding or an innovative solution to a challenging data-mining problem, judged on technical quality, relevance, originality, significance, and clarity. Deployed systems, new benchmarks, and experimental comparisons fit the 2026 Applied Track better.
- Scope vocabulary to use naturally in the abstract and introduction: data mining algorithms, pattern discovery, graph mining, anomaly detection, and applied analytics.
- Official anchor domain: icdm2026.neu.edu.cn for the 2026 edition (the host site changes every year; www.computer.org holds the proceedings). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to ICDM when the paper is a data-mining method, pattern-discovery result, or applied
  mining study suited to a broad IEEE data-mining audience.
- Compare KDD for larger data-mining impact and applied discovery, SDM for
  mathematical/statistical rigor, CIKM for information/knowledge management, and
  SIGMOD/VLDB/ICDE for database systems.

## What distinguishes this venue from its closest siblings

- **Sponsorship.** **IEEE**-sponsored data-mining flagship; distinguish from **SDM** (**SIAM**-sponsored) and **KDD** (**ACM**).
- **Routing.** Topic scope across ICDM/SDM/KDD overlaps heavily; route by **community, cycle, and paper format** rather than prestige.
- **Center of gravity.** Algorithmic data-mining contributions with strong empirical evaluation; since 2026 ICDM also has its own Applied Track, so compare it with KDD's applied-data-science lane.

## ICDM-specific routing detail

- Prefer ICDM when the paper is data-mining research with algorithmic, applied, or scalable mining contribution across structured, graph, temporal, text, or heterogeneous data.
- Route mathematically focused data-mining methods to SDM, database-system contributions to ICDE/SIGMOD/VLDB, and broad ML method papers to ICML/NeurIPS/ICLR.
- ICDM evidence should show mining task definition, baselines, scalability, dataset realism, ablations, and interpretability or application relevance.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- For ICDM, the evidence must support the venue-specific signature: a data-mining methods paper with careful baselines and defensible discovery claims.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; do not overclaim or hide cherry-picked results.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: http://icdm2026.neu.edu.cn/CallforResearchTrack/list.htm (depth-pack source map, verified 2026-12-27); proceedings: https://www.computer.org/csdl/proceedings/icdm
- Verified essentials for ICDM 2026 (Shenyang, November 12-15, 2026, now held), as of 2026-12-27; no official ICDM 2027 call was found:
  - At most 10 pages in IEEE two-column format, references and appendices included; longer papers are rejected without review.
  - The Research Track is triple-blind; the Applied Track, new in 2026, is single-blind. A paper goes to one track only.
  - A reproducibility checklist is required at submission. The calls describe no rebuttal.
  - Do not post or publicize the paper on preprint servers during review; a preprint posted before submission may stay.
- For the full workflow install `icdm-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, reproducibility checklist, code/data expectations, and camera-ready requirements.
- Review workflow and portal: the CyberChair system at wi-lab.com for ICDM 2026. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ICDM, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle data mining papers and explains the technical delta.
- [ ] The paper fits 10 pages with references and appendices, the reproducibility checklist is complete, and a Research Track paper is anonymous for triple-blind review.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- More than 10 pages, identifying text or code links in a Research Track paper, or submission to both tracks or another venue.
- A contribution framed for a neighboring field while giving ICDM reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `siam-international-conference-on-data-mining` for mathematical or statistical methods, `acm-international-conference-on-web-search-and-data-mining` for web and search data. `acm-sigkdd-conference-on-knowledge-discovery-and-data-mining` is a step up, not a fallback. If ICDM declines a sound paper, broader options are `acm-international-conference-on-information-and-knowledge-management` and `european-conference-on-machine-learning-and-principles-and-practice-of-knowledge-discovery`; `international-conference-on-discovery-science` is a smaller one for work on scientific discovery.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE International Conference on Data Mining (ICDM)
[Contribution type] algorithm / theory / mining system / application or deployment / dataset or benchmark / experimental analysis
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / track / deadline / format / anonymity / preprint rule / AI-use / reproducibility checklist / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
