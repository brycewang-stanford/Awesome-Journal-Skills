---
name: recsys-author-response
description: Use when drafting an ACM RecSys rebuttal or author clarification during the author-response window, covering the 500-character factual correction RecSys allows, anonymity, anchoring answers to submitted evidence and the anonymous repository, the recurring objections about untuned baselines, leakage, and offline-online gaps, and Senior-PC-focused clarification.
---

# RecSys Author Response

Use this after RecSys reviews are released. RecSys 2027 calls the phase the **author clarification
period: May 13–20, 2027** (AoE). Authors may submit one short **anonymous clarification of up to 500
characters** that points out factual errors or misconceptions in the reviews. It **cannot introduce
new material or proposed revisions**; clarifications that do so are not considered in the
discussion (2027 Main Track call, read 2026-12-27; the 2026 rebuttal had the same cap and purpose).
Further instructions arrive with the reviews, so reopen them before drafting. 500 characters is
about three sentences in total, not per reviewer: the correction plus its evidence anchor.

## Triage

- Answer concerns that move the decision: correctness, recommendation novelty, evaluation
  validity, reproducibility, and fit.
- Use **already-submitted** evidence — paper sections, tables, ablations, the appendix, and the
  anonymous repository. The rebuttal clarifies; it does not add a new experiment the reviewers
  cannot see.
- Keep the reply anonymous: no institution, platform, deployed-system name, or repository owner.
- Correct factual misreadings only. A requested comparison or tuning detail belongs here only when
  the review wrongly says the paper lacks it.
- Do not concede with a promised fix: a proposed revision puts the whole clarification at risk.
- Do not paste new result tables the reviewers had no chance to vet; point to what exists.

## Drafting pattern

1. State the decision-critical correction in the first line.
2. Point to the exact submitted evidence (table, figure, appendix section, repository path).
3. Explain the recommendation consequence — what it means for the ranking claim or deployment.
4. Stop. Do not add a promised camera-ready change, and count characters including spaces.

## Recommender-reviewer pushback patterns

| Pushback | What it signals | RecSys-ready fix |
|---|---|---|
| "Were the baselines tuned as hard as your method?" | The reviewer read the 2019 reproducibility literature | Point to the equal-budget tuning grid in the appendix and the per-baseline selected settings; never wave it off as "standard config" |
| "This is a random split on sequential data" | Suspected temporal leakage | Confirm the temporal/leave-one-last protocol and where it is stated; if the split really was random, there is no factual error to correct |
| "Offline nDCG gains may not deploy" | The offline-online gap objection | Anchor to the off-policy estimate, the simulator, or an A/B result; if the paper already scopes the claim to offline, quote where |
| "Metrics look sampled, not full-ranking" | Sampled-metric distortion suspected | State whether ranking is over the full item set and the cutoff, citing where the paper says so; do not add a new number |
| "Missing the obvious matrix-factorization baseline" | A weak-comparison gap | Anchor to the appendix comparison if it exists; otherwise spend the characters elsewhere |

## Response micro-example

Reviewer claim: the baselines were left on default settings, so the Recall@20 gain is not credible.
The submission says otherwise, so this is a factual error. Clarification (218 characters):

> R2 states that baselines used default settings. This is a misreading: Appendix C lists the shared
> grid, the equal trial budget, and the selected values for every baseline. All Table 1 results use
> those tuned baselines.

## Clarification calibration

- One or two decision-critical corrections are all 500 characters hold; pick the misreading the
  Senior PC most needs corrected.
- Submit by May 20, 2027 AoE; the window is one week.
- If the reviews contain no factual error, a clarification is optional; do not fill it with thanks
  or promises.
- Mechanics vary by cycle; recheck the instructions sent with the reviews.

## Output format

```text
[Priority issue] <reviewer concern>
[Decision dimension] correctness / novelty / evaluation validity / reproducibility / fit
[Draft clarification] <anonymous text, character count <= 500>
[Evidence anchor] <table / figure / appendix / repository path>
[Forbidden content removed] <identity leaks, new material, proposed revisions, unsupported claims>
```
