---
name: eurosys
description: Use when targeting EuroSys (EuroSys) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for systems.
---

# EuroSys (EuroSys)

## Conference positioning

The European Conference on Computer Systems (EuroSys) is the annual conference of the European Chapter of ACM SIGOPS. It covers systems research across OS, distributed systems, storage, cloud, and systems security. It rewards a systems paper with implementation depth and systems-community relevance. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names EuroSys / European Conference on Computer Systems as the target venue.
- A manuscript in computer systems research needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, author-response, artifact-evaluation, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: systems research (from any region; the venue is European, the topic need not be) across OS, distributed systems, storage, cloud, and systems security.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to EuroSys's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat EuroSys as a broad computer-systems venue: operating systems, distributed systems, storage, cloud, and systems security should be shown through built artifacts and workloads. Do not write it as a pure networking or architecture paper.
- Contribution hook to foreground: a significant problem, a compelling solution, and a rigorous evaluation that shows benefits, limitations, and advantages over prior work. Deployment experience papers count when their lessons are general and backed by quantitative analysis.
- Scope vocabulary to use naturally in the abstract and introduction: systems research across OS, distributed systems, storage, cloud, and systems security.
- Official anchor domain: 2027.eurosys.org (each edition has its own subdomain). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in systems and
  the author can say why EuroSys reviewers are the primary audience, not merely a convenient
  deadline.
- Closest roster neighbors to compare before final routing: `acm-symposium-on-operating-systems-principles` (SOSP), `usenix-symposium-on-operating-systems-design-and-implementation` (OSDI), `usenix-symposium-on-networked-systems-design-and-implementation` (NSDI), `usenix-conference-on-file-and-storage-technologies` (FAST). Break ties by contribution type, evidence shape,
  reviewer community, and the current official CFP from 2027.eurosys.org. USENIX
  ended USENIX ATC after 2025; ACM SIGOPS now runs it as the ACM SIGOPS ATC
  (`usenix-annual-technical-conference`), which still takes practical systems papers.

## What distinguishes this venue from its closest siblings

- **What EuroSys is.** The **ACM (SIGOPS Europe)** flagship for **computer systems** broadly — OS, distributed systems, storage, virtualization, and systems for ML.
- **vs the networking venues.** SIGCOMM/INFOCOM/CoNEXT are networking-specific; bring OS/runtime/distributed-systems contributions to EuroSys.
- **vs SOSP/OSDI.** EuroSys is the European systems flagship alongside the USENIX/ACM OS venues; route by cycle, community, and systems sub-area rather than prestige.

## EuroSys-specific routing detail

- Prefer EuroSys when the contribution is broad computer-systems research: OS, distributed systems, storage, cloud, runtimes, or systems infrastructure with a built artifact.
- Route networking protocol/measurement to INFOCOM/SIGCOMM/CoNEXT, flagship USENIX/ACM systems to OSDI/SOSP/NSDI, and storage-specific work to FAST.
- EuroSys evidence should show system design, workload realism, implementation depth, performance/reliability tradeoffs, and operational constraints.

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

- Official call: https://2027.eurosys.org/cfp.html (EuroSys 2027; taken from the EuroSys depth pack's official source map, verified 2026-11-24; the call page was re-read 2026-12-27 and matches).
- Verified essentials, EuroSys 2027 (Rabat, Morocco, 19-22 April 2027), as of those dates:
  - Both 2027 submission cycles have closed (spring papers 14 May, fall papers 24 September 2026). Fall authors: responses are due 8 January 2027 and decisions 29 January. No EuroSys 2028 call was found.
  - At most 12 pages of technical content plus unlimited references, text at 10 points or larger; supplementary material is a separate, optional-to-read file.
  - Double-blind; at most three submissions per author per cycle; if a version is already public (arXiv, technical report), the submission should have a substantially different title and system name. The optional author response corrects factual errors or answers reviewers only (500 words suggested, no new experiments).
  - Any use of AI tools must be fully disclosed. ACM open access: unless the corresponding author's institution is in ACM Open or a waiver applies, there is a 2027 subsidized APC of $500 (ACM/SIG member) or $750 (non-member).
- For the full workflow install `eurosys-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at EuroSys, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle systems papers and explains the technical delta.
- [ ] The paper meets the current formatting, anonymity, per-author limit, and AI-disclosure rules; artifact evaluation is optional and follows acceptance.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving EuroSys reviewers too little technical or empirical substance.

## Re-routing decision

If the paper fits better elsewhere: `usenix-conference-on-file-and-storage-technologies` for storage and `usenix-symposium-on-networked-systems-design-and-implementation` for networked systems. Neither they nor SOSP and OSDI are fallbacks.

If it misses EuroSys's bar: `usenix-annual-technical-conference` (now the ACM SIGOPS ATC) for practical systems work, or `acm-conext` for networking. A paper not accepted in one EuroSys cycle may not be submitted to the next one unless the committee offers revise-and-resubmit.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] European Conference on Computer Systems (EuroSys)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / template / cycle deadline / page limit / anonymity / per-author limit / AI-use disclosure / author response / artifact evaluation (optional) / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
