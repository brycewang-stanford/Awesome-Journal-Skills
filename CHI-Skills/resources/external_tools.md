# External Tools - CHI

Access date: 2026-07-08; CHI 2027 papers, review-process, and publication-ready pages re-read 2026-12-28

Everything in this pack is a snapshot of the CHI 2027 cycle (with CHI 2026 outcome
data as the historical anchor). Open the live pages below before acting on any date,
threshold, or form; where the live pages disagree with this pack, the live pages win.

## Official workflow surfaces

- CHI 2027 conference site: https://chi2027.acm.org/
- CHI 2027 Papers call: https://chi2027.acm.org/authors/papers/
- CHI 2027 Papers review process: https://chi2027.acm.org/papers-review-process/
- CHI 2027 reviewer matching (descriptors replace subcommittees):
  https://chi2027.acm.org/authors/papers/identifying-reviewers-for-your-paper/
- CHI 2027 guides: Guide to a Successful Submission, Contributions to CHI, the
  Anonymization Policy, CHI Publication Formats, and the publication-ready author
  instructions (all under https://chi2027.acm.org/)
- Previous cycle (anchor data and outcome reports): https://chi2026.acm.org/
- Next cycle (announced, no call yet at the 2026-12-28 check): https://chi2028.acm.org/
- CHI Steering Committee (standing policies, incl. the ADR rubric):
  https://chi.acm.org/
- SIGCHI author guides (accessibility, videos):
  https://sigchi.org/resources/guides-for-authors/
- PCS — Precision Conference Solutions (submission system):
  https://new.precisionconference.com/
- ACM TAPS workflow and `acmart` documentation: https://www.acm.org/publications/taps/
- ACM open-access policy: https://www.acm.org/publications/openaccess
- ACM Digital Library (proceedings, exemplar verification): https://dl.acm.org/

## Author-side verification passes

Run in this order against the live pages before each milestone:

1. **Calendar pass** — submission-site opening, the September deadline, resubmission
   and notification dates, TAPS / publication-ready / registration deadlines; note
   each date's timezone wording on the live page.
2. **Length-and-format pass** — current word-count wording (encouraged range,
   short-paper line, desk-reject threshold), the single-column template version, and
   any new required sections or statements in the template.
3. **Reviewer-matching pass** — the current cycle's descriptor vocabulary (CHI 2027
   replaced subcommittees with descriptors) or, if a later cycle restores them, the
   subcommittee list; re-run the fit test in `chi-topic-selection` if it changed.
   Confirm the Review Responsibility Policy slots and ORCID/DBLP fields too.
4. **Anonymity-and-policy pass** — anonymization wording (including supplemental
   materials and external links), dual-submission rules, and any AI-use disclosure
   fields added to PCS since this snapshot.
5. **Media pass** — video figure and caption requirements, PCS upload caps and
   formats, video-preview specs for the publication-ready package.
6. **Post-acceptance pass** — TAPS instructions, accessibility requirements
   (alt text fields in PCS), e-rights and open-access arrangements, registration
   and presentation rules.

## Useful non-official tooling

- `texcount` for word counts against the length norms; `latexdiff` for the
  tracked-changes resubmission.
- `pdfinfo` / `pdftotext` (poppler) for metadata and identity-leak sweeps.
- `ffmpeg` / `ffprobe` for video-figure encoding, caption muxing, and QA.
- For double-blind sharing: [Anonymous GitHub](https://anonymous.4open.science/) for code
  (redacts the terms you list in text files; PDFs and images pass unchanged) and
  [Figshare private links](https://info.figshare.com/user-guide/how-to-use-private-links/)
  for data and materials (author metadata removed; clean the files yourself).
- OSF: anonymized view-only links still work for registrations (embargo them during
  review). No new OSF projects since 2026-11-16; existing ones become read-only after
  2027-02-19 and get no new anonymous links from then
  (https://www.cos.io/osf-changes, read 2026-12-28).
- The shared ML-conference reproducibility kit in this repository (see
  `code/README.md`) for smoke-checking anonymous artifact packages.

## Do not infer

- Do not project the 2027 dates or the 2026 word-count wording onto later cycles;
  CHI has changed review structure, desk-reject criteria, and length policy
  repeatedly in recent years.
- Do not assume ML-conference conventions apply: CHI has no OpenReview, no separate
  supplement deadline, no short rebuttal text box, and no described artifact-badge
  process (the publication-ready page only says supplements inform ACM badging).
- Do not assume the previous cycle's reviewer-routing scheme survives into the current
  one (CHI 2026 subcommittees → CHI 2027 descriptors).
- If official surfaces disagree (conference site vs SIGCHI guide vs PCS form), treat
  the newest statement from that cycle's chairs as controlling, and record the
  conflict in your submission notes.
