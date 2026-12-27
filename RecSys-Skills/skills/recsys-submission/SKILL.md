---
name: recsys-submission
description: Use when auditing an ACM RecSys submission before the deadline — routing between the Main, Reproducibility, Industry and Resource tracks, the ACM two-column content-page budgets with appendices counted inside, double-blind anonymization for recommender papers, the anonymous-repository expectation, and desk-reject triage.
---

# RecSys Submission

Run this audit before anything is uploaded to the RecSys submission system. RecSys is a
single-community but multi-track venue: the same manuscript can be legal in one track and
desk-rejectable in another, so the audit begins with "which track is this PDF for?" and only
then checks format. The **RecSys 2027 Main Track call is live** (read 2026-12-27 at
`recsys.acm.org/recsys27/call/`); 2027 calls for the other tracks are not published, so those rows
are RecSys 2026 history. Reopen the call before acting.

## RecSys 2027 Main Track hard gates (all 23:59 AoE)

| Date | Gate |
|---|---|
| Mon Mar 1, 2027 | EasyChair opens (select "RecSys 2027 Main Track") |
| **Thu Apr 1, 2027** | Abstract due — no abstract, no paper; placeholder abstracts are removed. **Author list freezes**: names, order and affiliations cannot change after this, camera-ready included |
| **Thu Apr 8, 2027** | Paper PDF due; titles and abstracts can be revised until now; one qualified co-author designated as potential reviewer; conflicts with PC/SPC members declared before the paper goes in |
| May 13–20, 2027 | Author clarification period (500 characters) |
| Thu Jun 24, 2027 | Notifications |

- **Reviewer nomination (new).** Each submission designates one co-author who has at least one
  peer-reviewed full paper in recommender systems or a related field, or equivalent experience.
  Current PC members qualify automatically; if no co-author qualifies, request an exemption from
  the Program Chairs.
- **AI use goes in the methods section.** AI use in the research that bears on the conclusions
  (designing experiments, generating or analyzing data, producing code, implementing models,
  creating artifacts) is described in detail there. Writing assistance alone needs no disclosure.
  (The 2026 call asked for an Acknowledgments disclosure instead.)
- **Human-subjects research** needs a statement naming the regulatory review and approval, or
  explaining why none was required.

## Pick the track before the format

The 2027 Main Track takes **long and short papers only**; the 2026 "Past, Present and Future" type
is not in the 2027 Main Track call. In 2026 RecSys dropped the Late-Breaking Results (LBR) poster
track and added Research & Practice (R&P) Notes; no 2027 call for either is published yet
(checked 2026-12-28).

| Track | Budget (edition) | What belongs here |
|---|---|---|
| Main - long paper | 8 pages (2027) | A rounded recommendation contribution with offline (and ideally online) evidence |
| Main - short paper | 4 pages (2027) | One focused, complete contribution: a novel idea, a targeted finding, or a negative result |
| Reproducibility | 8 pages + up to 2 reference pages (2026; 2027 not published) | Repeating, refuting, or re-scoping prior results |
| Industry | 4–8 pages, not anonymous (2026; 2027 not published) | Deployed systems, production constraints, live A/B evidence |
| Resource / Dataset | 4 pages, not anonymous (2026; 2027 not published) | A community dataset or software resource with build methodology |
| R&P Notes (posters) | 2 pages + 1 (2026; 2027 not published) | Short findings/experiences; replaced LBR in 2026 |

