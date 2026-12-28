---
name: acm-mobicom
description: Use when targeting ACM MobiCom (MobiCom) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for mobile networking.
---

# ACM MobiCom (MobiCom)

## Conference positioning

ACM MobiCom (MobiCom) is the annual ACM SIGMOBILE conference on wireless networking and mobile computing. It rewards wireless or mobile research that faces real wireless/mobile constraints, whether a new design, a theory or measurement result, or lessons from deployment. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names MobiCom / ACM MobiCom as the target venue.
- A manuscript in mobile computing needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: mobile computing, wireless networks, edge systems, sensing, and mobile AI infrastructure.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to MobiCom's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat MobiCom as the wireless networking and mobile computing flagship: radio behavior, wireless protocols, mobility, edge connectivity, spectrum, measurement, and network performance are its long-standing core, and the 2027 call also lists sensing and perception, on-device and embodied AI, wearables and XR, and mobile/wireless security. The paper should not read like a general mobile-app paper.
- Contribution the 2027 call asks for: novel and foundational research, or lessons from real deployments and production environments, that offers insights of broad relevance to mobile and wireless researchers. Criteria are originality, technical soundness, significance, rigor of evaluation, and impact; a clear discussion of assumptions and limitations is viewed favorably.
- Scope vocabulary to use naturally in the abstract and introduction: mobile computing, wireless networks, edge systems, sensing, and mobile AI infrastructure.
- Official anchor domain: www.sigmobile.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to MobiCom when the contribution is mobile networking, wireless systems, protocols,
  measurement, networked mobile infrastructure, or wireless and mobile sensing.

## What distinguishes this venue from its closest siblings

- **What MobiCom is.** The **ACM SIGMOBILE** flagship for **mobile computing and wireless networking** — the protocol/wireless/networking side of mobile.
- **vs MobiSys.** MobiSys (also ACM SIGMOBILE) is the **mobile systems and services** venue; route systems/platform work there and wireless/networking work here.
- **Routing.** Lower-layer wireless and networking contributions fit MobiCom; end-to-end mobile systems fit MobiSys.

## MobiCom-specific routing detail

- Prefer MobiCom when the core novelty is a mobile or wireless networking mechanism: radio behavior, spectrum use, protocol design, edge connectivity, measurement at mobility scale, or network performance under realistic channel and deployment constraints.
- Compare MobiSys first when the research claim is an end-to-end mobile/embedded platform, sensing pipeline, wearable system, or mobile service whose artifact behavior matters more than the wireless/networking mechanism; the MobiCom 2027 call accepts sensing, wearable, and mobile-health topics too, so the choice is one of emphasis, not a scope exclusion.
- Compare with SIGCOMM/NSDI for broader networked-systems claims, WiSec for security/privacy, SenSys (which has absorbed IPSN and IoTDI) and UbiComp for sensing and ubiquitous computing, and MobiSys for device/platform/system integration.

## Method & evidence bar

- Build the artifact or prototype far enough that the core design can be measured under realistic workloads.
- Use appropriate baselines, sensitivity analyses, and workload characterization; look for hidden bottlenecks.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For a MobiCom systems paper, the evidence must support the venue-specific signature: real wireless/mobile constraints and convincing deployment evidence. The 2027 call also accepts theory, algorithms, datasets, and measurements; match the evidence to the contribution.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://www.sigmobile.org/mobicom/2027/cfp.html (read 2026-12-27). Series page: https://www.sigmobile.org/mobicom/
- **Edition status:** MobiCom 2027 is the 33rd edition (Athens, October 18-22, 2027). Its summer round has closed; every winter-round date is still "TBD".
- **Length and format:** at most 12 pages including figures and tables, references extra; appendices allowed but reviewers need not read them; `\documentclass[sigconf,10pt]{acmart}`; no embedded hyperlinks in the PDF; registration abstract of at least 100 words.
- **Review:** double-blind, two rounds per deadline, optional rebuttal of at most 500 words with no new experiments; outcomes are accept, one-shot revision, or reject (then no resubmission until 11 months after the MobiCom deadline the paper was submitted to). Each submission names a senior author who reviews up to three papers. ACM Open covers the APC for participating institutions; otherwise the 2027 rate is $500 (ACM/SIG member) or $750 (non-member).
- For the full workflow install `mobicom-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: HotCRP, one site per edition (`mobicom27.hotcrp.com` for 2027).
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at MobiCom, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle mobile networking papers and explains the technical delta.
- [ ] The PDF is anonymous, in 10pt `sigconf`, without embedded hyperlinks, and the senior author who will review is named.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving MobiCom reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `acm-mobisys` for an end-to-end mobile system, `acm-conference-on-security-and-privacy-in-wireless-and-mobile-networks` for wireless security, `acm-sigcomm` or `usenix-symposium-on-networked-systems-design-and-implementation` when mobility is incidental, `acm-international-joint-conference-on-pervasive-and-ubiquitous-computing` for sensing and its applications. SIGCOMM, NSDI, MobiSys, and UbiComp are not easier.

**If the paper misses MobiCom's bar:** `ieee-infocom` for protocols, algorithms, and performance analysis, or `acm-conext` for networking and measurement.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM MobiCom (MobiCom)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
