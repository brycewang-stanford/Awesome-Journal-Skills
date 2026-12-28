---
name: icdt-author-response
description: Use when responding to ICDT (International Conference on Database Theory) referees — principally the short rebuttal window that ICDT 2027 lists for its second submission cycle, where you supply the argument for each identified proof gap, plus the case of a first-cycle reject that reviewers invite to the second cycle, keeping the response anonymous and mapping every referee point to a concrete argument or change.
---

# ICDT Author Response

Write the response for a venue where the referees **checked your proofs**. ICDT's author-interaction
mechanism is a **short rebuttal**, and only where the cycle has one: the ICDT 2027 call lists a
window for Cycle 2 (3-7 November 2026) and none for Cycle 1; the ICDT 2026 call lists none. There is
**no revise-and-resubmit decision** in either call. So the rebuttal must *contain* the missing
argument, not promise it.

> Confirm the interaction model for the live cycle on the current call. The ICDT 2027 call and
> dates page do not state the length or form of a rebuttal, or whether a changed PDF is accepted (read
> 2026-12-27) — follow the instructions sent with the reviews.

The triage below also serves the one path back into the venue after a Cycle-1 reject: a Cycle-2
submission that the reviewers explicitly requested.

## Triage the referee points first

Sort every point by kind, because the fix differs:

| Point kind | Example | Response |
|---|---|---|
| Correctness gap | "The proof of Lemma 4 omits the cyclic case" | Give the missing case in the response; this is top priority |
| Missing bound | "Only the upper bound is proved" | Give the matching lower-bound argument or scope the claim honestly |
| Model ambiguity | "Is this data or combined complexity?" | State the model exactly; name the statement you will correct |
| Positioning | "How does this differ from [PODS year]?" | State the precise delta to the prior result (icdt-related-work) |
| Clarity | "Definition 2 is hard to parse" | Restate it in one or two sentences; commit to the rewrite |
| Genuine misreading | The referee misunderstood a quantifier | Correct it, point to the line, *and* commit to fixing the prose that allowed the misreading |

Correctness first, then bounds, then model, then clarity and positioning.

## Supply the argument, not a debate

- **Close the gap in the response itself**, then say where it will go: "The cyclic case of Lemma 4
  follows by [two-line argument]; it goes into Appendix A."
- **Prefer a proof over an opinion.** "The missing lower bound follows by reduction from [problem],
  as sketched here" beats "we believe the lower bound is not essential."
- **Where you decline a request, say why, technically.** "A matching lower bound would require
  resolving [open problem]; we instead scope the claim to [restricted class] (Theorem 3)." An
  explicit, reasoned decline is respected; a silent omission is not.
- **Never argue taste.** "We think the model is natural" moves nothing; a referee who found a gap
  wants it closed, not defended.

## Anonymity in the response (since 2024)

The regular track is anonymous through review, so the response text must not de-anonymize you:

- No author names, no "our prior work," no acknowledgments.
- Do not link an arXiv/full version that names you.
- Keep self-citations third-person (see `icdt-related-work`).

## A point-by-point skeleton for the rebuttal

```text
Summary: the answers that matter most (e.g., "the cyclic case of Lemma 4 is proved below; the
         matching lower bound follows by reduction; the measure is combined complexity").

R1.1 [correctness] "Lemma 4 omits the cyclic case."
     -> The cyclic case holds: <argument>. It goes into the proof of Lemma 4.
R1.2 [bound] "Only an upper bound is shown."
     -> A matching lower bound follows by reduction from <problem>: <sketch>.
R2.1 [model] "Data or combined complexity?"
     -> Combined complexity. Section 3 and the abstract will say so explicitly.
R2.2 [positioning] "Relation to [X, PODS year]?"
     -> Their result is the special case of bounded arity; this paper removes that restriction.
```

## The cross-cycle rule (do not misuse the response)

If your paper was **rejected** in Cycle 1, you **may not submit it to Cycle 2 unless the reviewers
explicitly requested it**, and a response cannot change that. If they did request it, close every
named gap in the paper before the Cycle-2 deadline. Otherwise reroute (`icdt-topic-selection`).

## Output format

```text
[Interaction type] rebuttal window / invited Cycle-2 submission / na (rejected)
[Point triage] correctness / bound / model / positioning / clarity, each -> concrete argument
[Changes committed] <list of paper edits with locations>
[Declines] <each declined request + technical reason>
[Anonymity] response non-identifying? yes/no
```
