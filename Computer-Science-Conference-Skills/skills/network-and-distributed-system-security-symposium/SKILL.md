---
name: network-and-distributed-system-security-symposium
description: Use when targeting Network and Distributed System Security Symposium (NDSS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for security.
---

# Network and Distributed System Security Symposium (NDSS)

## Conference positioning

NDSS is the Internet Society's annual symposium on network and distributed system security, covering network security, distributed systems security, web security, privacy, and applied cryptography. It rewards a networked-security paper with realistic attacker model and careful experimental validation. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names NDSS / Network and Distributed System Security Symposium as the target venue.
- A manuscript in network security needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, ethics, resubmission, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: network security, distributed systems security, web security, privacy, and applied cryptography.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to NDSS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: a paper can be rejected regardless of scientific merit if it does not address ethical concerns adequately, and an IRB exemption may not be enough (2027 call). Settle disclosure and mitigation before writing up attacks or measurements.
- Contribution to show: a clear relation to real systems, networks, and their applications, with a focus on system design and implementation; systematization papers are in scope, particularly with new insights and compelling evidence (2027 call).
- Scope vocabulary to use naturally in the abstract and introduction: network security, distributed systems security, web security, privacy, and applied cryptography.
- Official anchor domain: www.ndss-symposium.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in network
  or systems security and the author can say why NDSS reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `usenix-security-symposium` (USENIX
  Security), `acm-conference-on-computer-and-communications-security` (CCS), `privacy-enhancing-technologies-symposium` (PETS), `annual-computer-security-applications-conference`
  (ACSAC). Break ties by contribution type, evidence shape, reviewer community, and the
  current official CFP from www.ndss-symposium.org.

## NDSS-specific routing detail

- Prefer NDSS when the security contribution is anchored in networked, distributed, web, protocol, privacy, or applied-cryptography settings and the threat model is realistic enough for Internet-deployed systems.
- Use USENIX Security as the closest contrast: USENIX Security suits broader systems-security artifacts and measurement, while NDSS is especially natural for network/protocol security, responsible disclosure, deployment realism, and web-scale adversary models.
- Route to PETS when privacy is the primary lens, CCS or IEEE S&P for broader security-theory/system balance, IMC/SIGCOMM for networking measurement, and ACSAC for applied operational security when the novelty bar is more practitioner-facing.

## Method & evidence bar

- Define the threat model, attacker capabilities, disclosure posture, and ethics review before presenting results.
- Use realistic targets, baselines, and measurement methodology; avoid sensational claims unsupported by evidence.
- For defenses, evaluate adaptive attacks and deployment costs; for attacks, document responsible handling.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Make the security claim precise: vulnerability class, adversary model, defense guarantee, or measurement finding.
- Explain impact without overstating exploitability beyond the tested conditions.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://www.ndss-symposium.org/ndss2027/submissions/call-for-papers/ (re-read 2026-12-27; the `ndss-skills` source map has more detail).
- **NDSS 2027 is in Seoul, March 22-26, 2027, and both submission cycles are closed** (papers were due May 6 and August 19, 2026). No NDSS 2028 call was found.
- **Length:** at most 13 pages excluding the Ethics Considerations section, references, and appendices; NDSS two-column template on US letter.
- **Review:** double-blind, two rounds per cycle, with a rebuttal and interactive discussion in Round 2; outcomes are Accept, Minor Revision, Major Revision, or Reject. A paper rejected in summer cannot return in the fall cycle. At most six submissions per author per cycle.
- **Statements:** disclose generative-AI use in proportion to the text generated; the Ethics Considerations section is optional but expected for human-subjects or disclosure-sensitive work. Proceedings are open access.
- For the full workflow install `ndss-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: a separate HotCRP site for each submission cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at NDSS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle security papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, and AI-disclosure requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Vague threat model or unhandled ethical risk.
- Defense evaluated only against weak or non-adaptive attacks.
- Measurement paper with biased sampling and no validation.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving NDSS reviewers too little technical or empirical substance; the 2027 call lets a topic-fit pre-filter desk-reject theoretical cryptography or proofs with no implementation or evaluation, and work that is mainly AI or ML.

## Re-routing decision

**Better fit elsewhere:** `privacy-enhancing-technologies-symposium` when privacy is the primary lens, `acm-conference-on-computer-and-communications-security` for proof-centered applied cryptography, and IMC (`imc-skills`) for Internet measurement without an adversary. `ieee-symposium-on-security-and-privacy`, `usenix-security-symposium`, and CCS are peers for a revised paper, not fallbacks.

**Broader, narrower, or less selective:** `annual-computer-security-applications-conference` for applied defenses, `european-symposium-on-research-in-computer-security`, `international-symposium-on-research-in-attacks-intrusions-and-defenses`, `acm-asia-conference-on-computer-and-communications-security`, and `acm-conference-on-security-and-privacy-in-wireless-and-mobile-networks` for wireless and mobile security.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Network and Distributed System Security Symposium (NDSS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / rebuttal (Round 2) / artifact evaluation / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
