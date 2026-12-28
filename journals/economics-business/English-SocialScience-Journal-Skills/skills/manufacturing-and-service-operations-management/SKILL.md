---
name: manufacturing-and-service-operations-management
description: Use when targeting Manufacturing and Service Operations Management (M&SOM) or deciding whether an operations-management theory / modeling / empirical manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Manufacturing and Service Operations Management (manufacturing-and-service-operations-management)

## Journal positioning

M&SOM is INFORMS's dedicated operations-management journal, the field's home for rigorous OM theory and models with a growing empirical wing. It publishes analytical work on supply chains, inventory, service operations, capacity, and revenue management, alongside increasingly prominent empirical and behavioral OM. Where Operations Research prizes OR methodology for its own sake and Management Science spans all of management, M&SOM is OM-first: the contribution must speak to operations management theory and practice. The readership is the OM research community, so the operational insight must be central, not incidental.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the INFORMS / M&SOM site and the editorial submission system.

## When to trigger

- The author names M&SOM (or the INFORMS / UTD24 OM elite) as the target venue.
- An analytical or empirical OM paper on supply chain, inventory, service, capacity, or revenue management needs an OM-flagship home.
- A modeling paper needs re-framing so the operational insight, not the math, is the contribution.
- The author needs M&SOM's desk-reject risks and a credible OM / OR / MS alternative list before submitting.

## Scope & topic fit

- Supply chain management: contracting, coordination, sourcing, information sharing, risk and disruption.
- Inventory and capacity management, production planning, and operations strategy.
- Service operations: queueing-based service design, retail and online operations; healthcare, environmental and societal operations (the journal has an Environment, Health and Society department).
- Revenue management and pricing; behavioral operations and increasingly empirical OM using field data or experiments.

## Method & evidence bar

- Analytical papers need a correct, non-trivial model with proofs and a clear, generalizable operational insight; assumptions must be operationally defensible.
- Empirical papers need credible identification or a defensible structural OM model, with data appropriate to the operations question.
- Behavioral OM needs adequate power, sound experimental design, and replicability.
- The contribution must advance OM understanding; technical novelty without an operations payoff is not enough.

## Structure & house style

- The introduction frames an operations problem and states the managerial insight and method early; it situates the paper in the OM literature.
- Models lead with structure and intuition; full proofs and extensions go to an electronic companion / online appendix (at most 16 pages at submission).
- Empirical papers report and interpret operational magnitudes (e.g., effects on lead time, fill rate, throughput, cost), not only significance.
- The discussion connects the result to OM theory and to operational decisions.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://pubsonline.informs.org/page/msom/submission-guidelines (the live page refuses automated reads; checked 2026-11-24 through an archive snapshot of 2026-02-08 and a search rendering, as recorded in the depth pack's source map).
- Verified essentials, as of that date:
  - New submissions are at most 32 pages, including references, tables, figures and appendices, in the M&SOM LaTeX or Word style; the separate anonymized online supplement is at most 16 pages.
  - Structured abstract of at most 300 words under three headings: Problem definition; Methodology/results; Managerial implications. Up to 5 keywords.
  - Double-anonymous review; authors name a department, 2 preferred Department Editors, 3 Associate Editors and 6 reviewers.
  - No submission fee is stated.
- For the full workflow install `msom-skills`.
- Re-check department names and editors: Ming Hu becomes Editor-in-Chief on 1 January 2027 (INFORMS announcement of 2026-08-06).
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the operations-management insight and why OM scholars should care.
- [ ] The contribution is stated as a model result / identification / operational mechanism, not as significance.
- [ ] Modeling assumptions are operationally defensible; proofs are complete in the electronic companion.
- [ ] Empirical results report operational magnitudes and address identification.
- [ ] Abstract, anonymization, references, and data/code policy match the current M&SOM guide.

## Common desk-reject triggers

- A technically sound model with no operational insight or with operationally implausible assumptions.
- An empirical paper with no identification or with data disconnected from the operations question.
- A pure OR methodology paper with no OM payoff, or a broad-management paper not OM-centered.
- Significant coefficients without operational magnitude or mechanism.

## Re-routing decision

- Broad management insight across subfields → `management-science` (choose the right department).
- OR methodology / optimization / queueing theory for its own sake → `operations-research`; computational/algorithmic → `informs-journal-on-computing`.
- Broad OM for the POMS audience, including interfaces with marketing, finance, or information systems → `production-and-operations-management`.
- Survey-based, behavioral, or theory-testing empirical OM → `journal-of-operations-management`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Manufacturing and Service Operations Management
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the operational insight + rigor clear M&SOM's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <32-page cap / structured abstract / department and editor choices / electronic companion / data-code>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
