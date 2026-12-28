---
name: eccv-camera-ready
description: Use when preparing an accepted ECCV paper for Springer LNCS publication — the enlarged final page budget, Springer author kit and licensing, the June 30 AoE camera-ready cutoff in 2026, registration as a publication condition, ECVA open-access mirroring about four weeks before the conference, and arXiv synchronization.
---

# ECCV Camera Ready

Use this after an ECCV acceptance. Unlike its CVF-published siblings, ECCV's
version of record is a **Springer LNCS book series**, with a free mirror on
the **ECVA papers portal (ecva.net)** — two publication targets with different
mechanics, plus your own arXiv copy as a third. In 2026, decisions arrived
June 17 and the camera-ready deadline was extended to **June 30, AoE** — a
thirteen-day sprint.

## The three publication surfaces

| Surface | Who controls it | What to check |
|---|---|---|
| Springer LNCS proceedings | Springer, via the ECCV author kit | Final page budget, licence/copyright form, source archive requirements |
| ECVA open-access mirror | ECVA (ecva.net/papers.php) | Appears no earlier than ~4 weeks before the conference; PDF + supplement listed with the Springer DOI |
| arXiv v2+ | You | Update to the accepted text after checking Springer's self-archiving terms for LNCS |

ECCV 2024's record shows the scale of the machine you are feeding: LNCS
volumes 15059–15147 carried 2,387 papers. Metadata errors (author order,
affiliation spelling, title casing) propagate into a printed book series and
its DOIs — fix them in the source, not in a later erratum.

## Page budget and rewrite pass

- ECCV 2026 allowed **15 pages excluding cited references** (and at least 6) —
  one page more than the submission, on the same counting basis. The organizers
  asked for acknowledgements on page 15, so do not plan the whole page for text.
- Spend the gained room in priority order: (1) rebuttal promises made to
  reviewers, (2) acknowledgements and funding, (3) camera-ready-only
  clarifications ACs asked for. Do not add claims nobody reviewed.
- De-anonymization is a rewrite, not a find-and-replace: restore first-person
  self-citations, insert the real code URL where the anonymous text said "will
  be released", and delete the anonymity scaffolding sentences.

## Springer-specific mechanics

- Publication in the proceedings required every paper to be covered by a **full
  registration of a listed author** (not student, not virtual; one covers up to
  two papers; by July 17 in 2026) and a compliant camera-ready before the
  deadline. An author or authorized delegate is expected to present in person;
  unattended papers might be removed from the proceedings.
- Springer's Meteor system takes **one upload only**: a single PDF plus source
  files (LaTeX or Word) that match it exactly, with supplementary material in a
  `Supplementary_Material` folder. The Licence-to-Publish is signed online there.
- Authors cannot be added or removed, and the title changes only if the review
  process asked for it. Papers may be screened again for AI-generated content,
  plagiarism and hallucinated references, even after acceptance.
- A Datasets/Benchmarks paper must include a stable public URL to the data by
  this deadline or be removed from the proceedings.
- ORCID, affiliation, and email fields feed SpringerLink's indexed metadata;
  have every co-author confirm their own entry.

## Rebuttal-promise ledger

```text
For each promise made in the one-page rebuttal:
  [P1] "clarify training schedule in Sec 4.1"  -> done in v_final? yes/no
  [P2] "add failure cases to supplement"       -> done? yes/no
  [P3] "cite reviewer-suggested prior work"    -> done + discussed? yes/no
Unkept promises are visible to the same reviewers at the poster in Malmö.
```

## June-to-September sequencing (2026 anchors)

1. **June 17–30**: camera-ready text, Springer forms, registration, metadata.
2. **July**: public code/model release while the paper is fresh
   (`eccv-artifact-evaluation`), arXiv update, project page.
3. **~Mid-August**: ECVA/Springer open-access copies surface (~4 weeks before
   the conference) — verify your PDF and supplement render correctly.
4. **September 8–12, Malmö**: poster/talk, workshops on the 8th–9th; Schengen
   visa and travel booked well before August.

## Output format

```text
[Camera-ready state] compliant / blocked / at-risk
[Springer package] <PDF + source + licence form + metadata status>
[Promise ledger] <rebuttal promise -> kept / dropped-with-reason>
[Open-access check] <ECVA mirror + arXiv version plan>
[Registration + Malmö logistics] <who registers, who presents, visa state>
```
