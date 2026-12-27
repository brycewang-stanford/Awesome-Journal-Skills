---
name: icra-submission
description: Use when auditing an ICRA paper for upload — PaperPlaza account and metadata, the 8-page total limit including references, IEEE two-column template compliance, the double-anonymous rule, AI-use disclosure, video-attachment specs (180 s, 20 MB), dual-submission conflicts with RA-L, and return-without-review triggers.
---

# ICRA Submission

Final-gate audit for a direct ICRA conference submission on PaperPlaza
(`ras.papercept.net`), the RAS submission system used across ICRA, IROS, and RA-L.
Everything here is anchored to the ICRA 2027 call (re-read 2026-12-27), whose
submission is closed. ICRA 2028 is set for Rio de Janeiro, May 15-19, 2028, but its call
is not published (checked 2026-12-28); the numbers move, so open the current year's "call for papers" page before trusting any of them.

## Hard limits (ICRA 2027 values — reverify each year)

| Check | 2027 rule | Consequence if violated |
|---|---|---|
| Page count at submission | 8 pages for the complete paper: text, figures, tables, acknowledgment, **and references** | Returned without review |
| Format | IEEE two-column conference template (RAS PaperPlaza support page templates), PDF only | Compliance failure at upload |
| Anonymity | Double-anonymous: no authors/affiliations in the PDF; full author list entered in PaperPlaza metadata | May be desk rejected |
| AI-generated content | Text, figures, images, or code made with AI disclosed in the acknowledgments section: system, sections, manner of use | Disqualification, no registration refund |
| Keywords | At least three from the RAS list | Weak routing |
| Video attachment | ≤ 180 seconds, ≤ 20 MB, one of mpeg/mp4/mpg, height ≥ 480, ≥ 20 fps | Rejected by the upload form |
| Video timing | Only inside the posted windows (2027 cycle: Aug 5–Sep 9 and Sep 18–22, 2026) | No video on record, no late path |
| Deadline | Sep 16, 2026, 23:59 **PST** (not AoE; extended by one day) | Closed portal |

The Pacific-time detail is a live trap: authors calibrated to AoE deadlines at ML
conferences lose up to five hours.

## The anonymity rules

Through ICRA 2025, review was single-blind — author names printed on page one.
ICRA 2026 switched to double-anonymous, and ICRA 2027 keeps it, under the RAS
rules for the double-anonymous review process. Concretely:

- Strip the author block, affiliations, and identifying acknowledgements/grant
  numbers from the PDF; keep the full, final author list in PaperPlaza metadata
  (it cannot be extended casually later — treat the metadata list as binding).
- Rewrite platform tells: "our previously developed XYZ-Arm [12]" becomes "the
  arm introduced in [12]". A unique robot may appear in pictures and video, but
  RAS asks you to hide its individual name unless it is widespread (Nao, Spot).
- Blur or crop lab-identifying scenery in figures *and in the video attachment* —
  posters on the wall, safety vests with logos, institute door signs — and blur
  people's faces.
- Anonymize linked material: a GitHub URL with a lab organization name is an
  identity leak. Use an anonymized mirror or omit the link at submission.
- An arXiv preprint is allowed; reviewers are told not to search for it.
- Thank people and funders only after acceptance. An AI-use disclosure is the one
  thing the call places in the acknowledgments; keep it free of names. RAS also asks
  that an AI-generated illustration name the tool and the prompt in its caption.

## PaperPlaza mechanics worth knowing in advance

- Every author needs a PaperPlaza PIN; collecting PINs from six co-authors on
  deadline night is a known time sink — do it the week the site opens.
- The system runs its own PDF compliance test (fonts embedded, page size, page
  count); a failing PDF can be re-uploaded until the deadline, so test early.
- Keywords/session topics are chosen from a fixed RAS taxonomy and steer which
  Associate Editor sees the paper — the call asks for at least three; pick the
  closest, not the broadest.
- The submission confirmation email is the only receipt; archive it.

## PDF craft the compliance checker enforces

- Fonts must be embedded — the usual failures are figures exported from
  MATLAB/matplotlib with Type 3 or missing fonts; regenerate with embedded
  TrueType/Type 1 before deadline week.
