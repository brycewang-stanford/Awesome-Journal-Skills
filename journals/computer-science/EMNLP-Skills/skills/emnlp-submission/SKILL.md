---
name: emnlp-submission
description: Use when auditing an EMNLP submission before the ACL Rolling Review deadline, covering ACL-template compliance, the 8-page long / 4-page short caps, the mandatory Limitations section, the Responsible NLP checklist and its desk-reject enforcement, anonymization without an anonymity period, venue preference, and the qualified service contributor ARR now requires for guaranteed review.
---

# EMNLP Submission

Run this audit before uploading to the ARR OpenReview site. EMNLP does not operate its own
submission portal: the paper enters ACL Rolling Review, and the conference only sees it later
at commitment. The ARR rules below were re-read on
2026-12-27. **For EMNLP 2027 the ARR submission deadline is April 5, 2027** (2027.emnlp.org);
its call, commitment date and every later date are still unannounced, so conference-side facts
below are EMNLP 2026's and labelled. Reopen both sites before acting on any number.

## The two-owner rule

Half of the submission rules belong to ARR, half to the conference, and confusing the owners
causes real mistakes:

| Question | Who owns the answer | Latest answer |
|---|---|---|
| Deadline for the reviewed PDF | ARR cycle calendar | EMNLP 2027: April 5, 2027 (EMNLP 2026 was May 25, 2026) |
| Page caps and template | ARR CFP | ACL templates; long ≤ 8 content pages, short ≤ 4 |
| Limitations section | ARR CFP | Mandatory, after the conclusion, uncounted |
| Checklist | ARR Responsible NLP checklist | Separate OpenReview form, due within 48 hours of the deadline; desk-reject enforced |
| Whether the paper is reviewed at all | ARR sustainable-reviewing policy | Guaranteed only with a qualified service contributor; otherwise a lottery |
| Which venue the paper reaches | Conference commitment | EMNLP 2027: TBA (EMNLP 2026 was August 2, 2026) |
| Acceptance decision | Conference SACs and PCs | EMNLP 2027: TBA (EMNLP 2026 was August 20, 2026) |

The May 2026 cycle fed both EMNLP 2026 and AACL-IJCNLP 2026, and the form asked authors to
declare the intended venue at submission time; a May submission that did not select EMNLP
could not be committed to it. Whether the April 2027 cycle is shared is not announced. If the
form asks, declare deliberately.

## Format gate

- Compile with the current official ACL style files, untouched. ARR's stated policy is
  rejection without review for modified templates or styles borrowed from other venues.
- Count only content pages against the cap: references are unlimited, and the Limitations
  and Ethical Considerations sections are exempt. Do not "save space" by shrinking the
  Limitations section — it is free and reviewers read it.
- Short papers are a different genre, not a truncated long paper: one claim, one clean
  experiment, four pages. A compressed eight-page study reads as exactly that.
- Appendices go after the references in the same PDF, in the double-column format; a
  single-column appendix is a listed desk-rejection cause unless an ACLPUB
  exception covers it.
- Appendices and supplementary files are permitted for reproducibility, but reviewers are
  not promised to read them; the content-page body must carry the argument.

## Anonymization under the no-embargo policy

ACL abolished the anonymity period: you may post and publicize a preprint at any time. The
submission itself must still be double-blind. In practice this means the PDF cannot close
the loop between itself and your public identity:

- Self-citations in the third person ("Kim et al. showed", never "we previously showed").
- No acknowledgements of people, grant numbers, or lab names in the reviewed version. The one
  thing ARR lets the Acknowledgements section hold at submission is the generative-AI
  disclosure.
- Repository and demo links must be anonymized (anonymous.4open.science or equivalent) —
  a github.com/yourlab URL is a leak even though your arXiv preprint is legal.
- Scrub PDF metadata and any dataset README inside supplementary archives.

```bash
# Mechanical leak sweep on the submission PDF and supplementary archive
pdftotext main.pdf - | grep -nEi 'github\.com/[a-z0-9-]+|huggingface\.co/[a-z]|acknowledg|grant'
pdfinfo main.pdf | grep -Ei 'author|creator|producer'
unzip -l supp.zip | grep -Ei '\.git|username|/home/'
```

## Checklist as a desk-reject surface

