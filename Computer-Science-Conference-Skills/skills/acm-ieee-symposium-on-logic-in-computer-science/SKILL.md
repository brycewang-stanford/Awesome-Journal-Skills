---
name: acm-ieee-symposium-on-logic-in-computer-science
description: Use when targeting ACM/IEEE Symposium on Logic in Computer Science (LICS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for logic in CS.
---

# ACM/IEEE Symposium on Logic in Computer Science (LICS)

## Conference positioning

ACM/IEEE Symposium on Logic in Computer Science (LICS) is a top computer-science conference venue for logic, semantics, type theory, automata, verification, proof theory, and theoretical CS. It rewards a logic paper with rigorous theorem contribution and clear computer-science relevance. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names LICS / ACM/IEEE Symposium on Logic in Computer Science as the target venue.
- A manuscript in logic needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: logic, semantics, type theory, automata, verification, proof theory, and theoretical CS.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to LICS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat LICS as a logic in CS venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: logic, semantics, type theory, automata, verification, proof theory, and theoretical CS.
- Distinctive fingerprint for reviewer calibration: logic, semantics, type, theory, automata, verification, proof, theoretical, venue-specific, contribution, lics, siglog.
- Official anchor domain: lics.siglog.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in logic in CS
  and the author can say why LICS reviewers are the primary audience, not merely a convenient
  deadline.
- Closest roster neighbors to compare before final routing: `acm-sigplan-international-
  conference-on-functional-programming` (ICFP), `international-conference-on-computer-aided-
  verification` (CAV). Break ties by contribution type, evidence shape, reviewer community,
  and the current official CFP from lics.siglog.org.

## What distinguishes this venue from its closest siblings

- **What LICS is.** The annual Symposium on **Logic in Computer Science** — foundational logic, semantics, type theory, automata.
- **Publisher change.** Long known as the ACM/IEEE Symposium (the series home page still uses that title and still names ACM SIGLOG and an IEEE Computer Society technical committee as cosponsors), LICS moved its proceedings to **LIPIcs** (Dagstuhl, open access) from LICS 2026. The LICS 2026 site carries an "In cooperation with ACM" logo, and the 2027 call uses "Annual Symposium on Logic in Computer Science".
- **vs CAV.** CAV is applied/algorithmic verification; LICS is the foundational-logic venue.
- **vs ICALP / STOC.** ICALP/STOC are broad theory; LICS is logic-focused.

## LICS-specific routing detail

- Prefer LICS when the contribution is logic in computer science: semantics, proof theory, type theory, automata/logic, verification foundations, category theory, or formal methods theory.
- Route empirical software repository mining to MSR, verification tooling to CAV, and programming-language implementation work to PLDI/ICFP when logic is not the core.
- LICS evidence should foreground definitions, theorems, proof structure, examples, and significance for logic/CS foundations.

## Method & evidence bar

- Provide precise definitions, complete theorem statements and proofs; put detail that does not fit in a clearly marked appendix, which reviewers read at their discretion.
- Compare each main theorem with the closest known result and state what is new in the statement or the proof technique.
- For LICS, the evidence must support the venue-specific signature: a logic paper with rigorous theorem contribution and clear computer-science relevance.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Open with a succinct problem statement, a summary of the main results, and their significance for computer science, phrased for the non-specialist (the LICS call asks for this); specialist development follows.
- Keep examples small but nontrivial, and use them to motivate the definitions.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for papers, LICS 2027 (42nd edition, Montreal, 21-24 June 2027): https://lics.siglog.org/lics27/cfp.php (read 2026-12-27; series page https://lics.siglog.org/).
- Verified essentials, LICS 2027, as of that date:
  - Title and abstract of about 100 words by 14 January 2027, full paper by 21 January 2027 (AoE, firm); author response 25-28 March; notification 15 April 2027.
  - LIPIcs format, 22 pages excluding references, optional marked appendix. LIPIcs publishes the proceedings open access with no publication charge.
  - New for 2027: review is **single-blind** (submissions are not anonymous; LICS 2026 was lightweight double-blind). The submitted version must be on arXiv within one week after the deadline. Each person may co-author at most three submissions, and at most one in which no author has previously published at LICS.
  - Substantive use of generative AI (text, proofs, code, ideas) must be disclosed under a marked heading before the references.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Portal: HotCRP for LICS 2027.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at LICS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle logic in CS papers and explains the technical delta.
- [ ] The paper satisfies the current official template, authorship-visibility (single-blind in 2027), arXiv, AI-disclosure, and author-response requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Proof gaps, or main results that can only be assessed from the appendix.
- No comparison with related work, or no explanation of relevance to logic and computer science.
- A tool or empirical paper with no foundational logic contribution.
- Formatting, dual-submission, submission-cap, arXiv-posting or AI-disclosure violations under the current-year policy.
- A contribution framed for a neighboring field while giving LICS reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses LICS's bar, compare against `acm-sigplan-symposium-on-principles-of-programming-languages` / `international-conference-on-computer-aided-verification` / `acm-sigplan-international-conference-on-functional-programming` / `international-conference-on-principles-of-knowledge-representation-and-reasoning` (ICALP has its own depth pack, `icalp-skills`). Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM/IEEE Symposium on Logic in Computer Science (LICS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
