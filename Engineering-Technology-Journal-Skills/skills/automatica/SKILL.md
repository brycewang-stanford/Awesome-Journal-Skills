---
name: automatica
description: Use when targeting Automatica or deciding whether a systems-and-control manuscript fits this venue. Encodes the journal's fit, the methodological-breadth-with-guarantees bar, theory rigor, the Automatica-vs-TAC routing, house style, official-submission re-check, and desk-reject heuristics.
---

# Automatica (automatica)

## Journal positioning

Automatica is the IFAC-affiliated flagship journal of systems and control,
publishing rigorous, methodologically developed contributions across control,
estimation, identification, optimization, and the analysis of dynamical systems.
The defining expectation is a **method with theoretical guarantees** — stability,
convergence, optimality, robustness — developed with enough breadth and depth to
constitute an archival advance, not a single narrow result. Compared with its
sibling `ieee-transactions-on-automatic-control`, Automatica leans toward fuller
methodological development and breadth. Both carry short formats: TAC has Technical
Notes; Automatica has Brief Papers and Technical Communiqués. Route by the **form and
length of the main result**. The publisher describes a "blend of theoretical and applied
papers of archival, lasting value"
(https://shop.elsevier.com/journals/automatica/0005-1098, read 2026-12-28), so applied
work is in scope when its result carries beyond one system. Papers that only tune a known
controller, and simulation studies with no generalizable result, are a poor fit. This skill is a **fit / venue-selection
/ re-framing** tool. It does not replace the journal's current official author
guidelines. Before submitting, re-check the live Automatica author information.

## When to trigger

- The author names Automatica for a control, estimation, identification, or
  systems-theory manuscript and wants a fit/framing check.
- A contribution must be re-framed from "we solved this instance" into a method
  with stated guarantees and developed generality.
- The author is choosing between Automatica and `ieee-transactions-on-automatic-control`
  by the form and length of the result, or between a full paper and a brief paper.
- The author needs Automatica's methodological-rigor bar and a re-routing path for
  application-heavy work.

## Scope & topic fit

- Control synthesis and analysis: nonlinear, robust, adaptive, optimal,
  predictive, and geometric control, developed as a general method.
- Estimation, filtering, and system identification with consistency, convergence,
  or error guarantees.
- Networked, distributed, multi-agent, hybrid/switched, and event-triggered systems;
  consensus and distributed optimization with proofs.
- Optimization for control, game-theoretic control, and learning-based control when
  the result carries rigorous stability/convergence/regret guarantees.
- Stochastic systems and control; data-driven control with provable properties.

## Method & evidence bar

- In a theoretical paper the central object is a **method backed by theorems** with correct, complete
  proofs under clearly stated, non-vacuous assumptions; breadth of applicability is valued.
- Assumptions must be reasonable and explicitly discussed; a guarantee that holds
  only under assumptions presupposing the conclusion is not a contribution.
- Numerical examples illustrate and stress-test the method; they support but never
  substitute for the proofs.
- The development should be fuller than a single lemma: motivate the method, prove
  its properties, and discuss its scope and limitations.
- Position precisely against the closest prior methods — weaker assumptions, wider
  system class, tighter bounds, constructive vs. existence, improved computation.
- Notation standard and consistent; the problem formulation mathematically precise
  before any result is stated.

## Structure & house style

- Standard journal article in the systems-and-control style; Automatica publishes
  Papers, shorter **Brief Papers**, **Technical Communiqués** (new ideas and brief
  technical comments), Survey Papers, and Correspondence Items — match the type to the
  scope.
- Survey Papers start with a 3-page proposal; a full survey sent without one is returned
  without review.
- The introduction frames the open methodological problem and the gap, then states
  the contribution; it is not an application survey.
- Main results are numbered theorems/propositions/lemmas with proofs (in-text or
  appendix per current format); a clear method statement precedes the analysis.
- Figures are used purposefully — block diagrams, convergence/phase plots — and the
  paper rests on its theorems, not its simulations.
- Keep the example section proportionate to the theoretical development.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and
  `../../resources/official-source-map.md`; start from the Elsevier anchors, then
  cite the current Automatica author-information page you checked.
- Official author guidelines: https://www.sciencedirect.com/journal/automatica/publish/guide-for-authors
  (publisher refused automated reads on 2026-12-27; facts below come from the search
  rendering of that page, 2026-12-27 and the archive snapshot of 2024-03-23).
- Verified essentials (confirm on the live page before relying on a number):
  - Current rendering: abstract up to 250 words; nominal lengths in the two-column format
    are 12 pages for Papers, 8 for Brief Papers, and 5 for Technical Communiqués.
  - Current rendering: single-anonymized review, typically at least two reviewers.
  - Snapshot only: nominal sizes include figures, tables, and references.
  - Snapshot only: submission is a PDF through PaperCept. The current rendering did not
    name the system, so follow the journal page's submit link.
  - LaTeX is encouraged; for a first submission use the standard `article` style or the
    journal's `autart.cls`, without your own macros (snapshot).
  - Work based on a conference paper must be substantially different, cite it, and
    explain the difference in the cover letter (snapshot).
- Re-check article types, length limits, and the submission system.
- Confirm reproducibility/data/code expectations for any numerical results.
- Re-check competing-interests, funding, author-contribution (CRediT), and AI-use
  disclosure requirements, and open-access options.
- If the live official instructions conflict with this skill, the official
  instructions win.

## Pre-submission self-check

- [ ] The contribution is a method with explicit guarantees and developed generality (or, for an applied paper, a result that carries beyond one system) — not one solved instance.
- [ ] Every theoretical result has a complete, correct proof under non-vacuous, discussed assumptions.
- [ ] Novelty is pinned to specific prior methods (weaker assumptions / wider class / tighter bound / better computation).
- [ ] The methodological development is fuller than a single short note; scope and limitations are discussed.
- [ ] The problem formulation is mathematically precise before any result is stated.
- [ ] Article type (Paper / Brief Paper / Technical Communiqué) matches the scope and length fits current limits.

## Common desk-reject triggers

- Application/tuning paper: a known method applied to one system with no guarantee or lesson that generalizes.
- A claimed new method with simulation-only "validation" and no theorem, or a theorem whose assumptions assume the result.
- Incremental extension with no weakening of assumptions or broadening of the system class.
- Incorrect, incomplete, or hand-waved proofs; inconsistent or undefined notation.
- Scope mismatch: a signal-processing, pure-optimization, or machine-learning paper with control as a label.

## Re-routing decision

- Sharp single theorem or short note → an Automatica Brief Paper or Technical Communiqué, or a Technical Note in `ieee-transactions-on-automatic-control`.
- Signal-processing estimation/detection as the core → `ieee-transactions-on-signal-processing`.
- Robotics planning/control as the central contribution → `ieee-transactions-on-robotics` / `the-international-journal-of-robotics-research`.
- Industrial-application control with hardware as the contribution → `ieee-transactions-on-industrial-electronics`.
- Optimization theory with no control object → a dedicated optimization venue.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Automatica
[Topic tags] <2–3 closest control subtopics>
[Contribution type] method-with-guarantee / analysis result / identification-estimation method
[Method/evidence] <does the result clear Automatica's breadth + proof-rigor bar?>
[Top risk] <the single most likely reason for rejection>
[Article type] Paper / Brief Paper / Technical Communiqué / Survey (proposal first)
[Official items to re-check] <article type / length / format / data-code / disclosures>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
