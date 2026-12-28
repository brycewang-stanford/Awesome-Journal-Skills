---
name: ieee-rsj-international-conference-on-intelligent-robots-and-systems
description: Use when targeting IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for robotics.
---

# IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)

## Conference positioning

IROS is the annual robotics conference co-sponsored by the IEEE Robotics and Automation Society and the Robotics Society of Japan, covering intelligent robots, embodied systems, perception, navigation, manipulation, and human-robot interaction. It rewards a robotics paper with integrated system validation and credible robot experiments. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, and AI-use policy every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names IROS / IEEE/RSJ International Conference on Intelligent Robots and Systems as the target venue.
- A manuscript in intelligent robots needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, page-budget, video, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: intelligent robots, embodied systems, perception, navigation, manipulation, and human-robot interaction.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to IROS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: with eight pages including references and appendices, and no rebuttal described for the regular 2026 review, the submitted PDF must itself answer questions about hardware, trials, and failure rates.
- Scope vocabulary to use naturally in the abstract and introduction: intelligent robots, embodied systems, perception, navigation, manipulation, and human-robot interaction.
- Official anchor domain: `YYYY.ieee-iros.org` for each edition; www.ieee-ras.org for the series. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in robotics
  and the author can say why IROS reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing:
  `ieee-international-conference-on-robotics-and-automation` (ICRA),
  `robotics-science-and-systems` (RSS),
  `acm-ieee-international-conference-on-human-robot-interaction` (HRI). Break ties by
  contribution type, evidence shape, reviewer community, and the current official CFP on the
  edition's own site.

## What distinguishes this venue from its closest siblings

- **Sponsorship & cadence.** **Co-sponsored by IEEE RAS and the Robotics Society of Japan (RSJ)** (hence "IEEE/RSJ"), established 1988; one of the largest robotics conferences, with a broad perception-and-systems program — distinct from **ICRA**, the IEEE-RAS-only flagship.
- **Center of gravity.** "Intelligent Robots and Systems": perception, sensing, and integrated autonomy at scale.
- **vs RSS.** RSS is single-track and selective, with a focus on foundations and algorithms; send theory-forward work there, deployed-system breadth here.

## IROS-specific routing detail

- Prefer IROS when the contribution is intelligent robots and systems: perception-action integration, autonomy, robot learning, navigation, manipulation, human-aware robotics, or fielded systems.
- Treat ICRA as the close peer on a different calendar; route experimental robotics methodology to ISER (not annual) and human-interaction studies to HRI/RO-MAN.
- IROS evidence should make system integration, embodied constraints, experiments, reliability, and intelligent behavior under realistic conditions visible.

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

- Newest official call: https://2026.ieee-iros.org/contribute/call-for-papers/ (read 2026-12-27); series page: https://www.ieee-ras.org/conferences-workshops/financially-co-sponsored/iros
- Verified for IROS 2026 only (Pittsburgh, September 27 - October 1, 2026, now past):
  - Up to 8 US-letter pages including references and appendices. This replaced the old 6+2 model; extra pages cannot be bought.
  - Double-anonymous; no rebuttal phase in the regular review described by the call; papers rejected from ICRA 2026 could come in as an "ICRA-IROS transfer" with an Author Response File. AI-generated content is disclosed in the acknowledgments.
  - One optional 1-minute video, up to 10 MB. No combined RA-L + IROS submission option in 2026.
- IROS 2027 is set for Florence, September 27 - October 1, 2027 (https://2027.ieee-iros.org/), but no call, deadline or page rule was on that site as of 2026-12-27.
- For the full workflow install `iros-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, code/data expectations, video limits, any transfer option from ICRA, and camera-ready requirements.
- Confirm the portal: PaperPlaza (`ras.papercept.net`) for IROS 2026.
- Check registration and IEEE copyright steps; accepted IROS 2026 papers had to be presented in person.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at IROS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle robotics papers and explains the technical delta.
- [ ] The paper satisfies the current official template, page-limit, anonymity, AI-disclosure, and video requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Simulation-only evidence for a claim about real robots.
- No clear task distribution, few trials, or missing failure analysis.
- A learning curve without robot-specific insight or system integration.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving IROS reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `acm-ieee-international-conference-on-human-robot-interaction` for human-subjects interaction studies, `ieee-international-conference-on-automation-science-and-engineering` for factory-scale automation, `conference-on-robot-learning` when the learning method is the contribution, and `robotics-science-and-systems` for one foundational claim. CoRL and RSS are not easier targets, and `ieee-international-conference-on-robotics-and-automation` is a peer for the next cycle.

**Narrower or less selective:** `ieee-ras-international-conference-on-humanoid-robots` for humanoids, `ieee-international-conference-on-robot-and-human-interactive-communication` for interactive robots, or, for early results, an IROS workshop or late-breaking-results slot (IROS 2026 had calls for both).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / video / ICRA-IROS transfer / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
