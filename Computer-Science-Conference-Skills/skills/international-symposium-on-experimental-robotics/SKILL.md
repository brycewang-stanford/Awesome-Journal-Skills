---
name: international-symposium-on-experimental-robotics
description: Use when targeting International Symposium on Experimental Robotics (ISER) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for experimental robotics.
---

# International Symposium on Experimental Robotics (ISER)

## Conference positioning

ISER is the symposium of the International Foundation of Robotics Research (IFRR) on experimental robotics, held about every two years as a small, single-track meeting. It covers field robots, manipulation, navigation, embodied learning, and real-world validation. It rewards a robotics paper where experimental evidence and real-world performance are the contribution. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ISER / International Symposium on Experimental Robotics as the target venue.
- A manuscript in experimental robotics needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, extended-abstract, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: experimental robotics, field robots, manipulation, navigation, embodied learning, and real-world validation.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ISER's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the 2025 abstract outline gives "Main Experimental Insights" two of its six pages, more than any other section. State what the experiments taught, not only that the system worked.
- Contribution hook to foreground: theories and principles validated by experiments. IFRR says papers on how a theoretical conjecture was confirmed, revised, or invalidated are of great interest, and it values constructive reports on unsuccessful projects.
- Scope vocabulary to use naturally in the abstract and introduction: experimental robotics, field robots, manipulation, navigation, embodied learning, and real-world validation.
- Official anchor domain: ifrr.org (which links the site of each edition). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to ISER when the evidence is the contribution: real robot experiments, field trials,
  hardware constraints, repeatability, failures, and performance under physical-world
  conditions.
- Do not confuse ISER with ISRR. ISRR should read as agenda-setting robotics research; CoRL as
  robot learning; ICRA/IROS as broader robotics conference targets.

## What distinguishes this venue from its closest siblings

- **What ISER is.** The **International Symposium on Experimental Robotics** — single-track, **experiment-validated** robotics results.
- **vs ISRR.** ISRR (International Symposium on Robotics Research) is the **foundational/forward-looking** robotics symposium; ISER emphasizes experimental validation.
- **vs ICRA/IROS.** The IEEE flagships are larger and multi-track; ISER/ISRR are selective single-track symposia — route by format and emphasis.

## ISER-specific routing detail

- Prefer ISER when the contribution is experimentally grounded robotics: real-robot protocols, embodied system behavior, controlled experimental design, or empirical comparison of robotic methods.
- Route broad robotics theory and long-horizon research vision to ISRR, flagship robot systems to RSS/ICRA/IROS, and human-interaction claims to HRI/RO-MAN when people are central.
- ISER evidence should make robot platform, task distribution, number of trials, reset policy, failure modes, and sim-to-real boundaries inspectable.

## Method & evidence bar

- Report hardware, simulation, environment, task distribution, reset procedure, and failure cases; embodied evidence must be inspectable.
- Compare against meaningful robot-learning, planning, or control baselines under matched assumptions.
- Separate simulation gains from real-world transfer and quantify reliability, not only best-case success.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the robot task and system constraint before the algorithmic component.
- Use the optional video to show the experiments; the 2025 review was single-blind.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Newest published call: https://iser2025.org/call-for-papers/ and https://iser2025.org/author-instructions/ (read 2026-12-27). Series page of the International Foundation of Robotics Research (IFRR): http://ifrr.org/iser. The older `iser-robotics.org` address did not respond.
- **Not annual:** recent editions fell in 2021, 2023, and 2025. IFRR lists the next one for Český Krumlov, Czech Republic, in 2027; no call or site for it was found on 2026-12-27. The bullets below are **2025** rules (19th, Santa Fe, July 6-10, 2025; abstracts were due March 15, 2025).
- **Two-stage submission:** a six-page extended abstract in a prescribed outline (motivation, technical approach, experiments, insights, references), then a final paper of at most 10 pages, with two more at $125 each. Springer SPAR format.
- **Review is single-blind.** An optional video of up to 40 MB may accompany the abstract.
- **Size:** IFRR says fewer than 50 papers are presented.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, code/data expectations, video limits, and final-paper requirements.
- Confirm the portal: PaperCept in 2025.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ISER, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle experimental robotics papers and explains the technical delta.
- [ ] The extended abstract follows the prescribed outline and SPAR format, with the single-blind author block and a video within the size limit.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Simulation-only evidence for a claim about real robots.
- No clear task distribution, few trials, or missing failure analysis.
- A learning curve without robot-specific insight or system integration.
- Formatting, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ISER reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere, not easier:** `robotics-science-and-systems` for a technical advance that does not rest on the experiments, `conference-on-robot-learning` for a learning method, `international-symposium-on-robotics-research` for a wider research agenda.

**If the paper misses ISER's bar, or the next edition is too far off:** `ieee-international-conference-on-robotics-and-automation` or `ieee-rsj-international-conference-on-intelligent-robots-and-systems`, both larger, broader, and annual, or Field and Service Robotics (FSR, also an IFRR symposium, no profile here) for field trials.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Symposium on Experimental Robotics (ISER)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / abstract outline / format / single-blind author block / AI-use / video / final-paper page fee
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
