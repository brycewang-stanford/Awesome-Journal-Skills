---
name: recsys-review-process
description: Use when explaining or planning around ACM RecSys peer review — the mutually-anonymous model with at least three PC members and a Senior PC overseer, the rebuttal phase, how the reproducibility-crisis culture shapes reviewer priorities, the offline-versus-online evaluation lens, and how acceptance leads to ACM Digital Library publication.
---

# RecSys Review Process

Use this to reason about review-stage strategy. Reopen the current Call for Contributions, the
committees page, and any reviewer guidelines before making process claims — mechanics are
cycle-specific.

## Process model

- RecSys review is **mutually anonymous** (double-blind). Each submission is read by **at least
  three PC members** and overseen by a **Senior PC member** who synthesizes the recommendation.
- After reviews there is an **author clarification period** (2027 Main Track: May 13–20; called the
  rebuttal in 2026) — one anonymous note of up to 500 characters, for factual errors and
  misconceptions only. New material or proposed revisions void it.
- New for 2027: **reciprocal reviewing**. Each submission designates one qualified co-author as a
  potential reviewer by the paper deadline (April 8, 2027); chairs may call on nominees depending on
  submission volume, so tell that co-author to keep April–June workable.
- Submissions are screened with text-similarity tools and possibly other computational analysis;
  the 2027 call says automated analysis is never the sole basis for a decision.
- Decisions arrive June 24, 2027. Chairs assign accepted papers to oral or poster; the call says the
  format does not reflect standing.
- The 2027 call names relevance, originality, rigor and impact on the field, plus replicability.
  In practice reviewers weigh recommendation novelty, evaluation validity, reproducibility, clarity, and
  relevance to the recommender community — not raw metric wins alone.
- The most useful reply is a decision-focused clarification that gives the Senior PC a clean
  rationale for acceptance or rejection.
- Accepted papers are published in the **ACM Digital Library**, so camera-ready compliance and
  metadata matter as much as the initial decision.

## Who reviews here, and what they distrust

- The pool is a **single-domain recommender community**: expect at least one reviewer who has
  internalized the field's reproducibility debate and will probe baseline tuning line by line.
- Because RecSys is topically tight, matches are close and an under-tuned comparison or a leaky
  split gets caught rather than skimmed past.
- Borderline offline-evaluation papers usually fall on one of three edges: baselines tuned less
  hard than the proposed method, a random split where a temporal one was needed, or an offline
  metric asserted to imply a deployment win with no bridge.

## Scoring leverage table

| Review dimension | What raises it | What sinks it |
|---|---|---|
| Recommendation novelty | A named user/item modeling or evaluation idea | An architecture swap with no recommendation-specific insight |
| Evaluation validity | Equal-budget baselines, temporal split, full-ranking metrics, variance | Untuned baselines, random split, sampled metrics reported as full |
| Deployment relevance | Off-policy estimate, simulator, or A/B result | "Offline nDCG rose, therefore users benefit" |
| Reproducibility | A runnable anonymous repository regenerating the tables | A promise to release code "upon acceptance" only |
| Clarity | One notation source, honest limitations | Buried assumptions; a random-split protocol left implicit |

## Stage-by-stage realism

- Initial reviews: triage by what the Senior PC would weigh, not by reviewer tone.
- Clarification: one week and 500 characters; a precise correction on the central evaluation
  misreading beats a line-by-line reply (see `recsys-author-response`).
- Decision: the Senior PC synthesizes; one unresolved evaluation-validity objection outweighs
  several resolved clarity complaints.
- Post-decision: ACM Digital Library publication means the rights form and metadata become the
  final gate.

## Vignette: reading a split decision

Two reviewers like the method; one flags that baselines were tuned only on defaults. At RecSys
that single objection is decisive because it maps onto the community's reproducibility anxiety —
so if the paper does report an equal-budget grid, the 500-character clarification should spend itself
on *that* misreading. If the baselines really were on defaults, no clarification can fix it.

## Output format

```text
[Current stage] submitted / reviews / clarification / decision / camera-ready
[Decision actors] <PC reviewers / Senior PC>
[Likely leverage] <novelty / evaluation validity / deployment relevance / reproducibility / clarity>
[Forbidden moves] <identity leak / new material or proposed revisions / unsupported deployment claims>
[Next response move] <one action>
```
