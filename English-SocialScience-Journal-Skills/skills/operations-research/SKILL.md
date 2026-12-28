---
name: operations-research
description: Use when targeting Operations Research (OR) or deciding whether an optimization / stochastic-models / queueing / applied-mathematical-modeling manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Operations Research (operations-research)

## Journal positioning

Operations Research is the flagship methodological journal of INFORMS and one of the founding journals of the OR discipline. It publishes work that advances the methodology of operations research — optimization, stochastic processes, queueing, dynamic and Markov decision models, game theory, and applied mathematical modeling — where the contribution is usually a genuine theoretical or methodological advance; one area, Real-World OR Innovations, takes papers whose contribution is an implemented OR solution with measured impact. The readership is methodologically sophisticated; a paper is judged on the depth, correctness, and significance of its mathematical contribution and the importance of the problem it addresses.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the INFORMS / Operations Research site and the editorial submission system.

## When to trigger

- The author names Operations Research / OR (or the INFORMS methodological flagships) as the target venue.
- An optimization, stochastic-modeling, queueing, or decision-process paper has a real theoretical contribution and the author is choosing among OR, MS, and the computing venue.
- An applied modeling paper needs re-framing around a methodological advance rather than a case study.
- The author needs OR's desk-reject risks and a credible INFORMS / OM alternative list before submitting.

## Scope & topic fit

- Optimization: linear, integer, nonlinear, stochastic, robust, and combinatorial optimization; theory, structure, and provably good algorithms.
- Stochastic models: queueing networks, Markov decision processes, dynamic programming, applied probability, simulation methodology.
- Game theory, mechanism design, and decision analysis applied to operational and strategic problems.
- Application areas (revenue management, logistics, healthcare, energy, networks, supply chains) when the paper delivers a methodological contribution to the problem.
- Implemented OR with practical impact, through the Real-World OR Innovations area: its statement asks for an account of the actual implementation, quantified benefits, a novel method or application area, a verification letter from the organization and a one-page non-technical executive summary (https://pubsonline.informs.org/page/opre/editorial-statement/area-editors-statements, search rendering, 2026-12-28).

## Method & evidence bar

- Outside the Real-World OR Innovations area, a genuine methodological or theoretical advance: new model, new structural result, new algorithm with analysis, or a new framework — with rigorous proofs and clearly stated assumptions.
- Correctness and depth are paramount; results must be non-trivial and the contribution must be situated against the existing OR methodology literature.
- Algorithmic papers need complexity or convergence analysis and, where relevant, computational evidence — but pure benchmark engineering without a methodological contribution fits the computing venue better.
- Modeling assumptions must be defended and the managerial or scientific insight made explicit.

## Structure & house style

- The introduction states the problem, the gap in existing methodology, and the nature of the contribution precisely, without equations or mathematical notation; it situates the work in the OR literature.
- Theorems, propositions, and proofs are central; lengthy proofs and computational details go to an online supplement / electronic companion.
- Notation is rigorous and consistent; assumptions are stated explicitly and their necessity discussed.
- A concluding discussion draws out the methodological significance and, where applicable, managerial implications.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://pubsonline.informs.org/page/opre/submission-guidelines (the live page refuses automated reads; checked 2026-11-24 through an archive snapshot of 2026-03-09 and a search rendering, as recorded in the depth pack's source map).
- Verified essentials, as of that date:
  - Regular papers are at most 30 pages excluding references (Focused Technical 20; Lengthy generally no more than 40), at 1.5 spacing, 11-point; the e-companion may not be longer than the paper, and for Focused Technical papers it holds only code and experiment details, no proofs.
  - Abstract of at most 200 words, text only; up to 3 keywords; the introduction contains no equations or mathematical notation.
  - Soft double-anonymous review: reviewers do not see author names, but the Area and Associate Editors do. Authors choose an area and propose 3 Associate Editors and 5 reviewers.
  - The cover letter declares financial interests, or their absence. Code and data are expected with instructions to reproduce results; exemptions are requested in the cover letter.
- For the full workflow install `ors-skills`.
- No submission fee is stated. Re-check the area list and its scope statements at https://pubsonline.informs.org/page/opre/editorial-statement/area-editors-statements.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the methodological contribution (new model / result / algorithm / framework), or, for Real-World OR Innovations, the implemented solution and its measured impact.
- [ ] All theorems are correctly proved; assumptions are explicit and defended.
- [ ] The contribution is positioned against the OR methodology literature, not just an application area.
- [ ] Computational or numerical evidence (if any) supports — but does not substitute for — the theoretical contribution.
- [ ] Abstract, notation, anonymization, references, and data/code policy match the current OR guide.

## Common desk-reject triggers

- An application or case study with no methodological advance ("we applied known method X to problem Y"). Real-World OR Innovations also rules out straightforward implementations of existing methods.
- Incremental extensions with trivial or unproven results.
- An algorithm paper that is pure computational benchmarking with no theoretical analysis.
- A managerial-insight paper better suited to an OM venue, or a behavioral/empirical paper with no OR methodology.

## Re-routing decision

- Broad management insight or empirical work across subfields → `management-science` (choose the right department).
- Computational/algorithmic emphasis, ML-for-OR, reproducible solvers → `informs-journal-on-computing`.
- OM theory/models (supply chain, inventory, service, revenue management) → `manufacturing-and-service-operations-management` or `production-and-operations-management`.
- Empirical / behavioral / survey-based OM → `journal-of-operations-management`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Operations Research
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the methodological contribution clear OR's theory bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <area / page tier / equation-free introduction / electronic companion / data-code>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
