---
name: acm-sigcomm
description: Use when targeting ACM SIGCOMM (SIGCOMM) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for networking.
---

# ACM SIGCOMM (SIGCOMM)

## Conference positioning

SIGCOMM is the annual conference of ACM SIGCOMM, the Special Interest Group on Data Communication, with papers published in PACMNET. It covers computer networks, Internet measurement, protocols, data centers, congestion control, and networked systems. It rewards a networking paper with sharp problem framing and measurement or implementation at credible scale. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names SIGCOMM / ACM SIGCOMM as the target venue.
- A manuscript in computer networks needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, track-choice, accessibility, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: computer networks, Internet measurement, protocols, data centers, congestion control, and networked systems.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to SIGCOMM's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Internet measurement, protocol design, congestion control, routing, data-center networking, or deployed network systems must be technically central. A generic distributed-systems artifact needs a network insight to fit.
- Contribution hook to foreground: a research paper should significantly advance the state of the art through a new idea, a rigorous evaluation or re-evaluation of an existing one, or better understanding of current usage. An experience paper is judged on the depth of its lessons, not the size of the deployment.
- Official anchor domain: conferences.sigcomm.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the central contribution is to networking and most networking
  researchers, not only specialists in the subarea, could follow why it matters.
- Closest roster neighbors to compare before final routing: `usenix-symposium-on-operating-systems-design-and-implementation` (OSDI), `usenix-symposium-on-networked-systems-design-and-implementation` (NSDI), `acm-mobicom` (MobiCom), `acm-mobisys` (MobiSys). Break ties by
  contribution type, evidence shape, reviewer community, and the current official CFP from
  conferences.sigcomm.org.

## What distinguishes this venue from its closest siblings

- **What SIGCOMM is.** ACM SIGCOMM's main conference on **networking**: Internet architecture, protocols, measurement, and network systems.
- **vs INFOCOM.** INFOCOM (IEEE) is larger and more **performance/theory/modeling**-tolerant; SIGCOMM rewards a built, measured networking contribution.
- **vs CoNEXT.** CoNEXT, also run by ACM SIGCOMM, suits a strong result of narrower scope; SIGCOMM asks for a principle that carries beyond one setting.

## SIGCOMM-specific routing detail

- Prefer SIGCOMM when the contribution is a networking result: Internet architecture, protocols, measurement, congestion/control, routing, programmable networks, or networked infrastructure.
- Route shorter or more focused experimental networking work to CoNEXT, networked systems artifacts to NSDI, and IEEE communications/networking work to INFOCOM when that community owns the claim.
- SIGCOMM evidence should make network-scale realism, protocol behavior, measurement validity, deployment constraints, and comparison to mature network baselines explicit.

## Method & evidence bar

- For a system or protocol, build the artifact or prototype far enough that the core design can be measured under realistic workloads; the 2027 call also takes theory, analysis, and studies of current usage, which need sound models or data instead.
- Use appropriate baselines, sensitivity analyses, and workload characterization; look for hidden bottlenecks.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For SIGCOMM, the evidence must support the venue-specific signature: a networking paper with sharp problem framing and measurement or implementation at credible scale.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://conferences.sigcomm.org/sigcomm/2027/cfp/ and https://conferences.sigcomm.org/sigcomm/2027/submission/ (both read 2026-12-27; the call text was revised after 2026-11-24, so discard older notes on publication and decision outcomes).
- **SIGCOMM 2027:** 41st edition, Bangkok, August 8-12, 2027. One hard paper deadline, February 2, 2027, with no extensions.
- **Length and format:** body at most 12 pages including figures and tables; references and optional appendices are extra, and body claims cannot rest on appendix experiments; abstract at most 200 words; 10-point two-column ACM format (`\documentclass[sigplan,review]{acmart}` recommended), PDF under 15 MB.
- **Review:** double-blind, with **no author response period in 2027**. Acceptances are conditional on a shepherd-approved revision, and authors receive one short consensus review rather than separate reports. Accepted papers are published in the SIGCOMM issue of PACMNET.
- **Journal-only option:** a paper the PC supports but that needs a major revision may be offered publication in a journal, without a SIGCOMM presentation. The call does not name the journal and expects to give details in January 2027, so re-read it before relying on this route.
- **Accessibility is a review criterion:** the PC says it will reject papers whose motivation or approach most SIGCOMM attendees would likely not understand.
- Every submission names a reciprocal reviewer; at most eight submissions per author; ORCIDs and an ethics description are required on submission.
- Experience-track titles start with "Experience:" and are judged on lessons from deployment or operation.
- For the full workflow install `sigcomm-skills`; its source map (re-verified 2026-12-28) follows the same revised call, which no longer offers a CCR article outcome.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact evaluation after acceptance (voluntary in 2027), shepherding, and camera-ready requirements.
- Confirm the portal: HotCRP; the 2027 call names `sigcomm27.hotcrp.com`.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at SIGCOMM, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent networking papers and explains the technical delta.
- [ ] The paper satisfies the current template, anonymity, and ethics-description requirements, and answers likely objections in the text, since authors get no response period.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving SIGCOMM reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere, not easier: `usenix-symposium-on-networked-systems-design-and-implementation` when the value is in the built system, `acm-mobicom` for wireless and mobile mechanisms. For a measurement study whose main value is the data or the method, also compare ACM IMC (no profile here).

Narrower or incremental results: `acm-conext`, or `ieee-infocom` for modeling, analysis, and performance work. An early idea without a full evaluation suits `acm-workshop-on-hot-topics-in-networks`. A paper the PC supports but wants heavily revised may be offered the journal-only option described above.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGCOMM (SIGCOMM)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / track / deadline / format / anonymity / ethics / AI-use / reciprocal reviewer / shepherding / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
