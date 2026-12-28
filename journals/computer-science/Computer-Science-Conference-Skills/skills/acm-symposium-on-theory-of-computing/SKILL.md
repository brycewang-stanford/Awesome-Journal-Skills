---
name: acm-symposium-on-theory-of-computing
description: Use when targeting ACM Symposium on Theory of Computing (STOC) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for theory.
---

# ACM Symposium on Theory of Computing (STOC)

## Conference positioning

The ACM Symposium on Theory of Computing (STOC) is the annual ACM SIGACT conference on the theory of computation: algorithms, complexity, cryptography theory, learning theory, quantum computing, and theoretical foundations. It rewards a theory paper with major theorem contribution and broad theoretical-computer-science significance. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names STOC / ACM Symposium on Theory of Computing as the target venue.
- A manuscript in theoretical computer science needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs a proof-gap, exposition, AI-disclosure, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: algorithms, complexity, cryptography theory, learning theory, quantum computing, and theoretical foundations.
- Best submissions make a precise contribution type visible: a theorem, an algorithm with proved bounds, a lower bound, a new model, or a proof technique.
- The paper should explain why the result matters to STOC's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the committee puts substantial weight on exposition and on the clarity of arguments and proofs across the whole submission, and the first twelve pages after the title page must address theorists in general, "not solely" experts in the subarea (2027 call).
- Contribution hook to foreground: why the result matters given prior work, plus the key technical and conceptual ideas behind it, all inside those twelve pages. The call also encourages papers that extend the reach of the theory of computing or raise important problems that would benefit from theoretical study.
- Scope vocabulary to use naturally in the abstract and introduction: algorithms, complexity, cryptography theory, learning theory, quantum computing, and theoretical foundations.
- Official anchor domain: acm-stoc.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Use this profile when the main result is a proved statement about computation that theorists
  outside the subarea would want to know.
- Closest roster neighbors to compare before final routing:
  `ieee-symposium-on-foundations-of-computer-science` (FOCS), `conference-on-learning-theory` (COLT), and
  `acm-ieee-symposium-on-logic-in-computer-science` (LICS). Break ties by which community can
  judge the result best.

## What distinguishes this venue from its closest siblings

- **Sponsorship & season.** **ACM SIGACT**, held annually since 1969, traditionally in **May/June**; with **FOCS** (its **IEEE**-sponsored **autumn** sister) it forms the top-two theory-of-computing pair.
- **Scope is near-identical to FOCS.** Differentiate by **deadline/cycle and program committee**, not by topic or prestige; pick whichever cycle the result is ready for.
- **vs SODA/CCC/ITCS.** Algorithms-heavy work may fit SODA; complexity-specific work CCC; conceptual/early theory ITCS — route by sub-area when STOC/FOCS breadth is not the best home.

## STOC-specific routing detail

- Prefer STOC when the paper can sell a broad theoretical-computer-science breakthrough to a cross-area SIGACT audience: the first page should make the theorem, model, and conceptual payoff legible beyond one narrow subcommunity.
- Treat FOCS as the closest peer, but use STOC for the spring-cycle version of a result whose positioning benefits from ACM SIGACT breadth, STOC plenary visibility, or a cleaner story around algorithms/complexity/crypto/theory convergence.
- Do not use STOC merely because the result is mathematical. A strongly empirical algorithms paper, a specialized complexity classification, or a cryptographic construction with protocol-specific evaluation may route better to SODA, CCC, CRYPTO, EUROCRYPT, or a domain venue.

## Method & evidence bar

- Give exact theorem statements and complete proofs.
- Explain the computational model, assumptions, and complexity bounds at the level reviewers can audit.
- Connect the result to a durable algorithmic or theoretical problem rather than a one-off instance.
- For STOC, the evidence must support the venue-specific signature: a theory paper with major theorem contribution and broad theoretical-computer-science significance.
- State the limits of the result: tightness, conditional assumptions, and what stays open.

## Structure & house style

- Lead with the formal problem and the new capability the paper creates.
- Use figures or examples to make the model clear before dense proof detail.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://acm-stoc.org/stoc2027/stoc2027-cfp.html (depth-pack source map, verified 2026-12-27); series home: https://acm-stoc.org/
- Verified essentials, as of 2026-12-27:
  - STOC 2027 (59th, Atlanta, June 6-10, 2027) is the latest published call; its deadline, November 2, 2026, has passed. No STOC 2028 page exists.
  - No page limit, but only the abstract, table of contents and first twelve pages are sure to be read; single column, 11 pt or larger, 1-inch margins.
  - STOC 2027 submissions are not anonymous (STOC 2026 was double-blind). They are posted publicly with author consent, capped at five per author, and need a 20-30 minute author video. The call labels several of these policy experiments, so do not assume them for 2028.
  - Substantive generative-AI use goes in an AI methodology statement at the end of the paper. No rebuttal round is announced.
- For the full workflow install `stoc-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, anonymity policy, dual-submission policy, AI-use policy, video requirement, and camera-ready requirements.
- Review workflow and portal: HotCRP (stoc27.hotcrp.com for 2027). Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at STOC, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is no broader than the theorems proved, under the model and assumptions stated.
- [ ] Related work includes the nearest current-cycle STOC, FOCS, and subarea papers and explains the technical delta.
- [ ] The submission meets the current format, author-video, and AI-methodology-statement rules, and follows that year's anonymity policy.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Experimental gains offered in place of a theorem.
- Theory result whose significance is unclear outside a narrow variant.
- Proof gaps in the central claim.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- Opening pages that only specialists in the subarea can follow; the 2027 call allows desk rejection for poor exposition.

## Re-routing decision

- **Peer for another cycle, not a fallback:** `ieee-symposium-on-foundations-of-computer-science`.
- **Better fit elsewhere:** SODA (pack `soda-skills`) for results of interest mainly to algorithms, `conference-on-learning-theory` for learning theory, `acm-ieee-symposium-on-logic-in-computer-science` for logic, CCC (no profile or pack here) for complexity, ITCS (pack `itcs-skills`) when the concept is stronger than the technique.
- **Broader or less selective:** ICALP (pack `icalp-skills`), ESA, or STACS (no profiles or packs here), or a theory journal when the proofs need more space.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM Symposium on Theory of Computing (STOC)
[Contribution type] algorithm / lower bound / structural theorem / model / proof technique / other
[Main evidence gap] <single most important missing proof step, comparison, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / author video / AI-use / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
