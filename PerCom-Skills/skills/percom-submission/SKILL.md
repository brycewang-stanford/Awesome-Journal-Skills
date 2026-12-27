---
name: percom-submission
description: Use when auditing an IEEE PerCom research-track submission for HotCRP readiness, covering the mandatory paper-registration step, the IEEEtran 9+1 two-column page budget, double-blind anonymization, the open-data / human-subjects plan, IEEE Xplore publication, and desk-reject triage before the AoE cutoff.
---

# PerCom Submission

Run this audit before uploading to the PerCom HotCRP site (`percom2027.hotcrp.com` for the current
cycle, now closed). PerCom research papers publish in **IEEE Xplore** and are reviewed **double-blind**, so the
submission must be both anonymous and complete on its own — the bounded rebuttal is for
clarification, and additional experiments are not expected. Every number below comes from the PerCom 2027 call, re-read on 2026-12-27 through
percom.org's own CFP PDF, an archived copy of the CFP page, and HotCRP (see
`resources/official-source-map.md`); treat them as a one-cycle snapshot and reopen the live call
first.

**Cycle status, 2026-12-27:** PerCom 2027 submissions and notifications are past. No PerCom 2028 call
was found, so there is no open research-track deadline; do not project the 2026 dates forward.

## The two-step deadline

PerCom separates **paper registration** from **paper submission**, and both are AoE:

- **Registration** locks in title, abstract, authors, and topic areas about a week early (PerCom
  2027: **11 September 2026**, moved from the 4 September first announced). Miss it and the system will not accept the PDF later.
- **Submission** uploads the anonymized PDF (PerCom 2027: **18 September 2026** AoE, moved from 11
  September).

Register with the *real* title and abstract, not a placeholder — the abstract drives TPC bidding,
and a registered abstract that diverges from the final paper quietly worsens your reviewer match.

## Format and page budget

- **IEEE conference template (LaTeX or Word), 10pt, two-column, PDF.** The PerCom 2027 call links the
  standard IEEE templates and names no class option; `\documentclass[10pt, conference,
  compsocconf]{IEEEtran}` on US letter comes from the PerCom **2026 camera-ready** instructions. This
  is the IEEE path, not ACM `acmart`.
- **Page budget (verify per cycle):** **at most 9 pages** of technical content — text, figures,
  tables, and appendices all count — **plus up to 1 additional page for references only**. There is
  no unlimited appendix inside the paper; anything reviewers must read to judge it lives in the 9.
- Margins, font, and column geometry are fixed by the template; **editorial compression, not
  template tampering, is how you recover space.** The wrong template, a non-PDF file, or going over
  the limit are named desk-reject grounds in the call.

## Double-blind sweep

PerCom runs **double-blind** review: authors anonymize in good faith and **cite their own prior
work in the third person** (do not omit it — omission is itself a tell). Because ubicomp papers
lean on datasets, testbeds, and deployments, the leak surface is wide:

```bash
# Mechanical pass on the submission PDF and any anonymized dataset/artifact archive
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'
pdftotext paper.pdf - | grep -nEi 'github\.com/[a-z0-9-]+|ieee-dataport|zenodo\.org/record|acknowledg|IRB|university' | head
unzip -l artifact.zip | grep -Ei '\.git/|\.DS_Store|/home/|/Users/' | head
grep -rni 'our (lab|testbed|deployment)|@[a-z0-9.]*\.edu' artifact/ --include='*.md' | head
```

The ubicomp-specific leaks: a testbed or smart-home named after your lab, a photo of the sensor
rig showing a building or a face, a dataset link pointing at a personal repository, an IRB protocol
number tied to your institution, and a "we deployed in our department" phrasing. Re-host datasets
behind an anonymizing link *before* upload: the call lists links to
external content that reveals identity, and institutional or funding references, as desk-reject
grounds. Posting the paper on arXiv is **not** treated as an anonymity violation.

## Open data and human subjects at submission time

These are community expectations, **not stated PerCom rules**: the readable 2027 call text requires
neither an open-data plan nor an ethics statement. Reviewers of human-subjects sensing still look for
both:

- State an **open-data plan**: what dataset exists, whether/where it will be released after
  acceptance, and — for anything you cannot share (privacy, IRB limits) — exactly why.
- Provide an **anonymized** dataset/code link or upload anonymized material for the reviewers.
- State **IRB/ethics approval and consent** for human-subjects data collection, and the
  de-identification done — reviewers tend to read a missing ethics note as a weakness.

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Over 9 pages of technical content | Desk-reject-grade | Cut or move to the dataset/artifact; the reference page does not absorb body text |
| Template altered (10pt two-column changed, margins, shrunk font) | Named desk-reject ground | Recompile clean, recover space editorially |
| Identity leak in PDF, dataset link, testbed name, or a photo | Anonymity violation | Re-anonymize and re-host; scrub PDF metadata |
| Own prior work omitted for "anonymity" | Double-blind done wrong | Restore the citation in the third person |
| Abstract/authors not registered by the earlier date | No submission slot exists | Nothing fixes this post-AoE — calendar it now |
| Paper incomplete, out of scope, or clearly immature | Named desk-reject ground | Hold for the next cycle or reroute |
| No open-data plan, no ethics note for human data | Likely reviewer criticism (community norm) | Add the plan + IRB/consent statement |
| Same study under review elsewhere | Dual-submission exposure | Withdraw one venue; verify the current concurrent-submission wording |

## Final-week order of operations

1. Freeze the body early; references can churn, the argument cannot.
2. Register title/abstract/authors/topics well before the registration cutoff.
3. Build the anonymized dataset/artifact link and place the open-data plan and ethics note in the
   paper.
4. Run the mechanical anonymity checks on the *final* PDF and the *final* archive, not drafts.
5. Fill every HotCRP field — topics that match your evidence, conflicts for every coauthor's
   institution and recent collaborators — a day early; late conflicts are the classic midnight
   failure.
6. Re-download the uploaded PDF and read it cold to confirm it is the file you meant.

## Reverify each cycle

- The exact dates, the rebuttal window, and the early-rejection wording.
- The page budget (PerCom 2027 posts 9+1) and any required IEEEtran options.
- WiP/demo/industry/workshop deadlines (separate), dual-submission wording, the optional artifact
  call, and AI disclosure (the 2027 call states no rule, but
  [IEEE policy](https://conferences.ieeeauthorcenter.ieee.org/author-ethics/guidelines-and-policies/submission-policies/)
  requires AI-generated content to be disclosed in the acknowledgments) — all cycle-volatile.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue percom-skills   # from a clone of the AJS repository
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
[PerCom submission status] ready / blocked / needs work
[Registration] title/abstract/authors/topics locked by the earlier deadline? yes/no
[Format] pages used (body/refs), IEEE two-column 10pt template compliance
[Anonymity] clean / leaks: <where>
[Open data + ethics] dataset link present? open-data plan? IRB/consent stated?
[Fix queue] <ordered, with owners and dates before the AoE cutoff>
```
