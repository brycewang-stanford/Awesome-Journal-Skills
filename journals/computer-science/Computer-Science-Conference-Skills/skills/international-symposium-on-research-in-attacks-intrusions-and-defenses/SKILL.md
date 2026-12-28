---
name: international-symposium-on-research-in-attacks-intrusions-and-defenses
description: Use when targeting International Symposium on Research in Attacks, Intrusions and Defenses (RAID) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for attacks and defenses.
---

# International Symposium on Research in Attacks, Intrusions and Defenses (RAID)

## Conference positioning

The International Symposium on Research in Attacks, Intrusions and Defenses (RAID) is an annual computer-security symposium centered on real-world threats and on ways to prevent, detect, and measure them; its 2026 proceedings are with Springer. It rewards an attack/defense paper with realistic evaluation and operational security relevance. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names RAID / International Symposium on Research in Attacks, Intrusions and Defenses as the target venue.
- A manuscript in intrusion detection needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, ethics, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: intrusion detection, attacks, malware, defenses, cybercrime measurement, and security operations; the 2026 call takes all aspects of computer security and encourages measurement studies, public tools or datasets, and experience papers.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to RAID's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: papers are judged on novelty, significance, technical correctness, clarity, and ethics (2026 call), so ethics is a review criterion and not only a formality.
- Contribution hook to foreground: a well-motivated security problem and a new way to identify, prevent, detect, mitigate, or measure a real threat. An experience paper must state the lessons learned clearly.
- Scope vocabulary to use naturally in the abstract and introduction: intrusion detection, attacks, malware, defenses, cybercrime measurement, and security operations.
- Official anchor domain: one site per edition (raid2026.org, raid2027.org). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Route to RAID when the paper is about attacks, intrusions, malware, detection, defense,
  measurement, or operational security evidence.
- Compare S&P/CCS/USENIX/NDSS for broader security, ACSAC for applied security, and
  WiSec/FC/PETS when the threat domain is specialized.

## RAID-specific routing detail

- Prefer RAID when the paper studies attacks, intrusions, malware, detection, defenses, adversarial measurement, incident analysis, or deployed security monitoring.
- Route privacy-first work to PETS, wireless and mobile security to WiSec, financial-system security to FC, and security work of broad interest to CCS/S&P/USENIX/NDSS when the scope and evidence fit those PCs.
- RAID evidence should include adversary model, dataset or deployment provenance, detection/evasion analysis, ethical handling, and operational relevance for intrusion defense.

## Method & evidence bar

- Define the threat model, attacker capabilities, disclosure posture, and ethics review before presenting results.
- Use realistic targets, traffic, or samples and current baselines; for learned detectors, report false positives at realistic base rates and check for temporal or sample leakage.
- For defenses, evaluate adaptive attacks and deployment costs; for attacks, document responsible handling.
- For RAID, the evidence must support the venue-specific signature: an attack/defense paper with realistic evaluation and operational security relevance.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Make the security claim precise: vulnerability class, adversary model, defense guarantee, or measurement finding.
- Explain impact without overstating exploitability beyond the tested conditions.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Newest published call: https://raid2026.org/call.html (read 2026-12-27). Each edition has its own site; the older `raid-symposium.org` address did not respond.
- **Edition status:** RAID 2026 (29th, Lancaster, UK, October 11-14, 2026) has met; its single deadline was April 16, 2026. RAID 2027 (30th, Chicago) has a site, https://raid2027.org/, but its call was still "announced soon". The bullets below are **2026** rules.
- **Length and format:** 20 pages excluding references, in unmodified Springer LNCS; appendices are unlimited at submission but reviewers need not read them, and a total page cap applies to the camera-ready. The 2026 proceedings are with Springer.
- **Review:** double-blind, at least three reviewers, no major or minor revision rounds. Avoid a title that matches a public technical report.
- **Ethics:** disclose IRB approval or waiver, vulnerability-disclosure steps, and handling of personal data where they apply.
- Re-check for a new cycle: deadline, publisher template, page limit, anonymity, dual submission, ethics disclosures, AI-use policy, and camera-ready cap. The 2026 call mentions no rebuttal, and with no revision rounds the submitted version must stand on its own; it encourages public tools and datasets.
- Confirm the portal: HotCRP in 2026.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at RAID, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle attack, detection, and measurement papers and explains what is new.
- [ ] The PDF is in unmodified LNCS and anonymous, ethics and disclosure steps are described, and experiments carry enough detail to be reproduced.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Vague threat model or unhandled ethical risk (the 2026 call says serious ethical or legal concerns alone can mean rejection).
- Defense or detector evaluated only against weak or non-adaptive attacks.
- Measurement paper with biased sampling and no validation.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving RAID reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** `network-and-distributed-system-security-symposium` or another of the four large security conferences only if the result is stronger and broader than RAID needs; `privacy-enhancing-technologies-symposium` for privacy.
- **Comparable options on another calendar:** `annual-computer-security-applications-conference` for applied work, `european-symposium-on-research-in-computer-security`, or `acm-asia-conference-on-computer-and-communications-security`.
- **Narrower:** DIMVA (no profile in this bundle) for intrusion detection and malware, or a security workshop for early results.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Symposium on Research in Attacks, Intrusions and Defenses (RAID)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / deadline / LNCS format / anonymity / ethics and disclosure / AI-use / camera-ready page cap / registration
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