- US Letter page size per the IEEE template is the safe choice; PaperPlaza accepts
  A4 for review, but the final version follows the conference page size.
- Vector figures where possible: reviewers zoom into plots of contact forces
  and trajectories, and rasterized 300-dpi exports turn to mush at 400%.
- Keep the final PDF a sane size — a 60 MB paper full of uncompressed photos
  strains the system and the reviewers' patience even where no hard cap bites.

## Dual-submission and the RA-L boundary

The same manuscript may not be simultaneously under review at ICRA and anywhere
else — including RA-L, arXiv exempted (a preprint is allowed). Workshop papers may be
extended unless they have a DOI. The clean patterns:

- ICRA reject in January → revise → RA-L in February. Legal and common.
- IROS reject → ICRA in the **IROS–ICRA transfer** category, with an anonymized
  Author Response File that includes the IROS reviews (`icra-author-response`).
- RA-L accept in autumn → transfer within the posted window for conference
  presentation. Legal; this is the designed pathway.
- Same PDF to ICRA (September) and RA-L (October) "to hedge": dual submission,
  discoverable trivially since both run on PaperPlaza infrastructure with
  overlapping editorial boards.

## Metadata fields that outlive the deadline

Three PaperPlaza fields have consequences authors rarely anticipate:

- **Author list**: feeds the eventual IEEE Xplore record; a co-author omitted
  "to add later" creates an authorship dispute vector, not a placeholder.
- **Keywords**: route the paper to an Editor's area and its reviewer pool —
  effectively the only reviewer-selection influence authors get (see
  `icra-review-process`).
- **Abstract**: printed in the program and reviewer-bidding views; a stale
  abstract that diverges from the PDF makes bidding reviewers feel misled.

## Return-without-review triage

```text
severity ▲
  │ 9th page of any kind .............. certain return, no repair after deadline
  │ author names on page 1 (2026+) .... administrative reject
  │ template swapped for ML style ..... compliance flag, likely return
  │ AI-generated content with no
  │   disclosure in acknowledgments .... disqualification risk — add it now
  │ video 200 s / 25 MB ............... attachment refused; trim or re-encode
  │ acknowledgements naming the grant
  │   and PI .......................... anonymity leak; delete for review
  ▼ metadata abstract ≠ PDF abstract ... sloppiness signal to the AE; sync them
```

## Pre-upload sequence (final 48 hours)

1. Regenerate the PDF from a clean clone of the paper repo; confirm the IEEE
   template class file is untouched.
2. Run the page check: the whole PDF, bibliography included, is at most 8 pages.
3. Anonymity sweep: PDF metadata (`pdfinfo`), acknowledgements, self-citations,
   figure backgrounds, video frames, embedded links.
4. Play the video attachment start to finish on a machine without the lab
   codecs; verify duration, size, and that captions carry no names.
5. Enter/verify PaperPlaza metadata: authors, keywords, abstract synced to PDF.
6. Upload paper and video; pass the compliance check; archive the confirmation.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue icra-skills   # from a clone of the AJS repository
```

It reports, with a location for each finding:

- this venue's machine-readable limits, review mode and required statements, when the venue has a
  rules block (`--list-venues`);
- citations ↔ references;
- table and figure numbering, cross-references and standard-error notes;
- abstract numbers traced to the tables;
- placeholders and tracked changes.

With the Research Toolkit pack installed, `rt-submission-readiness` runs the same check as stage 0
of the full pre-submission pipeline (scorecard → referee panel → polish → cover letter). Anything
it lists as *not checked* still needs the manual items below.

## Output format

```text
[ICRA upload verdict] go / fix-first / no-go
[Page audit] total <n>/8, references included
[AI disclosure] in acknowledgments / not needed
[Anonymity audit] pass / leaks: <list>
[Video audit] <s>s / <MB>MB / format / window date ok?
[Metadata audit] authors final? keywords chosen? abstract synced?
[Dual-submission] clear / conflict: <venue>
[Deadline math] <local time> vs 23:59 Pacific = <hours remaining>
```
