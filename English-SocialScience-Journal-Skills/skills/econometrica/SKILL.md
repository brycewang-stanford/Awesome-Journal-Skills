---
name: econometrica
description: Use when targeting Econometrica or deciding whether an economics manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Econometrica (econometrica)

## Journal positioning

Econometrica is the journal of the Econometric Society and one of the economics "top-5" (with AER, QJE, JPE, REStud) — the most technical of the five. It publishes econometric theory, economic theory, and highly rigorous structural and empirical work, where the contribution is typically a new theorem, a new identification result, or a new estimator, established to the field's highest formal standard. The readership is technically expert; a paper succeeds on the depth and correctness of its formal contribution, not on topical interest alone.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Econometric Society / Wiley site and the editorial submission system.

## When to trigger

- The author names Econometrica (or the top-5 with a technical contribution) as the target venue.
- A paper proves new theorems, establishes new identification, or develops a new estimator with full asymptotic theory.
- A structural or empirical paper rests on a genuinely new methodological contribution that needs the most rigorous venue.
- The author needs Econometrica's desk-reject risks and a credible top-5 / methods-journal alternative list.

## Scope & topic fit

- Econometric theory: estimation, inference, identification, asymptotics, nonparametrics, time series, panel, and high-dimensional methods.
- Economic theory: decision theory, game theory, mechanism and market design, general equilibrium, with general theorems.
- Highly rigorous structural econometrics where the identification and estimation argument is itself a contribution.
- Empirical and applied work is within the journal's stated scope ("all branches of economics", https://www.econometricsociety.org/publications/econometrica/about, read 2026-12-28); in this skill's judgment it fares best when paired with a genuine new method or identification result, not standard applied designs.

## Method & evidence bar

- The formal bar is the filter: theory papers need correct, general theorems with complete proofs; econometrics papers need new identification or estimation results with rigorous large-sample (and where relevant finite-sample) theory.
- Assumptions must be minimal, stated precisely, and economically or statistically motivated; results should generalize beyond a worked example.
- New estimators require consistency, asymptotic distribution, valid inference, and ideally simulation and an empirical illustration.
- Proofs, regularity conditions, and Monte Carlo evidence are expected in full, but within the page limits below (appendices count toward the paper's limit, and the supplemental appendix has its own cap); correctness is non-negotiable.

## Structure & house style

- The introduction states the formal problem, the gap in existing theory, the precise contribution (theorem/estimator/identification result), and how it improves on prior results.
- Definitions, assumptions, propositions, and theorems are stated formally in the main text; long proofs move to the in-paper appendix, and the supplemental appendix holds only non-essential additional results and robustness.
- Econometrica caps the supplemental appendix, requires the main paper to be self-contained, and enforces a replication standard; the title page carries a short abstract and keywords, and JEL codes are optional.
- Notation must be consistent and economical; exhibits (where present) support a method's properties (size, power, coverage) rather than a topical narrative.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.econometricsociety.org/publications/econometrica/information-authors/instructions-submitting-articles (read 2026-12-27, with the policies page https://www.econometricsociety.org/publications/econometrica/editorial-procedures-and-policies).
- Verified essentials, as of that date:
  - At most 45 pages including references and appendices (at least 12-pt font, 1.5 spacing, 1.25-inch margins); supplemental appendix at most 25 pages; exceptions need the Editor's permission before submission; abstract at most 150 words; keywords required.
  - Full author affiliations go on the title page, so the manuscript is not anonymized; review is single-anonymized (Wiley's Author Compliance Tool, https://authors.wiley.com/asset/ACT.xlsx, read 2026-12-28; the society's pages name no model).
  - The submitting author must be an Econometric Society member; non-refundable fee of US$125 (regular member) or US$50 (only if all coauthors qualify for the student rate); authors in low-income countries are exempt if all coauthors qualify. Accepted papers also pay a publication fee of 50% of the production cost per page. Submission is through Editorial Express.
  - Papers with empirical, experimental or simulation results provide data, code and a README before acceptance, and the Data Editor checks reproducibility; exemptions must be requested at initial submission.
  - Each author completes a financial-disclosure form. Experimental papers include full instructions at submission, and studies that generate their own data must be preregistered (data collection begun before 2026 is exempt).
- For the full workflow install `econometrica-skills`.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the new theorem, identification result, or estimator that is the contribution.
- [ ] The contribution is stated as a formal result, not as an empirical finding or statistical significance.
- [ ] The introduction positions the paper against the precise prior theory/econometrics it generalizes or corrects.
- [ ] All proofs are complete and correct; assumptions are minimal and motivated; asymptotics/inference are rigorous.
- [ ] Supplementary material, proofs, and any replication package match the current official guide.

## Common desk-reject triggers

- An applied paper with standard methods and no new theorem, estimator, or identification result.
- A theory result that is a narrow special case, lacks general proofs, or restates known results.
- An estimator proposed without asymptotic theory, valid inference, or simulation evidence.
- Incomplete or incorrect proofs, hidden assumptions, or sloppy formal exposition.

## Re-routing decision

- Rigorous but more topical applied econometrics → `journal-of-econometrics`, `journal-of-applied-econometrics`, `journal-of-business-and-economic-statistics`, or `quantitative-economics`.
- General economic-theory results without the top-5 importance → `journal-of-economic-theory` or `aej-microeconomics`; game theory → `games-and-economic-behavior` (its editors resigned in August and left in November 2026; check who handles papers first).
- General-interest empirical or applied work → `american-economic-review`, `quarterly-journal-of-economics`, or `journal-of-political-economy`.
- Frontier theory/methods with novelty over generality → `review-of-economic-studies`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Econometrica
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the formal contribution — theorem / estimator / identification — clear Econometrica's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <society membership and fee / 45-page limit / supplemental appendix / replication policy>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
