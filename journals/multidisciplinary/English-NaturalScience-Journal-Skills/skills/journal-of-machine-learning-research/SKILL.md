---
name: journal-of-machine-learning-research
description: Use when targeting Journal of Machine Learning Research (JMLR) or deciding whether a machine learning methods or theory manuscript fits this open-access venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Journal of Machine Learning Research (journal-of-machine-learning-research)

## Journal positioning

Journal of Machine Learning Research (JMLR) is the primary open-access archival journal for machine learning research, published by JMLR, Inc. rather than a society or commercial press, with no publication fees. It is editorially independent, author-friendly in format, and strongly archival in culture: the expectation is rigorous methods and theory, open code, and lasting scientific contribution — not fast-paced competitive benchmarking. JMLR is read by the global ML research community as a reference for foundational methods, algorithms, and theory. It is not a conference proceedings replacement and does not reward framing calibrated to leaderboard position.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the JMLR site (jmlr.org) and the editorial submission system.

## When to trigger

- The author names JMLR as the target venue.
- An ML methods or theory paper requires the archival, no-APC, open-access format and the author is assessing fit versus TPAMI, Transactions on Machine Learning Research (TMLR), or Nature Machine Intelligence.
- A paper provides a rigorous theoretical analysis, a new algorithmic framework, or a well-grounded empirical methodology for which JMLR's archival depth is appropriate.
- The author wants to understand JMLR's editorial culture and rejection profile.

## Scope & topic fit

- Machine learning algorithms: supervised, unsupervised, semi-supervised, reinforcement, and self-supervised learning methods with rigorous analysis or strong theoretical grounding.
- Statistical learning theory: generalization bounds, PAC learning, information-theoretic analyses, minimax rates.
- Optimization for machine learning: convergence analysis, stochastic optimization, second-order methods.
- Probabilistic graphical models, Bayesian methods, and approximate inference with theoretical or methodological depth.
- Kernel methods, ensemble methods, and classical ML methods — still in scope when the contribution is rigorous.
- Machine Learning Open Source Software (MLOSS) track: significant, already used open-source ML software. There is no datasets track in JMLR; dataset papers belong to the sister journal DMLR (Journal of Data-centric Machine Learning Research).
- Out of scope: applications of ML to other domains, and unsolicited surveys (surveys are by invitation only).

## Method & evidence bar

- Rigor over novelty-signaling: a contribution must be technically correct, well-motivated, and clearly situated relative to the existing literature — the standard is a careful journal referee, not a crowd-sourced conference review.
- Theory papers must include correct, complete proofs; informal arguments or proof sketches are insufficient as the primary contribution; clearly label theorems, lemmas, and corollaries.
- Empirical papers must demonstrate the method's behavior across multiple settings, include ablations, and characterize when and why the method works; cherry-picked favorable benchmarks are a known failure mode.
- Reported experiments should be reproducible, and JMLR strongly encourages appendices with data or source code; it does not state a mandatory code release for regular papers.
- Report hyperparameters, implementation details, and random seeds, so that results can be reproduced from the paper and associated code (JMLR's stated rule is only that reported experiments should be reproducible).
- JMLR sets no hard page limit, but length has a cost: over 35 pages (appendices included) review is slower and the paper may be rejected if no action editor or reviewers are found; over 50 pages needs a justification in the cover letter and may be desk-rejected.

## Structure & house style

- The JMLR LaTeX style file is mandatory from first submission: papers not in it are rejected without review.
- The abstract should convey the technical problem, the approach, and the main result concisely; JMLR readers are ML specialists, so technical language is appropriate.
- A thorough related-work section is expected and valued: JMLR referees will notice omissions; the section should explain technical relationships, not just list papers.
- Appendices count toward the page thresholds above; use them and supplementary material for proofs, additional experiments, and extended derivations; but the main text should be self-contained for the central claims.
- MLOSS submissions have their own format: a description of up to four pages plus references, a public repository, an open-source licence, and evidence of an active user community in the cover letter.
- References should follow JMLR style; re-check the current style guide.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.jmlr.org/author-info.html and, for software, https://www.jmlr.org/mloss/mloss-info.html (both read 2026-12-27).
- Verified essentials, as of that date:
  - Submit a PDF under 5 MB in the JMLR style at https://jmlr.csail.mit.edu/manudb/; abstract of at most 200 words; five keywords; running title of at most 50 characters.
  - The title page carries author details, so review is not double-blind; a paper normally gets an action editor and three reviewers.
  - The cover letter must disclose overlapping publications, confirm co-author consent, declare conflicts (including with action editors), suggest 3-5 action editors and 3-5 reviewers, and list keywords.
  - No publication fees; accepted papers carry a CC BY licence and authors keep copyright.
- Choose the track (regular or MLOSS) and say so in the cover letter for MLOSS.
- Ensure all proofs (for theory papers) are complete and correctly stated; plan for extended appendix if needed.
- Prior conference version: allowed if disclosed, attached, and substantively extended. Adding omitted proofs, minor extra experiments, or background is listed as an insufficient extension. Simultaneous submission is not allowed.
- Disclose funding and competing interests covering the 36 months before submission.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the technical contribution: algorithm, theory result, or method — and what problem it definitively addresses.
- [ ] All theoretical claims are supported by complete, formally stated proofs (theorem + proof, not informal argument).
- [ ] Empirical evaluation covers multiple settings, baselines, and ablations; implementation details allow reproduction.
- [ ] Code and data are available and documented where possible (a public repository is required for MLOSS).
- [ ] Related work correctly positions the contribution relative to technically adjacent ML literature.
- [ ] If submitting a prior conference version, the extension is clearly documented and meets JMLR policy.

## Common desk-reject triggers

- Incremental improvement on a standard benchmark with no theoretical insight, algorithmic novelty, or understanding of why it works.
- Theory paper with informal proofs or proof sketches presented as the primary contribution without complete formal arguments.
- Not using the JMLR style file (rejected without review), or experiments that cannot be reproduced from the paper.
- An application of ML to another domain, or an unsolicited survey.
- Related work that ignores technically close prior work in the ML literature.
- A paper calibrated to conference hype cycles (incremental SOTA claim, NeurIPS/ICML framing) without the depth and completeness JMLR expects.

## Re-routing decision

Papers with computer vision emphasis and archival evaluation → `ieee-transactions-on-pattern-analysis-and-machine-intelligence`. Papers with broader AI significance or real-world application framing for a mixed audience → `nature-machine-intelligence`. Papers with robotics integration and system-level demonstration → `science-robotics`. Fast-paced new results where archival depth is not yet possible → ML conference venues.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of Machine Learning Research
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the technical rigor, proof completeness, and reproducibility clear the JMLR bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <JMLR style file / page thresholds / track selection / code availability / proof completeness / prior-version policy / disclosures>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
