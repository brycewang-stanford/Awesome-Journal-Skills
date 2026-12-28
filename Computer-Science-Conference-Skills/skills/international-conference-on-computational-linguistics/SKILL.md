---
name: international-conference-on-computational-linguistics
description: Use when targeting International Conference on Computational Linguistics (COLING) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for computational linguistics.
---

# International Conference on Computational Linguistics (COLING)

## Conference positioning

International Conference on Computational Linguistics (COLING) is the conference of the International Committee on Computational Linguistics (ICCL), covering computational linguistics, multilingual NLP, semantics, syntax, resources, and language technology. It rewards a computational-linguistics paper where linguistic grounding and broad NLP relevance are both visible. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names COLING / International Conference on Computational Linguistics as the target venue.
- A manuscript in computational linguistics needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, ARR-cycle, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: computational linguistics, multilingual NLP, semantics, syntax, resources, and language technology.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to COLING's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: papers under the 2027 theme "NLP for Linguistics" should show what NLP adds to the scientific study of language. The call singles out under-researched languages and phenomena, and invites critical perspectives on current NLP technology.
- Contribution hook to foreground: substantial, original research in any area of computational linguistics and NLP. Reviews come from ARR, whose guidelines accept models, resources, surveys, linguistic or social analysis, position papers, theory, and reproductions as contributions, and score soundness separately from excitement.
- Official anchors: https://coling-iccl.org/, which redirected to the COLING 2027 site on 2026-12-28, and the ACL Anthology COLING venue page (https://aclanthology.org/venues/coling/) for past proceedings. Each edition runs its own site, and older ones used other domains (e.g. coling2025.org). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in computational
  linguistics and the author can say why COLING reviewers are the primary audience, not merely
  a convenient deadline.
- Closest roster neighbors to compare before final routing: `annual-meeting-of-the-association-for-computational-linguistics` (ACL), `conference-on-empirical-methods-in-natural-language-processing` (EMNLP), `north-american-chapter-of-the-association-for-computational-linguistics` (NAACL), `joint-international-conference-on-computational-linguistics-language-resources-and-evaluation` (LREC / LREC-COLING). Break ties by contribution type, evidence shape, reviewer community, and the
  current official CFP for the edition you are targeting.

## COLING-specific routing detail

- Prefer COLING when the contribution is computational linguistics: language analysis, resources, multilingual NLP, syntax/semantics, generation, evaluation, or linguistically informed models.
- Route speech to Interspeech or IEEE ASLI, and broad empirical NLP to ACL/EMNLP/NAACL when those communities are the primary audience.
- COLING evidence should include linguistic motivation, dataset or annotation quality, multilingual or phenomenon coverage when claimed, and error analysis tied to language behavior.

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

- Official call, newest edition: https://2027.coling-iccl.org/calls/main_conference_papers/ (COLING 2027, the 32nd, Macau, May 9-14, 2027; read 2026-12-27). It is closed to new papers: the last eligible ARR cycle closed October 12, 2026 and commitment closed December 23, 2026. Past proceedings: https://aclanthology.org/venues/coling/.
- The conference describes itself as biennial, but recent spacing is irregular (2022, 2024 jointly with LREC, 2025, 2027); do not assume a yearly deadline.
- Verified for the COLING 2027 main conference only:
  - Long papers up to 8 pages and short papers up to 4 (main body only), with unlimited references and appendix.
  - A limitations section after the conclusion and before the references is mandatory; an ethics section is optional.
  - Special theme "NLP for Linguistics", selectable only when committing to COLING, not at ARR submission.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, eligible ARR cycles, ARR author-response rules, and camera-ready requirements.
- Confirm the review workflow and portal: COLING 2027 takes main-conference papers only through ACL Rolling Review (ARR), then a commitment on OpenReview; confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at COLING, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle computational linguistics papers and explains the technical delta.
- [ ] The submission meets the current official rules on template, length, and anonymity, went through an eligible ARR cycle, and has the mandatory limitations section.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving COLING reviewers too little technical or empirical substance.

## Re-routing decision

`annual-meeting-of-the-association-for-computational-linguistics` and `conference-on-empirical-methods-in-natural-language-processing` are peers or more selective, not fallbacks; `north-american-chapter-of-the-association-for-computational-linguistics` and `european-chapter-of-the-association-for-computational-linguistics` are other general options when their calls are open. Smaller, more focused venues are realistic next steps: `starsem-conference-on-computational-semantics` for semantics (it takes ARR commitments in 2027), `conference-on-computational-natural-language-learning` (direct submission in 2027), `international-natural-language-generation-conference` for generation, and `sigdial-conference-on-discourse-and-dialogue` for dialogue. COLING takes language-resource papers too, but when the resource itself is the whole contribution, compare LREC (`joint-international-conference-on-computational-linguistics-language-resources-and-evaluation`).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Computational Linguistics (COLING)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / limitations section / ARR cycle and commitment / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
