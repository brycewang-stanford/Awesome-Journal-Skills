---
name: aaai-conference-on-artificial-intelligence
description: Use when targeting AAAI Conference on Artificial Intelligence (AAAI) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for AI/ML.
---

# AAAI Conference on Artificial Intelligence (AAAI)

## Conference positioning

AAAI Conference on Artificial Intelligence (AAAI) is the annual general-AI conference of the Association for the Advancement of Artificial Intelligence, covering the field from machine learning to search, planning, knowledge representation, and ethics. It rewards a general-AI contribution whose interest is broader than a single narrow subcommunity. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names AAAI / AAAI Conference on Artificial Intelligence as the target venue.
- A manuscript in artificial intelligence needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: broad artificial intelligence across reasoning, learning, search, knowledge, agents, and applications.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to AAAI's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: The main track is one pool for the whole field, scored by one set of criteria, so write beyond a single ML subcommunity. The Social Impact and AI Alignment tracks use a different rubric; Social Impact weighs fit to a socially important problem, not only technical novelty.
- Contribution the AAAI-27 call asks for: significance and novelty, sound theory or experiments, relevance to the AAAI community, and clear exposition. It expressly encourages work that cuts across areas of AI or bridges AI and a related field.
- Scope vocabulary to use naturally in the abstract and introduction: broad artificial intelligence across reasoning, learning, search, knowledge, agents, and applications.
- Official anchor domain: aaai.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the paper advances AI itself and the author can say why a general-AI
  audience, rather than one ML or application community, should review it.
- Closest roster neighbors to compare before final routing: `international-conference-on-machine-learning` (ICML),
  `international-conference-on-learning-representations` (ICLR),
  `international-joint-conference-on-artificial-intelligence` (IJCAI),
  `european-conference-on-artificial-intelligence` (ECAI). Break ties by contribution type, evidence shape,
  reviewer community, and the current official CFP from aaai.org.

## What distinguishes this venue from its closest siblings

- **What AAAI is.** The **AAAI**-sponsored broad AI flagship, very large and topic-wide. The location moves: AAAI-26 met in Singapore and AAAI-27 is in Montréal.
- **vs IJCAI.** IJCAI (International Joint Conferences on AI) is the **global** generalist AI flagship; route by cycle and community, both are AI-wide.
- **vs ECAI.** ECAI (EurAI) is the **European** generalist AI conference; reserve domain venues (NeurIPS/ICML/CVPR/ACL) for method-specific work.

## AAAI-specific routing detail

- Prefer AAAI when the paper is broad AI research for a general AI audience: reasoning, planning, learning, search, NLP, vision, agents, ethics, or applications with clear AI novelty.
- Send narrow ML method papers to ICML/NeurIPS/ICLR when ML reviewers are the audience.
- AAAI evidence should make the AI contribution, task scope, baselines, generality, and cross-area relevance explicit.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- For AAAI, the evidence must support the venue-specific signature: a general-AI contribution whose interest is broader than a single narrow subcommunity.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; do not overclaim or hide cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official author instructions, newest edition: https://aaai.org/conference/aaai/aaai-27/submission-instructions/ (AAAI-27, Montréal, February 16-23, 2027; rules verified 2026-12-28 in the AAAI depth pack's source map). The AAAI-27 paper deadline (July 28, 2026) has passed and no AAAI-28 page is published yet.
- Verified for the AAAI-27 Main Technical Track only:
  - 7 pages of non-reference content inside a 9-page PDF; pages 8-9 are for references only; AAAI two-column style.
  - Double-blind on OpenReview, in two phases; Phase 1 includes one non-decisional AI-generated review, and papers rejected in Phase 1 get no author response.
  - Reproducibility checklist uploaded separately; supplementary files due three days after the paper, with no web links, not even anonymous repositories.
  - At least one author must present in person; there is no remote option.
  - Official AI-use wording conflicts. Follow the current page, document the role of any AI system in the manuscript (required by the [AAAI publication policy](https://aaai.org/aaai-publications/aaai-publication-policies-guidelines/), archived copy of 2026-12-08 read 2026-12-28), and ask the chairs if unsure. The [current policies page](https://aaai.org/conference/aaai/aaai-27/policies-aaai-27-authors/) (posted November 2026) and the Main Technical Track call let authors "judiciously use generative AI tools" with full responsibility for the content; an [earlier policies page](https://aaai.org/conference/aaai/aaai-27/policies-for-aaai-27-authors/) (July 2026), still online, prohibits LLM-generated text except as experimental material. Editing your own text is allowed under both.
- For the full workflow install `aaai-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: AAAI-27 uses OpenReview; confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at AAAI, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent AI and ML papers and explains the technical delta.
- [ ] The PDF is anonymous and in the AAAI style, the reproducibility checklist is uploaded, and nothing points to supplementary material on the web, not even an anonymous repository.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving AAAI reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** learning methods to `international-conference-on-machine-learning` or `neural-information-processing-systems`; agents, planning, and knowledge representation to `international-conference-on-autonomous-agents-and-multiagent-systems`, `international-conference-on-automated-planning-and-scheduling`, or `international-conference-on-principles-of-knowledge-representation-and-reasoning`. None of these, nor IJCAI, is an easier version of AAAI.

**If a sound paper misses AAAI on significance:** consider `european-conference-on-artificial-intelligence`, `asian-conference-on-machine-learning` for learning work, or the workshop nearest to the topic.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] AAAI Conference on Artificial Intelligence (AAAI)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
