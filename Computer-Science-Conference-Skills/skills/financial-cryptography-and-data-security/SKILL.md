---
name: financial-cryptography-and-data-security
description: Use when targeting Financial Cryptography and Data Security (FC) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for financial security.
---

# Financial Cryptography and Data Security (FC)

## Conference positioning

FC is the annual conference of the International Financial Cryptography Association (IFCA), published in Springer LNCS. It covers financial cryptography, blockchain, digital assets, payment systems, and the economics of security. It rewards a financial-security paper with technical mechanism and economic or operational context. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names FC / Financial Cryptography and Data Security as the target venue.
- A manuscript in financial cryptography needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, paper-type, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: financial cryptography, blockchain, digital assets, payment systems, economics, and security.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to FC's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: committee members need not read appendices, so the main text must be intelligible without them. Move the threat model, the main theorem statements, and the key measurements into the page limit.
- Contribution hook to foreground: for a regular paper, a novel scientific contribution; for a short paper, novelty and potential to spark interest and future research; for an SoK, insight beyond a literature review, such as research gaps or challenges to common assumptions (2027 call).
- Scope vocabulary to use naturally in the abstract and introduction: financial cryptography, blockchain, digital assets, payment systems, economics, and security.
- Official anchor domain: fc27.ifca.ai (each edition has its own subdomain). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to FC when the security contribution is financial cryptography, blockchain, payment
  systems, digital assets, financial privacy, or market/security intersections.
- Compare CHES for crypto hardware, PETS for privacy, CCS/S&P/USENIX for broad security, and
  economics/finance venues when the contribution is empirical finance.

## What distinguishes this venue from its closest siblings

- **Real neighbors.** CCS / IEEE S&P (security) and CRYPTO/EUROCRYPT (crypto theory); FC differs by its finance and blockchain focus.
- **vs AsiaCCS.** AsiaCCS covers security in general; FC is the finance/crypto-applications venue.

## FC-specific routing detail

- Prefer FC when the security contribution is financial: payments, blockchains, digital assets, economic incentives, market abuse, financial privacy, or applied cryptography in financial systems.
- The 2027 call also lists general topics such as applied cryptography, privacy, malware, network, and system security, so a paper without a financial angle is not excluded; still compare AsiaCCS/CCS/S&P/USENIX/NDSS for general computer security, and PETS for privacy-first protocols or measurements, when finance is not the main object.
- FC evidence should combine threat model, economic or protocol assumptions, adversary incentives, empirical or formal validation, and implications for financial systems.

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

- Official call: https://fc27.ifca.ai/cfp.html (FC 2027, read 2026-12-27).
- Verified essentials, FC 2027 (31st edition, Barbados, 8-12 February 2027), as of that date:
  - The paper deadline has passed (24 September 2026, notification 12 November). No FC 2028 call was found; the co-located workshops have their own calls.
  - Springer LNCS format, three paper types: regular (15 pages plus references and appendices), short (8 pages plus references, no appendices, title starting "Short Paper:"), and systematization of knowledge (20 pages plus references and appendices, title starting "SoK:").
  - Submissions must be anonymous, and failure to anonymize is grounds for desk rejection; public preprints (ePrint, arXiv) are allowed.
  - Each accepted paper needs at least one registration at the general or academic rate and an IFCA copyright form; open access is optional for an extra publisher fee. For 2027, posters were chosen only by referral from the main track.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, any author-response or artifact stage (the 2027 call describes neither), and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at FC, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle financial security papers and explains the technical delta.
- [ ] The paper satisfies the LNCS format, the anonymity rule, IFCA's ethics and etiquette page, and the "Short Paper:" or "SoK:" title prefix where it applies.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Vague threat model or unhandled ethical risk.
- Defense evaluated only against weak or non-adaptive attacks.
- Measurement paper with biased sampling and no validation.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving FC reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `privacy-enhancing-technologies-symposium` for privacy without a financial angle, `iacr-conference-on-cryptographic-hardware-and-embedded-systems` for implementations and side channels, an IACR conference for cryptographic theory. The four security flagships are a step up, not a fallback.

**If the paper misses FC's bar:** first the routes inside FC, since a rejected regular submission may be offered acceptance as a short paper, and the co-located workshops have their own calls. Otherwise `acm-asia-conference-on-computer-and-communications-security`, `european-symposium-on-research-in-computer-security`, or, for applied defenses, `annual-computer-security-applications-conference`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Financial Cryptography and Data Security (FC)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / paper type / format / anonymity / ethics / AI-use / copyright form / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
