---
name: sigmetrics-author-response
description: Use when responding to ACM SIGMETRICS reviews, above all a Resubmit decision, where the revision goes to one of the next three deadlines, is treated as a new submission, and may get different reviewers, so every concern must be resolved in the paper itself; also covers the change ledger, shepherding replies after an accept, and anonymity.
---

# SIGMETRICS Author Response

Use this after SIGMETRICS reviews are released. The SIGMETRICS 2026 and 2027 calls describe **no
rebuttal and no response letter**. What they offer is a **Resubmit** outcome: the 12-month ban is
waived, and a revision may go to **one of the next three deadlines**, where it is **treated the same
as a new submission and may be reviewed by a different set of reviewers**. So the response that
counts is the **revised paper itself**. Keep a change ledger for your own discipline, and send a
letter only if the submission site or the PC asks for one.

## Triage

- Answer what affects the decision: model rigor, proof correctness, assumption validity, the
  soundness and fairness of empirical/simulation evidence, novelty, and reproducibility.
- Use evidence that already exists or that the revision will concretely add — a completed proof
  case, a new simulation, a validated assumption — never a vague promise.
- Correct factual misreadings first; a reviewer who misread a lemma or a plot is often persuadable.
- Preserve **double-anonymity** in anything that circulates before decision (the Operational
  Systems Track may name the deploying organization or system, never the authors).

## The change ledger for a Resubmit (the distinctive SIGMETRICS move)

Turn the first-round reviews into a **change ledger** and close every item **in the paper**. A new
reviewer will not have your earlier exchange, so each fix must be visible without it:

```text
[R1.1] Reviewer concern (quoted briefly): "prove the bound holds for the heavy-tailed case"
       -> Action: DONE  | added Thm. 1 case (b) and its proof in §3.2 (App. B for the full derivation)
       -> Where: §3.2, Appendix B; simulator run in artifact/sim/heavy_tail.ipynb validates it
[R2.1] Reviewer concern: "validate the M/G/1 assumption against a real workload"
       -> Action: DONE  | added §5.1 fitting the service-time distribution to the trace; QQ-plot Fig. 6
[R2.2] Reviewer concern: "compare against the size-aware optimal, not only the default"
       -> Action: DONE  | added the SRPT-style baseline, tuned with an equal budget (Table 2)
[R3.1] Reviewer concern: "discuss estimation error in fetch size"
       -> Action: DONE  | §6 quantifies degradation under estimation error and bounds it
```

Two rules follow from "treated as a new submission": **close the whole list**, because an original
reviewer may still see it, and **re-read the paper as a stranger would**, because a new reviewer can
raise objections nobody raised before. Do not refer to "the previous submission" in the paper.

## Choosing the resubmission deadline

- You may target **one of the next three deadlines**, including ones in the next conference year — pick
  a later one if the fix needs a real proof or a new measurement campaign.
- Submitting the same work elsewhere before withdrawing it from the SIGMETRICS process is a
  simultaneous-submission violation.
- The revision must meet the current call's rules in full (reviewer nomination, AI-use disclosure,
  reproducibility declaration), not the rules of the round it came from.

## Reviewer pushback patterns

| Pushback | What it signals | SIGMETRICS-ready response |
|---|---|---|
| "The proof omits a case / an assumption is unstated" | Rigor/correctness doubt | Add the case or state the assumption explicitly; give the full derivation in an appendix |
| "The model assumption is unrealistic" | Construct validity of the model | Fit the assumption to a real workload/trace; quantify the gap and bound its effect |
| "The baseline is not the right/optimal one" | Fairness of the comparison | Add the strongest baseline (e.g. size-aware optimal), tuned with an equal, documented budget |
| "Simulation and analysis are not shown to agree" | Validation gap | Overlay the analytic curve on simulated measurements with confidence intervals |
| "Not reproducible" | Open-science gap | Ship the seeded simulator, trace-processing scripts, and analysis notebooks |

## After an Accept with Shepherding

Every accepted paper is shepherded. Answer the shepherd point by point; the shepherd must approve the
camera-ready before it is uploaded to ACM, and unauthorized changes after approval are not allowed.

## Anonymity (easy to slip)

- Refer to your own prior work in the third person, as in the paper.
- Describe artifact changes without linking to an identity-revealing repository; use the anonymized
  location.
- Do not thank a named collaborator or funder in anything that circulates before decision.

## Calibration

- Respond to the criterion the reviewer actually raised, not the one you would rather defend.
- The revised paper carries the argument; any letter only maps the list.
- Whether the site accepts a cover note with a resubmission is not stated in the call; ask the TPC
  chairs rather than assuming.

## Output format

```text
[Turn] resubmission / shepherding reply
[Resubmission deadline] which of the next three deadlines, and why
[Priority issue] <reviewer concern>
[Decision dimension] rigor / proof / assumption validity / evidence / novelty / reproducibility
[Change ledger] <concern -> DONE/JUSTIFIED-INFEASIBLE + where in paper/appendix/artifact>
[List-closure check] every concern resolved in the paper itself? yes/no
[Fresh-reader check] does the paper stand alone for a new reviewer? yes/no
[Anonymity check] <no identity leak: passed/issues>
```
