---
name: sigmetrics-submission
description: Use when auditing an ACM SIGMETRICS submission for HotCRP readiness, covering the choice among the three rolling deadlines (summer/fall/winter), the separate abstract-registration step, the 20-page single-column acmsmall budget plus unlimited references and a correctness-only appendix, double-anonymous review (and the Operational Systems Track exception), track selection, the reviewer-nomination, AI-use, reproducibility, and ethics declarations, POMACS publication, and desk-reject triage before the AoE cutoff.
---

# SIGMETRICS Submission

Run this audit before uploading to the per-deadline SIGMETRICS HotCRP site. SIGMETRICS research
papers are published as **journal articles in POMACS** (Proceedings of the ACM on Measurement and
Analysis of Computing Systems), submitted on a **three-deadlines-per-year rolling model**, so the
submission is judged like a journal manuscript that also earns a conference slot. Every number
below was read directly from the SIGMETRICS 2027 call on 2026-12-27 (see
`resources/official-source-map.md`); treat them as a one-cycle snapshot and reopen the live call
first.

## Choose the deadline first

SIGMETRICS has **three deadlines a year** — summer, fall, winter — each on its own HotCRP site.
This is the biggest departure from a single-annual-deadline conference:

- Every deadline feeds the same POMACS journal; there is no "main" deadline.
- Papers accepted from the **summer and fall** deadlines appear in POMACS **before** the
  conference; a winter acceptance publishes in the following issue. Pick the deadline whose
  notification and publication timing fits your goals (graduation, a job-market cycle, the
  conference you want to present at).
- SIGMETRICS 2027 dates, all 23:59 **AoE**, hard: **Summer** abstract Jul 3 / paper Jul 10 2026
  (closed); **Fall** abstract Oct 2 / paper Oct 9 2026 (closed); **Winter** abstract **Jan 4** / paper
  **Jan 11 2027**, notification Mar 10 2027 — the **next open deadline** as of 2026-12-27, on
  `sigmetrics27winter.hotcrp.com`. No SIGMETRICS 2028 call is published yet.

## The two-step deadline

Each deadline separates **abstract registration** from **paper submission**, both AoE:

- **Abstract registration** locks title, abstract, authors, conflicts, and **track** roughly a
  week early. Miss it and the system will not accept the PDF later.
- **Paper submission** uploads the anonymized PDF a week after. Register with the *real* title and
  abstract — a submission without a substantive title and abstract at the registration deadline is
  rejected without notice. The author list is expected not to change after the last submission.

## Track selection

Select the track that matches your evidence on the submission site:

- **Theory** (stochastic processes, queueing, scheduling, caching theory, algorithms, control).
- **Measurement & Applied Modeling** (principled measurement/simulation of real systems —
  networking, distributed systems, architecture, cloud, edge/IoT, HPC).
- **Systems** (design, implementation, or practical evaluation of systems, with a contribution to
  modeling and performance analysis before the empirical validation).
- **Learning** (ML/AI algorithm design and analysis, or learning *for* systems, with guarantees).
- **Operational Systems Track** (deployed systems in significant real-world use).

These are the **five tracks** of both the 2026 and 2027 calls. Pick **one**; a second only for papers
with a strong interdisciplinary element. You must also select one or more **topics** on the site.

## Format and page budget

- **ACM `acmsmall`** single-column template, unmodified. This is the journal (POMACS) format, not a
  two-column conference style.
  Use `\documentclass[acmsmall, screen, review]{acmart}` and submit a printable PDF. Papers that
  violate the formatting rules are returned without review.
- **Page budget (verify per cycle):** SIGMETRICS 2027 allows **up to 20 pages** of technical content
  including all tables and figures, **plus unlimited pages for references**. No changes to margins,
  spacing, or font sizes from the style files.
- Editorial compression, not template tampering, is how you recover space. A proof-heavy paper that
  only fits by shrinking the model description is over-scoped for the body — move derivations to the
  appendix.
- **Appendix: extra and unlimited in length, but restricted in purpose.** It does not count toward the
  20 pages; it may only justify the technical correctness of claims made in the body (proofs,
  additional experimental validation). Reviewers are not obliged to read it, and novelty is judged
  from the body.

## Declarations the call requires (SIGMETRICS 2027)

