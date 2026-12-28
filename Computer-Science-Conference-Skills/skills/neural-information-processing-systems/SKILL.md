---
name: neural-information-processing-systems
description: Use when targeting Conference on Neural Information Processing Systems (NeurIPS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for AI/ML.
---

# Conference on Neural Information Processing Systems (NeurIPS)

## Conference positioning

The Conference on Neural Information Processing Systems (NeurIPS) is an annual interdisciplinary conference on machine learning and neighboring fields: broad machine learning, generative AI, optimization, statistics, and interdisciplinary AI. It rewards a broad, high-novelty ML paper with evidence that matters beyond one benchmark family. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names NeurIPS / Conference on Neural Information Processing Systems as the target venue.
- A manuscript in broad machine learning needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, checklist, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: broad machine learning, generative AI, optimization, statistics, and interdisciplinary AI.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to NeurIPS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: authors pick one contribution type (General, Theory, Use-Inspired, Concept & Feasibility, or Negative Results), and reviewers read quality, clarity, significance, and originality in the light of that choice (2026 handbook). Choose it before writing the introduction.
- Contribution hook to foreground: new and original research, which need not be a new method. The 2026 call also encourages in-depth analysis of existing methods that gives new insight into their limitations or behavior.
- Scope vocabulary to use naturally in the abstract and introduction: broad machine learning, generative AI, optimization, statistics, and interdisciplinary AI.
- Official anchor domain: neurips.cc. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Use this profile when the lesson holds for machine learning beyond one application or data
  type, or when the paper joins ML to another field in a way both can use.
- Closest roster neighbors to compare before final routing: `international-conference-on-machine-learning` (ICML), `international-conference-on-learning-representations` (ICLR).
  With such similar scope, the calendar and each year's rules often decide.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- For NeurIPS, the evidence must support the venue-specific signature: a broad, high-novelty ML paper with evidence that matters beyond one benchmark family.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call and handbook: https://neurips.cc/Conferences/2026/CallForPapers and https://neurips.cc/Conferences/2026/MainTrackHandbook (re-read 2026-12-27; the `neurips-skills` source map has more detail).
- **NeurIPS 2026 (Sydney, December 6-12, with Atlanta and Paris satellites) has met.** The 2027 edition was listed only as "Europe", with no dates or call; use the 2026 rules as a baseline, not as the 2027 rules.
- **Length:** 9 content pages including figures and tables; references, appendices, and the checklist are extra; one more page at camera-ready. Official LaTeX style only.
- **Review:** double-blind on OpenReview, including supplementary and linked material; author responses of up to 10,000 characters per review.
- **Required statement:** the NeurIPS paper checklist; a missing checklist is a desk rejection. The Main, Evaluations & Datasets, and Position Paper tracks have separate calls and cannot be switched after submission.
- For the full workflow install `neurips-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: OpenReview and the current-year official author guide.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at NeurIPS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle AI/ML papers and explains the technical delta.
- [ ] The paper uses the official style within the page limit, includes the completed checklist, and is anonymized along with its code, supplements, and links.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A missing paper checklist, or margins and font sizes changed from the NeurIPS style (2026 rules).

## Re-routing decision

- **Peers for another deadline, not a fallback:** `international-conference-on-machine-learning` and `international-conference-on-learning-representations`.
- **Better fit elsewhere:** `artificial-intelligence-and-statistics` or `uncertainty-in-artificial-intelligence` for statistical and probabilistic work, `conference-on-learning-theory` for theory, `conference-on-machine-learning-and-systems` for ML systems, `aaai-conference-on-artificial-intelligence` or `international-joint-conference-on-artificial-intelligence` for AI beyond learning.
- **Less selective or broader:** `european-conference-on-machine-learning-and-principles-and-practice-of-knowledge-discovery`, `asian-conference-on-machine-learning`, the journal TMLR (no profile here) for sound work of narrower interest, or a workshop for early results.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Conference on Neural Information Processing Systems (NeurIPS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / contribution type / checklist / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
