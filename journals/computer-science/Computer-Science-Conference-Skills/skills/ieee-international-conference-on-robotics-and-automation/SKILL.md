---
name: ieee-international-conference-on-robotics-and-automation
description: Use when targeting IEEE International Conference on Robotics and Automation (ICRA) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for robotics.
---

# IEEE International Conference on Robotics and Automation (ICRA)

## Conference positioning

ICRA is an annual flagship conference of the IEEE Robotics and Automation Society and covers all areas of robotics: manipulation, perception, planning, control, automation, and embodied AI. It rewards a robotics paper with hardware/simulation evidence, clear task definition, and real-world constraints. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ICRA / IEEE International Conference on Robotics and Automation as the target venue.
- A manuscript in robotics needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, video, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: robotics, automation, manipulation, perception, planning, control, and embodied AI systems.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ICRA's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as embodied-systems researchers. Hardware, simulation, task distributions, and failure rates matter more than a clean curve alone.
- Scope vocabulary to use naturally in the abstract and introduction: robotics, automation, manipulation, perception, planning, control, and embodied AI systems.
- Official anchor domain: 2027.ieee-icra.org for the 2027 edition (`YYYY.ieee-icra.org` each year); www.ieee-ras.org for the series. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in robotics
  or automation and the author can say why ICRA reviewers are the primary audience, not merely
  a convenient deadline.
- Closest roster neighbors to compare before final routing:
  `ieee-rsj-international-conference-on-intelligent-robots-and-systems` (IROS),
  `robotics-science-and-systems` (RSS). Break ties by contribution type, evidence shape, reviewer community, and the current official CFP from
  2027.ieee-icra.org.

## What distinguishes this venue from its closest siblings

- **Sponsorship & cadence.** A flagship of the **IEEE Robotics & Automation Society (RAS)**, held annually (RAS counts three flagship conferences, CASE among them) — distinct from **IROS**, which is **co-sponsored by IEEE RAS and the Robotics Society of Japan (RSJ)** (the "IEEE/RSJ" in its name).
- **Center of gravity.** Broad automation / manipulation / planning / control across the full robotics stack.
- **vs RSS.** RSS is single-track and foundations/algorithmic-model forward; route model-and-theory results there and integrated hardware/system results here. Confirm the current cycle on the year site.

## ICRA-specific routing detail

- Prefer ICRA when the contribution is broad robotics and automation: manipulation, locomotion, perception, control, planning, field robots, industrial robotics, or integrated robot systems.
- Route intelligent-robot systems and community/cycle fit to IROS, experimental-method depth to ISER, and robotics research vision to ISRR (neither ISER nor ISRR meets every year).
- ICRA evidence should include robot platform, task setup, trials, baselines, failure analysis, and whether results transfer beyond a single demonstration.

## Method & evidence bar

- Report hardware, simulation, environment, task distribution, reset procedure, and failure cases; embodied evidence must be inspectable.
- Compare against meaningful robot-learning, planning, or control baselines under matched assumptions.
- Separate simulation gains from real-world transfer and quantify reliability, not only best-case success.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the robot task and system constraint before the algorithmic component.
- Use video or supplementary material only as allowed by the current anonymous-review policy.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://2027.ieee-icra.org/contribute/call-for-icra-2027-papers-now-accepting-submissions/ (depth-pack source map, verified 2026-12-27); series page: https://www.ieee-ras.org/conferences-workshops/fully-sponsored/icra/
- Verified essentials for ICRA 2027 (Seoul, May 24-28, 2027), as of 2026-12-27; submission closed on September 16, 2026 and no ICRA 2028 call was found:
  - 8 pages for the complete paper, references and acknowledgment included, with no appendix allowance; longer papers are returned without review.
  - Double-anonymous review. The published timeline shows no rebuttal stage.
  - Optional video (at most 180 seconds and 20 MB), accepted only in the two initial-submission windows (August 5 - September 9 and September 18-22, 2026), never later.
  - AI-generated content is disclosed in the acknowledgments; at least three RAS keywords are selected in the portal.
- For the full workflow install `icra-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, video rules, any author-response stage, and camera-ready requirements.
- Review workflow and portal: PaperPlaza (ras.papercept.net). Confirm for the current cycle.
- Check on-site presentation, separate registration, proceedings copyright, and post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ICRA, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle robotics papers and explains the technical delta.
- [ ] The paper satisfies the current official template and anonymity requirements, answers likely objections in the text because no rebuttal follows, and has any video ready for the initial-submission upload windows.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Simulation-only evidence for a claim about real robots.
- No clear task distribution, few trials, or missing failure analysis.
- A learning curve without robot-specific insight or system integration.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ICRA reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `robotics-science-and-systems` for algorithmic foundations and `conference-on-robot-learning` when learning is the contribution; neither is a fallback. `acm-ieee-international-conference-on-human-robot-interaction` fits human-subject questions.

**Closest peer, not a fallback:** `ieee-rsj-international-conference-on-intelligent-robots-and-systems` has the same breadth and meets later in the year, so it is the next cycle for a paper whose gaps have been fixed (no IROS 2027 deadline was posted on 2026-12-27).

**Narrower work:** use `ieee-ras-international-conference-on-humanoid-robots`, `international-symposium-on-distributed-autonomous-robotic-systems` (multi-robot; held every two years), or `ieee-international-conference-on-robot-and-human-interactive-communication`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE International Conference on Robotics and Automation (ICRA)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / video / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
