---
name: acm-mobisys
description: Use when targeting ACM MobiSys (MobiSys) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for mobile systems.
---

# ACM MobiSys (MobiSys)

## Conference positioning

MobiSys is the annual ACM SIGMOBILE conference on mobile systems, applications, and services, covering mobile and embedded systems, sensing, wearables, edge computing, and mobile applications. It rewards a mobile-systems paper whose artifact and measurements survive real-device constraints. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names MobiSys / ACM MobiSys as the target venue.
- A manuscript in mobile and embedded systems needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, author-identification (single-blind), artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: mobile and embedded systems, sensing, wearables, edge computing, and mobile applications.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to MobiSys's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: device constraints, operating systems, sensing, wearables, energy, edge computation, deployment, and application behavior matter. The paper should not be only a wireless-protocol contribution better suited to MobiCom.
- Contribution hook to foreground: advance "the design, implementation, and evaluation of mobile systems" with a working, reproducible implementation and rigorous practical evaluation. Insights from deploying and operating real systems also count.
- Scope vocabulary to use naturally in the abstract and introduction: mobile and embedded systems, sensing, wearables, edge computing, and mobile applications.
- Official anchor domain: www.sigmobile.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to MobiSys when the contribution is mobile systems, sensing, ubiquitous computing
  infrastructure, energy, deployment, or mobile platform design.
- Compare MobiCom for mobile networking, UbiComp for ubiquitous interaction, NSDI/SIGCOMM for
  networked systems, and WiSec for security/privacy.

## What distinguishes this venue from its closest siblings

- **What MobiSys is.** The **ACM SIGMOBILE** conference on **mobile systems, applications, and services** — the systems/platform side of mobile computing.
- **vs MobiCom.** MobiCom is wireless/networking-forward; bring mobile-systems and on-device/sensing-systems work here.
- **Routing.** Reserve MobiSys for built mobile systems and services; route protocol/wireless results to MobiCom.

## MobiSys-specific routing detail

- Prefer MobiSys when the contribution is a built mobile, embedded, wearable, sensing, edge, or application system whose research value depends on real-device constraints, energy, latency, deployment, or user/context behavior.
- Use MobiCom when the decisive novelty is wireless networking, spectrum/protocol design, mobility measurement, or network-layer performance rather than the mobile system as an artifact.
- Compare with UbiComp for human/context-rich ubiquitous systems, SenSys (into which IPSN and IoTDI have merged) for sensing infrastructure, NSDI/SOSP/OSDI for broader systems abstractions, and CHI/IMWUT when user experience or longitudinal deployment is primary.

## Method & evidence bar

- Build the artifact or prototype far enough that the core design can be measured under realistic workloads.
- Use appropriate baselines, sensitivity analyses, and workload characterization; look for hidden bottlenecks.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For MobiSys, the evidence must support the venue-specific signature: a mobile-systems paper whose artifact and measurements survive real-device constraints.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://www.sigmobile.org/mobisys/2027/call_for_papers/ (read 2026-12-27). Series page: https://www.sigmobile.org/mobisys/
- **Edition status:** MobiSys 2027 is the 25th edition (Ho Chi Minh City, June 21-25, 2027). Its only paper deadline, December 4, 2026, has passed; the rebuttal window is February 8-12, 2027.
- **Review is single-blind since 2026:** submissions carry the authors' names, affiliations, and contact information. Do not anonymize on the strength of older calls. Papers past the first round get a rebuttal of at most 500 words, for correcting factual errors or answering reviewers' questions.
- **Length and format:** at most 12 pages of main content including figures and tables; appendix and references are outside the cap; `\documentclass[sigconf,10pt]{acmart}`; registration abstract of at least 100 words. LLM-generated text must be identified in the paper (editing or proofreading your own text is exempt), and human-subject work certifies ethics review at submission.
- There is also an "Emerging Ideas" track (title starts with "[Emerging Ideas]"), judged on originality, insight, and plausibility rather than completeness, so the full-artifact bar above applies to regular papers. ACM Open covers the APC for participating institutions; otherwise the 2027 rate is $500 (ACM/SIG member) or $750 (non-member).
- For the full workflow install `mobisys-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, appendix rules, single-blind policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: HotCRP, one site per edition (`mobisys27.hotcrp.com` for 2027).
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at MobiSys, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle mobile systems papers and explains the technical delta.
- [ ] The paper satisfies the current template, single-blind author block, ethics-certification, and LLM-text rules; artifact evaluation is optional and follows acceptance.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving MobiSys reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `acm-mobicom` when the wireless or network mechanism is the result, `acm-international-joint-conference-on-pervasive-and-ubiquitous-computing` when user behavior or context is, `usenix-symposium-on-networked-systems-design-and-implementation` when the system is not specifically mobile. All three are highly selective too, so choose them for fit, not as an easier second try.

Bold idea without a full on-device evaluation: the Emerging Ideas track, HotMobile, or a workshop.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM MobiSys (MobiSys)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / single-blind author block / ethics / AI-use / rebuttal / optional artifact evaluation / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