- **Reciprocal reviewer nomination** (new for Fall/Winter): one senior co-author, with experience
  equivalent to an assistant professor or higher and at least two related peer-reviewed papers, must
  be nominated as a referee. Omitting a suitable nominee leads to rejection. Exempt: submissions with a TPC-member
  co-author or without a senior co-author.
- **AI/LLM use:** its extent must be disclosed **in the Methods section**. Hallucinated or factually
  incorrect content leads to summary rejection.
- **Reproducibility declaration:** state at submission which data, code, and artifacts will be released
  and where (preferably Zenodo or similar), or why not.
- **Ethics attestation:** attest during submission that the work meets your institution's ethical
  standards; an ethics subsection is encouraged for work with users or user data.
- **Conflicts:** declare conflicts with PC members truthfully; missing or false ones can mean rejection.

## Double-anonymous sweep

SIGMETRICS runs **double-anonymous** ("double-blind") review: make a good-faith effort to
anonymize; do not identify yourself explicitly or by implication.

```bash
# Mechanical pass on the submission PDF and any anonymized artifact archive
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'
pdftotext paper.pdf - | grep -nEi 'github\.com/[a-z0-9-]+|our (system|prior) work|acknowledg|grant|university of' | head
unzip -l artifact.zip | grep -Ei '\.git/|\.DS_Store|/home/|/Users/' | head
```

The SIGMETRICS-specific leaks: a system named after your group, a trace whose provenance names your
institution, a self-citation phrased in the first person, a cluster path in a simulation script.
Only **non-destructive** anonymization is required: a system name may stay if reviewers need it.
arXiv posting is allowed, preferably far from the deadline and without wide announcement.
**Exception:** the **Operational Systems Track** may reveal the deploying organization or the
deployed system where needed, but its submissions stay anonymous — confirm which track's rules apply before scrubbing.

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Technical content over 20 pages | Returned without review | Cut, or move proofs/validation to the unlimited appendix; references do not absorb body text |
| New contributions placed in the appendix | Misuse; may go unread | The appendix may only support correctness; move the contribution to the body |
| No senior co-author nominated as reviewer (and not exempt) | Named rejection ground | Nominate one before the deadline |
| AI/LLM use not disclosed in the Methods section | Policy violation | Add the disclosure |
| Two-column or non-acmsmall template | Named desk-reject ground | Recompile in single-column acmsmall |
| Identity leak in PDF, plots, or code (Operational track: the deployer's or system's name is allowed) | Anonymity violation | Re-anonymize and re-host; scrub PDF metadata |
| Abstract not registered by the earlier date | No submission slot exists | Nothing fixes this post-AoE — calendar it now |
| Wrong track selected | Poor reviewer match | Fix at registration; a second track only if truly interdisciplinary |
| Same paper under review elsewhere (incl. a paper still in the SIGMETRICS process) | Simultaneous-submission violation | Withdraw one |
| SIGMETRICS reject from the last 12 months (not a Resubmit) | Ineligible | Submit elsewhere |

## Final-week order of operations

1. Choose the deadline and confirm its abstract and paper dates on the current HotCRP site.
2. Freeze the model/theorem and the evaluation early; references can churn, the argument cannot.
3. Register title/abstract/authors/conflicts/track/topics and the reviewer nominee before the registration cutoff.
4. Build the anonymized artifact (model, seeded simulator, trace scripts) and reference it.
5. Run the mechanical anonymity checks on the *final* PDF and archive, not drafts.
6. Re-download the uploaded PDF and read it cold to confirm it is the file you meant.

## Reverify each cycle

- The three deadline dates and abstract-vs-paper offsets (they move every cycle).
- The page budget and which acmsmall revision is required.
- The track list and each track's anonymity policy (Operational Systems differs).
- The reviewer-nomination, AI-disclosure, and reproducibility-declaration rules.
- Whether an artifact/reproducibility track runs (none is described on the 2027 site as of 2026-12-27).

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue sigmetrics-skills   # from a clone of the AJS repository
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
[SIGMETRICS submission status] ready / blocked / needs work
[Deadline] summer / fall / winter <cycle> — abstract + paper dates confirmed?
[Registration] title/abstract/authors/conflicts/track locked by the earlier deadline? yes/no
[Format] pages used (body), acmsmall single-column compliance
[Declarations] reviewer nominee / AI use in Methods / release plan / ethics attestation done? yes/no
[Anonymity] clean / leaks: <where> (note Operational-track exception if applicable)
[Fix queue] <ordered, with owners and dates before the AoE cutoff>
```
