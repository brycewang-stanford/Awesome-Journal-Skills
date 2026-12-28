---
name: uncertainty-in-artificial-intelligence
description: Use when targeting Conference on Uncertainty in Artificial Intelligence (UAI) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for AI statistics.
---

# Conference on Uncertainty in Artificial Intelligence (UAI)

## Conference positioning

Conference on Uncertainty in Artificial Intelligence (UAI) is the annual conference of the Association for Uncertainty in Artificial Intelligence (AUAI), published in PMLR. It covers probabilistic reasoning, graphical models, causal inference, decision making under uncertainty, and calibrated ML. It rewards a paper where uncertainty modeling is the contribution rather than an afterthought. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names UAI / Conference on Uncertainty in Artificial Intelligence as the target venue.
- A manuscript in probabilistic reasoning needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, AI-use-statement, author-discussion, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: probabilistic reasoning, graphical models, causal inference, decision making under uncertainty, and calibrated ML.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to UAI's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as statistical ML specialists. Emphasize assumptions, uncertainty, inference, identifiability, and mathematical clarity before application spectacle.
- Contribution hook to foreground: novel theory, methodology, or applications in AI, machine learning, or statistics, reviewed for technical correctness, novelty, justification of claims, and clarity of writing.
- Official anchor domain: www.auai.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in reasoning,
  learning, or deciding under uncertainty and the author can say why UAI reviewers are the
  primary audience, not merely a convenient deadline.
- Closest roster neighbors to compare before final routing:
  `international-joint-conference-on-artificial-intelligence` (IJCAI),
  `artificial-intelligence-and-statistics` (AISTATS), `conference-on-learning-theory` (COLT),
  `international-conference-on-machine-learning` (ICML). Break ties by contribution type,
  evidence shape, reviewer community, and the current official CFP from www.auai.org.

## UAI-specific routing detail

- Prefer UAI when the paper's core contribution is uncertainty itself: probabilistic reasoning, graphical-model structure, calibration, causal inference under uncertainty, Bayesian decision making, or robust decisions with imperfect information.
- Use AISTATS when the contribution is broader statistical machine learning or estimation/inference methodology where uncertainty is present but not the central representation or decision object.
- Compare with NeurIPS/ICML for general ML method breadth, COLT for learning-theory guarantees, KR/IJCAI for symbolic reasoning, and applied venues when the uncertainty method is mostly a domain evaluation wrapper.

## Method & evidence bar

- For papers with a technical method, compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Where a method or model is the contribution, report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official submission instructions: https://www.auai.org/uai2027/submission_instructions (UAI 2027, Toronto, August 16-20, 2027; rules verified 2026-12-27 in the UAI depth pack's source map).
- Verified for UAI 2027:
  - Submissions open January 25 and close **February 26, 2027** (AoE), supplement included; no separate abstract deadline is posted.
  - Main part at most 8 pages in the UAI LaTeX template; unlimited references and appendices in the same PDF. Overlength or off-format papers are desk-rejected. Double-blind.
  - New in 2027: a **mandatory AI-use statement** immediately before the references, outside the page limit, even when no AI was used.
  - New in 2027: each submission nominates a qualified author as reviewer or area chair (an exemption is possible if no author qualifies), and no author may appear on more than 10 papers.
- For the full workflow install `uai-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, code and data expectations, author-discussion format, and camera-ready requirements.
- Confirm the review workflow and portal: UAI 2027 uses OpenReview; authors can take part in the discussion April 23-30, 2027. Proceedings appear in PMLR.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at UAI, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle probabilistic AI and ML papers and explains the technical delta.
- [ ] The submission meets the current official rules on template, length, and anonymity, has the mandatory AI-use statement, and nominates a qualified author as reviewer or claims the exemption.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving UAI reviewers too little technical or empirical substance.

## Re-routing decision

`artificial-intelligence-and-statistics` is the closest peer, for statistical ML in which uncertainty is not the central object. `neural-information-processing-systems` and `international-conference-on-machine-learning` are larger and broader, not fallbacks for a paper that misses UAI's bar. Realistic fallbacks are `asian-conference-on-machine-learning` or `european-conference-on-machine-learning-and-principles-and-practice-of-knowledge-discovery` for general ML, and, outside this roster, the smaller PGM (probabilistic graphical models) and CLeaR (causal learning and reasoning) conferences.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Conference on Uncertainty in Artificial Intelligence (UAI)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use statement / author discussion / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
