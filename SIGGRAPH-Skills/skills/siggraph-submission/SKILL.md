---
name: siggraph-submission
description: Use when auditing an ACM SIGGRAPH / SIGGRAPH Asia Technical Papers submission for Linklings readiness, covering the form-then-paper-then-upload deadlines, the acmart (>=2.21) format, the single track with 9-page Conference eligibility (SIGGRAPH 2027), the mandatory review commitment, the representative image and supplemental video, and desk-risk triage before the UTC cutoff.
---

# SIGGRAPH Submission

Run this audit before you finalize on the SIGGRAPH **Linklings** site. Every SIGGRAPH
Technical Papers submission is first considered as a **journal article in ACM Transactions on
Graphics (TOG)** with a conference presentation slot, so the package is judged to a journal bar
while moving on a conference clock. Every number below was read from the **SIGGRAPH 2027** technical-papers call,
anonymity policy and submissions FAQ (re-verified directly on 2026-12-27; see
`resources/official-source-map.md`); treat them as a one-cycle snapshot and reopen the live call
first. SIGGRAPH runs **two cycles a year** — SIGGRAPH (deadline ~January) and SIGGRAPH Asia
(deadline ~May) — so confirm which one you are targeting. The SIGGRAPH Asia 2027 call is not out;
the last published Asia rules (2026) are the older dual-track, 7-page model described at the end of
the format section.

## The three deadlines (22:00 UTC/GMT, not AoE)

SIGGRAPH separates the **submission form**, the **paper** and the **upload of checksummed files**, and
all three are absolute:

- **Submission form** takes title, abstract, topic areas, and the *complete* co-author list
  (SIGGRAPH 2027: **21 January 2027, 22:00 UTC/GMT**). After this the author list can no longer be
  edited and no new submissions can be created — a missed form deadline means no paper exists.
- **Paper deadline** takes the paper PDF (or an MD5 checksum of it), the representative image and
  all supplemental materials (SIGGRAPH 2027: **28 January 2027, 22:00 UTC/GMT**). At some point that
  day the system accepts checksums only.
- **Upload and conflicts deadline** one day later accepts only files matching the registered MD5
  checksums (SIGGRAPH 2027: **29 January 2027, 22:00 UTC/GMT**). By then **every** co-author must have
  entered conflicts and expertise keywords **and confirmed the commitment to review** for each
  submission ("Linklings - My submissions"). One missing field rejects the paper, without exception.
  The call's deadline widget prints "Submissions Form & Conflicts" on 21 January, so enter conflicts by
  then to be safe.
- SIGGRAPH Asia uses the same stages (2026: form 5 May, paper 12 May, upload 13 May, 23:59 AoE; 2027
  dates not published as of 2026-12-27).

**Optional English review comes first.** To have the best chance with the SIGGRAPH 2027 English Review
Service, a *completed* submission must be in Linklings by **5 January 2027**; it never extends a deadline.

**The review commitment is real work.** An author on N submissions can be asked for up to N tertiary
reviews. Declining, not finishing, or being flagged for low quality desk-rejects *all* of that
author's submissions; silence for five business days can count as declining. Settle this with every
co-author before the form deadline locks the list.

The MD5-checksum option lets you freeze the PDF at the paper deadline and upload the exact bytes by
the upload deadline; the checksum you register must match the file you upload.

## Format and page budget

- **ACM `acmart` class, version 2.21 or higher** (2.16 in 2026) — earlier versions "will not produce a
  valid submission". Use the `acmtog` double-column format "without any alteration", with the required
  citation style, or the paper is desk-rejected; LuaLaTeX with TeX Live 2025+ is recommended. It is
  not IEEEtran and not the `sigconf` format you may know from other ACM venues. Submit with
  `\documentclass[acmtog,anonymous,review]{acmart}` and `\acmSubmissionID{<paper ID>}`; the paper
  itself must be Adobe PDF, and LaTeX packages must be on the TAPS accepted list.
- **No page limit on submission (2027).** Typical length is 8-12 pages without references. But only a
  submission of **at most 9 pages excluding references** can be accepted as a **Conference Paper**;
  anything longer is Journal-or-reject. **Figures and tables count** toward the 9 pages, references do
  not, and **no appendix may sit in the main document** — it counts against the 9 pages and can cost
  eligibility. The figures-only pages of 2026 no longer exist.
- **SIGGRAPH Asia, last published rule (2026):** authors chose dual-track or Journal-only, with
  dual-track papers at most 7 pages excluding references and up to two figures-only pages. Wait for the
  2027 Asia call before formatting to either rule.
- Number every page and stamp your paper ID (obtained from the submission form) on each page.

## Anonymity — SIGGRAPH Technical Papers are double-blind

The 2027 call states that "the SIGGRAPH review process is double-blind". Concretely: no names or
affiliations, **no acknowledgements** (add them back at camera-ready), clean PDF metadata, no
recognisable author voice narrating the video, and anonymous supplemental and code. Cite your own
published work in the third person; cite overlapping work under review elsewhere anonymously and
upload it as anonymous review-only supplemental; do **not** cite a public arXiv version of this
same paper — list it in the form's hidden "Prepublication" field. The anonymity policy also bans
project pages, PR and social-media publicity from two weeks before the deadline (**14 January 2027**)
until the decision; posting to arXiv is allowed if it does not mention SIGGRAPH or use the ACM TOG
format. Direct anonymity breaks are desk-rejected.

## Generative AI disclosure

The ACM Policy on Authorship applies: disclose any use of generative-AI tools that generated new
content (beyond grammar correction). Citations to non-existent material get a paper rejected —
verify every reference. Any hidden text or prompt aimed at reviewers or automated tools is rejected
without review, with further sanctions for the authors.

