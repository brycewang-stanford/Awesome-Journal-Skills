---
name: international-conference-on-learning-representations
description: Use when targeting International Conference on Learning Representations (ICLR) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for AI/ML.
---

# International Conference on Learning Representations (ICLR)

## Conference positioning

ICLR is an annual machine-learning conference with public reviewing on OpenReview; its call covers all areas of machine learning, and representation and deep learning, generative models, and optimization are its center. It rewards a learning-representation paper that can survive public review, revision, and comparison to fast-moving prior work. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ICLR / International Conference on Learning Representations as the target venue.
- A manuscript in representation learning needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, public-discussion, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: representation learning, deep learning, generative models, and optimization.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ICLR's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewers answer four questions (2027 guide): what problem is tackled, whether the approach is well motivated and placed in the literature, whether the paper supports its claims, and how significant the work is.
- Significance means new, relevant, impactful knowledge for the community. State-of-the-art results are not required, and their absence alone is no ground for rejection.
- Scope vocabulary to use naturally in the abstract and introduction: representation learning, deep learning, generative models, optimization.
- Official anchor domain: iclr.cc. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to ICLR when the paper is about representation learning, deep-learning methods,
  architectures, optimization behavior, or empirically grounded learning insights suited to
  open review.
- Compare ICML for broader ML methods/theory, NeurIPS for broad ML/AI impact, AISTATS/UAI/COLT
  for statistics/uncertainty/theory, and domain venues for application-first work.

## What distinguishes this venue from its closest siblings

- **What ICLR is.** The **International Conference on Learning Representations** — deep/representation learning, **OpenReview** open-review model.
- **vs ICML / NeurIPS.** ICML (IMLS) and NeurIPS are the other two ML flagships; ICLR is deep-learning-forward with public OpenReview — route by cycle and topic emphasis, not prestige.
- **Routing.** Vision-specific → CVPR/ICCV/ECCV; NLP → ACL-family; theory → COLT.

## ICLR-specific routing detail

- Prefer ICLR when the contribution is representation learning, deep-learning architecture, optimization, generative modeling, self-supervision, interpretability, or learning dynamics with strong conceptual framing.
- Route statistically grounded ML theory/estimation to AISTATS/COLT/UAI, broad ML methods to ICML/NeurIPS, and systems/infrastructure work to MLSys when deployment mechanics dominate.
- ICLR evidence should show why the representation or learning mechanism matters, with ablations, controlled comparisons, robustness checks, and clear failure analysis.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official author guidelines, newest edition: https://iclr.cc/Conferences/2027/AuthorGuidelines (ICLR 2027, the 15th, San Francisco, April 26-30, 2027; read 2026-12-27). The paper deadline (September 25, 2026) has passed, and no ICLR 2028 page existed at that date.
- Verified for ICLR 2027 only:
  - Main text at most 9 pages at submission, 10 for the discussion phase and camera-ready; references and appendices are unlimited.
  - Double-blind on OpenReview with public reviews and discussion; a submission withdrawn after the paper deadline stays visible and is de-anonymized.
  - A mandatory AI use statement in the paper, outside the page limit.
  - At most 20 papers per author, plus reciprocal-reviewing duties that can lead to desk rejection.
- For the full workflow install `iclr-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, code/data expectations, discussion-phase revision rules, and camera-ready requirements.
- Confirm the review workflow and portal: ICLR 2027 uses OpenReview; confirm for the edition you target.
- Check presentation and registration duties and post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ICLR, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the closest recent ICLR, ICML, and NeurIPS papers and explains the technical delta.
- [ ] The paper satisfies the current official template and anonymity requirements, carries the AI use statement, and the authors are free to answer and revise during the public discussion.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ICLR reviewers too little technical or empirical substance.

## Re-routing decision

**Peers, not fallbacks:** `neural-information-processing-systems` and `international-conference-on-machine-learning` are as selective; go there only after answering the reviews, which stay public. `aaai-conference-on-artificial-intelligence` / `international-joint-conference-on-artificial-intelligence` have a wider AI audience but are also competitive.

**Better fit elsewhere:** `artificial-intelligence-and-statistics` for statistical methods, `conference-on-learning-theory` for theorem-first work, and the vision or NLP venues above for application-first work.

**Fallback for sound work of narrower interest:** `asian-conference-on-machine-learning`, `european-conference-on-machine-learning-and-principles-and-practice-of-knowledge-discovery`, or an ICLR workshop.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Learning Representations (ICLR)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / code link / discussion phase / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
