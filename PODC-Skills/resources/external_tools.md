# External Tools - ACM PODC

Access date: 2026-07-09; PODC 2027 links and rules read 2026-12-27

Use these surfaces after reopening the current PODC cycle pages. PODC mechanics — the exact dates,
anonymity, page limits, the rebuttal, and the Brief Announcements limits — are decided per edition.
`podc.org` answers direct fetches; `dl.acm.org` refuses automated ones (cross-check dblp). Do not confuse this venue with
**PODS** (Principles of Database Systems) or with **DISC** (the EATCS distributed-computing
symposium); see the guards in [`official-source-map.md`](official-source-map.md).

## Official workflow

- PODC series hub: https://www.podc.org/
- PODC 2027 home (Reykjavik University, Jun 21-25, 2027): https://www.podc.org/podc2027/
- PODC 2027 call for papers: https://www.podc.org/podc2027/call-for-papers/
- PODC 2027 program committee: https://www.podc.org/podc2027/program-committee/
- PODC 2027 submission site: "To be announced" on 2026-12-27; reopen the call
- PODC 2026 home (Royal Holloway, Jul 6-10, 2026): https://www.podc.org/podc2026/
- PODC 2026 call for papers: https://www.podc.org/podc2026/call-for-papers/
- PODC 2026 program committee: https://www.podc.org/podc2026/program-committee/
- PODC 2026 submission site (HotCRP): https://podc26.hotcrp.com/
- Dijkstra Prize (joint PODC/DISC): https://www.podc.org/dijkstra/
- Doctoral Dissertation Award (joint PODC/DISC): https://www.podc.org/dissertation/
- Co-located SPAA 2026: https://spaa.acm.org/
- ACM Master (`acmart`) template: https://www.acm.org/publications/proceedings-template

## Cross-check surfaces (when the gateway blocks the primary page)

- dblp PODC proceedings series: https://dblp.org/db/conf/podc/ (accepted-paper and exemplar
  verification; match the venue string to a PODC edition, not DISC/SPAA/OPODIS).
- ACM DL PODC conference page: https://dl.acm.org/conference/podc (proceedings tables of contents).
- DMANET theory-announcements blog: the PODC call-for-papers postings mirror the official dates.
- wikicfp PODC entry and confsearch (deadline aggregation) for a quick cross-check of the cutoff.
- The PODC/DISC community feed (`@podc_disc@mathstodon.xyz`) for chair announcements.

## Author-side checks

- Submission-site profile, conflicts, coauthor list; the **abstract** step (2 Feb 2027) that precedes
  the full-paper deadline (8 Feb 2027); no author on more than five regular submissions.
- Single-column format (11-point, or `acmsmall,nonacm`); **at most 15 pages** excluding references; the
  importance and prior-work context are clear in the first couple of pages; full proofs are in the
  body or the appendix.
- **Author block and disclosure:** PODC 2027 is not anonymous, so all names and affiliations are on the
  paper; the AI disclosure section is at the end if AI use was substantive; every author accepts that
  the submission will be posted publicly.
- **Regular vs. Brief Announcement** decision: is the result complete-with-proof (regular) or an
  announcement / in-progress / published-elsewhere item (≤5-page Brief Announcement)?
- Proof appendix completeness and an explicit model box (network, timing, fault, cost measure)
  before the abstract's result statement.

## Do not infer

- Do not infer the review model: PODC 2026 was **lightweight double-blind**, PODC 2027 is **not
  anonymous** — do not carry either forward without reading the current call.
- Do not assume a rebuttal carries over: the 2026 call describes none, the 2027 call gives one to every
  reviewed submission (dates TBD).
- Do not assume the page-budget wording, the Brief Announcement limits, or any AI-disclosure policy
  carry over between editions.
- Do not import an artifact-evaluation / badge workflow: PODC has **no artifact track**. The
  "evaluation" of a PODC paper is the proof and the honesty of the model/assumptions.
- If pages disagree, treat the newest call for papers, the submission-site deadline, or a direct chair
  announcement as controlling, and record the conflict.