## No track to choose, but one length decision (2027)

There is a **single submission track**: every paper is judged for acceptance as a **Journal Paper**
(TOG). The committee may accept a submission of at most 9 pages as a **Conference Paper** instead,
after the rebuttal, when the main weakness is insufficient validation or comparisons (see
`siggraph-review-process`). So the only lever you hold is length: keep an early-stage or riskier paper
at 9 pages or fewer to leave that outcome open, and let a mature paper run as long as its validation
needs. Do not cut decisive comparisons just to get under 9 pages.

## Supplemental materials — optional by rule, decisive in practice

The 2027 call invites supplemental files but requires only the representative image. Still, SIGGRAPH
evaluates *results*, and results in graphics are temporal and visual. Plan the
supplemental package as a first-class deliverable, not an afterthought:

- **Representative image** — a single still that will front the paper in the program; required, JPEG,
  landscape, at least 1,500 x 1,000 px.
- **Supplemental video** — the reviewers' primary evidence for animation, simulation, rendering,
  and interaction claims. You must hold **permissions for every image in the paper and every frame
  of the video at submission time**.
- **Code, data, and additional results** — uploaded as supplemental material; appendices go here,
  never in the paper PDF. Three files are accepted, **each up to 500 MB**: a video (**five minutes or
  less**, MP4), one code/data zip, and one zip or PDF of extra material. Everything is published in the
  ACM DL on acceptance unless you label it **"For review only"** (anonymized overlapping papers, the
  anonymous cover letter).

```bash
# Mechanical pre-upload pass on the PDF and the supplemental bundle
pdfinfo paper.pdf | grep -Ei 'title|pages'
pdffonts paper.pdf | grep -i 'no'          # catch un-embedded fonts (Type3/no-embed) -> production reject
ffprobe -hide_banner supplemental.mp4 2>&1 | grep -Ei 'codec|duration|resolution'
du -h supplemental/*                        # confirm each file is under the portal size cap
```

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| `acmart` older than v2.21, altered format, wrong citation style | Desk reject | Recompile against the current class; do not patch the .cls |
| Over 9 pages excluding references | Not a reject: Journal-only outcome, Conference acceptance closed | Cut only if you want the Conference outcome and the evidence survives |
| Appendix inside the main PDF | Breaks the main-document rule; counts toward the 9 pages | Move it to the supplemental |
| A co-author has not confirmed the review commitment | Automatic reject at the upload deadline | Every co-author confirms, per submission, in Linklings |
| No supplemental video for a temporal/visual result | Scored against you | Produce the results video; static frames cannot show motion/interaction |
| Missing permissions for a video frame or figure | Ethics/production block | Re-shoot, replace, or clear rights before upload |
| Author list wrong after the form deadline | Uneditable | Nothing fixes this post-form-deadline — lock authors before it |
| Paper ID not on every page | Handling error | Regenerate the PDF with the ID stamped |
| Names, acknowledgements, identifying repo URL or PDF metadata | Desk reject (anonymity) | Use the `anonymous,review` options, strip metadata, anonymize repos |
| No conflicts entered by a co-author at the upload deadline | Automatic reject | Have every co-author enter conflicts and expertise keywords in Linklings |

## Final-week order of operations

1. Freeze the body early; the argument and the results figures cannot churn in the last 48 hours.
2. Complete the **submission form** (title/abstract/topics/all co-authors) well before its earlier
   deadline; register the MD5 checksum if you plan to freeze bytes.
3. Render the final results video and the representative image; verify permissions on every asset.
4. Run the mechanical PDF/video checks on the *final* files, not drafts.
5. Fill every Linklings field — topic areas that match your evidence, conflicts for every
   co-author's institution and recent collaborators — a day early.
6. Re-download the uploaded PDF and video and inspect them cold to confirm they are the files you
   meant.

## Reverify each cycle

- Which cycle you are in (SIGGRAPH vs SIGGRAPH Asia) and its exact UTC cutoffs.
- The required acmart revision (2027: 2.21), and whether a page rule or a track choice applies.
- The anonymity policy and embargo window (2027: double-blind; embargo from 14 January 2027).
- The review commitment and its deadline (2027: 29 January, 22:00 UTC).
- Supplemental size limits (2027: 500 MB per file), video length (2027: five minutes or less), and
  the generative-AI disclosure wording.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue siggraph-skills   # from a clone of the AJS repository
```

It reports, with a location for each finding:

- this venue's machine-readable limits, review mode and required statements, when the venue has a
  rules block (`--list-venues`);
- citations ↔ references;
- table and figure numbering, cross-references and standard-error notes;
- abstract numbers traced to the tables;
- placeholders and tracked changes.

For this venue a main text over 9 pages is reported as a FLAG, not a failure: 9 pages is the line for a
Conference acceptance, not a SIGGRAPH 2027 submission limit.

With the Research Toolkit pack installed, `rt-submission-readiness` runs the same check as stage 0
of the full pre-submission pipeline (scorecard → referee panel → polish → cover letter). Anything
it lists as *not checked* still needs the manual items below.

## Output format

```text
[SIGGRAPH submission status] ready / blocked / needs work
[Cycle] SIGGRAPH 20XX (Jan) / SIGGRAPH Asia 20XX (May)
[Form] title/abstract/topics entered and all authors final by the earlier deadline? yes/no
[Format] acmart >=2.21, unaltered acmtog? no appendix in the PDF?
[Length] pages excluding references: <=9 (Conference outcome open) / >9 (Journal only)
[Co-authors] conflicts + keywords + review commitment confirmed by every co-author? yes/no
[Supplemental] representative image? results video? permissions cleared?
[Fix queue] <ordered, with owners and dates before the UTC cutoff>
```