Since December 2024, ARR desk-rejects submissions whose Responsible NLP checklist answers
are incorrect, incomplete, or misleading. Treat the checklist as testimony, not paperwork:
answer it against what the PDF actually contains, and fix the PDF where the honest answer
would look bad. Typical mismatches that get caught: claiming license documentation the
paper lacks, "yes" on reported hyperparameters that appear nowhere, and human-annotation
questions skipped because the ratings came from crowdworkers "informally."

## Obligations that ride along

- **Service contributor (ARR, since October 2026).** Name one qualified person, usually an
  author, who will review or chair in this cycle and vouches that the paper is ready. One
  person can cover at most 2 submissions. They must file the contributor form within 48 hours
  of the submission deadline. Without this the paper goes into a lottery and is desk-rejected
  if not drawn. From January 2027 the person must also qualify for the paper's track, unless they
  have at least 2 ACL Anthology publications. Check with the tool at
  aclrollingreview.org/qualifications.
- **Per-author caps:** at most 20 submissions per cycle, and at most 5 as first or joint-first
  author.
- **OpenReview profiles:** every author needs a complete profile with ORCID within a week of
  the deadline, and the submitting author before it. Listing a co-author by email only is no
  longer enough.
- **If the contributor drops out,** they must file the emergency form and supply a qualified
  replacement, or every submission they serve or co-author is desk-rejected.
- In 2026 all authors had to file a reviewer-registration form two days after submission. ARR
  says that compulsory form is gone, but EMNLP 2027's date table still lists one (TBA).
  Check the call.
- The 2026 call singles out thinly sliced submissions, hallucinated citations, and fully
  AI-generated papers as sanctionable; AI writing assistance is allowed. Verify every
  reference resolves to a real paper before upload — citation hallucination is now a
  named offense, and it is mechanically detectable.

## Long or short: decide before the audit

The format choice is strategic, not cosmetic, and it interacts with the audit:

- A long paper with one experiment and six pages of framing reviews worse than the same
  content as a short paper — reviewers calibrate expectations to the format, and a thin
  long paper invites the "thinly sliced" reading the 2026 call warns about.
- A short paper cannot absorb reviewer requests: there is no room to add the control
  experiment R2 wants, so short-paper responses lean harder on scope discipline being
  right the first time.
- A previous ARR version must be linked, with a point-by-point account of the revisions. A
  paper whose meta-review scored 1.5 must skip a cycle; one scored 1 cannot come back. A paper
  withdrawn more than 48 hours after the deadline must also skip a cycle.
- Resubmission across formats is possible between cycles, but reviewers who saw the
  long version will notice a short version that simply deleted the weaknesses.

## Dual submission and the preprint boundary

ARR's dual-submission rules prohibit the same work being under review at another
archival venue simultaneously; the venue-preference declaration does not create an
exception. What is *not* dual submission: a public arXiv preprint (explicitly allowed,
no embargo), a non-archival workshop presentation, or a rejected earlier ARR cycle of
the same paper. What is: a concurrent NeurIPS/journal submission of substantially the
same content, and quietly hoping the calendars never collide. When any prior version of
the paper exists — arXiv, workshop, previous ARR cycle — the OpenReview form has fields
for saying so; fill them. Declaring does not excuse an overlap: the ARR call rejects any
paper that overlaps significantly with published or forthcoming archival work "without
exception", allows no overlap in stated contributions, and caps re-used text at 10% of tokens.

## Fix order for the final 72 hours

1. Freeze the content pages; push overflow into appendices, never into the margins.
2. Rerun the anonymization sweep on the final PDF, not the draft you swept last week.
3. Re-answer the checklist against the frozen PDF; repair contradictions in whichever
   direction is honest.
4. Verify every citation resolves (DOI, Anthology ID, or arXiv ID) — no exceptions.
5. Complete the OpenReview form, venue-preference declaration included, and confirm the
   checklist form and the service-contributor form are calendared (both within 48 hours of
   the deadline).

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue emnlp-skills   # from a clone of the AJS repository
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
[EMNLP submission status] ready / blocked / at risk
[Format] template, content pages vs cap, Limitations present
[Anonymity] clean / leaks: <where>
[Checklist] consistent / contradictions: <items>
[Obligations] service contributor + form, checklist form, ORCID profiles, venue declaration
[Fix queue] <ordered actions before the ARR deadline>
```
