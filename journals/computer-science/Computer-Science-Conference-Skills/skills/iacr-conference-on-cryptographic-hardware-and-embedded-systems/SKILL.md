---
name: iacr-conference-on-cryptographic-hardware-and-embedded-systems
description: Use when targeting IACR Conference on Cryptographic Hardware and Embedded Systems (CHES) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for crypto hardware.
---

# IACR Conference on Cryptographic Hardware and Embedded Systems (CHES)

## Conference positioning

The Conference on Cryptographic Hardware and Embedded Systems (CHES) is the IACR's area conference on the design and analysis of cryptographic hardware and software implementations. It is a journal/conference hybrid: papers are submitted to and published in the gold open-access journal *IACR Transactions on Cryptographic Hardware and Embedded Systems* (TCHES), normally four issues a year, and are then presented at the annual CHES conference. It rewards a crypto-implementation paper with reproducible evidence from a real platform and, for physical attacks and countermeasures, a precise leakage or fault model. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CHES / IACR Conference on Cryptographic Hardware and Embedded Systems as the target venue.
- A manuscript in cryptographic hardware needs a conference-fit read before being formatted or submitted.
- A general security, circuits, or cryptography paper must be re-framed around the cryptographic implementation.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: cryptographic hardware, side channels, embedded security, implementation attacks, and countermeasures.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CHES's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Contribution hook to foreground: a result about designing or analyzing a cryptographic implementation, in hardware or software. A systematization paper takes the title prefix "SoK:" and must add significant value beyond prior work, such as new insights or a reasoned challenge to earlier assumptions.
- Scope vocabulary to use naturally in the abstract and introduction: cryptographic hardware, side channels, embedded security, implementation attacks, and countermeasures.
- Official anchor domain: ches.iacr.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Use this profile when the novelty sits in how cryptography is implemented, attacked, or protected
  on a real platform. A new scheme with a routine implementation belongs at a cryptography venue.
- Closest neighbors: `acm-asia-conference-on-computer-and-communications-security` (ASIACCS) and
  `european-symposium-on-research-in-computer-security` (ESORICS) for system-level attacks, and IEEE
  HOST (no profile in this bundle) for hardware security that is not mainly cryptographic.

## Method & evidence bar

- Define the threat model, attacker capabilities, disclosure posture, and ethics review before presenting results.
- Use realistic targets, baselines, and measurement methodology. For efficient implementations, name the platform and report area or memory, cycles or latency, and energy where relevant, against prior work at the same security level.
- For defenses, evaluate adaptive attacks and deployment costs; for attacks, document responsible handling.
- For CHES, the evidence must support the venue-specific signature: a crypto-implementation paper with reproducible evidence from a real platform and, for physical attacks and countermeasures, a precise leakage or fault model.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Make the security claim precise: vulnerability class, adversary model, defense guarantee, or measurement finding.
- Explain impact without overstating exploitability beyond the tested conditions.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official author instructions: https://ches.iacr.org/2027/papersubmission.php; call: https://ches.iacr.org/2027/callforpapers.php; AI policy: https://ches.iacr.org/2027/aipolicy.php (all read 2026-12-27).
- Verified essentials, CHES 2027 / TCHES volume 2027 (conference in Cancun, September 6-9, 2027), as of that date:
  - Next deadline: TCHES 2027 Issue 3, 15 February 2027 (AoE; rebuttal 17-24 April, notification 15 May). It is the last regular 2027 issue: the Issue 4 deadline was cancelled as a temporary measure.
  - Also for Issue 3: at most five submissions per author, a pre-screening step, and, if submissions exceed review capacity, random selection of which papers are reviewed.
  - Up to 20 pages including figures, tables and appendices, excluding bibliography. Long Papers (up to 40 pages) need Editors-in-Chief approval requested at least one week before the deadline. Use the `iacrj` LaTeX class from Issue 3 onward (`iacrtrans` before).
  - Anonymous submission with a rebuttal. Outcomes: Accept, Minor Revision, Major Revision, Reject & Resubmit, Reject; resubmitting a rejected paper needs approval. Accepted papers must be presented at CHES.
  - Generative-AI use must be disclosed, with the version and prompts described for anything beyond basic editing. The policy asks for an acknowledgement even for grammar or spell checking, although the ACM text it paraphrases below that exempts such use; acknowledging it is the safe reading.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CHES, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle crypto hardware papers and explains the technical delta.
- [ ] The submission uses the `iacrj` class, is anonymous, stays within 20 pages with appendices counted, and discloses generative-AI use.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Vague threat model or unhandled ethical risk.
- Defense evaluated only against weak or non-adaptive attacks.
- Side-channel or fault result with no account of the device, setup, trace count, or leakage model.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving CHES reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** Crypto, Eurocrypt, or Asiacrypt (no profiles in this bundle) when the scheme or proof is the result; the four large security conferences only when the attack or defense matters beyond cryptographic implementation.
- **Broader or narrower options:** `acm-asia-conference-on-computer-and-communications-security`, `annual-computer-security-applications-conference`, or IEEE HOST; the COSADE workshop (no profile) for a focused side-channel result, but only once a new edition is announced: on 2026-12-28 its site did not respond, and an archive snapshot of 2026-03-02 still showed COSADE 2024. A Reject & Resubmit decision points back to a later TCHES issue.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IACR Conference on Cryptographic Hardware and Embedded Systems (CHES)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / issue deadline / `iacrj` class / page limit or Long Paper approval / anonymity / AI-use / rebuttal / presentation duty
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
