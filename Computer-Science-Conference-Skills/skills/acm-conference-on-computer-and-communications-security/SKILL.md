---
name: acm-conference-on-computer-and-communications-security
description: Use when targeting ACM Conference on Computer and Communications Security (CCS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for security.
---

# ACM Conference on Computer and Communications Security (CCS)

## Conference positioning

ACM Conference on Computer and Communications Security (CCS) is the annual conference of ACM SIGSAC, the ACM special interest group on security, and covers security, privacy, cryptography, software/systems security, web security, and measurement. It rewards a security paper with strong novelty, a complete threat model, and a rigorous evaluation. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CCS / ACM Conference on Computer and Communications Security as the target venue.
- A manuscript in security needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: security, privacy, cryptography, software/systems security, web security, and measurement.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CCS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: authors pick one track by the abstract deadline (ten in 2027, from Software Security to Applied Cryptography). Each runs as a separate mini-conference with its own committee, so set the threat model and baselines by that track's standards.
- Contribution hook to foreground: a novel contribution to a real-world aspect of security and privacy, judged on practical importance, novelty, rigor, quality of execution, and presentation. A theoretical paper has to make a convincing case for its relevance to practice.
- Official anchor domain: www.sigsac.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to CCS when the paper is a broad computer-security contribution with a clear threat
  model, attack/defense evidence, and systems or protocol relevance to the ACM security
  community.
- Compare IEEE S&P, USENIX Security, and NDSS carefully. The right venue depends on threat
  model, artifact/reproducibility posture, ethics constraints, and community scope.

## What distinguishes this venue from its closest siblings

- **What CCS is.** The **ACM** Conference on **Computer and Communications Security**, run by SIGSAC.
- **vs IEEE S&P.** IEEE S&P (Oakland) is the IEEE counterpart. It, **USENIX Security**, and **NDSS** cover much the same ground, so choose among them by community and cycle.
- **Routing.** Crypto-theory fits CRYPTO/EUROCRYPT; general security research also fits ESORICS and applied security ACSAC; privacy fits PETS.

## CCS-specific routing detail

- Prefer CCS when the paper fits the broad ACM security community across systems, web, software, privacy, crypto applications, measurement, and attacks/defenses.
- Compare IEEE S&P for the Oakland community, USENIX Security for artifact-heavy systems/security work, NDSS for networked security, and PETS for privacy-first framing.
- CCS evidence should make the threat model, novelty, responsible handling, adaptive evaluation, and broader security impact defensible to a cross-area security PC.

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

- Official call for papers: https://www.sigsac.org/ccs/CCS2027/cfp.html (34th CCS, Atlanta, October 11-15, 2027; read 2026-12-27). On 2026-12-27 the conference news log still promised a finalized version, so reopen the call before submitting.
- Verified for CCS 2027 only:
  - Two cycles, all 11:59 PM AoE. First: abstract January 11, paper January 15, 2027. Second: abstract April 12, paper April 19, 2027. A first-cycle reject cannot go to the second. Title, abstract, authors, and track freeze at the abstract deadline.
  - At most 12 pages in unaltered two-column ACM `sigconf`, excluding bibliography and marked appendices; final versions at most 15 pages in total. No SoK or survey papers; at most 7 papers per author per cycle.
  - Double-blind on HotCRP with ORCIDs for all authors. Every paper needs an "Open Science" appendix; papers with ethical concerns add "Ethical Considerations". Artifacts must be at the registered anonymous URL within three days of the paper deadline.
  - New in 2027: an "R0" triage rejects immature papers before full review.
- For the full workflow install `acm-ccs-skills`; its source map follows the same 2027 call.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: one HotCRP site and one author-selected track per cycle; optional artifact evaluation follows acceptance.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CCS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle security papers and explains the technical delta.
- [ ] The submission meets the current official rules on template, anonymity, and AI use, and has the "Open Science" appendix plus "Ethical Considerations" where concerns arise.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Vague threat model or unhandled ethical risk.
- Defense evaluated only against weak or non-adaptive attacks.
- Measurement paper with biased sampling and no validation.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving CCS reviewers too little technical or empirical substance.

## Re-routing decision

If the paper fits CCS but was rejected, `ieee-symposium-on-security-and-privacy`, `usenix-security-symposium`, and `network-and-distributed-system-security-symposium` are equally selective peers for a stronger version, not fallbacks. Realistic fallbacks are `european-symposium-on-research-in-computer-security` for general security, `annual-computer-security-applications-conference` for applied work, `international-symposium-on-research-in-attacks-intrusions-and-defenses` for attacks and defenses, and `acm-asia-conference-on-computer-and-communications-security`. Better fits elsewhere: `privacy-enhancing-technologies-symposium` for privacy-first work and CRYPTO/EUROCRYPT for cryptographic theory.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM Conference on Computer and Communications Security (CCS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
