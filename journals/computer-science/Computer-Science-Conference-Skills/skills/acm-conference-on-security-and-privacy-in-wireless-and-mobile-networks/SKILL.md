---
name: acm-conference-on-security-and-privacy-in-wireless-and-mobile-networks
description: Use when targeting ACM Conference on Security and Privacy in Wireless and Mobile Networks (WiSec) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for wireless/mobile security.
---

# ACM Conference on Security and Privacy in Wireless and Mobile Networks (WiSec)

## Conference positioning

WiSec is the annual ACM SIGSAC conference on security and privacy in wireless and mobile networks and their applications, from the physical layer and cellular protocols to IoT, sensing, and mobile platforms. It rewards a wireless/mobile security paper where physical/network context is central to the threat model. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names WiSec / ACM Conference on Security and Privacy in Wireless and Mobile Networks as the target venue.
- A manuscript in wireless or mobile security needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, research-ethics, artifact-label, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: wireless, mobile, IoT, sensing, RF, and network security/privacy.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to WiSec's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: ethics is reviewed in every paper. Authors must convince reviewers that new vulnerabilities were disclosed to the right parties, and a test that could cause harm, such as jamming, needs its safeguards described (2027 call).
- Contribution hook to foreground: for a full or short paper, a novel contribution tied to one of the call's wireless or mobile systems; for an SoK paper, value to the community, such as a new viewpoint, a convincing taxonomy, or evidenced research gaps. A plain survey is not suitable.
- Scope vocabulary to use naturally in the abstract and introduction: wireless, mobile, IoT, sensing, RF, and network security/privacy.
- Official anchor: https://www.sigsac.org/wisec/ (ACM SIGSAC series page, links each edition; `wisec.acm.org` did not answer on 2026-12-27). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to WiSec when the security/privacy contribution is specifically wireless, mobile,
  cellular, IoT, or edge-network focused.
- Compare S&P/CCS/USENIX/NDSS for broader security, MobiCom/MobiSys for mobile systems, and
  FC/PETS when finance or privacy is the central frame.

## What distinguishes this venue from its closest siblings

- **Real neighbors.** CCS / NDSS / USENIX Security / IEEE S&P for general security, and MobiCom for wireless research without an adversary.

## WiSec-specific routing detail

- Prefer WiSec when the attack, defense, measurement, or privacy claim depends on RF, cellular, Wi-Fi, Bluetooth, sensing, IoT, vehicular, or mobile-edge assumptions.
- Route protocol or wireless-performance papers without a security threat model to MobiCom or INFOCOM.
- The evaluation should connect adversary capability to physical or network context, not just re-label a generic security result as mobile.

## Method & evidence bar

- Define the threat model first: attacker position, radio and hardware capabilities, knowledge, and cost.
- Test attacks and defenses on real devices, radios, or networks where the claim depends on them, and state the channel, distance, and device conditions; a formal or cryptographic paper needs proofs or verified models instead.
- For defenses, evaluate adaptive attacks and deployment cost; for attacks, document vulnerability disclosure and the steps taken to avoid harm (for example when jamming).
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Make the security claim precise: vulnerability class, adversary model, defense guarantee, or measurement finding.
- Explain impact without overstating exploitability beyond the tested devices and conditions.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for papers, WiSec 2027 (20th edition, Singapore, 29 June - 2 July 2027): https://ntu-dtc.github.io/wisec2027/call-for-papers/ (read 2026-12-27; site linked from the ACM SIGSAC series page).
- Verified essentials, WiSec 2027, as of that date:
  - Two submission cycles with firm deadlines: 30 November 2026 (closed) and 15 February 2027 AoE (notification 12 April 2027). A paper rejected in the first cycle may go to the second only if invited; uninvited resubmissions are rejected without review.
  - Full papers: at most 10 pages in ACM `sigconf` double column, excluding bibliography and well-marked appendices, and 12 pages in total. Short papers: up to 6 pages all included. SoK papers ("SoK:" title prefix): 10 pages plus bibliography/appendices, 15 in total.
  - Double-blind review; submissions are also reviewed for research ethics and can be rejected on that ground alone.
  - Open access: no APC for ACM Open institutions, otherwise an APC unless waived (the call quotes $250 for ACM/SIG members and $350 for non-members, but other 2027 ACM calls such as HRI and TEI quote $500 and $750, so confirm the rate with ACM).
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, any author-response stage (the 2027 call describes none), and camera-ready requirements.
- Portal: HotCRP, one site per cycle; the second-cycle link was still "to be updated" in the call on 2026-12-27.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at WiSec, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle wireless/mobile security papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, and ethics requirements, and states at submission whether artifacts will go to evaluation (optional, but availability counts in the paper's favor).
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Vague threat model, or undisclosed vulnerabilities and other unhandled ethical risk.
- Defense evaluated only against weak or non-adaptive attacks.
- A generic security result in which the wireless or mobile setting plays no role.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving WiSec reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `privacy-enhancing-technologies-symposium` when privacy matters more than the wireless setting, `acm-mobicom` when there is no adversary. NDSS, USENIX Security, CCS, and IEEE S&P want a result that matters beyond wireless and are more selective, so they are not fallbacks.

**If the paper misses WiSec's bar:** `annual-computer-security-applications-conference` for a deployable defense, `acm-asia-conference-on-computer-and-communications-security` or `european-symposium-on-research-in-computer-security` for general security. A compact but mature result can be a WiSec short paper, and a preliminary one a poster or demo.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM Conference on Security and Privacy in Wireless and Mobile Networks (WiSec)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / optional artifact label / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
