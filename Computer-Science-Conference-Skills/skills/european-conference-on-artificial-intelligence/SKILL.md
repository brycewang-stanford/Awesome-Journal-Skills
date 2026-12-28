---
name: european-conference-on-artificial-intelligence
description: Use when targeting European Conference on Artificial Intelligence (ECAI) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for AI/ML.
---

# European Conference on Artificial Intelligence (ECAI)

## Conference positioning

European Conference on Artificial Intelligence (ECAI) is the general AI conference of the European Association for Artificial Intelligence (EurAI), held annually since 2023 and open to authors and topics from any region. It covers reasoning, learning, agents, planning, and applications, and rewards a general AI paper that speaks to readers across AI areas. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ECAI / European Conference on Artificial Intelligence as the target venue.
- A manuscript in artificial intelligence needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: broad AI research across reasoning, learning, agents, planning, and applications.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ECAI's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: ECAI 2027 has a special Responsible AI track that takes methods, empirical studies, policy, and interdisciplinary work on trustworthy and socially beneficial AI. Choose it when that is the contribution, not as an ethics paragraph in a technical paper.
- Contribution hook: the 2027 call particularly encourages work that "introduces new AI problems, advances AI methods, opens new application domains, or crosses traditional disciplinary boundaries within AI". Reviewers also assess reproducibility, scholarship, and potential impact.
- Scope vocabulary to use naturally in the abstract and introduction: broad AI research across reasoning, learning, agents, planning, and applications.
- Official anchor domain: ecai2027.org (the site changes each edition; https://www.eurai.org/ecai is the standing EurAI page). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the paper addresses AI at large; a result that matters to a single subfield usually fits that subfield's own conference better.
- Closest neighbors to compare: `international-joint-conference-on-artificial-intelligence` (IJCAI) and `aaai-conference-on-artificial-intelligence` (AAAI), the other broad-AI conferences.

## What distinguishes this venue from its closest siblings

- **What ECAI is.** The **European Conference on AI** (EurAI) — the **European** generalist AI conference.
- **vs AAAI / IJCAI.** Same broad-AI scope; ECAI is the EurAI conference — route by community and cycle. In some years ECAI is held jointly with IJCAI (2018, 2022, 2026; https://www.eurai.org/ecai/history); submit through the joint call then.
- **Routing.** The 2027 call takes work on all aspects of AI from an international community and names computer vision, language, and machine learning among its areas; NeurIPS/ICML/CVPR/ACL are the specialist alternatives. Novel or deployed applications are steered to PAIS, held within ECAI.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- For learning papers, report ablations that isolate the claimed mechanism; for reasoning, planning, or multiagent theory, give full definitions and proofs or complexity results instead. Do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- For ECAI, the evidence must support the venue-specific signature: a general AI paper that speaks to readers across AI areas.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://ecai2027.org/calls/main-track.html (ECAI 2027 main track, read 2026-12-27). ECAI 2026 was held jointly as IJCAI-ECAI 2026 (https://2026.ijcai.org/); ECAI 2027 is standalone again.
- Verified essentials, ECAI 2027 (30th edition, Athens, October 2-7, 2027), as of that date:
  - Mandatory abstract by April 26, full paper by April 30, 2027 (AoE); the author list is final at the abstract deadline. The submission site opens February 14, 2027; the LaTeX template was not yet published.
  - Double-blind, two phases: Phase 1 rejections (June 11) get no author response; responses run June 26-30, final notification July 16.
  - At most 7 pages of main text plus 2 pages for references and an optional ethics statement; overlength papers may be rejected without review. Per person, at most 5 submissions as co-author and 3 as lead author.
  - One qualified reciprocal reviewer per paper where one exists; papers rejected at another double-blind archival conference in the previous 12 months must attach a cover letter, the previous reviews and an anonymized copy of the previous submission; in-person presentation. Proceedings are open access, publisher to be announced.
- For the full workflow install `ecai-skills`; its source map covers this call (checked 2026-12-28).
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ECAI, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent papers from the AI area concerned and explains the technical delta.
- [ ] The main text fits the page limit, the supplement is anonymous and not needed to judge the paper, and earlier reviews are attached if the 12-month resubmission rule applies.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ECAI reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** `european-conference-on-machine-learning-and-principles-and-practice-of-knowledge-discovery` for learning and data mining, `international-conference-on-principles-of-knowledge-representation-and-reasoning` for reasoning, `international-conference-on-automated-planning-and-scheduling` for planning, `international-conference-on-autonomous-agents-and-multiagent-systems` for agents. `international-joint-conference-on-artificial-intelligence` and `aaai-conference-on-artificial-intelligence` share the broad scope but are not a fallback.
- **Right scope, smaller result:** an ECAI workshop, or a smaller general AI conference such as PRICAI or a national one (outside this bundle).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] European Conference on Artificial Intelligence (ECAI)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / supplement / author response / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
