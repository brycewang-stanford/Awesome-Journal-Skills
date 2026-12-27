# External Tools - UAI

Access date: 2026-12-27 (UAI 2027 pages)

Open the current-cycle UAI pages before using any workflow below; every cap, date, and
form in this pack is a 2027 snapshot unless it is labelled 2026. If the live pages and this pack disagree, the
live pages win.

## Official workflow surfaces

- AUAI (organizing association): https://www.auai.org/
- UAI 2027 conference site: https://www.auai.org/uai2027/
- UAI 2027 Call for Papers: https://www.auai.org/uai2027/call_for_papers
- UAI 2027 submission instructions: https://www.auai.org/uai2027/submission_instructions
- UAI 2027 important dates: https://www.auai.org/uai2027/important_dates
- UAI 2027 LaTeX template: https://www.auai.org/uai2027/public/formatting/uai2027-template.zip
- UAI 2027 conflicts of interest: https://www.auai.org/uai2027/conflict_of_interest
- UAI 2027 code of conduct: https://www.auai.org/uai2027/code_of_conduct
- UAI 2027 OpenReview group: https://openreview.net/group?id=auai.org/UAI/2027
- Not posted for 2027 yet, so the 2026 pages are the latest: reviewer/AC instructions
  https://www.auai.org/uai2026/instructions_for_reviewers_and_area_chairs , camera-ready
  https://www.auai.org/uai2026/camera-ready_instructions , registration
  https://www.auai.org/uai2026/registration
- PMLR proceedings index: https://proceedings.mlr.press/
- UAI mailing list (official announcements): https://groups.google.com/g/uai-list

## Author-side verification passes

Run these against the live pages, in this order, before upload:

1. **Calendar pass** — submission window, response window, notification, camera-ready,
   conference dates; all AoE unless stated otherwise.
2. **Format pass** — current template version, main-part page cap, appendix placement
   (in-PDF for 2027), PDF size cap, supplement ZIP cap.
3. **Anonymity pass** — third-person self-reference, acknowledgement/grant removal,
   link policy, plus metadata scrubbing of PDF and ZIP.
4. **Policy pass** — dual submission, mandatory AI-use statement before the References,
   reciprocal-reviewer nomination, at most 10 papers per author, any checklist added since.
5. **Post-acceptance pass** — camera-ready instructions, PMLR forms, registration and
   presentation requirements, poster specs.

## Useful non-official tooling

- `pdfinfo` / `pdftotext` (poppler) for metadata and leak scans of the single PDF.
- `git archive` for building clean, history-free supplement ZIPs.
- OpenReview profile pages for conflict hygiene across the author list.
- The shared ML-conference reproducibility kit in this repository (see
  `code/README.md`) for artifact smoke checks.

## Do not infer

- Do not project the 2027 dates, the 8-page/20 MB/50 MB caps, or the in-PDF-appendix
  rule onto any other year; the PDF cap, the AI-use rule and the reviewing obligation all
  changed between 2026 and 2027.
- Do not assume UAI keeps AISTATS-style rules or vice versa merely because both publish
  in PMLR; their supplement handling and calendars already differed in 2026.
- Do not assume the absence of an abstract deadline, checklist, or submission fee persists;
  none is posted for 2027 as of 2026-12-28 (recheck each new cycle).
- When official pages conflict, prefer the newest dated announcement, then the
  OpenReview group's own instructions, then direct chair communication — and record the
  conflict in your notes.
