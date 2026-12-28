---
name: physical-review-x
description: Use when targeting Physical Review X (PRX) or deciding whether a physics manuscript fits this open-access, highly selective, all-of-physics, longer-form APS venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Physical Review X (physical-review-x)

## Journal positioning

Physical Review X is APS's fully open-access flagship for physics results that rank among the most significant advances in the field but require more space than the Letter format allows. PRX publishes longer articles across all of physics, with an editorial bar set on lasting impact: a paper must meet one or more stated criteria, such as a fundamental discovery, a landmark in a fast-moving topic, key new connections between subfields or disciplines, an important new direction for an established field, a significant advance of a field's state of the art, a new paradigm, or high-impact community tools or databases. PRX sits above the archival Physical Review family (PRB, PRD, PRC, PRE) in selectivity and alongside PRL in ambition, but without PRL's strict length constraint. Reaching several subfields is one route to acceptance, not a requirement. Open-access publication under a Creative Commons license is mandatory.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the APS site and the PRX submission system.

## When to trigger

- The author has a high-significance physics result that exceeds PRL's length limit but would be arbitrarily truncated by fitting it into a Letter.
- A paper spans subfields (e.g., condensed matter + quantum information, or AMO + quantum computing), or profoundly advances a single one.
- An author is deciding between PRX and `physical-review-letters`, `nature-physics`, or the subfield PRs, and needs to map significance level and length requirements.
- The open-access requirement is a factor and the author needs to understand PRX's licensing model before committing.

## Scope & topic fit

- Major advances across all APS-covered physics subfields: condensed matter, quantum information, atomic/molecular/optical, high-energy particle physics, nuclear, astrophysics/cosmology, statistical/soft/biological physics — within one field or across several.
- Large-scale experimental results (quantum computing demonstrations, precision measurements, materials characterization campaigns) that require full methodological reporting not compressible into a Letter.
- Comprehensive theoretical frameworks or new formalism with demonstrated reach or lasting value to a field.
- Interdisciplinary physics results where the physics content is dominant and the interdisciplinary bridge is well developed.
- Results in quantum technologies, photonics, or topological systems with implications for multiple physics communities.

## Method & evidence bar

- Editorial decisions rest on PRX's published acceptance criteria (at least one must be met); state which one applies and support it.
- Experimental results require complete systematic-uncertainty reporting, reproducibility documentation, and, increasingly, data availability; large datasets should be deposited.
- Theoretical papers must present complete derivations or clearly scoped proofs; do not defer critical steps to future papers.
- Computational physics papers need full numerical methodology, convergence analysis, and accessible code where feasible.
- The significance bar is above the archival Physical Review subfield journals and the evaluation criterion is lasting impact in the relevant field or fields, without PRL's brevity constraint.

## Structure & house style

- Research Articles have no length limit, but manuscripts should not be padded; PRX articles are typically substantial because the result merits it, not for completeness theatre.
- The introduction, discussion, and conclusion should let readers outside the field grasp the main results and their significance.
- Supplemental Material is permitted but main-text completeness is expected; the key physics must be derivable from the article itself.
- Display items should be publication-quality and interpretable to non-specialists; schematic diagrams explaining the physical setup or concept are encouraged.
- Open-access mandatory: all articles published under a Creative Commons license; re-check current licensing options and APC waiver/funder-deal policies.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://journals.aps.org/prx/authors (read 2026-12-27; acceptance criteria at https://journals.aps.org/prx/about).
- Verified essentials, as of that date:
  - Research Article: no length limit. Perspective: 7,500 words, invited. Comment or Reply: 3,500 words. PRX has no Letter type, and the page states no abstract word limit; the APS-wide style page asks for about 5% of the article and under 500 words (https://journals.aps.org/authors/style-basics).
  - A nontechnical popular summary of at most 150 words is required before publication; published papers carry titles in all references.
  - Single-anonymized review. Data Availability Statement required in every published article (entered at submission); substantive AI use disclosed in the paper. A PDF suffices for review; REVTeX is preferred, Word accepted.
  - Gold open access (CC BY): 2026 APC USD 4,685, due once accepted, with waivers for lower-income countries; questions about waiver eligibility must reach APS no later than submission (https://journals.aps.org/authors/apcs).
- Re-check institutional open-access agreements, figure resolution requirements, and APS code and software policies.
- Confirm the cover letter gives the context, the key findings, and why the work meets a PRX criterion, plus submission history and referee suggestions.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] The result clearly meets at least one published PRX criterion, and its significance can be explained to a physicist outside the field.
- [ ] The manuscript is longer than PRL allows because the physics requires it, not because supplementary detail was moved into the main text.
- [ ] All uncertainties, systematic effects, and numerical convergence checks are reported in the main text.
- [ ] Open-access funding is planned: an institutional agreement, the APC on acceptance, or a waiver query sent before submission.
- [ ] The introduction does not presuppose subfield specialist knowledge.

## Common desk-reject triggers

- A result that is correct but an ordinary advance within its field, meeting none of PRX's criteria — this belongs in `physical-review-b`, `physical-review-d`, or peers.
- A manuscript structured as a Letter padded to article length without the physics requiring the expanded treatment.
- An introduction written at subfield depth that readers outside the field cannot follow.
- Preliminary or partial results that do not stand on their own; a companion paper is fine only as a declared joint submission.

## Re-routing decision

If none of PRX's criteria can be argued: condensed matter / materials → `physical-review-b`; particles / gravitation → `physical-review-d`; quantum information of outstanding impact but field-focused → `prx-quantum`. If the result is Letter-length and cross-subfield important → `physical-review-letters`. If a broad non-specialist narrative can be written for a general physics audience → `nature-physics`. For quantum-technology results specifically, `prx-quantum` (also OA, APS) is a peer venue that may better serve a focused quantum-information community.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Physical Review X
[Topic tags] <2–3 closest topics>
[Method/evidence] <which PRX acceptance criterion does the result meet, and is the methodology complete?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <open-access/APC / data policy / article type / popular summary / cover-letter significance argument>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
