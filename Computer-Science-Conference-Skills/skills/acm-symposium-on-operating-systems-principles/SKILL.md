---
name: acm-symposium-on-operating-systems-principles
description: Use when targeting ACM Symposium on Operating Systems Principles (SOSP) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for systems flagship.
---

# ACM Symposium on Operating Systems Principles (SOSP)

## Conference positioning

ACM Symposium on Operating Systems Principles (SOSP) is a top computer-science conference venue for operating systems, distributed systems, storage, reliability, security, and systems abstractions. It rewards a systems paper with a new abstraction or architecture validated by real implementation and workloads. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names SOSP / ACM Symposium on Operating Systems Principles as the target venue.
- A manuscript in operating systems needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: operating systems, distributed systems, storage, reliability, security, and systems abstractions.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to SOSP's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as systems researchers. A real artifact, workload, and design tradeoff are stronger than a conceptual sketch.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: operating systems, distributed systems, storage, reliability, security, and systems abstractions.
- Distinctive fingerprint for reviewer calibration: operating, distributed, storage, reliability, security, abstractions, venue-specific, contribution, flagship, sigops.
- Official anchor domain: sigops.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in systems
  flagship and the author can say why SOSP reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `eurosys` (EuroSys),
  `architectural-support-for-programming-languages-and-operating-systems` (ASPLOS),
  `usenix-symposium-on-operating-systems-design-and-implementation` (OSDI), `usenix-symposium-
  on-networked-systems-design-and-implementation` (NSDI). Break ties by contribution type,
  evidence shape, reviewer community, and the current official CFP from sigops.org.

## SOSP-specific routing detail

- Prefer SOSP when the paper contributes a durable systems abstraction, architecture, operating-system mechanism, distributed protocol, storage/reliability design, or security/system interface validated by a serious artifact and workloads.
- Use RecSys when the contribution is recommendation/ranking behavior, user modeling, platform evaluation, or recommender fairness; a production recommender deployment belongs at SOSP only if the systems design is the reusable research claim.
- Compare with OSDI for implementation-heavy systems, NSDI/SIGCOMM for networked systems, FAST for storage depth, ASPLOS for hardware/software co-design, and security venues when the threat model is central.

## Method & evidence bar

- Build the artifact or prototype far enough that the core design can be measured under realistic workloads.
- Use appropriate baselines, sensitivity analyses, and workload characterization; systems reviewers look for hidden bottlenecks.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For SOSP, the evidence must support the venue-specific signature: a systems paper with a new abstraction or architecture validated by real implementation and workloads.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://sigops.org/s/conferences/sosp/2026/cfp.html (depth-pack source map, verified 2026-12-27); series home: https://sigops.org/s/conferences/sosp/
- Verified essentials, as of 2026-12-27:
  - SOSP 2026 (Prague) is the latest published call and has met. SIGOPS lists Vancouver as the SOSP 2027 site (https://www.sigops.org/newsletter-issue/3952/), but no 2027 call, dates or rules were posted. SOSP has been annual since 2024.
  - SOSP 2026 rules: at most 12 pages of technical content, references not counted; `\documentclass[sigplan,10pt]{acmart}` recommended.
  - SOSP 2026 review was double-blind; the author response corrects factual errors and answers reviewer questions, ideally in under 500 words, with no new experiments.
  - SOSP 2026 had an abstract registration deadline (March 26 AoE) before the paper deadline (April 1 AoE).
- For the full workflow install `sosp-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Review workflow and portal: HotCRP in 2026; optional post-acceptance artifact evaluation through https://sysartifacts.github.io/. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at SOSP, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle systems flagship papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving SOSP reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses SOSP's bar, compare against `usenix-symposium-on-operating-systems-design-and-implementation` / `usenix-symposium-on-networked-systems-design-and-implementation` / `acm-sigcomm` / `architectural-support-for-programming-languages-and-operating-systems`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM Symposium on Operating Systems Principles (SOSP)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
