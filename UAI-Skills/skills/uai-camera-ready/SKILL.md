---
name: uai-camera-ready
description: Use when converting an accepted UAI paper into its PMLR proceedings version, covering de-anonymization, final formatting against the UAI template, metadata for the PMLR volume, restoring public code and data links, poster and spotlight preparation for the conference, and sequencing work back from the camera-ready deadline.
---

# UAI Camera Ready

Use this after the acceptance email. For UAI 2027, notification is June 1 and
camera-ready files are due July 8, 2027, ahead of the August 16–20 conference in Toronto —
roughly five weeks that also contain registration, travel, and poster production. The 2027
camera-ready instructions are not posted yet (checked 2026-12-27). The
2026 ones (re-verified 2026-11-23) allowed up to 9 pages of content
plus unlimited references and appendices in the same file, required
`\documentclass[accepted]{uai2026}`, and asked for the final PDF, a LaTeX source ZIP and
a signed PMLR license agreement on OpenReview. Reopen the current camera-ready
instructions on the UAI site before starting; these mechanics are settled per cycle.

## Where the paper is going

Accepted UAI papers are published as a volume of the Proceedings of Machine Learning
Research. The series is open access, and no author-side publication fee is stated on the UAI or
PMLR pages; registration is the cost to plan for. Recent anchors, useful for citing prior UAI work correctly
and for knowing what your own entry will look like: UAI 2021 = PMLR v161, 2022 = v180,
2023 = v216, 2024 = v244, 2025 = v286, 2026 = v337. The 2027 volume number is assigned by
PMLR; look it up once the volume page exists.

```bibtex
@inproceedings{deshpande24a,
  title     = {Calibrated and Conformal Propensity Scores for Causal Effect Estimation},
  author    = {Deshpande, Shachi and Kuleshov, Volodymyr},
  booktitle = {Proceedings of the Fortieth Conference on Uncertainty in Artificial Intelligence},
  series    = {Proceedings of Machine Learning Research},
  volume    = {244},
  pages     = {1083--1111},
  year      = {2024},
  publisher = {PMLR}
}
```

Use this shape (verified against the PMLR v244 metadata) as the model for your own
eventual entry and for citing UAI papers in the camera-ready bibliography.

## De-anonymization pass

Reverse every anonymity measure deliberately rather than by memory:

- Restore the author block, affiliations, and correct ordering; cross-check against the
  OpenReview author list, which feeds proceedings metadata.
- Rewrite third-person self-references back to natural phrasing where it helps clarity.
- Reinstate acknowledgements and grant numbers that the submission rules forced out.
- Keep the AI-use statement and make sure it is still true after the final edits; the 2027
  template lists it as mandatory back matter, after Acknowledgements and before References.
- Replace the anonymized supplementary archive with a public, versioned repository link;
  the CFP's strong encouragement of code and data release is easiest to honor now, when
  no anonymity constraint remains.
- Re-run metadata checks in reverse: the PDF should now carry the true title and authors.

## Reconciling with the review record

- Implement every change you committed to during the author-response phase; area chairs
  occasionally check, and co-authors always remember differently.
- Fold in reviewer-requested clarifications that fit without altering claims. Camera-ready
  is for sharpening accepted content, not for smuggling in new results.
- Keep a one-page changelog mapping each commitment to the section where it landed —
  useful internally and if chairs ask.

## Production checklist

| Item | Failure it prevents |
|---|---|
| Current-cycle UAI template, final (non-anonymous) mode | Volume-wide formatting mismatch flagged by proceedings editors |
| Title/abstract identical across PDF, OpenReview, and PMLR forms | Broken indexing and citation splits |
| Every appendix referenced from the main text still resolves | Dangling "see App. D" after camera-ready edits |
| Figures regenerated from final code | Plot-vs-table divergence in the archival version |
| Signed PMLR license agreement (2026) plus LaTeX source ZIP | Publication held back on paperwork |
| Repository tagged with a release matching the paper | "Code link rots by conference week" failure |

## Presentation obligations

For 2027 the call states that all accepted papers are presented in poster sessions
and spotlight presentations, physically or remotely, with selected papers receiving
longer slots. Practical consequences:

- Prepare a poster and a short spotlight talk as the default; treat a longer oral as a
  bonus you learn about later.
- At least one author of each accepted paper must register (2027 rule). The 2027 call keeps
  the physically-or-remotely wording, but no 2027 registration page is up; in 2026
  online-only registration counted and fees ran EUR 200–650. Reconfirm the category a
  remote presenter needs.
- Build the poster from the paper's inference story — the model, the assumption set, the
  guarantee or diagnostic, one decisive experiment — rather than shrinking eight pages
  onto A0.

## Small print that bites in July

- Toronto (2027) puts Canadian entry documents on the critical path for many authors — check
  requirements and start the invitation-letter process the week of notification.
- The July 8 deadline falls in summer-holiday season; confirm your
  co-authors' availability for the forms-and-proofread window before assuming it.
- Poster printing on-site versus shipping is a real decision at international venues;
  decide two weeks out, not on arrival.

## Sequence from acceptance to the conference

1. Week 1: changelog from review commitments; assign owners.
2. Weeks 2–3: text edits, restored identities, regenerated figures.
3. Week 4: public repository release, tagged and linked from the paper.
4. Weeks 5–6: PMLR forms and metadata; internal proofread of the merged PDF.
5. Before the deadline: upload, then re-download and cold-read the archived file.
6. Remaining weeks: registration, visa/travel if attending in person, poster print,
   spotlight rehearsal.

## Metadata consistency sweep

PMLR entries are generated from structured metadata, so one inconsistency propagates
to Google Scholar, DBLP, and every future citation. Sweep these pairs:

- [ ] PDF title ↔ OpenReview title ↔ PMLR form title (including math in titles,
      which PMLR renders from LaTeX — check the escaped form).
- [ ] Author name spellings and diacritics ↔ each author's canonical publishing name;
      a dropped accent forks a Scholar profile.
- [ ] Author list and order in the PDF ↔ the OpenReview record. Both were final at the
      submission deadline (UAI 2027); acceptance does not reopen them.
- [ ] Abstract in the form ↔ abstract in the PDF after final edits.
- [ ] Repository URL in the paper ↔ the tagged release, not the moving main branch.
- [ ] BibTeX self-entry drafted for your own website ↔ the volume's eventual format
      (model it on the verified entry above).

## Output format

```text
[Camera-ready state] not started / in edits / forms pending / uploaded
[Deadline distance] <days to current official camera-ready date>
[Commitment coverage] <review promises implemented / total>
[Public artifacts] repo tagged? data linked? license chosen?
[Presentation prep] poster / spotlight / long-talk status
```
