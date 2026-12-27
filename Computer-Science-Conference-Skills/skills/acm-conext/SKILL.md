---
name: acm-conext
description: Use when targeting ACM CoNEXT (CoNEXT) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for networking.
---

# ACM CoNEXT (CoNEXT)

## Conference positioning

ACM CoNEXT (CoNEXT) is a top computer-science conference venue for emerging networking technologies, Internet measurement, networked systems, and protocols. It rewards a networking paper with focused novelty and strong experimental or measurement evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CoNEXT / ACM CoNEXT as the target venue.
- A manuscript in emerging networking technologies needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: emerging networking technologies, Internet measurement, networked systems, and protocols.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CoNEXT's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat CoNEXT as an emerging networking venue with tolerance for focused, forward-looking network ideas when backed by sound measurement or prototype evidence. It differs from SIGCOMM by scope and maturity, and from INFOCOM by systems/networking taste.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: emerging networking technologies, Internet measurement, networked systems, and protocols.
- Distinctive fingerprint for reviewer calibration: emerging, networking, technologies, internet, measurement, networked, protocols, venue-specific, contribution, sigcomm, pacmnet.
- Official anchor domain: conferences.sigcomm.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in networking
  and the author can say why CoNEXT reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `acm-mobicom` (MobiCom), `acm-
  mobisys` (MobiSys), `ieee-infocom` (INFOCOM), `eurosys` (EuroSys). Break ties by
  contribution type, evidence shape, reviewer community, and the current official CFP from
  conferences.sigcomm.org.

## What distinguishes this venue from its closest siblings

- **What CoNEXT is.** ACM SIGCOMM's **Conference on emerging Networking EXperiments and Technologies** — a venue for **emerging and experimental** networking research. Accepted papers are published as journal articles in PACMNET (Proceedings of the ACM on Networking).
- **vs SIGCOMM.** SIGCOMM is the established ACM flagship; route field-defining results there and newer/experimental directions to CoNEXT.
- **vs INFOCOM.** INFOCOM (IEEE) leans performance/theory and is larger; CoNEXT is smaller and experiment-forward within the ACM community.

## CoNEXT-specific routing detail

- Prefer CoNEXT when the paper is networking research with a strong systems, measurement, protocol, or experimental angle but not necessarily the broadest SIGCOMM flagship framing.
- Route flagship networking architecture and protocol results to SIGCOMM, networked systems artifacts to NSDI, and IEEE networking theory/measurement to INFOCOM when that community fits better.
- CoNEXT evidence should include realistic network settings, measurement methodology, protocol or system design, reproducibility, and operational implications.

## Method & evidence bar

- Build the artifact or prototype far enough that the core design can be measured under realistic workloads.
- Use appropriate baselines, sensitivity analyses, and workload characterization; systems reviewers look for hidden bottlenecks.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For CoNEXT, the evidence must support the venue-specific signature: a networking paper with focused novelty and strong experimental or measurement evidence.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for papers: https://conferences.sigcomm.org/co-next/2027/#!/cfp (CoNEXT 2027, Rio de Janeiro, December 6-9, 2027, dates marked "to be confirmed"; rules verified 2026-12-27 in the CoNEXT depth pack's source map).
- Verified for CoNEXT 2027 only:
  - Two cycles a year; the December cycle has closed and the next is June: registration May 28, 2027, submission June 4, 2027. A rejected paper may not return to any CoNEXT deadline for 12 months.
  - Long papers up to 16 pages plus 4 of appendices; short papers up to 10 plus 2; references unlimited; single-column `acmsmall`.
  - Double-anonymous on HotCRP; outcomes are accept, reject, or a one-shot major revision. The call mentions no rebuttal.
  - An ethics statement is required in every paper. One sentence is enough only when the work raises no ethical issues; human-subjects or sensitive-data work must discuss them.
- For the full workflow install `conext-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: CoNEXT uses one HotCRP site per cycle; optional ACM artifact badges need an opt-in before the paper deadline.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CoNEXT, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle networking papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving CoNEXT reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses CoNEXT's bar, compare against `acm-symposium-on-operating-systems-principles` / `usenix-symposium-on-operating-systems-design-and-implementation` / `usenix-symposium-on-networked-systems-design-and-implementation` / `acm-sigcomm`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM CoNEXT (CoNEXT)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
