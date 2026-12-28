---
name: experimental-economics
description: Use when targeting Experimental Economics or deciding whether a lab- or field-experiment manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Experimental Economics (experimental-economics)

## Journal positioning

Experimental Economics is the journal of the Economic Science Association (the ESA), the leading specialist outlet for experimental methods in economics. Since January 2025 it has been published by Cambridge University Press as a fully open-access journal; the former Springer site is closed to submissions. It rewards papers in which a carefully designed experiment — lab or field — answers a question about behavior, institutions, or theory that observational data cannot cleanly identify. The readership is experimental and behavioral economists who scrutinize design, incentive-compatibility, and replicability, so the experiment itself is the core of the contribution.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the ESA / Cambridge University Press site and the editorial submission system.

## When to trigger

- The author names Experimental Economics (or the ESA outlet) as the target venue.
- A paper's central evidence is an experiment and the design is the contribution.
- A behavioral or theory-testing paper needs re-framing so the experimental design and incentives are foregrounded.
- The author needs this venue's desk-reject risks and a credible experimental / behavioral alternative list.

## Scope & topic fit

- Laboratory experiments testing theory, preferences, learning, or institutional rules.
- Field and lab-in-the-field experiments on economic behavior and institutions.
- Behavioral economics: social preferences, risk/time, bounded rationality, with experimental identification.
- Mechanism/market-design and game-theoretic predictions tested experimentally; methodological and replication contributions.

## Method & evidence bar

- Experimental design is the filter: clear hypotheses, appropriate treatments and controls, randomization, and adequate power.
- Two entry conditions are absolute: the journal considers only studies that do not deceive participants and in which participants are incentivized. The procedure must also rule out confounds and demand effects.
- Pre-registration and pre-analysis plans are increasingly the norm; replication and direct/conceptual replication studies are valued.
- Analysis must use appropriate inference (e.g., correct treatment of clustering at the session/group level) and report effect sizes, not only significance.

## Structure & house style

- The introduction states the research question, the theoretical prediction or hypothesis, the design, and the headline result early, and says why an experiment is the right tool.
- Document the design fully: instructions, treatments, sample, incentives, and procedures should be transparent and reproducible (often via an appendix with full instructions).
- Uses a 150-250 word abstract and 4-6 keywords (the official pages do not mention JEL codes); state pre-registration status explicitly where it applies.
- Exhibits report treatment effects with effect sizes and uncertainty; the central comparison should be readable from one figure or table.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/preparing-your-materials (read 2026-12-27). Do not use the old Springer guidelines.
- Verified essentials, as of that date:
  - Single-anonymized review: reviewers know the authors, so names stay on the title page.
  - Participant instructions are submitted with the paper; a "Statements and Declarations" section is required, and incomplete submissions are returned. The corresponding author supplies an ORCID iD, and appendices are a separate file. No page or word limit is stated.
  - A replication package (instructions, eligibility rules, programs, raw data, readme) goes to the Data Editor before acceptance.
  - Open-access charge after acceptance: the fees page lists USD 3,655 (ESA members USD 2,925) but also a sentence with lower figures, so confirm with Cambridge; institutional agreements and waivers apply.
- Re-check pre-registration and ethics/IRB expectations; the pages read do not spell them out.
- For the full workflow install `experimental-economics-skills`.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why an experiment (not observational data) is necessary to answer this question.
- [ ] The contribution is stated as a designed treatment effect / mechanism test, not as statistical significance.
- [ ] The design (treatments, incentives, power, randomization) is fully documented and reproducible.
- [ ] Pre-registration status and IRB/ethics are disclosed; inference handles session/group clustering.
- [ ] Full instructions, data, and code are ready for the official deposit.

## Common desk-reject triggers

- Deception of participants, or hypothetical (non-incentivized) choices: the journal does not consider such studies.
- An experiment with no clear hypothesis or with weak incentives.
- Underpowered designs or inference that ignores session/group-level dependence.
- Demand effects or confounds left uncontrolled by the design.
- "First to run this experiment" with no theoretical or methodological advance.

## Re-routing decision

- General-interest at the top with an experimental result → `american-economic-review`; broad general field → `european-economic-review`.
- Game-theory / mechanism-design predictions with theory as the core → `games-and-economic-behavior` (its editors resigned in August and left in November 2026; check who handles papers first); pure theory → `journal-of-economic-theory`.
- Field-experiment policy evaluation on labor/education/health → `journal-of-human-resources` or `journal-of-health-economics`; econometrics of experiments → `journal-of-applied-econometrics` or `international-economic-review`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Experimental Economics
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the experimental design clear this venue's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <Cambridge portal / instructions / declarations / open-access charge / data-code>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
