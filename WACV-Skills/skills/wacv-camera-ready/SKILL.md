---
name: wacv-camera-ready
description: Use when preparing a WACV camera-ready after acceptance, covering de-anonymization, IEEE Xplore plus CVF open-access dual publication, IEEE copyright and PDF checks, the dataset and code release obligation, per-paper registration, and preparing the winter-conference talk or poster once a paper clears Round 1 or Round 2.
---

# WACV Camera-Ready

Use this once a paper is accepted — at Round 1 outright or after the Round 2 decision — to
turn the reviewed submission into the version of record. WACV publishes **dually** (CVF open
access and IEEE Xplore), so camera-ready has both a CVF and an IEEE side. Facts are the WACV
2027 cycle as read on 2026-12-27 (camera-ready for both rounds was due November 2, 2026);
confirm the deadline, page allowance, and forms on the current Author Guidelines.

## From reviewed PDF to version of record

| Step | What changes | Watch for |
|---|---|---|
| De-anonymize | Add author names, affiliations, acknowledgements, funding | Do not also re-break a claim reviewers accepted |
| Incorporate final edits | Fold in required revision changes, fix typos | The 2027 kit gives eight pages excluding references, and the author guidelines state no extra one (read 2026-12-28); follow the acceptance packet |
| Add real links | Project page, code repo, dataset now permitted | These were banned at review — add them only now |
| IEEE + CVF forms | IEEE copyright, PDF validation, metadata | A signed IEEE copyright release is required; no authors may be added or removed |
| Registration | One in-person-rate author registration per paper ($550 per extra paper in 2027), even if you attend virtually | Unrecorded by November 17, 2026, the paper was left out of the proceedings |

## De-anonymize carefully

The camera-ready is the first time author identity, acknowledgements, funding, and real
repository links are allowed. Add them — but do not use the de-anonymization pass to quietly
strengthen a claim the reviewers accepted in weaker form; the accepted content is what was
reviewed. Restore only identity and the links that review forbade.

## Dual publication: CVF open access + IEEE Xplore

```text
Where a WACV paper lands after camera-ready:
  CVF open access (openaccess.thecvf.com) → the accepted version, free, with a watermark
  IEEE Xplore                             → the version of record (indexed, citable)
Both come from the same camera-ready package; the 2027 kit says "no extra page charges" and no
article-processing charge is mentioned; the cost is registration. Cite the IEEE/CVF WACV proceedings, not an arXiv id.
```

## Honor the release obligation

If a dataset or code was claimed as a contribution, the camera-ready is when it must be
genuinely available: public repository, stated license, and (for datasets) any consent or
collection basis documented. Turn the anonymous review artifact into the public release (see
`wacv-artifact-evaluation`), and make sure the paper's links point to it.

## Prepare the winter presentation

WACV is a **winter conference** (WACV 2027: January 4-8, Hilton Orlando Lake Buena Vista). Once
accepted, prepare the assigned format — poster or talk — and plan for the venue and travel.
Papers with nobody presenting in person are removed from the proceedings unless the authors
justify the absence ahead of time. CVF posts the papers two weeks before the conference, which is
also the latest public-disclosure date for patent purposes.
WACV 2027 also required a 4-minute video (uploaded to YouTube and linked), a full poster image and a
thumbnail for every main-conference paper, oral or poster, by December 22, 2026; posters are
48 x 24 inches, landscape.
Because applications work is judged visually, a poster or talk that shows the system working
under its real constraint lands better than one that only reports a table.

## Reverify each cycle

- The camera-ready deadline and whether an extra page over the 8-page body is granted.
- The exact IEEE copyright / PDF validation steps and CVF metadata fields.
- Per-paper registration and in-person vs virtual presentation obligations.
- The dataset/code public-availability deadline.

## Output format

```text
[De-anonymized] names/affil/acks/funding added; claims unchanged: yes/no
[Links] real repo/project/dataset links added (were banned at review): yes/no
[Forms] IEEE copyright + PDF validation + CVF metadata complete: yes/no
[Release] dataset/code public with license by the obligation: yes/no
[Registration] at least one author registered per paper: yes/no
[Presentation] winter talk/poster prepared for the real-constraint story: yes/no
```
