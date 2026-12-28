---
name: usenix-symposium-on-operating-systems-design-and-implementation
description: Use when targeting USENIX Symposium on Operating Systems Design and Implementation (OSDI) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for computer systems.
---

# USENIX Symposium on Operating Systems Design and Implementation (OSDI)

## Conference positioning

OSDI is the annual USENIX symposium on systems design and implementation: operating systems, distributed systems, storage, cloud infrastructure, and systems for machine learning. It rewards a systems paper whose design is built, measured, and shown to change performance or reliability tradeoffs. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names OSDI / USENIX Symposium on Operating Systems Design and Implementation as the target venue.
- A manuscript in operating systems needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, track-choice, anonymity, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: operating systems, distributed systems, storage, cloud infrastructure, and practical systems design.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to OSDI's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as systems researchers. A real artifact, workload, and design tradeoff are stronger than a conceptual sketch.
- An excellent paper (2027 call) motivates a significant problem, proposes a compelling solution, demonstrates its practicality and benefits, and articulates the advance over recent and historical work. The Operational Systems track asks instead for experience that expands public knowledge of systems; novel research ideas are not required.
- Scope vocabulary to use naturally in the abstract and introduction: operating systems, distributed systems, storage, cloud infrastructure, and practical systems design.
- Official anchor domain: www.usenix.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in computer
  systems and the author can say why OSDI reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `eurosys` (EuroSys),
  `acm-symposium-on-operating-systems-principles` (SOSP),
  `usenix-symposium-on-networked-systems-design-and-implementation` (NSDI), `acm-sigcomm`
  (SIGCOMM). Break ties by contribution type, evidence shape, reviewer community, and the
  current official CFP from www.usenix.org.

## What distinguishes this venue from its closest siblings

- **Organizer & scope.** **USENIX** Symposium on **Operating Systems** Design & Implementation — OS, runtime, storage, and systems infrastructure.
- **vs NSDI.** NSDI (also USENIX) is **networked/distributed** systems; route OS/runtime/storage results here and networked-systems results to NSDI.
- **vs SOSP.** SOSP (ACM SIGOPS) is the other top OS flagship; both now run every year (OSDI annually since 2021, SOSP since 2024), so submission date and committee are the practical routing axis, not topic.

## OSDI-specific routing detail

- Prefer OSDI when the contribution is an operating-system, runtime, storage, resource-management, cloud-infrastructure, or systems-design result with a built artifact.
- Route networked/distributed infrastructure where the network is the object to NSDI, storage-specific persistence work to FAST, and ACM SIGOPS-cycle peers to SOSP when timing/community fits better.
- OSDI evidence should expose the system abstraction, implementation constraints, workload realism, design tradeoffs, and performance or reliability change against mature baselines.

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

- Official call: https://www.usenix.org/conference/osdi27/call-for-papers (OSDI '27, Baltimore, July 7-9, 2027; call re-read 2026-12-27). Its single paper deadline, December 8, 2026, has passed; abstracts had to be registered by December 1.
- Verified for OSDI '27 only:
  - At most 12 pages including figures and tables, plus references; no extra pages for appendices in the PDF (https://www.usenix.org/conference/osdi27/requirements-authors), but separate supplementary files are allowed. Accepted papers get 14 pages plus references.
  - Double-blind, with a public system name replaced; the Operational Systems track may use real company and system names (author names stay hidden) and marks its titles "(Operational Systems)". At most 8 submissions per author.
  - No revise-and-resubmit; some papers may be accepted conditionally, which means heavyweight shepherding with required changes. An early round on the first pages was planned if submission volume required it. The call describes no author-response period.
  - Text wholly or largely generated by AI counts as fraud; use of coding agents to build the system must be disclosed in the paper.
- For the full workflow install `osdi-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, supplementary-file and artifact rules, any author-response stage, and camera-ready requirements.
- Confirm the review workflow and portal: HotCRP; each OSDI '27 submission also names a volunteer candidate senior reviewer unless exempt.
- At least one author registers at the full (non-student) rate and presents. Artifact evaluation follows acceptance (OSDI '26 awarded only "Artifacts Available"); check for the current call.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at OSDI, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle systems papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, and AI-disclosure requirements, and stands alone without the supplementary files, which reviewers need not read.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving OSDI reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `usenix-symposium-on-networked-systems-design-and-implementation` when the network is the object, `architectural-support-for-programming-languages-and-operating-systems` when hardware or language support is, `usenix-conference-on-file-and-storage-technologies` for storage. `acm-symposium-on-operating-systems-principles` and `eurosys` are peers with other deadlines; go there with a stronger paper, not the same one.

**Fallback for a sound system with a smaller advance:** `usenix-annual-technical-conference` (now the ACM SIGOPS ATC), which takes the same breadth of systems work. An idea without a built system is not ready for any of these.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] USENIX Symposium on Operating Systems Design and Implementation (OSDI)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / supplement / post-acceptance artifact / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
