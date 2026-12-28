---
name: international-joint-conference-on-artificial-intelligence
description: Use when targeting International Joint Conference on Artificial Intelligence (IJCAI) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for AI/ML.
---

# International Joint Conference on Artificial Intelligence (IJCAI)

## Conference positioning

International Joint Conference on Artificial Intelligence (IJCAI) is an annual international conference covering all of AI. It takes AI research across learning, reasoning, planning, knowledge, agents, and applications. It rewards a concise AI paper with broad intellectual framing and strong cross-area relevance. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names IJCAI / International Joint Conference on Artificial Intelligence as the target venue.
- A manuscript in artificial intelligence needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, reproducibility, author-response, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: AI research across learning, reasoning, planning, knowledge, agents, and applications.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to IJCAI's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: two PC members read each paper in Phase 1, and a paper without sufficiently positive reviews is rejected with no author response. Make the AI contribution and its evidence clear in the first pages; reproducibility is also a review criterion.
- Contribution hook to foreground: selection rests on novelty and originality, correctness, clarity, significance, impact, and presentation. The main track especially encourages novel AI problems, AI techniques for novel application domains, and work that crosses discipline boundaries within AI.
- Official anchor domain: www.ijcai.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in
  artificial intelligence and the author can say why IJCAI reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing:
  `aaai-conference-on-artificial-intelligence` (AAAI) and `european-conference-on-artificial-intelligence` (ECAI)
  for broad AI, and `neural-information-processing-systems` (NeurIPS) for learning methods. Break ties by contribution type, evidence shape, reviewer community, and the current
  official CFP from www.ijcai.org.

## What distinguishes this venue from its closest siblings

- **What IJCAI is.** The **International Joint Conferences on AI** — the **international** generalist AI conference (historically biennial, now annual).
- **vs AAAI.** AAAI is the generalist conference run by the AAAI society; same breadth, different organizer and cycle, and neither is limited to one region.
- **vs ECAI.** ECAI is the EurAI-run generalist venue, open to all regions and held jointly with IJCAI in some years (2026 was joint); send method-specific work to the conference of its own field.

## IJCAI-specific routing detail

- Prefer IJCAI when the paper targets the international broad-AI community with AI novelty across reasoning, learning, planning, agents, language, vision, or responsible AI.
- Choose among IJCAI, AAAI, and ECAI by cycle and community, not by the authors' region, and route deep ML representation or optimization claims to ICML/NeurIPS/ICLR.
- IJCAI evidence should show AI relevance beyond one benchmark, with strong baselines, clear task framing, generality, and responsible limitations.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- For learning papers, report ablations that isolate the claimed mechanism; for reasoning, planning, or multiagent theory, give full definitions and proofs or complexity results instead. Do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://2027.ijcai.org/ijcai-2027-call-for-papers-main-track/ (facts below from the `ijcai-skills` source map, re-verified 2026-12-27). Series page: https://www.ijcai.org/
- **IJCAI 2027:** 36th edition, Kyoto, August 7-13, 2027, with a satellite event in Hengqin, August 15-17. Abstract January 4, 2027; full paper with appendix January 11, 2027 (AoE).
- **Length:** 7 body pages including figures and tables, plus up to 2 pages of references; overlength papers are rejected without review.
- **Review:** double-blind, two phases; weak Phase 1 papers are summarily rejected without an author response. Each main-track submission designates one qualified author as reciprocal reviewer, unless an exemption applies; at most 8 submissions per author; ORCID required.
- **Fee:** USD 100 per submission unless none of its authors appears on another IJCAI 2027 submission. AI may polish text the authors wrote but not generate the initial text; AI-assisted results, experiments, or analysis must be labelled and described in a Use of AI statement.
- For the full workflow install `ijcai-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: ChairingTool for 2027, with a separate site for the main track and each special track, linked from https://2027.ijcai.org/ijcai-2027-submission-process/.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at IJCAI, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle AI papers and explains the technical delta.
- [ ] The submission meets the current official rules on template, length, anonymity, reciprocal reviewing, and AI use, and the reproducibility checklist has been worked through.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving IJCAI reviewers too little technical or empirical substance.

## Re-routing decision

`aaai-conference-on-artificial-intelligence` is an equally selective peer for another cycle, not a fallback. `european-conference-on-artificial-intelligence` is the realistic next general call: in 2027 its abstract (April 26) and paper (April 30) deadlines follow IJCAI's notification (April 21). Better fits elsewhere: `neural-information-processing-systems` or `international-conference-on-machine-learning` for learning methods, `international-conference-on-automated-planning-and-scheduling` for planning, `international-conference-on-principles-of-knowledge-representation-and-reasoning` for knowledge representation and reasoning, and `international-conference-on-autonomous-agents-and-multiagent-systems` for agents. Work aimed at science, health, the arts, or social good may suit one of IJCAI's own special tracks; their deadlines match the main track's, so choose before submitting.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Joint Conference on Artificial Intelligence (IJCAI)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / reproducibility / author response / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
