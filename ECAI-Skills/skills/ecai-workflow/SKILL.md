---
name: ecai-workflow
description: Use to plan an ECAI campaign end to end — run the single-round year backward from the paper deadline through the abstract/registration step, Phase 1 cut, author-response window, notification, and the open-access camera-ready, on the ECAI 2027 (Athens) calendar, with IJCAI-ECAI 2026 kept as history.
---

# ECAI Workflow

Plan the ECAI year **backward from the paper deadline**, because ECAI is a **single-round** process
with a **two-deadline** front (abstract, then paper) and **no revision round** to catch a gap later.
First confirm which regime the edition is in — it changes the calendar owner, the template, and whether
PAIS is available:

- **ECAI 2027 (live):** standalone, Athens, 2-7 October 2027, with PAIS; its own template and rules.
  Publisher and licence not announced yet.
- **IJCAI-ECAI 2026 (past):** joint with IJCAI in Bremen; IJCAI process, template and proceedings.

## The ECAI 2027 calendar (23:59 AoE; ecai2027.org, checked 2026-12-27)

```text
Submission site opens .......... 14 February 2027
Abstract + final author list ... 26 April 2027
Full paper ..................... 30 April 2027           <- anonymized PDF
Phase 1 notification ........... 11 June 2027            <- rejects here get no author response
Author response ................ 26-30 June 2027
Final notification ............. 16 July 2027            <- accept / reject (no revision round)
Camera-ready ................... 27 August 2027
Registration ................... opens 2 July; early rate until 10 August 2027
Conference ..................... 2-7 October 2027, Athens (main conference 4-7 Oct)
```

These replace the dates the site showed earlier (paper 14 April, phase 1 on 15 May, rebuttal
15-18 June, notification 15 July 2027). PAIS 2027 shares the abstract, paper and final
notification dates. A main-track paper that is not accepted can go, with its reviews, to an ECAI
workshop by 21 July 2027, but only to workshops that opt in to the Review Transfer Option.

For the shape of the previous, joint edition (IJCAI-ECAI 2026): abstract 12 January, paper
19 January, summary-reject 4 March, author response 7-10 April, notification 29 April 2026.

## Backward plan from the paper deadline

- **Deadline − 12 weeks:** decide **ECAI vs IJCAI/AAAI** and **main track vs PAIS**
  (`ecai-topic-selection`). Routing before writing is the highest-leverage move, because the 7-page
  budget and the venue's breadth shape the paper.
- **− 10 weeks:** lock the contribution and the **evidence type** (proof vs experiment) per claim
  shape (`ecai-experiments`); name threats/assumptions now — you cannot add them in a later round.
- **− 8 weeks:** draft the body to the **first-page arc** and the 7-page budget
  (`ecai-writing-style`); start the anonymized supplement (`ecai-reproducibility`).
- **− 4 weeks:** finish full proofs / complete experiments with seeds and spread; write delta-first
  related work (`ecai-related-work`).
- **− 2 weeks:** internal review; run the **double-blind sweep** and the **body/supplement split**
  (`ecai-supplementary`).
- **Abstract deadline (26 April 2027):** register title/abstract/keywords with the *real* text. The
  author list is final after this, so settle authorship and ORCIDs first.
- **Paper deadline (30 April 2027, only four days later):** run `ecai-submission` end to end on the
  final PDF, supplement, template, and submission limit. Plan for the PDF to be essentially done
  when the abstract is registered.

## After submission

- **Phase 1 (to 11 June 2027):** at least two reviews; a paper without sufficiently positive ones can
  be rejected here with no response. Your nominated reciprocal reviewer must deliver on time, or
  your own paper is at risk.
- **Rebuttal window:** `ecai-author-response` — one short, precise, double-blind reply; fix factual
  misreadings and supply asked-for numbers; promise only minor camera-ready edits.
- **Notification:**
  - **Accept** → `ecai-camera-ready` (de-anonymize, correct template and announced publisher, open-access
    forms, DOI/citation, register to present) and make the supplement a permanent open release
    (`ecai-artifact-evaluation`).
  - **Reject** → revise substantively and reroute (AAAI/IJCAI/specialist venue) or aim at the next
    ECAI; there is no appeal that reopens the decision (`ecai-review-process`).

## Parallel tracks to run early

- **Reproducibility is not a last-minute task.** Seeds, cached outputs, and full proofs must be
  produced *as you do the work*; they cannot be retrofitted at the deadline (`ecai-reproducibility`).
- **PAIS decision is a fork, not an afterthought.** A deployed-application paper aimed at PAIS
  leads with real-world impact, is reviewed single-blind and has its own call — decide before the
  abstract deadline.
- **Submission limit** (ECAI 2027: 5 per person as co-author, 3 as lead author) — coordinate across your group early so you do
  not have to withdraw a paper at the deadline.

## Milestone checklist

```text
[ ] Edition rules read from the live call (ECAI 2027: standalone, own template)
[ ] Track chosen: main track vs PAIS
[ ] Evidence type set per claim (proof vs experiment); threats/assumptions named
[ ] Body drafted to 7-page arc; supplement started and anonymized
[ ] Author list and ORCIDs final, reciprocal reviewer agreed, before the abstract deadline
[ ] Abstract registered by the earlier deadline
[ ] Double-blind sweep + body/supplement split done before paper upload
[ ] Rebuttal plan ready for the response window
[ ] Camera-ready path (template/publisher/forms/DOI/registration) mapped
```

## Reverify each cycle

Regime (standalone vs joint), all dates and AoE cutoffs, the submission limit, the ethics/AI policy,
and the camera-ready production instructions — none are stable across editions.
