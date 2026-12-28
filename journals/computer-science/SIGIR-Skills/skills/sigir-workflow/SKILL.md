---
name: sigir-workflow
description: Use when planning a SIGIR project calendar — backward-planning from the January-pattern abstract/paper deadlines to the July conference, sequencing evidence freeze, significance testing, and anonymization, coordinating multi-track decisions, and wiring the SIGIR/ECIR/CIKM/WSDM/SIGIR-AP fallback calendar into one pipeline.
---

# SIGIR Workflow

SIGIR is an annual single-cycle venue with a distinctive rhythm: recent editions
put the full-paper deadline in mid-January (2025: abstract Jan 16, paper Jan 23;
**SIGIR 2027: abstract January 14, paper January 21, 2027 AoE**, verified on
sigir2027.org 2026-12-27), notification in early spring (April 5, 2027), camera-ready
and author registration in late April (April 30, 2027), and the conference in July
(SIGIR 2027: July 19-24, San Jose, California; 2026: July 20-24, Melbourne). Industry
shares the full-paper dates; most other tracks stagger two to four weeks behind. Plan backward from the dates
you verify, and treat every date in this file as a pattern anchor, not a promise.

SIGIR is a conference run by ACM SIGIR (the special interest group): there is no
standing editor-in-chief — program leadership rotates per edition — and no
submission fee is mentioned in the SIGIR 2027 calls. Costs arrive as registration and travel, plus an ACM article processing charge
after acceptance: none if the author's institution is in ACM Open, otherwise payable unless waived
(SIGIR 2027 policies page; it states no amount, and ACM's 2027 conference rate is $500 for ACM/SIG
members, $750 for others).

## The annual shape

| Phase (pattern) | Months (recent cycles) | Owner's job |
|---|---|---|
| Track decision + scoping | Aug-Oct | Pick full/short/resource/repro target; freeze claim |
| Evidence build | Oct-Dec | Collections, baselines, runs, ablations |
| Writing + audits | Dec-Jan | Style, related-work, submission audits |
| Abstract → paper deadlines | mid-Jan | Metadata frozen a week early; PDF last |
| Review window | Feb-Mar | Response prep if a channel opens; next-venue scouting |
| Notification → camera-ready | Mar-Apr | TAPS pipeline, artifacts public |
| Conference | Jul | Presentation, community work |

## SIGIR 2027 dates by track (23:59 AoE, checked 2026-12-27)

| Track | Abstract | Submission | Notification |
|---|---|---|---|
| Full | Jan 14 | Jan 21 | Apr 5 |
| Industry (SIRIP) | Jan 14 (papers) | Jan 21 (papers, presentations, panels) | Apr 5 |
| Workshop proposals | — | Jan 15 | Feb 15 |
| Perspectives | Jan 28 | Feb 4 | Apr 12 |
| Short | Jan 30 | Feb 4 | Apr 19 |
| Resources; Reproducibility and Replicability; Demonstrations; Low Resource Environments | Feb 4 | Feb 11 | Apr 5 |
| Tutorial proposals; Doctoral Colloquium | — | Feb 25 | Apr 5 |

Camera-ready is April 30, 2027, except Short (**May 14**) and workshop summaries (April 29). Author
registration is April 30 even for short papers.

## Backward plan from the paper deadline

| Weeks out | Milestone for a ranking/retrieval paper |
|---|---|
| 10+ | Claim frozen; collection lineup chosen against the claim's scope |
| 8 | Baselines reproduced at current strength, tuning protocol logged |
| 6 | Main results stable across seeds; ablation matrix running |
| 4 | Full draft in `sigconf`; significance script wired to run files; missing OpenReview profiles requested (approval can take two weeks) |
| 3 | Internal mock review by an evaluation-minded reader |
| 2 | Repository mirror anonymized; PAPER_MAP written |
| 1 | Submission audit (`sigir-submission`); PC nominee confirmed; buffer |
| 0 | Abstract by its deadline, PDF by its deadline, both AoE |

