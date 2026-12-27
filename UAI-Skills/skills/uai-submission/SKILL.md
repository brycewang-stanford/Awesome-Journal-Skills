---
name: uai-submission
description: Use when auditing a UAI submission for OpenReview readiness, covering the February paper deadline, the 8-page main part with unlimited appendices in one PDF, the 20 MB file cap, the optional 50 MB supplementary ZIP, the mandatory AI-use statement, reciprocal-reviewer nomination, double-blind rules, dual-submission checks, and desk-reject triage before upload.
---

# UAI Submission

Run this audit before uploading to the UAI OpenReview site. Every number below was read
from the UAI 2027 pages on 2026-12-27; treat them as one cycle's snapshot and reopen the
current Call for Papers and submission instructions at auai.org before acting on any of
them. Four things changed from 2026: a mandatory AI-use statement, reciprocal reviewing, a
10-paper cap per author, and a 20 MB PDF limit.

## What the 2027 cycle requires

UAI packages the whole submission into a single PDF, which changes how deadline week
feels compared with venues that collect a separate supplement later:

- Submission runs on OpenReview (the `auai.org/UAI/2027/Conference` group), open from
  January 25, 2027 and closing February 26, 2027, 23:59 Anywhere on Earth, supplementary
  material included. An OpenReview account is required; the call suggests creating it by
  January 25 with an institutional email. No separate abstract-registration deadline is
  posted for 2027.
- The main part of the manuscript must not exceed 8 pages. References and appendices
  (proofs, experimental protocols, extra detail) are unlimited but must follow the
  main part **inside the same PDF**, with appendices starting on a new page.
- The PDF itself is capped at 20 MB (15 MB in 2026); an optional supplementary ZIP (source
  code, data) is capped at 50 MB. Reviewers are not required to look inside the ZIP.
- Manuscripts must use the UAI 2027 LaTeX template (`uai2027.cls`). Overlength or
  format-violating papers "will be desk-rejected (rejected without review)".
- **An AI-use statement is mandatory**, placed immediately before the References. Say how AI
  tools were used in the research and the writing, or state explicitly that none were. It
  does not count toward the 8 pages; the template asks for at most half a page (one
  column). Disclosure does not by itself count against the paper; omission breaks a
  stated rule.
- **Reciprocal reviewing.** Each submission nominates one author to serve as reviewer or
  (senior) area chair. The nominee needs at least one accepted publication at UAI, ICML,
  NeurIPS, ICLR, AISTATS, JMLR, TMLR, CVPR, AAAI, IJCAI, AIJ, JAIR, KDD or COLT. At most
  five submissions may share a nominee, and an author with three or more submissions must
  serve. A submission can be exempted only if none of its authors qualifies, and no author
  may receive more than one exemption.
- **No author may appear on more than 10 papers.**

## Anonymity sweep, UAI phrasing

The UAI instructions are specific: refer to your own prior work in the third person, keep
names out of the acknowledgements, omit detailed grant information, and drop any external
link that could reveal identity or affiliation. The 2027 class file strips the author block,
contributions and acknowledgements unless the `accepted` option is set, but it cannot clean
your prose, your links, or an AI-use statement that names an internal lab tool. Because appendices ride inside the
reviewed PDF, an identity leak in a proof appendix is exactly as fatal as one on page 1.

Sweep in this order: author block, running headers, acknowledgements, grant numbers,
self-citations ("our earlier method [3]" is a leak when [3] is yours), repository URLs,
dataset-hosting links, notebook screenshots in the appendix, and PDF metadata.

```bash
# Pre-upload mechanical checks on the single submission PDF and ZIP
pdfinfo paper.pdf | grep -Ei 'author|creator'          # metadata identity fields
pdftotext paper.pdf - | grep -nEi 'github\.com|gitlab|acknowledg|grant no' | head
du -h paper.pdf supplement.zip                          # 20 MB PDF / 50 MB ZIP caps (2027)
unzip -l supplement.zip | grep -Ei '\.git/|DS_Store|/home/|users/' | head
```

Treat any hit as a blocker, not a judgment call: the double-blind language in the UAI
instructions is written as a requirement on authors, not as advice.

## Desk-risk triage

