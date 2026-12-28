---
name: ieee-international-conference-on-automation-science-and-engineering
description: Use when targeting IEEE International Conference on Automation Science and Engineering (CASE) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for automation.
---

# IEEE International Conference on Automation Science and Engineering (CASE)

## Conference positioning

CASE is the annual automation conference of the IEEE Robotics and Automation Society, covering automation science, manufacturing, logistics, cyber-physical systems, scheduling, and industrial robotics. It rewards an automation paper that combines algorithmic design with operations or manufacturing evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, and AI-use policy every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CASE / IEEE International Conference on Automation Science and Engineering as the target venue.
- A manuscript in automation science needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, format, paper-category, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: automation science, manufacturing, logistics, cyber-physical systems, scheduling, and industrial robotics.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CASE's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Edition focus: CASE 2026 concentrated on Smart Industry (optimization, production and inventory planning, industrial control, embodied robots; https://2026.ieeecase.org/about-case-2026/, archived 2025-12-30). Look up the 2027 focus before framing the paper.
- Contribution to show: the CASE 2026 site calls the conference a primary forum for "cross-industry multidisciplinary research in automation", so say which industry the problem comes from and what carries over to others.
- Scope vocabulary to use naturally in the abstract and introduction: automation science, manufacturing, logistics, cyber-physical systems, scheduling, and industrial robotics.
- Official anchor domain: 2027.ieeecase.org for the 2027 edition; www.ieee-ras.org for the series. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in automation
  and the author can say why CASE reviewers are the primary audience, not merely a convenient
  deadline.
- Closest roster neighbors to compare before final routing:
  `ieee-international-conference-on-robotics-and-automation` (ICRA),
  `ieee-rsj-international-conference-on-intelligent-robots-and-systems` (IROS). Break ties by
  contribution type, evidence shape, reviewer community, and the current official CFP from
  2027.ieeecase.org.

## What distinguishes this venue from its closest siblings

- **What CASE is.** The **IEEE RAS** flagship (one of three the society counts) for **automation science & engineering** — manufacturing, scheduling, logistics, planning, and automation systems with an industrial/operations slant.
- **vs ICRA/IROS.** Send general manipulation/perception/control to ICRA/IROS; reserve CASE for automation-systems and applied-engineering contributions.

## CASE-specific routing detail

- Prefer CASE when the core claim is automation science: manufacturing cells, logistics, scheduling, industrial cyber-physical systems, automation platforms, or operations-aware robotics.
- Route robot-human dialogue, trust, social behavior, and assistive interaction studies to RO-MAN/HRI unless automation workflow is the main object.
- CASE evidence should connect algorithms to operational constraints such as throughput, takt time, reliability, safety envelopes, resource allocation, or deployment workflow.

## Method & evidence bar

- Report the plant, line, hardware or simulation model, the workload or task distribution, and the failure cases, so the evidence can be inspected.
- Compare against meaningful scheduling, planning, control, or robotics baselines under matched assumptions.
- Separate simulation gains from real-world transfer and quantify reliability, not only best-case success.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the automation task and its operational constraint before the algorithmic component.
- Use video or supplementary material only as the current call allows; the review mode for CASE 2027 was not verified.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official pages: https://2027.ieeecase.org/ (its Contributing menu holds the Call for Papers) and the series page https://www.ieee-ras.org/conferences-workshops/fully-sponsored/case/. Both refuse automated reads; read 2026-12-27 through a Wayback snapshot of the series page (2026-11-01) and search renderings of the official pages.
- Verified essentials, as of that date:
  - Next edition: CASE 2027, the 23rd, Linz, Austria, August 23-27, 2027. Special-session proposals are due January 15, 2027; regular and special-session papers March 1, 2027.
  - CASE 2027 page limits, review mode and fees were not verified. The CASE 2026 call (https://2026.ieeecase.org/call-for-papers/) set 6 pages including references, up to 2 more at an extra charge, and returned papers over 8 pages without review; work-in-progress and industry presentation-only papers had 4 pages.
  - Accepted T-ASE papers can also be presented at CASE; check the transfer window in the call.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, code/data expectations, and camera-ready requirements. Whether CASE 2027 has an author response was not verified.
- Confirm the portal in the call: IEEE RAS conferences, CASE among them, use PaperPlaza (https://ras.papercept.net/).
- Check whether accepted papers require in-person presentation, separate registration, or an IEEE copyright form.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CASE, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle automation papers and explains the technical delta.
- [ ] The paper satisfies the current official template, page-limit, ethics, and, if the call asks for it, anonymity requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Simulation-only evidence for a claim about a deployed automation system or real robot.
- No clear task distribution, few trials, or missing failure analysis.
- An algorithm or learning curve without automation-specific insight or system integration.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving CASE reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `ieee-international-conference-on-robotics-and-automation` or `ieee-rsj-international-conference-on-intelligent-robots-and-systems` for general robot perception, manipulation, or control, `international-conference-on-automated-planning-and-scheduling` for planning and scheduling algorithms, and `integration-of-constraint-programming-artificial-intelligence-and-operations-research` for optimization methods. None of these is a fallback for thin automation evidence.

**Smaller formats:** a work-in-progress paper or an industry presentation at CASE itself, both offered in 2026. IEEE ETFA (not in this roster) is another home for factory automation.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE International Conference on Automation Science and Engineering (CASE)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / review mode and anonymity / ethics / AI-use / extra-page charge / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
