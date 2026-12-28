---
name: conference-on-health-inference-and-learning
description: Use when targeting Conference on Health, Inference, and Learning (CHIL) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for AI for health.
---

# Conference on Health, Inference, and Learning (CHIL)

## Conference positioning

Conference on Health, Inference, and Learning (CHIL) is the annual conference of the Association for Health Learning and Inference (AHLI) on machine learning and health. It covers machine learning for health, clinical inference, health systems, fairness, robustness, and deployment constraints. It rewards a health ML paper with clinical grounding, validation discipline, and clear claims about use context. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CHIL / Conference on Health, Inference, and Learning as the target venue.
- A manuscript in machine learning for health needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, required-section, author-discussion, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: machine learning for health, clinical inference, health systems, fairness, robustness, and deployment constraints.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CHIL's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the CHIL 2027 criteria are relevance to health, quality, originality, clarity, significance, reproducibility, and ethical data handling. Reproducibility includes cohort demographics, subgroup statistics, and train/validation/test splits.
- Contribution hook to foreground: a substantive computational contribution with a health application; the call can desk-reject work that lacks either. Technical, applied or evaluative, and societal-impact papers are all invited.
- Scope vocabulary to use naturally in the abstract and introduction: machine learning for health, clinical inference, health systems, fairness, robustness, and deployment constraints.
- Official anchor domain: chil.ahli.cc. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in AI for health
  and the author can say why CHIL reviewers are the primary audience, not merely a convenient
  deadline.
- Closest roster neighbors to compare before final routing: `machine-learning-for-health` (ML4H),
  `acm-sigkdd-conference-on-knowledge-discovery-and-data-mining` (KDD),
  `medical-image-computing-and-computer-assisted-intervention` (MICCAI, imaging only),
  `acm-conference-on-fairness-accountability-and-transparency` (FAccT, audits and policy). Break ties by contribution type, evidence shape, reviewer
  community, and the current official CFP from chil.ahli.cc.

## CHIL-specific routing detail

- Prefer CHIL when the novelty depends on health context: clinical prediction, care delivery, health-system deployment, fairness across patient populations, robustness under clinical shift, or validated inference from health data.
- Use KDD/ICML/NeurIPS only when the general machine-learning or data-mining contribution is strong without the clinical setting; CHIL reviewers should see why the health setting changes the method, validation, or failure analysis.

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

- Official call: https://chil.ahli.cc/submit/call-for-papers/ (CHIL 2027, read 2026-12-27). The old domain www.chilconference.org now redirects to an empty hosting page; do not use it.
- Verified essentials, CHIL 2027 (8th edition, Chicago, June 28-30, 2027), as of that date:
  - Submission on OpenReview by February 3, 2027; all authors need complete OpenReview profiles (register by January 15); notification April 12.
  - Double-blind, at least 3 reviewers; reviews are released March 12 and author/reviewer discussion is dated March 26. Papers are 8-10 pages including figures and tables, in the CHIL template; references and supplementary pages are unlimited and outside the limit.
  - Three required end sections, outside the page limit: Data and Code Availability, Institutional Review Board (IRB), and Statement on AI Use. A missing one can mean desk rejection.
  - Archival proceedings; at least one author must register, attend and present. Each submission nominates one qualified co-author as reciprocal reviewer (minimum three papers), with an exemption for teams that have no qualifying author.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, any author-response stage, and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CHIL, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle AI for health papers and explains the technical delta.
- [ ] The paper meets the current CHIL template, page range, and anonymity rules, includes all three required end sections, and nominates a reciprocal reviewer or claims the exemption.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving CHIL reviewers too little technical or empirical substance.

## Re-routing decision

If the paper fits better elsewhere: `neural-information-processing-systems`, `international-conference-on-machine-learning`, or `international-conference-on-learning-representations` when the method stands without the health setting, `medical-image-computing-and-computer-assisted-intervention` for imaging, `acm-conference-on-fairness-accountability-and-transparency` for audits and policy. None of these is a fallback.

If it misses CHIL's bar, the closest next step is `machine-learning-for-health` (ML4H, also run by AHLI): archival Proceedings for complete work, non-archival Findings for a focused insight, negative result, or reproduction.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Conference on Health, Inference, and Learning (CHIL)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / CHIL template / deadline / page range / anonymity / data and code statement / IRB statement / AI-use statement / reciprocal reviewer / author-reviewer discussion / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
