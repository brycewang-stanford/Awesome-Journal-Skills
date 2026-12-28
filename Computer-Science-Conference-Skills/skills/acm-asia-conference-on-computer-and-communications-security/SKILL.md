---
name: acm-asia-conference-on-computer-and-communications-security
description: Use when targeting ACM Asia Conference on Computer and Communications Security (ASIACCS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for security.
---

# ACM Asia Conference on Computer and Communications Security (ASIACCS)

## Conference positioning

ACM Asia Conference on Computer and Communications Security (ASIACCS) is an annual ACM conference on all real-world aspects of computer and communications security and privacy. "Asia" is part of the series name, not a topical limit: the 2027 call states no regional scope. It rewards a security paper with strong methods and results that matter to general computer-security researchers. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ASIACCS / ACM Asia Conference on Computer and Communications Security as the target venue.
- A manuscript in computer and communications security needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, Open Science appendix, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: real-world security and privacy, including Systematization of Knowledge papers ("SoK:" in the title). The 2027 call discourages purely theoretical cryptography and papers primarily about blockchains or machine learning.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ASIACCS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: authors select one of seven tracks, and reviews usually come from that track. The AI Security track is for the security and privacy of AI/ML systems; a paper that uses ML to solve a web, network, or software security problem goes to the track of that domain.
- Contribution hook to foreground: a novel, real-world security or privacy result that is accessible and compelling to general security researchers. An SoK has to evaluate, systematize, and contextualize current knowledge; a survey without that insight is rejected.
- Scope vocabulary to use naturally in the abstract and introduction: computer and communications security, privacy, and the specific track topic.
- Official anchor: the edition site, https://asiaccs2027.cityu.edu.mo/ for 2027 (asiaccs.org did not respond on 2026-12-27). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to ASIACCS when the paper is a complete security or privacy contribution whose interest reaches
  beyond one specialty. The authors' region is not a criterion.
- CCS, IEEE S&P, USENIX Security, and NDSS cover the same ground; RAID suits attacks and intrusions,
  PETS privacy, and FC financial security.

## What distinguishes this venue from its closest siblings

- **What AsiaCCS is.** The **ACM Asia** Conference on **Computer and Communications Security** — a general ACM security and privacy venue with no regional topic scope.
- **Real neighbors.** CCS (the larger ACM security conference), ESORICS, IEEE S&P, NDSS — route by scope and cycle within the security family.
- **vs Financial Cryptography.** FC centers crypto+finance/blockchain; AsiaCCS is general security.

## AsiaCCS-specific routing detail

- AsiaCCS evidence should include a precise threat model, security argument, evaluation, ethical handling, and community positioning beyond simply choosing a convenient deadline.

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

- Official call for papers: https://asiaccs2027.cityu.edu.mo/call-for-papers/ (22nd ASIACCS, Macau, July 12-16, 2027; read 2026-12-27). Both 2027 paper deadlines have passed (August 21 and December 11, 2026); no 2028 call was found.
- Verified for ASIACCS 2027 only:
  - At most 12 pages in unaltered two-column ACM `sigconf`, plus up to 10 pages for bibliography and appendices.
  - Every paper needs an "Open Science" appendix after the references (half a page at most) with an anonymous artifact link or a stated reason; a missing one is grounds for desk rejection. Papers raising ethical concerns add an "Ethical Considerations" appendix. There is no formal artifact evaluation.
  - Double-blind on HotCRP, two cycles, early rejection then rebuttal; a first-cycle reject cannot return in the second cycle. ORCIDs are required for all authors by the deadline.
  - Without ACM Open coverage the 2027 APC is USD 500 (ACM/SIG members) or 750 (non-members).
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: ASIACCS 2027 uses one HotCRP site per cycle and one author-selected track; confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ASIACCS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle security papers and explains the technical delta.
- [ ] The paper meets the rules of the target cycle; for 2027: 12 + 10 pages, double-blind, an Open Science appendix with an anonymous artifact link or a reason, and an Ethical Considerations appendix where relevant.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Vague threat model or unhandled ethical risk.
- Defense evaluated only against weak or non-adaptive attacks.
- Measurement paper with biased sampling and no validation.
- No Open Science appendix, failed anonymization, fabricated references, abuse of the conflict declaration, or hidden prompts (the desk-rejection grounds the 2027 call names), or a double submission.
- A contribution framed for a neighboring field while giving ASIACCS reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `privacy-enhancing-technologies-symposium` for privacy-first work, `international-symposium-on-research-in-attacks-intrusions-and-defenses` for attacks and intrusions, `financial-cryptography-and-data-security` for blockchain or payment security.

Next stop for a general paper that ASIACCS rejects: `european-symposium-on-research-in-computer-security` (single-blind; its 2027 Spring deadline, April 20, falls after the ASIACCS second-cycle notification of March 31), or `annual-computer-security-applications-conference` when the work is applied and its lessons carry into practice. CCS, IEEE S&P, USENIX Security, and NDSS are not a fallback.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM Asia Conference on Computer and Communications Security (ASIACCS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / cycle and track / format / anonymity / ethics / Open Science appendix / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
