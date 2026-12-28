---
name: podc-workflow
description: Use when planning an ACM PODC campaign end to end — running the single annual cycle backward from the February deadline through the abstract step, non-anonymous review with a rebuttal, notification, camera-ready, and the arXiv full version — and coordinating the regular-paper-vs-Brief-Announcement decision along the way.
---

# PODC Workflow

Plan the year backward from the deadline. PODC runs a **single annual cycle** with a
straightforward accept/reject decision and **no journal-style revision round**, so unlike a
multi-cycle or major-revision venue, you get one shot per year — the leverage is all in what you
submit, not in a second read. Dates below are the PODC 2027 cycle
([call](https://www.podc.org/podc2027/call-for-papers/), read 2026-12-27); reopen the live call each
year.

## The PODC 2027 calendar (one cycle)

| Milestone | PODC 2027 (23:59 AoE) | PODC 2026, for planning only |
|---|---|---|
| Abstract | **2 February 2027** | 11 February 2026 |
| Full paper (regular or Brief Announcement) | **8 February 2027** | 16 February 2026 |
| Rebuttal | TBD | none described |
| Notification | TBD | 29 April 2026 |
| Camera-ready | not announced | 20 May 2026 |
| Conference | **21-25 June 2027**, Reykjavik University, Iceland | 6-10 July 2026, Egham |

The conference is about two weeks earlier than in 2026, so do not project the 2026 notification or
camera-ready dates onto 2027.

## Running the year backward

```text
[Jun 21-25]       present in person in Reykjavik; a paid registration by one author is required
[TBD]             camera-ready: compress to <=10 proceedings pages, ACM rights, public full version
[TBD]             notification
[TBD]             rebuttal, offered to every reviewed submission
[after Feb 8]     organizers post all submissions publicly
[Feb 8]           full-paper submission (regular or Brief Announcement), with author names
[Feb 2]           abstract
[Dec-Jan]         finish proofs; run podc-writing-style + podc-experiments; decide the track
[Sep-Nov]         prove the result; fix the model; run podc-topic-selection to confirm PODC vs DISC/SPAA
```

The scarce resource is **proof-closing time before early February**. A result that is "almost proved"
in January is a Brief Announcement in February, not a regular paper — plan the proof timeline, not
just the writing timeline.

## Where the leverage is (and is not)

- **Largest lever — the topic/abstract at registration.** A precise abstract and the right topic
  tags route your paper to reviewers who work in your model. A mismatched abstract sends a
  shared-memory paper to message-passing reviewers.
- **Second lever — the regular-vs-Brief-Announcement choice.** If the proof will not close by
  8 February, a Brief Announcement timestamps the result now and can leave a full paper for a
  later venue (check that venue's prior-publication rule); forcing an unfinished result into a regular paper spends the slot on a rejection.
- **No revision lever.** PODC gives accept/reject; there is no Major Revision to rescue a
  borderline paper. Everything that would have gone into a revision must be in the initial
  submission.
- **Rebuttal lever.** PODC 2027 offers one for every reviewed submission (dates TBD); see
  `podc-author-response`.
- **Submission cap.** Each person may be on at most five regular submissions.

## Coordinating neighboring venues

PODC 2026 was co-located with SPAA 2026; the PODC 2027 call names no co-located conference. If your
result straddles distributed and parallel computing, decide the target *before* the February deadline
(SPAA and PODC have separate submission processes and committees) using `podc-topic-selection`.

## The full-version / arXiv track (parallel to the whole cycle)

- You may post the full version (with all proofs) on **arXiv** at any time — before, during, or after
  review. PODC does not treat a preprint as dual submission.
- PODC 2027 encourages posting on arXiv and will itself make all submissions public soon after the
  deadline, so the submitted text must be ready for public reading.
- After acceptance, the arXiv full version is where the proofs the 10 proceedings pages cannot hold
  actually live; keep it in sync with the camera-ready.

## Common calendar mistakes

- **Missing the abstract deadline** (2 Feb) and discovering it on 8 Feb.
- **Treating notification as the finish line** — camera-ready has its own ACM rights and compression
  work; block time for it.
- **Assuming a revision round exists** — it does not; budget the proof to be *done* at submission.
- **Projecting last year's dates** — the deadlines, anonymity, and page limits are
  decided per edition.

## Output format

```text
[Cycle] PODC <year>; key dates (registration / submission / notification / camera-ready / conference)
[Track plan] regular paper / brief announcement, with the proof-completion date that justifies it
[Backward plan] milestone -> owner -> date, from conference back to today
[Leverage] topic/abstract routing; track choice; rebuttal
[arXiv] full-version posting plan; coauthor consent to public posting
[Risks] proof not closing by Feb; missed registration; wrong sibling venue
```
