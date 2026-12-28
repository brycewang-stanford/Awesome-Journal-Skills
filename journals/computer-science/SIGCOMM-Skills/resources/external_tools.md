# External Tools - ACM SIGCOMM

Access date: 2026-07-09; SIGCOMM 2027 links re-verified 2026-12-27.

Use these surfaces after reopening the current SIGCOMM cycle pages. SIGCOMM restates its rules
every edition, and the single annual deadline means one stale date can cost a whole year.

## Official workflow

- SIGCOMM 2027 home: https://conferences.sigcomm.org/sigcomm/2027/
- SIGCOMM 2027 Call for Papers: https://conferences.sigcomm.org/sigcomm/2027/cfp/
- SIGCOMM 2027 submission instructions: https://conferences.sigcomm.org/sigcomm/2027/submission/
- SIGCOMM 2027 organizing committee: https://conferences.sigcomm.org/sigcomm/2027/organization/
- SIGCOMM 2027 LaTeX template (linked from the instructions): https://github.com/epfl-laser/sigcomm27-latex-template
- SIGCOMM 2027 HotCRP site (up, but submissions still closed on 2026-12-27): https://sigcomm27.hotcrp.com
- Camera-ready instructions (the 2027 page still shows the SIGCOMM 2026 proceedings text; do not use its date or format for 2027): https://conferences.sigcomm.org/sigcomm/2027/cameraready/
- SIGCOMM Call for Artifacts (latest published: 2025): https://conferences.sigcomm.org/sigcomm/2025/cf-artifacts/
- SIGCOMM 2026 pages (history): https://conferences.sigcomm.org/sigcomm/2026/ and https://sigcomm26.hotcrp.com/deadlines
- ACM SIGCOMM award pages: https://www.sigcomm.org/awards/acm-sigcomm-test-of-time-paper-award and https://www.sigcomm.org/awards/best-paper-award

## Author-side verification passes

Run these against the live pages before every SIGCOMM upload; each is a discrete check the generic
tooling cannot make for you.

- **Clock pass.** The SIGCOMM 2027 paper cutoff is February 2, 2027, AoE, hard. Confirm it on the
  HotCRP `/deadlines` page once submissions open, plus any registration step HotCRP adds, and never
  reuse a previous edition's conversion. Reread the CFP too: its text changed between November and
  December 2026, and it promises further details in January.
- **Format pass.** Check the 12-single-spaced-page pre-reference limit including figures and tables,
  the 200-word abstract, the "Paper #N, X pages body, Y pages total" author block, 10-point type and
  at most 55 lines per column, a PDF under 15 MB, `\documentclass[sigplan,review]{acmart}` or the official template, and that
  references plus optional appendices sit outside the cap. Over-length pre-reference content is not
  reviewed; run Banal before upload.
- **Blindness pass.** Verify the PDF, plots, dataset and repository links, acknowledgments, and
  metadata carry no author or institution identity; SIGCOMM double-blind covers self-citation phrasing
  and any linked artifact.
- **Track pass.** Decide research versus experience track honestly; an operational-deployment paper
  judged on research-novelty criteria, or the reverse, wastes a full year on the single deadline.
- **Status pass.** After decisions, classify the outcome (SIGCOMM 2027: shepherded minor revision
  into PACMNET / major revision with a journal-only option / reject; no author response period) and
  read the mechanism the CFP attaches to it before acting.

## Camera-ready and artifacts

- Shepherd approval, including that any appendix is necessary. SIGCOMM 2027 papers publish in PACMNET,
  and the 2027 final format, deadline and production route are not published; TAPS with PDF plus source
  was the SIGCOMM 2026 rule.
- Artifact-evaluation committee submission for ACM badges (the SIGCOMM 2025 call offered Artifacts
  Available and Artifacts Evaluated - Functional); public archive with a DOI for permanent retrieval.

## Do not infer

- Do not infer SIGCOMM 2027 decision dates, or its final format or deadline, from the 2026 cycle, nor SIGCOMM 2028
  anything from 2027.
- Do not assume the same page budget, track list, review model (2027 dropped the author
  response and moved to PACMNET), artifact badges, or
  camera-ready toolchain without reopening the current official pages.
- If official pages disagree, treat the newest CFP, HotCRP deadline page, or a direct chair
  communication as controlling, and record the conflict.