| Finding at audit time | Risk level for UAI | What actually fixes it |
|---|---|---|
| Main part runs to page 9 | Stated desk rejection | Move protocol detail to the in-PDF appendix, not smaller fonts |
| Appendix separated into the ZIP | Reviewers may never read your proofs | Merge appendices back into the single PDF |
| Identity-revealing link anywhere | Explicitly forbidden by the submission instructions | Replace with an anonymized archive inside the 50 MB ZIP |
| AI-use statement missing | Breaks a mandatory 2027 rule | Add it before the References, even if the answer is "no AI tools were used" |
| Reciprocal nominee missing, unqualified, or shared by more than five papers | Desk-rejection ground (reciprocal-reviewing policy) | Reassign nominees across the group's submissions; check each OpenReview profile |
| PDF over 20 MB | Over the stated cap | Downsample figures; vectorize plots instead of PNG screenshots |
| Same paper under review elsewhere | Dual-submission violation | Withdraw one venue before the UAI deadline, and say nothing false on the form |
| First-person self-citations | Anonymity breach | Rewrite in third person; keep the citation itself |

## Ordering the final week

1. Freeze the 8-page main part first; the appendix can absorb overflow until the end,
   the main part cannot.
2. Assemble the combined PDF (main + references + appendices) and run the mechanical
   checks above on the merged file, not on the parts.
3. Build the supplementary ZIP last, from a clean export — never from a working
   directory containing `.git`, environment files, or cluster paths.
4. Complete OpenReview metadata (title, abstract, authors, conflicts, subject areas)
   a day early; the form, not the PDF, is what desk officers read first.
5. Re-download your own submission from OpenReview and open it cold. What you see is
   what reviewers get.

## Template discipline

Compile with the current year's official class file, unmodified: no geometry
overrides, no `\vspace` compression rituals, no font substitutions. Two-column
probabilistic papers overflow through display math, so recover space legitimately —
`align` consolidation, inline-izing trivial equations, moving derivation chains to
the appendix — rather than through spacing hacks that chairs can detect mechanically.

## Claims the paper must survive

UAI reviews against four posted criteria: technical correctness, novelty, whether claims
are backed up convincingly, and clarity of writing. A submission audit is therefore not
only formatting. Before upload, confirm that every theorem's assumptions are stated where
the theorem is, that every empirical claim has a table or figure behind it, and that the
abstract promises nothing the appendix cannot deliver. Code and data release is strongly
encouraged by the CFP — if you are not releasing, be ready to explain why during review
rather than hoping nobody asks.

## OpenReview form, drafted before deadline day

The PDF gets the attention; the form causes the late-night surprises. Draft every
field a day early:

```yaml
# openreview-form-draft.yaml — fill before the final upload session
title:            # identical to the PDF, including capitalization
abstract:         # word-for-word match with the PDF abstract; it drives bidding
authors:          # complete, ordered, each with an active OpenReview profile
conflicts:        # domain conflicts for every author, checked against coauthors
subject_areas:    # chosen for reviewer routing, not breadth (see uai-review-process)
supplementary:    # ZIP attached? or deliberately none — decide, don't default
reciprocal_reviewer:  # qualified nominee, on at most five submissions, has agreed to serve
ai_use_statement: # present in the PDF before the References; same facts as any form field
dual_submission:  # confirmed false at every coauthor's institution, in writing
```

Abstract-field drift is the sneaky one: edits to the PDF abstract in the last hours
rarely make it back into the form, and reviewers bid on the form.

## Cycle-volatile items — reverify every year

- Exact deadlines and the AoE convention; it was February 25 in 2026 and is February 26 in
  2027.
- Page, PDF-size, and ZIP-size caps (8 pages / 20 MB / 50 MB are the 2027 numbers).
- Wording and placement of the AI-use statement, which did not exist in 2026.
- Whether an abstract deadline, a checklist, or a submission fee is added (none is posted for
  2027 as of 2026-12-28 — recheck each new cycle).
- Reciprocal-reviewing thresholds, the per-author paper cap, and dual-submission scope.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue uai-skills   # from a clone of the AJS repository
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
[UAI submission status] ready / blocked / needs review
[Format] main-part pages, PDF size, ZIP size vs current caps
[Anonymity] clean / leaks found: <location list>
[Policy items] AI-use statement present? reciprocal reviewer named and qualified?
[Criteria exposure] weakest of: correctness / novelty / backing / clarity
[Fix queue] <ordered actions before the deadline>
```
