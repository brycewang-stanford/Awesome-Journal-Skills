---
name: micro-camera-ready
description: Use when a MICRO paper is accepted and the camera-ready is due — the nine-week July-to-September window in the 2026 cycle, de-anonymization and acknowledgments restoration, keeping full author lists in references, integrating rebuttal promises, the optional post-AE artifact appendix, and IEEE/ACM publication logistics.
---

# MICRO Camera-Ready

For the 2026 cycle: notification July 7, camera-ready **September 11, 2026** — nine
weeks, with artifact evaluation (see `micro-artifact-evaluation`) running inside
the same span and the symposium following in Athens, Oct 31 – Nov 4. This skill
turns the acceptance email into a correct published record.

## The nine-week plan

| Weeks | Work |
|---|---|
| 1 | Re-read reviews cold; extract every fix promised in the rebuttal into a tracked worklist |
| 2–4 | Execute the worklist: new runs promised, clarified methodology text, corrected figures |
| 3–6 | Artifact evaluation submission and evaluator support (parallel track) |
| 7 | De-anonymization pass + acknowledgments + final reference audit |
| 8 | Publisher formatting, copyright/rights forms, metadata |
| 9 | Buffer; upload early — September 11 was also the 2026 author-registration deadline |

## De-anonymization is an additive diff, not a rewrite

Produce the camera-ready as a reviewed diff against the accepted PDF:

- Author block, affiliations, ORCIDs in.
- **Acknowledgments restored** — people, funding agencies, grant numbers were
  *required to be absent* at submission (2026 guidelines), so they are easy to
  forget permanently. Check the grant-numbers list with every PI.
- Self-citations rewritten from third person where it now reads awkwardly.
- Artifact links swapped from anonymized mirrors to the permanent public home —
  coordinated with AE badge requirements (archival repository for the Available
  badge; a GitHub URL alone does not qualify).
- Nothing else moves without a reason traceable to a review or the rebuttal log.
  Silent post-acceptance content changes are how camera-readies grow claims the PC
  never reviewed.

```bash
# guardrails on the final build
latexdiff accepted.tex camera.tex > diff.tex && pdflatex diff.tex   # human-review the delta
grep -n "et al" references.bib && echo "expand authors (banned at submission; keep full lists)"
grep -inE "anonym|under review|blind" camera.tex                    # stale scaffolding
pdftotext camera.pdf - | grep -iE "acknowledg" || echo "MISSING acknowledgments?"
```

Note the second line: MICRO's all-authors-no-"et al." reference rule is stated for
submissions, and the camera-ready page read on 2026-12-27 (still the 2025 text) does not repeat it. Keep the
full author lists anyway, including in references added at camera-ready.

## Page arithmetic changes

Camera-ready page allowances are set per edition. For 2026 the registration page
(`micro59/attend/register.php`, re-verified 2026-12-27) says authors are allowed
**up to 13 body pages in the proceedings, excluding references and an artifact
evaluation appendix**, and may buy **up to two additional non-reference pages at
€150 per page** during registration. The purchased pages come on top of the 13, so 15 is
the ceiling (the same sentence for MICRO 2025 meant 12 + 2). The 2026 AE page confirms the **two-page-max artifact
appendix at no charge** for papers passing AE. The `micro59/submit/cameraready.php`
link still served the 2025 text on 2026-12-27 (12 pages + 2 purchasable, ACM TAPS,
`acmart` `sigconf`) — use it only as the earlier pattern.
Budget the appendix content early from the AE package README rather than writing
it fresh in week 8.

## Publication and indexing facts worth knowing

- MICRO proceedings appear in **both** the ACM Digital Library and IEEE Xplore
  (the symposium is IEEE/ACM; e.g., the 58th's proceedings are in the ACM DL, the
  40th's in Xplore). Your DOI will be the citable anchor — put it in the artifact
  README when the publisher assigns it.
- AE badges (Artifacts Available / Evaluated — Functional / Results Reproduced, per
  the 2026 AE page) are
  printed on the paper and attached as ACM DL metadata — the camera-ready and the
  AE outcome must land together.
- Registration for publication: the 2026 site set an **Author Registration
  Deadline of September 11, 2026 (AoE)**, the same day as camera-ready. The
  2026 call says accepted papers "will be presented at the conference"; none of the
  2026 pages says whether that must be in person (read 2026-12-27) — check
  the next edition's attend pages before booking nothing or everything.

## Presentation pipeline (the deadline after the deadline)

Athens follows seven weeks after camera-ready. Start the talk while the paper is
still warm:

- **The talk is the four-beat argument at 4x compression** (see
  `micro-writing-style`): one characterization slide, one insight slide, the
  block diagram, the headline bar chart with the cost line on the same slide.
  Everything else is backup slides for Q&A.
- **Q&A at MICRO is methodology Q&A.** Prepare backup slides for: baseline
  config table, sensitivity sweep edges, the worst-regressing workload, and the
  iso-storage comparison. These four cover most questions actually asked.
- The MICRO 2026 program ran four parallel talk tracks with poster sessions in the
  breaks and listed no lightning session for papers (read 2026-12-27). Formats change per
  edition — assign an owner to watch the next program and presenter pages.

## Post-camera-ready checklist

- [ ] arXiv posting updated to the final text (respecting the publisher's policy).
- [ ] Artifact repository tagged `micro26-camera-ready`, badge requirements met.
- [ ] Talk and poster pipeline started — the Athens slot arrives fast after the
      September deadline.
- [ ] Consider IEEE Micro **Top Picks** submission when the call opens: it selects
      from the year's architecture conference papers, and MICRO papers are core
      candidates.

## Metadata that outlives the conference

The camera-ready fixes the paper's permanent search surface — worth ten deliberate
minutes:

- Title and abstract as submitted to the publisher become the ACM DL / IEEE
  Xplore record; typos here are forever.
- Author name forms and ORCIDs consistent with each author's prior record, or
  the bibliometric graph splits.
- Index terms/keywords chosen for the mechanism community's search habits
  (structure names, not application buzzwords).
- The artifact DOI and the paper DOI should cross-reference: paper's artifact
  statement cites the Zenodo DOI; the Zenodo record cites the paper DOI once
  assigned.

## Output format

```text
[Worklist] rebuttal promises: N total, N done, N dropped-with-reason
[Diff audit] camera vs accepted: additive-only confirmed / flagged changes listed
[Restored] authors / acks+grants / self-citations / permanent links: done each
[References] et-al scan clean incl. new entries: yes / no
[AE coupling] badge target · archival deposit done · appendix drafted: status
[Publisher] rights form / metadata / page allowance: done each (unstated items named)
[Logistics] registration & presentation rules verified on live page: yes / pending
```
