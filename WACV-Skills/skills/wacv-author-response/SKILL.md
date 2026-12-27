---
name: wacv-author-response
description: Use when responding to WACV reviews, covering the Revise-and-Resubmit package (revised paper plus the required one-page rebuttal that explains the changes), the absence of any author response before the Round 1 decision or for new Round 2 papers, how to triage three reviews for the area chair, what the rebuttal can and cannot contain, and keeping the response double-blind.
---

# WACV Author Response

WACV has **one author-response instrument, and it travels with a revision**. Round 1 reviews
and decisions arrive together, so there is no window to argue before the recommendation is
set. Facts are the WACV 2027 cycle as read on 2026-12-27; reopen the current Author Guidelines
and the rebuttal template in the author kit before drafting.

## Know what you may send

| Situation | What you send | Constraint |
|---|---|---|
| R1 decision = Revise and Resubmit | **Revised paper + one-page rebuttal** (both listed as required), optional revised supplement | Kit's rebuttal template, one page including references and figures, anonymous, no links at all |
| R1 decision = Accept | Nothing | Go to camera-ready |
| R1 decision = Reject | Nothing this cycle | Resubmitting it to Round 2 as a new paper is a desk rejection |
| New Round 2 submission | *(none)* | The area chairs decide on the reviews directly |

One passage of the 2027 guidelines says authors "may optionally submit a rebuttal", while the
list of what a revised submission "should include" marks it required. Send it. A separate
confidential comment to the area chair is possible, in exceptional circumstances only.

The revised package goes back to the **same reviewers and area chairs**. In 2027 the authors had
from August 7 to August 28 to produce it, so the revision takes nearly all of the effort and
the page only has to make it easy to verify.

## The revision comes first

This is where WACV papers are actually won. Read the R1 reviews as a **revision
specification**, then:

- Enumerate each reviewer-requested change and map it to a concrete edit (new experiment,
  rewritten claim, added baseline, clarified assumption).
- Make exactly those changes in the paper, and keep the **artifact and supplement in sync**
  with the revised claims (see `wacv-artifact-evaluation`, `wacv-supplementary`).
- Keep the author list unchanged; nobody can be added or removed between rounds.
- Re-register the paper for Round 2 if the current Dates page asks for it, as 2027's did.

## The one-page rebuttal

The kit describes its job: address the reviewer concerns and highlight the changes made since
the original submission. Treat it as a single skimmable page for the **area chair**, who must
reconcile three reviews. Order it by decision impact, not by reviewer number:

1. **The single biggest shared concern first**, with the change that closes it and where it is in
   the revised paper.
2. **Factual corrections.** If an objection rests on a misread ("no ablation of component X" when
   Table 3 is exactly that), correct it in one line with the pointer.
3. **Calibrated concessions.** Concede what is true and say how the claim was scoped; a page that
   disputes everything reads as defensive to the AC.

A page that overruns, or has altered margins, is not reviewed.

```text
[AC summary line] The core objection (R2/R3): "X under condition C" — closed by new Sec. 4.3.
1. CORE: R1/R3 doubt robustness under C. Added Tab. 4: metric held within m over 3 seeds.
2. FACTUAL: R2 says no matched-baseline comparison. See Tab. 3 (same budget); caption clarified.
3. CONCEDE: R3 is right that the claim was too broad; abstract and Sec. 1 now scope it to S.
Change list: <request -> section/table in the revised paper>
```

## Anonymity holds throughout

The revised paper, supplement and rebuttal are all double-blind. Do not name your institution or
prior work in the first person, and put no link in the rebuttal: even anonymous links to code or
videos are ruled out. A response that leaks identity can undo the review it was meant to win.

## Reverify each cycle

- Whether the rebuttal still accompanies the revision, and its length and template.
- Whether revised papers must be re-registered, and by when.
- Whether rejected Round 1 papers are still barred from Round 2.

## Output format

```text
[Decision received] R1 Accept / Revise & Resubmit / Reject / R2 final
[Response allowed] revised paper + one-page rebuttal / none
[AC-facing summary] <one line naming the decisive objection and the change that closes it>
[Change map] each requested change → edit made and location: <mapping>
[Factual corrections] <list with pointers>
[Concessions/scoping] <what you concede>
[Anonymity] clean, no links: yes/no
```
