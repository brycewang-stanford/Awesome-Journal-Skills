---
name: usenix-symposium-on-networked-systems-design-and-implementation
description: Use when targeting USENIX Symposium on Networked Systems Design and Implementation (NSDI) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for networked systems.
---

# USENIX Symposium on Networked Systems Design and Implementation (NSDI)

## Conference positioning

USENIX Symposium on Networked Systems Design and Implementation (NSDI) is a USENIX symposium on the design, implementation, and practical evaluation of networked and distributed systems. It covers networked systems, distributed systems, cloud platforms, measurement, reliability, and infrastructure. It rewards a networked-systems paper with deployed or realistic-scale implementation evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names NSDI / USENIX Symposium on Networked Systems Design and Implementation as the target venue.
- A manuscript in networked systems needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, track-choice, prescreening, anonymity, one-shot-revision, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: networked systems, distributed systems, cloud platforms, measurement, reliability, and infrastructure.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to NSDI's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: prescreeners check three things in the Introduction: the topic is in scope, a PC member outside the subfield can follow it, and its claims fit the chosen track. Work that contributes nothing to the design of networked systems or the networking stack is out of scope.
- Contribution hook to foreground, by NSDI '27 track: research, a novel idea with compelling experimental or model evidence; frontiers, a bold idea that is hard to evaluate in the usual way, with some evidence of promise; operational systems, lessons from a large-scale deployment, no new idea needed.
- Scope vocabulary to use naturally in the abstract and introduction: networked systems, distributed systems, cloud platforms, measurement, reliability, and infrastructure.
- Official anchor domain: www.usenix.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in networked
  systems and the author can say why NSDI reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing:
  `acm-symposium-on-operating-systems-principles` (SOSP),
  `usenix-symposium-on-operating-systems-design-and-implementation` (OSDI), `acm-sigcomm`
  (SIGCOMM), `acm-mobicom` (MobiCom). Break ties by contribution type, evidence shape, reviewer
  community, and the current official CFP from www.usenix.org.

## What distinguishes this venue from its closest siblings

- **Organizer & scope.** **USENIX** Symposium on **Networked** Systems Design & Implementation — networked and distributed systems.
- **vs OSDI.** OSDI (also USENIX) is **operating-systems** design; route by whether the core contribution is a **networked/distributed-systems** result (here) or an **OS/runtime/storage** result (OSDI).
- **vs SIGCOMM/INFOCOM.** SIGCOMM (ACM) and INFOCOM (IEEE) lean networking-measurement/protocol; NSDI rewards a built, evaluated systems artifact.

## NSDI-specific routing detail

- Prefer NSDI when the central artifact is a networked or distributed system, cloud platform, infrastructure mechanism, reliability design, or measurement-driven implementation.
- Route OS/runtime/storage abstractions to OSDI/SOSP/FAST, protocol-centric networking to SIGCOMM, and purely analytical performance modeling to SIGMETRICS.
- NSDI evidence should show realistic scale, deployment or trace realism, distributed failure modes, latency/throughput tradeoffs, and operational constraints.

## Method & evidence bar

- Build the artifact or prototype far enough that the core design can be measured under realistic workloads.
- Use appropriate baselines, sensitivity analyses, and workload characterization; look for hidden bottlenecks.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call, newest edition: https://www.usenix.org/conference/nsdi27/call-for-papers (NSDI '27, Providence, May 11-13, 2027; call re-read 2026-12-27). Both NSDI '27 deadlines have passed. NSDI '28 is listed for May 9-11, 2028, Santa Clara, CA (https://www.usenix.org/conferences, read 2026-12-28), but its page, https://www.usenix.org/conference/nsdi28, was still an empty placeholder that day, with no call or deadlines.
- Verified for NSDI '27 only:
  - Two deadlines a year, spring and fall. A one-shot revision may return at a later deadline; a plain reject may not go to the next one.
  - At most 12 pages including footnotes, figures, and tables; references and appendices are extra, and reviewers need not read appendices.
  - Prescreening reads only the Introduction (no more than 3 pages). Choose one track: research, operational systems, or frontiers.
  - Double-blind; a concurrent arXiv version needs a different title and system name; at most 8 papers per author. Authors attest that the text is primarily human-written.
- For the full workflow install `nsdi-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, any author-response stage, and camera-ready requirements.
- Confirm the review workflow and portal: HotCRP, one site per deadline; artifact evaluation is optional and follows acceptance.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at NSDI, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle networked systems papers and explains the technical delta.
- [ ] The paper names its track, keeps the Introduction to 3 pages and the body within the page limit, follows that track's anonymity rules, and meets the authorship policy.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving NSDI reviewers too little technical or empirical substance.

## Re-routing decision

If the paper fits better elsewhere: `acm-sigcomm` for protocol-centric networking, `usenix-symposium-on-operating-systems-design-and-implementation` for OS and runtime work, `eurosys` for broader computer systems. None of these is a fallback.

If it misses NSDI's bar: `acm-conext` for networking, or `usenix-annual-technical-conference` (now the ACM SIGOPS ATC) for practical distributed and cloud systems. A paper rejected without a one-shot revision has to skip the next NSDI deadline.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] USENIX Symposium on Networked Systems Design and Implementation (NSDI)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / track / template / deadline / page limit / Introduction length / anonymity rules of the track / authorship policy / one-shot revision terms / artifact evaluation (optional) / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
