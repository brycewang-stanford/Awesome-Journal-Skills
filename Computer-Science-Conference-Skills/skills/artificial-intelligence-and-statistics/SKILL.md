---
name: artificial-intelligence-and-statistics
description: Use when targeting International Conference on Artificial Intelligence and Statistics (AISTATS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for AI statistics.
---

# International Conference on Artificial Intelligence and Statistics (AISTATS)

## Conference positioning

AISTATS is the annual conference where AI, machine learning, and statistics meet, published in PMLR. It covers statistical machine learning, probabilistic modeling, causal/statistical inference, and theory-backed methods. It rewards a statistically grounded ML paper with stronger inference, uncertainty, or theory than pure systems novelty. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names AISTATS / International Conference on Artificial Intelligence and Statistics as the target venue.
- A manuscript in statistical machine learning needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, reproducibility-checklist, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: statistical machine learning, probabilistic modeling, causal/statistical inference, and theory-backed methods.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to AISTATS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as statistical ML specialists. Emphasize assumptions, uncertainty, inference, identifiability, and mathematical clarity before application spectacle.
- Contribution hook to foreground: the call treats clarity as "a first-class criterion", and unclear, verbose, or padded papers may be rejected or desk-rejected. State the statistical question, the assumptions, and the result early and briefly.
- Scope vocabulary to use naturally in the abstract and introduction: statistical machine learning, probabilistic modeling, causal/statistical inference, and theory-backed methods.
- Official anchor domains: aistats.org and virtual.aistats.org (the edition's call, FAQ and dates). Quote annual rules only after opening the current-year call.

## Close-neighbor routing guardrail

- Use this profile only when the central contribution is in statistical or probabilistic machine
  learning and the author can say why AISTATS reviewers are its primary audience.
- Closest roster neighbors to compare before final routing:
  `aaai-conference-on-artificial-intelligence` (AAAI), `international-joint-conference-on-artificial-intelligence` (IJCAI),
  `uncertainty-in-artificial-intelligence` (UAI), `conference-on-learning-theory` (COLT).
  Break ties by contribution type, evidence shape, reviewer community, and the current
  official CFP from aistats.org.

## AISTATS-specific routing detail

- Prefer AISTATS when the contribution is a statistically grounded machine-learning method: inference quality, identifiability, estimation, causal/statistical assumptions, probabilistic modeling, or theory-backed empirical behavior.
- Use UAI when uncertainty representation, graphical models, probabilistic reasoning, or decision-making under uncertainty is the center of the paper rather than one evaluation metric.
- Compare with COLT when theorem depth dominates, ICML/NeurIPS when broad ML methodology or scale is primary, and statistics journals when asymptotic theory or inferential guarantees need fuller exposition.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- For AISTATS, the evidence must support the venue-specific signature: a statistically grounded ML paper with stronger inference, uncertainty, or theory than pure systems novelty.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and disclose any selection of results.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for papers: https://virtual.aistats.org/Conferences/2027/CallForPapers (AISTATS 2027, 30th edition, Montréal, May 3-6, 2027). Source: the `aistats-skills` depth pack's official source map, verified 2026-11-23.
- Verified essentials, as of that date:
  - The 2027 submission window has closed (abstracts September 29, full papers October 6, 2026); decisions are due January 20, 2027.
  - Length: 8 pages of main text at submission, 9 at camera-ready; references, the AI Use Statement, the reproducibility checklist and appendices are not counted; over-length main text is desk-rejected.
  - Required: an "AI Use Statement" section before the references, even if no AI was used; a paper without one is desk-rejected.
  - Review: double-blind, plus an LLM-generated factual-correctness review of every submission; one response per review, limited to 5,000 characters. Proceedings appear in PMLR.
- For the full workflow install `aistats-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: OpenReview; every submission must nominate one author as a reviewer or obtain an exemption, granted only exceptionally.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at AISTATS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent statistical-ML papers and explains the technical delta.
- [ ] The paper satisfies the current template and anonymity rules and carries the AI Use Statement and reproducibility checklist; supplementary files are ready by the paper deadline.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving AISTATS reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `uncertainty-in-artificial-intelligence` for probabilistic reasoning and decisions under uncertainty, `conference-on-learning-theory` for theorem-led work, and `international-conference-on-machine-learning` / `neural-information-processing-systems` / `international-conference-on-learning-representations` for broad ML. The last three are highly competitive too, so they are not a fallback.

Sound but judged too incremental: `asian-conference-on-machine-learning` (broader ML scope), or the journal TMLR, which reviews for supported claims rather than expected impact.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Artificial Intelligence and Statistics (AISTATS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / AI Use Statement / reproducibility checklist / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
