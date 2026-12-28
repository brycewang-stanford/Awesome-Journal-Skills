---
name: conference-on-lifelong-learning-agents
description: Use when targeting Conference on Lifelong Learning Agents (CoLLAs) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for continual learning.
---

# Conference on Lifelong Learning Agents (CoLLAs)

## Conference positioning

CoLLAs is the annual conference on the adaptation of machine-learning models, lifelong learning above all, with proceedings in PMLR. It covers continual learning, memory, transfer, and nonstationary learning. Its typical strong paper is evaluated across time, tasks, distribution shift, and retention rather than on one static benchmark. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CoLLAs / Conference on Lifelong Learning Agents as the target venue.
- A manuscript in continual learning needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: continual learning, lifelong agents, adaptation, transfer, memory, and nonstationary learning.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CoLLAs's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: adaptation is read broadly. The 2026 scope includes one-off fine-tuning, model merging, unlearning, model editing, and test-time adaptation, so a paper without a task sequence can fit if it names the adaptation problem.
- Contribution hook to foreground: novelty, technical quality, and potential impact, with results others can reproduce. The 2026 call also encourages proof-of-concept work with a novel idea, and in-depth analysis of existing methods, including their failure modes.
- Scope vocabulary to use naturally in the abstract and introduction: continual learning, lifelong agents, adaptation, transfer, memory, and nonstationary learning.
- Official anchor domain: lifelong-ml.cc. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is in continual learning
  or model adaptation and the author can say why CoLLAs reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `international-conference-on-machine-learning` (ICML),
  `international-conference-on-learning-representations` (ICLR),
  `international-conference-on-automated-machine-learning` (AutoML Conference),
  `conference-on-robot-learning` (CoRL, embodied agents only). Break ties by contribution type, evidence shape, reviewer community, and
  the current official CFP from lifelong-ml.cc.

## What distinguishes this venue from its closest siblings

- **vs AutoML.** The AutoML Conference is about **automated machine learning** (NAS, HPO, meta-learning pipelines); route continual-learning work here and automation-of-ML work there.
- **vs NeurIPS/ICML/ICLR.** The general ML flagships also take continual learning; choose CoLLAs when the lifelong-learning community is the target.

## CoLLAs-specific routing detail

- Prefer CoLLAs when the evaluation stress-tests learning over task sequences, nonstationary distributions, memory, forgetting, adaptation, transfer, or agent lifetime.
- Route NAS/HPO/search-pipeline automation to AutoML, ML infrastructure to MLSys, and broad method papers to NeurIPS/ICML/ICLR when continual learning is only an application.
- A continual-learning paper should make the temporal protocol and the retention/adaptation tradeoff impossible to miss; a one-off adaptation paper should show what the model gains and what it loses.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results, and report runs that failed to retain or adapt.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://lifelong-ml.cc/Conferences/2026/call (CoLLAs 2026, the latest published call, read 2026-12-27; the site needs JavaScript). CoLLAs 2027 is announced for September 14-17, 2027 in Montreal; no 2027 call was found on that date.
- Verified essentials from the CoLLAs 2026 call; re-check them when the 2027 call appears:
  - Double-blind review on OpenReview; accept, reject or conditional acceptance; authors may update the paper once during the rebuttal, with changes marked.
  - Strict limit of 9 single-column pages in the CoLLAs LaTeX style (LaTeX only), plus unlimited references and appendices in the same PDF; 10 pages at camera-ready.
  - Accepted main-track papers are published in PMLR. A separate non-archival track takes work in progress and recently published papers.
  - Large language models are allowed as a writing aid; authors stay fully responsible, and models cannot be authors.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CoLLAs, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle continual learning papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, and ethics requirements, and says what code and data will be released (strongly encouraged in 2026).
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving CoLLAs reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere, not easier:** `international-conference-on-machine-learning`, `neural-information-processing-systems`, or `international-conference-on-learning-representations` when the result matters to machine learning at large, `international-conference-on-automated-machine-learning` for search and configuration, `conference-on-robot-learning` for learning on robots.

**If the paper misses CoLLAs's bar:** `asian-conference-on-machine-learning` or `european-conference-on-machine-learning-and-principles-and-practice-of-knowledge-discovery` for a complete result, and the CoLLAs non-archival track or a continual-learning workshop for work in progress.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Conference on Lifelong Learning Agents (CoLLAs)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / code and data / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