References are **excluded** from the page count; figures, tables, acknowledgments and **appendices
count inside** it. Use the ACM two-column `sigconf` template unmodified
(`\documentclass[sigconf,anonymous]{acmart}`, or ACM's two-column interim Word template) — no
margin, font, or spacing surgery. The 2027 call also encourages alt text for figures.

## Anonymization for recommender papers specifically

Generic double-blind advice misses the leaks recommender papers actually carry:

- **Proprietary logs and platform.** "Interaction logs from our video platform in region X"
  can name the company. The 2027 call accepts naming a company that provided data, hosted
  experiments or deployed the solution **only if** that does not reveal or strongly suggest the
  authors' affiliation; when it would, keep the statistics and genericize the source.
- **Deployed system names.** If the ranker already runs in production under a public name, the
  name de-anonymizes; rename for review.
- **Preprints.** For 2027 arXiv posting or updating is allowed before and during review, but
  overlapping non-anonymous work posted before the abstract deadline must be disclosed in the
  EasyChair form, and the submission needs a sufficiently different title and abstract.
- **The anonymous repository.** RecSys encourages a code/data link **in the body of the paper**
  rather than a supplement upload — mirror it to an anonymized host and strip the owner, commit authors, and
  cluster paths from history.
- **Self-citations** in third person; **acknowledgements and funding** removed; **PDF metadata**
  stripped.

## Blocking risks

- Wrong track for the contribution (a deployed-system paper squeezed into a Main long paper, or
  a reproduction study submitted as a novel-method paper).
- Over budget once appendices are counted inside the limit.
- Identity leak via logs, platform, deployed system name, or repository owner.
- Untuned baselines or a random split on sequential data — not a format desk reject, but the
  fastest route to a low score (see `recsys-experiments`).
- Parallel submission of the same work to another venue or another RecSys track.
- An author change after April 1, 2027, an undeclared PC/SPC conflict, or a fabricated reference.

## Desk-reject and triage table

The 2027 call says the listed violations "may" be desk-rejected, at the Program Chairs' decision; plan
as if each one will be.

| Trigger | Severity at RecSys | Repair window |
|---|---|---|
| Over budget (appendix counted in) | Desk reject | None after the deadline |
| Template tampering | Desk reject or chair flag | None |
| Identity leak in PDF, logs, or repository | Desk reject | None |
| Wrong track's submission form | Not a listed ground; risks rejection or a forced move | Usually none |
| Parallel/dual submission | Desk reject at any time | None |
| Any author-list change (names, order, affiliations) after the abstract deadline | Not allowed; listed desk-reject ground | None after Apr 1, 2027 AoE |
| Undeclared conflict with a PC or SPC member | Listed desk-reject ground | Before the paper upload |
| Hallucinated references, invented results, misattributed quotes | Listed desk-reject ground | Before the deadline |
| No reviewer designated | Not a listed example, but the chairs may desk-reject for violating any requirement in the call | Designate or request an exemption by Apr 8, 2027 |
| Baselines untuned; random split on session data | Review-stage damage | Only before the deadline |

## Final-week sequence for an offline-evaluation paper

1. Freeze the split: regenerate every ranking table from the versioned dataset and a **temporal**
   split so the PDF and the anonymous repository agree.
2. Re-run baseline tuning last under an **equal budget**; a stale, under-tuned baseline is the
   classic reviewer catch when the numbers move.
3. Compress into the content-page budget by demoting per-dataset analyses to the appendix or
   repository, never by shrinking floats.
4. Anonymity sweep: PDF metadata, acknowledgements, log provenance, deployed-system name,
   repository owner.
5. Confirm the submission-form abstract matches the PDF abstract, the track is correct, the
   reviewer designation is filled in, and AI use in the research is described in the methods section.

```bash
# Pre-upload checks that catch the silent killers
pdfinfo paper.pdf | grep -iE "author|creator"                 # metadata identity leak
grep -inE "acknowledg|our (platform|service|company)" *.tex   # textual / platform leaks
pdftotext paper.pdf - | grep -icE "tuned|grid search|equal budget"  # baseline tuning stated?
pdftotext paper.pdf - | grep -icE "temporal split|leave-one-last"   # leakage-aware split?
```

## Format anchors

- RecSys uses the ACM **two-column** proceedings template; dense ranking tables and multi-panel
  offline/online figures overflow columns fast, so compress early rather than on deadline night.
- The Main Track counts above are from the RecSys 2027 call; the other tracks' are from 2026.
  Recheck the live Call for Contributions before relying on either.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue recsys-skills   # from a clone of the AJS repository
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
[RecSys readiness] Ready / Needs fixes / Wrong track / Not ready
[Track] main-long / main-short / reproducibility / industry / resource / R&P-note
[Budget check] <pages used>/<budget>, appendix-inside-budget confirmed yes-no
[2027 gates] <author list final by Apr 1 / reviewer designated / COI declared / AI use in methods>
[Anonymity risks] <logs / platform / deployed name / repository owner / metadata>
[Evidence risk] <baseline tuning / split leakage / offline-only claim>
[Fix order] <ordered blocking fixes>
```
