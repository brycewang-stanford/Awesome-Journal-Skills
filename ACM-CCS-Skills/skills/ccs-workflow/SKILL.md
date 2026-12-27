---
name: ccs-workflow
description: Use when planning an ACM CCS project timeline across the two HotCRP review cycles, from venue fit through abstract registration, full-paper upload, rebuttal, notification, revision, artifact evaluation, ACM camera-ready, and in-person presentation, with backward-planning offsets and the security big-four deadline-hopping calendar.
---

# CCS Workflow

Use this as the project-management skill for a CCS submission. CCS is a conference, not a
journal: it has no editor-in-chief. Since 2026 ACM publishes the proceedings open access, so
authors outside ACM Open institutions may pay an APC (the CCS call gives no amount;
EuroSys 2027 quotes ACM's 2027 rate as USD 500 ACM/SIG members, 750 non-members; 2026 was 250 / 350). The rotating leadership is the per-edition General
Chairs and Program Chairs (CCS 2027: General Chairs Meikang Qiu, Brendan Saltaformaggio and Saman
Zonouz; Program Chairs Lorenzo Cavallaro and Zhiqiang Lin, confirmed 2026-12-27 on the
organizing-committee page). Check every date below against the current call and work backward.

## The dual-deadline cycle

CCS runs two review cycles per year into one conference. A paper enters one cycle only; work
rejected in the first cycle may not be resubmitted (even revised) to the second cycle of the
same year. Pick the cycle from readiness, not hope — a thin first-cycle submission burns the
year at this venue.

CCS 2027 (Atlanta, USA, October 11-15, 2027), as posted on 2026-12-27; submission deadlines are
11:59 PM AoE (the call gives no hour for the rebuttal or camera-ready):

| Milestone | First cycle | Second cycle |
|---|---|---|
| Abstract registration | Jan 11, 2027 | Apr 12, 2027 |
| Full paper | Jan 15, 2027 | Apr 19, 2027 |
| Online artifacts | Jan 18, 2027 | Apr 22, 2027 |
| Early rejection (R0 and R1) | Mar 3, 2027 | Jun 2, 2027 |
| Rebuttal | Mar 15-22, 2027 | Jun 21-28, 2027 |
| Notification | Apr 14, 2027 | Jul 14, 2027 |
| Camera-ready | Jul 5, 2027 | Aug 8, 2027 |

The site's news log still describes the posted call as a draft to be finalized, so reopen
https://www.sigsac.org/ccs/CCS2027/cfp.html before each deadline. CCS 2026 (The Hague, November
2026) is closed; its dates (Cycle A paper Jan 14, Cycle B paper Apr 29, 2026) are history only.

## Milestones

- Venue fit: confirm the contribution is a broad security result for the SIGSAC PC.
- Evidence lock: freeze threat model, attack/defense implementation, adaptive evaluation,
  measurement validation, and the ethics/disclosure posture.
- Abstract registration: mandatory definitive title, abstract, author list with affiliations, and
  track in HotCRP before the abstract deadline, all frozen afterwards (CCS 2027), plus every
  author's ORCID iD. No paper without a registered abstract.
- Full-paper deadline: upload the anonymized 12-page ACM sigconf PDF plus appendices
  (including the mandatory Open Science appendix), with anonymous artifact URLs entered on HotCRP
  by the deadline and their content live within 3 days. Every author must also acknowledge the
  submission terms by this deadline (CCS 2027).
- R0 triage: new in CCS 2027; clearly immature papers are rejected without a full review cycle.
- Rebuttal window: respond to reviews in the author-response period (8 calendar days in 2027).
- Notification: accept, minor revision (revise within the cycle), or reject.
- Artifact evaluation: submit artifacts after acceptance for ACM badges if you opt in.
- Camera-ready and registration: ACM proceedings version of at most 15 pages in total (CCS 2027),
  then in-person presentation.

## Backward plan from the full-paper deadline

| Weeks out (heuristic) | Attack-plus-defense milestone |
|---|---|
| 10+ | Threat model frozen, attack primitive working end to end |
| 8 | Defense implemented; adaptive attacker designed against it |
| 6 | Measurement or evaluation runs complete, environment logged |
| 4 | Ethics and responsible-disclosure section drafted, disclosure initiated |
| 3 | Full draft in ACM sigconf two-column format |
| 2 | Internal red-team read by an adversarial-minded colleague |
| 1 | Author list and ORCID iDs final, abstract registered; anonymity sweep, Open Science and ethics appendices |
| 0 | Full paper in HotCRP, then artifacts within the 3-day grace period |

The abstract deadline falls 4 days before the full paper in the first CCS 2027 cycle and 7 days
before it in the second. Anchor every offset to the current cycle, never to a past calendar.

## Big-four deadline-hopping

CCS, IEEE S&P, USENIX Security, and NDSS run rolling multi-cycle deadlines, so a paper
rejected in one can often be reworked into the next open venue within weeks. Keep a live map:
a first-cycle CCS reject in March or April can target USENIX Security or the next NDSS cycle rather than
waiting a year. Never resubmit unchanged — reviewers rotate across all four venues.

## Coordination notes

- Assign one owner for the ethics/disclosure section and another for the anonymity sweep;
  shared ownership is how both slip.
- Archive the exact submitted PDF and appendices, since rebuttal replies must quote them.

## Output format

```text
[Current stage] idea / building / writing / abstract / submission / rebuttal / accepted / artifact
[Cycle] first / second and next official deadline (date + source, or unknown)
[Critical path] <three tasks that determine readiness>
[Risk register] <threat-model / anonymity / ethics / evidence / artifact / presentation>
[Owner map] <task -> person or role>
```
