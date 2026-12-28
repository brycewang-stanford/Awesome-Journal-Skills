---
name: ieee-symposium-on-foundations-of-computer-science
description: Use when targeting IEEE Symposium on Foundations of Computer Science (FOCS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for theory.
---

# IEEE Symposium on Foundations of Computer Science (FOCS)

## Conference positioning

FOCS is the annual symposium on the theory of computation sponsored by the IEEE Computer Society. It covers algorithms, complexity, cryptography, learning theory, logic, and foundations of computing. It rewards a theory paper with sharp result, proof novelty, and foundations-level importance. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names FOCS / IEEE Symposium on Foundations of Computer Science as the target venue.
- A manuscript in algorithms needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs a significance, proof-completeness, anonymity, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: algorithms, complexity, cryptography, learning theory, logic, and foundations of computing.
- Best submissions make a precise contribution type visible: algorithm, lower bound, structural theorem, protocol, or new model.
- The paper should explain why the result matters to FOCS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.

## Venue-specific calibration

- Reviewer lens: address "a broad spectrum of theoretical computer science researchers", not only your subarea. Papers that broaden the reach of the theory of computing, or raise problems that merit theoretical study, are encouraged (2026 call).
- Contribution hook to foreground: within the first ten pages, the importance of the result in the context of prior work and the key technical and conceptual ideas behind it. The committee need not read further.
- Scope vocabulary to use naturally in the abstract and introduction: algorithms, complexity, cryptography, learning theory, logic, and foundations of computing.
- Official anchor domain: focs.computer.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the central contribution is a theorem, algorithm, bound, or model
  in the theory of computing, and the author can say why theorists outside the subarea should
  care about it.
- Closest roster neighbors to compare before final routing: `acm-symposium-on-theory-of-computing` (STOC), `conference-on-learning-theory` (COLT). Break ties by
  contribution type, evidence shape, reviewer community, and the current official CFP from
  focs.computer.org.

## What distinguishes this venue from its closest siblings

- **Sponsorship & season.** **IEEE Computer Society** (TC on Mathematical Foundations of Computing), normally held in **autumn** (FOCS 2025 met in December); sister to **STOC** (**ACM SIGACT**, **spring**).
- **Scope is near-identical to STOC.** Differentiate by **deadline/cycle and program committee**, not by topic or prestige.
- **vs SODA/CCC/ITCS.** Route algorithms-heavy work to SODA, complexity-specific work to CCC, and conceptual/early theory to ITCS when the general theory venues are not the best fit.

## FOCS-specific routing detail

- Prefer FOCS when the manuscript is mature for the autumn foundations cycle and the core contribution is a proof or model advance whose importance can be evaluated by the broad IEEE foundations community.
- Use FOCS over STOC when timing or program-committee fit makes the fall cycle the cleaner launch point; do not claim a substantive prestige difference between the two general theory flagships.
- If the strongest contribution is engineering performance, a domain-specific cryptographic primitive, or a narrowly specialized complexity taxonomy, compare first with SODA, CRYPTO/EUROCRYPT, CCC, ITCS, or a subfield workshop rather than forcing a general FOCS frame.

## Method & evidence bar

- Give exact statements and complete proofs, so that the main claims can be fully verified from the submission.
- Explain the model of computation, assumptions, and complexity bounds at the level reviewers can audit.
- Connect the result to a durable algorithmic or theoretical problem rather than a one-off variant.
- For FOCS, the evidence must support the venue-specific signature: a theory paper with sharp result, proof novelty, and foundations-level importance.

## Structure & house style

- Lead with the formal problem and the new capability the paper creates.
- Use figures or examples to make the model clear before dense proof detail.
- No template or page limit was imposed in 2026, only font, margin, and spacing rules; the proofs belong in the submission itself.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.

## Official-cycle checklist

- Newest official call: https://focs.computer.org/2026/call-for-papers-2/ (FOCS 2026; read 2026-12-27)
- Verified for FOCS 2026 only (67th edition, New York, November 8-11, 2026, now past):
  - No page limit, and the full version is encouraged; the committee is only guaranteed to read the abstract, the references and the first ten pages after the title page. Proofs must let the main claims be fully verified.
  - Single column, 11-point or larger, at least 1-inch margins, letter paper.
  - Double-blind; posting the full version on arXiv, ECCC or IACR ePrint is encouraged. Substantive generative-AI use goes in an "AI Disclosure" statement at the end of the paper.
- FOCS 2027 is announced for San Diego, November 8-11, 2027 (FOCS 2026 business-meeting slides, https://tc.computer.org/tcmf/2026/11/15/focs-2026-business-meeting-slides/), but no 2027 site or call existed as of 2026-12-27; do not carry over the 2026 deadline of April 1.
- For the full workflow install `focs-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, formatting rules, anonymity policy, prior- and simultaneous-submission policy, AI-use policy, and camera-ready requirements. The 2026 call lists no rebuttal.
- Confirm the portal: HotCRP for FOCS 2026.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at FOCS, using the venue's scope rather than generic "top conference" language.
- [ ] Every claimed bound matches a stated theorem, with its model and assumptions, and a complete proof.
- [ ] Related work includes the nearest recent STOC, FOCS, and subfield papers and explains the technical delta.
- [ ] The submission is anonymous, single-column in 11-point or larger type, and carries an AI Disclosure if generative AI affected the substance.
- [ ] The first ten pages let a theorist outside the subarea judge the merits.

## Common desk-reject triggers

- Theory result whose significance is unclear outside a narrow variant.
- Proof gaps in the central claim.
- Author names in the submission, large departures from the formatting rules, or the same work under review elsewhere.
- A contribution framed for a neighboring field while giving FOCS reviewers too little theory.

## Re-routing decision

STOC is an equal, so `acm-symposium-on-theory-of-computing` is the next deadline for a revised paper, not a fallback. Better fit elsewhere: `conference-on-learning-theory` for learning theory, `acm-ieee-symposium-on-logic-in-computer-science` for logic, CCC for complexity, CRYPTO or EUROCRYPT for cryptography. When the result is correct but too specialized for a general audience, look at SODA (pack `soda-skills`) for algorithms, ITCS (pack `itcs-skills`) for a new concept or model, or ICALP (pack `icalp-skills`) for a broad European theory venue.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE Symposium on Foundations of Computer Science (FOCS)
[Contribution type] algorithm / lower bound or complexity / cryptography / learning theory / structural theorem / new model
[Main evidence gap] <single most important missing proof, comparison with prior bounds, or explanation of significance>
[Official items to re-check] CFP / deadline / formatting / anonymity / simultaneous submission / AI disclosure / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
