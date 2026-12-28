---
name: conference-on-learning-theory
description: Use when targeting Conference on Learning Theory (COLT) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for learning theory.
---

# Conference on Learning Theory (COLT)

## Conference positioning

COLT is the annual conference on the theory of machine learning, published in PMLR, covering statistical learning, online learning, bandits, optimization theory, and lower bounds. It rewards a theorem-first paper whose contribution is a sharp result, proof technique, or formal separation. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names COLT / Conference on Learning Theory as the target venue.
- A manuscript in formal learning theory needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs a proof-gap, exposition, anonymity, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: formal learning theory, statistical learning, online learning, bandits, optimization theory, and lower bounds.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to COLT's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as theorem-first. Definitions, proof novelty, rates, lower bounds, or separations must carry the paper.
- Exposition counts: reviewers will be told to place a high emphasis on its quality, so use the body to say what insight the theorem gives and why it matters. Move routine proofs to the appendix, but keep enough proof detail in the body to convince reviewers, who judge mainly from it.
- Scope vocabulary to use naturally in the abstract and introduction: formal learning theory, statistical learning, online learning, bandits, optimization theory, and lower bounds.
- Official anchor domain: learningtheory.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in learning
  theory and the author can say why COLT reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `artificial-intelligence-and-statistics` (AISTATS), `uncertainty-in-artificial-intelligence` (UAI),
  `acm-symposium-on-theory-of-computing` (STOC), `ieee-symposium-on-foundations-of-computer-science` (FOCS).
  Break ties by contribution type, evidence shape, reviewer community, and the current
  official CFP from learningtheory.org.

## Method & evidence bar

- Give exact statements and complete proofs; experiments are welcome as support, but the 2027 call says decisions rest primarily on the theoretical contribution.
- Explain the learning model, assumptions, rates, and computational or sample complexity at the level reviewers can audit.
- Connect the result to a durable statistical, algorithmic, or learning-theoretic problem; the 2027 call requires every submission to motivate, contextualise and explain its contribution.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the formal learning problem and the insight the result provides.
- Use figures or examples to make the model clear before dense proof detail.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://learningtheory.org/colt2027/cfp.html (COLT 2027, read 2026-12-27).
- Verified essentials, COLT 2027 (40th edition, Tokyo, June 28 - July 2, 2027), as of that date:
  - Deadline January 29, 2027 (AoE); expected rebuttal period March 29 to April 2; notification on or before May 3. Style files and submission instructions still read "coming soon".
  - Double-blind; one PDF with a main body of at most 12 PMLR-formatted pages, excluding references and special sections (Ethics, AI statements); no page limit on references and appendices, which must hold all proofs not in the body.
  - Authors are asked to declare any use of large language models in an "AI usage" section. If submissions exceed reviewing capacity, a per-author cap (estimated at 3 to 5 papers) is applied retroactively and surplus papers are removed at random.
  - No parallel submission to other proceedings conferences or journals, with one exception for papers under review at STOC'27 (a paper accepted there is removed from COLT review); STOC's own rules do not allow simultaneous submission, so ask both committees before relying on it. Accepted papers appear in PMLR (or as a 1-page extended abstract on request), and at least one author must present in person.
- For the full workflow install `colt-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, rebuttal format, and camera-ready requirements.
- Check separate registration, PMLR publication forms, and whether the authors prefer the one-page extended abstract.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at COLT, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle learning theory papers and explains the technical delta.
- [ ] The paper satisfies the current official template and anonymity requirements, declares any LLM use in the "AI usage" section, and leaves time for the rebuttal phase.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Benchmark gains with no explanation of why the method generalizes.
- Theory result whose significance is unclear outside a narrow variant.
- Proof gaps in the central claim, or proofs missing from both body and appendix.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving COLT reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `acm-symposium-on-theory-of-computing` / `ieee-symposium-on-foundations-of-computer-science` when the advance is in algorithms or complexity rather than learning; `international-conference-on-machine-learning` / `neural-information-processing-systems` when experiments carry as much weight as the theorems. None is a fallback.

**Fallback for a correct but narrower result:** `artificial-intelligence-and-statistics`, `uncertainty-in-artificial-intelligence` (probabilistic modeling and inference), `asian-conference-on-machine-learning`, or the annual Algorithmic Learning Theory conference (ALT, https://algorithmiclearningtheory.org/; no profile in this bundle). Fix a proof gap before resubmitting anywhere.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Conference on Learning Theory (COLT)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