The two-stage deadline is a real gate: the abstract registers title, authors, and
track, and late abstracts close the door regardless of PDF readiness. Freeze the
author list before the abstract — SIGIR 2027 allows no later change, camera-ready included.

## Multi-track coordination

Groups often have several irons: a full paper, a short paper from a side finding, a
resource from the data work. SIGIR's cross-track double-submission ban makes this a
planning problem, not just an ethics one:

- Assign each *contribution* to exactly one track before the abstract deadline.
- Stagger risk: if the full paper is rejected, which parts return as a short paper
  or resource paper next cycle? Write the modular repo accordingly.
- Short (Jan 30 / Feb 4) and Resources (Feb 4 / Feb 11) close after full papers but **before** the
  April 5 full-paper decision, so they cannot catch a rejected full paper in the same year. Use them for
  contributions that were never in the full paper.
- One person can be the reviewer nominee on at most two full papers (ten reviews): a group with several
  submissions must line up several qualified nominees.

## The fallback calendar

IR has a dense venue ring, so a SIGIR reject waits weeks, not a year:

```text
Typical resubmission ring (verify each venue's current dates):
SIGIR (Jan deadline, Jul conf)
  -> CIKM     (~May/Jun deadline, Nov conf)   broader IR+KM+DB scope
  -> SIGIR-AP (~Jul deadline, Dec conf)       regional; has advertised an R&R route
  -> WSDM     (~Aug deadline, Feb/Mar conf)   web search + data mining angle
  -> ECIR     (~Sep/Oct deadline, Mar/Apr conf) European IR, full+repro tracks
  -> back to SIGIR (Jan)
Journal exits: TOIS / TOIS-adjacent for work that outgrew 9 pages.
```

Each hop costs a re-framing pass, not just a re-upload: CIKM wants the knowledge/
data-management angle sharpened, WSDM the web/user-data angle, ECIR welcomes
reproducibility framing. Budget one week per hop for venue-fit revision.

## Ownership map

Deadline collapses at SIGIR are usually ownership failures, not effort failures.
Assign by name, once, in the scoping phase:

| Deliverable | Single owner's duty |
|---|---|
| Run files + significance script | One person regenerates every table end-to-end |
| Baseline tuning log | Proves symmetry claims during review |
| Anonymization sweep | Names, logs, leaderboards, metadata, repo history |
| OpenReview profiles (all authors, DBLP linked) + reviewer nominee | Abstract-deadline gate: author list frozen, profiles complete, qualified nominee agreed in advance (at most two nominations per person) |
| Camera-ready/TAPS | Starts the week of notification, not the week of the deadline |

Shared ownership of the anonymization sweep is the classic failure: everyone
assumes someone else checked the PDF metadata.

## Failure modes by phase

- **Claim still moving at week 6** → the collection lineup no longer matches the
  claim; scope-narrow now rather than during reviews.
- **Baselines start in week 4** → tuning symmetry becomes unprovable; this is the
  most-cited fatal review at this venue.
- **Anonymization at week 0** → leaderboard rows, repo history, and system names
  leak under deadline pressure (see `sigir-submission`).
- **Response window opens and nobody owns run files** → coordinate-based replies
  become impossible; archive the exact submitted PDF + runs at upload time.
- **Camera-ready collides with teaching/travel in April** → TAPS proofs get
  rubber-stamped; schedule the proof check like a review, not a formality.

## Output format

```text
[Current phase] scoping / evidence / writing / submitted / responding / camera-ready
[Verified dates] <each from the live Important Dates page, with URL + check date>
[Backward plan] next three milestones with owners
[Track map] contribution -> track, cross-track conflicts: none / <list>
[Fallback route] <next two venues with verified deadlines>
[Risk register] <top risk from the failure-mode list>
```
