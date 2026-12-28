---
name: aej-microeconomics
description: "Use when targeting American Economic Journal: Microeconomics or deciding whether a microeconomics manuscript (theory, or empirical and experimental work with a theoretical framework) fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics."
---

# American Economic Journal: Microeconomics (aej-microeconomics)

## Journal positioning

AEJ: Microeconomics is the American Economic Association's field home for microeconomics, including work narrower than AER's general-interest bar. Its stated focus is microeconomic theory, industrial organization, and the microeconomic side of international trade, political economy, and finance. It publishes theory and also empirical and experimental work that has a theoretical framework. Theory papers need general results, established formally. The contribution can be field-specific rather than discipline-wide, but the theory must be correct, general, and economically interesting; this is the home for serious theory that is excellent but narrower than a top-5 or Econometrica swing.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the AEA site and the ScholarOne submission system.

## When to trigger

- The author names AEJ: Micro as the target, or is stepping down from a top-5 / Econometrica theory submission.
- A paper offers a micro-theory, game-theory, mechanism-design, or IO contribution, or tests a theoretical framework with data or experiments.
- A strong theory paper is excellent but narrower than AER's general-interest bar and needs the right theory home.
- The author needs AEJ: Micro's desk-reject risks and a credible top-5 / theory-field alternative list.

## Scope & topic fit

- Microeconomic theory: decision theory, contract theory, information economics, and applied micro theory with general models.
- Game theory: equilibrium analysis, dynamic and repeated games, learning, and bargaining.
- Mechanism and market design: auctions, matching, allocation, and incentive design with characterization results.
- Industrial organization: oligopoly, pricing, platforms, and strategic firm behavior, modeled formally or estimated within a theoretical framework.
- Microeconomic aspects of international trade, political economy, and finance.
- Empirical and experimental papers built on a theoretical framework.

## Method & evidence bar

- For theory papers the formal bar is the filter: results must be correct, general, and proved — not a worked example or a narrow special case dressed as a theorem.
- Assumptions must be stated precisely and economically motivated; the model should illuminate a general economic force, not just generate one comparative static.
- Characterizations, existence/uniqueness, and welfare or comparative-statics results should generalize and be economically interpretable.
- Empirical and experimental papers need a theoretical framework that the evidence tests or disciplines. Data are not required, but data, simulations, and experiments must be handled to AEA availability and verification standards.

## Structure & house style

- The introduction states the economic question, the model, the main theoretical result, and why it matters and is general, before the formal development.
- State definitions, assumptions, and propositions/theorems cleanly in the main text; move long proofs to an in-paper appendix (it counts toward the page total). The AEA requires proofs of the formal results to be in the paper itself, so the Supplemental Appendix is only for nonessential extensions.
- The abstract is capped at 100 words, and the AEA Style Guide (optional at submission, required once accepted) wants standard errors in parentheses and no significance asterisks; notation must be consistent and economical.
- Where examples or figures are used, they should make the mechanism intuitive; the central result should be legible as a proposition.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.aeaweb.org/journals/mic/submissions (read 2026-11-24, as recorded in the depth pack's source map).
- Data and code policy: https://www.aeaweb.org/journals/data/data-code-policy.
- Verified essentials, as of that date:
  - Every manuscript must be anonymized, because the AEA is running a three-year trial of author-anonymized review: title and abstract on page 1, with names, affiliations, and acknowledgements in a separate "title page" PDF. The editorial-policy page still describes single-blind review.
  - Abstract at most 100 words. Strongly recommended maximum of 45 numbered pages (at least 12-point, 1.5 spacing, 1-inch margins), including figures, tables, references, and in-paper appendices.
  - Submission fee: AEA members USD 200 / 100 / 0, nonmembers USD 300 / 200 / 0 (high- / middle- / low-income country), with 50 percent refunded if rejected without review; USD 15 per typeset page on publication.
  - A Disclosure Statement PDF from each author, or the paper is not reviewed. AI use is described at submission; field experiments need an AEA RCT Registry number.
- For the full workflow install `aej-microeconomics-skills`.
- Re-check the fee tier, anonymization rules, and appendix conventions. The AEA pages read do not mention JEL codes; the ScholarOne form may still ask for them.
- Re-check the current supplementary-material policy and, if the paper uses data or simulations, the code/replication deposit and verification workflow.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the general theoretical result (or the theory the evidence tests) and the economic force it captures.
- [ ] For theory papers, the contribution is stated as a general, proved result, not as an example or special case.
- [ ] The introduction positions the paper against the recent theory frontier it advances.
- [ ] All proofs are complete and correct; assumptions are minimal and economically motivated; results generalize.
- [ ] Proofs, extensions, and any code/simulation material match the current official guide.

## Common desk-reject triggers

- A "theorem" that is a narrow special case, a worked example, or a restatement of known results.
- An interesting model with incomplete, incorrect, or hand-waved proofs.
- A result with no general economic insight — one comparative static with no broader force.
- A paper better suited to an empirical or general-interest venue but framed as pure theory.

## Re-routing decision

- Top-tier general theory or a new fundamental result → `econometrica` (theorem with full proofs) or `journal-of-economic-theory`.
- Game theory specifically → `games-and-economic-behavior` (its editors resigned in August and left in November 2026; check who handles papers first); frontier theory with strong novelty → `review-of-economic-studies`.
- General-interest theory of broad importance → `american-economic-review`, `journal-of-political-economy`, or `quarterly-journal-of-economics`.
- Applied empirics without a theoretical framework → `aej-applied-economics`; macro questions → `aej-macroeconomics`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] American Economic Journal: Microeconomics
[Topic tags] <2–3 closest topics>
[Method/evidence] <do the theory results, or the theory-grounded evidence, clear the generality + rigor bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / fee / LaTeX / proof appendix / supplementary material>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
