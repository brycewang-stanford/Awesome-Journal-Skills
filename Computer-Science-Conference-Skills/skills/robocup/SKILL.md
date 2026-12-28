---
name: robocup
description: Use when targeting RoboCup Symposium (RoboCup) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for robotics competitions.
---

# RoboCup Symposium (RoboCup)

## Conference positioning

The RoboCup Symposium is the scientific meeting of the RoboCup Federation, held each year with the RoboCup competitions and published in Springer LNAI. It covers robotics and AI, with robot soccer, rescue, service robots, benchmarking, and multi-robot teams at its center. It rewards a robotics paper grounded in competitive tasks, benchmarked systems, or reproducible league evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names RoboCup / RoboCup Symposium as the target venue.
- A manuscript in robot soccer needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, track-choice, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: robot soccer, rescue, service robots, competitions, embodied AI benchmarking, and multiagent robotics.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to RoboCup's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the Open Platforms & Tools track has its own test: an open design, tool, dataset, or benchmark that other teams can use, with a public tutorial good enough to guide a new user through installing or building it (2026 call).
- Contribution hook to foreground: the series page points to RoboCup's "experimental, interactive, and benchmark character", where new ideas are quickly adopted and field-tested. Show what the field test or benchmark revealed, not only the league result.
- Scope vocabulary to use naturally in the abstract and introduction: robot soccer, rescue, service robots, competitions, embodied AI benchmarking, and multiagent robotics.
- Official anchor domain: www.robocup.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is of use to the RoboCup
  community, for example through league tasks, shared benchmarks, or team robotics.
- Closest roster neighbors to compare before final routing:
  `ieee-rsj-international-conference-on-intelligent-robots-and-systems` (IROS),
  `international-symposium-on-experimental-robotics` (ISER),
  `ieee-ras-international-conference-on-humanoid-robots` (Humanoids),
  `international-symposium-on-distributed-autonomous-robotic-systems` (DARS); ISER
  and DARS do not meet every year. Break ties by contribution type, evidence shape, reviewer
  community, and the current official CFP from www.robocup.org.

## What distinguishes this venue from its closest siblings

- **What RoboCup is.** Organized by the **RoboCup Federation**: a **symposium paired with robot competitions/leagues** (soccer, rescue, @Home), where benchmark-through-competition is the culture.
- **vs Humanoids.** Humanoids (IEEE-RAS) is an archival humanoid-robotics conference; bring competition-grounded or league-benchmark work here, fundamental humanoid science there. The RoboCup Symposium is also archival: its proceedings appear in Springer's LNAI series after the event.
- **vs ICRA/IROS.** Route mature, generalizable robotics results to the IEEE flagships; RoboCup is strongest for results evidenced in its standardized leagues, although the call accepts general robotics and AI papers and does not require taking part in the competitions.

## RoboCup-specific routing detail

- Prefer RoboCup when the work is tied to competition leagues, robotic soccer, rescue, service robots, benchmark challenges, or league infrastructure and evaluation.
- Route humanoid-platform research to Humanoids, distributed multi-robot autonomy to DARS, and general robotics papers to ICRA/IROS/RSS when competition context is not central.
- RoboCup evidence should describe league rules, benchmark scenario, robot team behavior, competition metrics, reproducibility, and lessons beyond one event.

## Method & evidence bar

- Report hardware, simulation, environment, task distribution, reset procedure, and failure cases; embodied evidence must be inspectable.
- Compare against meaningful robot-learning, planning, or control baselines under matched assumptions.
- Separate simulation gains from real-world transfer and quantify reliability, not only best-case success.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the robot task and system constraint before the algorithmic component.
- Use video or supplementary material only as allowed by the current call.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official pages: https://www.robocup.org/symposium (series) and https://2026.robocup.org/symposium/ (newest published call), both read 2026-12-27.
- **The 2026 call is history:** 29th symposium, Incheon, July 6, 2026; papers were due April 24, 2026. RoboCup 2027 is June 17-21, 2027 in Nuremberg (https://2027.robocup.org/); no symposium call or deadline was posted there yet.
- **Length, 2026 baseline:** Main Track up to 12 pages including references, in Springer LNAI format; Open Platforms & Tools (the former Development Track) is an extended abstract of up to 4 pages with a link to a public tutorial site.
- The 2026 page says papers are peer-reviewed by the Program Committee but states no anonymity rule; that was not verified.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, code/data expectations, any author-response stage (the 2026 page describes none), and camera-ready requirements.
- Confirm the portal: the 2026 symposium used EasyChair.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at RoboCup, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle robotics competitions papers and explains the technical delta.
- [ ] The paper satisfies the current LNAI format, the page limit of its track, and any anonymity rule in the new call; an Open Platforms & Tools abstract links its public tutorial.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Simulation-only evidence for a claim about real robots.
- No clear task distribution, few trials, or missing failure analysis.
- A learning curve without robot-specific insight or system integration.
- Formatting, anonymity, dual-submission, or supplement violations under the current-year policy; for Open Platforms & Tools, a missing public tutorial link, which the 2026 call made mandatory.
- A contribution framed for a neighboring field while giving RoboCup reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere, not easier:** `ieee-rsj-international-conference-on-intelligent-robots-and-systems` or `ieee-international-conference-on-robotics-and-automation` for general robotics results, `ieee-ras-international-conference-on-humanoid-robots` for humanoid platforms, `international-symposium-on-distributed-autonomous-robotic-systems` for multi-robot coordination. RSS and CoRL are more selective still.

**If the paper misses the Main Track's bar:** Open Platforms & Tools when the reusable artifact is stronger than the research claim, IEEE ICARSC (autonomous robot systems and competitions, no profile here), or a robotics workshop for early league results.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] RoboCup Symposium (RoboCup)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / track / format / anonymity / AI-use / tutorial link / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
