---
name: sigir-submission
description: Use when auditing a SIGIR full or short paper before the deadline — the 9-page full-paper and 4-page short-paper budgets with appendices counted inside, ACM sigconf anonymization, per-track OpenReview/EasyChair venues, the author-as-reviewer duty, the OpenReview profile and author-list freeze, cross-track double-submission bans, AI-use disclosure, and desk-reject triage for the ACM SIGIR conference.
---

# SIGIR Submission

Run this audit before anything is uploaded to a SIGIR OpenReview group. SIGIR is a
multi-track venue where the same manuscript can be legal in one track and
desk-rejectable in another, so the audit starts with "which track is this PDF for?"
and only then checks format. Reopen the current edition's track page — every number
below is a SIGIR 2027 anchor (verified on sigir2027.org 2026-12-27, including the short-paper,
industry and policies pages published since November), not a permanent rule. Deadlines are
23:59 AoE.

## The two-format trap

SIGIR's full and short formats are not a long and a short version of the same bar.
A 4-page short paper is a complete argument about one focused finding; a 9-page full
paper is expected to carry a rounded evidence program (multiple collections, ablations,
significance tests, efficiency notes). The most common self-inflicted wound is
submitting a compressed full paper as a short paper — reviewers see missing evidence,
not admirable focus.

| Check | Full papers | Short papers |
|---|---|---|
| Deadlines (AoE) | Abstract January 14, paper January 21, 2027 | Abstract January 30, paper February 4, 2027 |
| Page budget | ≤ 9 pages, references excluded (+1 page after acceptance) | ≤ 4 pages, references excluded (+1 page after acceptance) |
| Generative-AI disclosure | Dedicated section; does not count toward the limit | Same |
| Appendices | Count **inside** the budget (2027 wording: everything except references) | Same — no appendix escape hatch |
| Template | ACM `sigconf` (`\documentclass[sigconf,natbib=true,anonymous=true]{acmart}`) / Word Interim; CCS concepts + keywords required for review | Same (the full-paper guidelines apply) |
| Review | Double-anonymous, fully anonymized | Double-anonymous, fully anonymized |
| Submission venue | OpenReview `ACM.org/SIGIR/2027/Conference` | OpenReview `ACM.org/SIGIR/2027/Short_Papers_Track` |
| Reviewing duty | Nominate one qualified author per submission (5 reviews); the same person at most twice | Same process; "more details to follow" |
| Author list | Frozen at the abstract deadline (Jan 14, 2027); all authors need complete OpenReview profiles (DBLP linked if ≥ 10 DBLP papers) | Frozen at its own abstract deadline (Jan 30, 2027); same profile rule |

The appendix rule is the sharpest edge on this table: unlike NeurIPS-style venues,
SIGIR gives you no unlimited appendix after the references. Proofs, prompt listings,
extra tables — either they fit in the budget or they move to the cited repository. The one
exemption in 2027: the required generative-AI disclosure is not counted. The full-paper
desk-reject list still names "any other content except for the references after page 9", so keep
the disclosure short and ask the program chairs before letting it be the only thing past page 9.

**Start OpenReview profiles today.** A new profile can take up to two weeks to approve, especially with a
public e-mail address, and every author needs a complete one before the abstract deadline.

## Anonymization for IR papers specifically

Generic double-blind advice misses the leaks IR papers actually have:

- **The system name.** If your ranker is already public under the same name (arXiv,
  a leaderboard, a plugin for Anserini/PyTerrier), the name itself de-anonymizes.
  The SIGIR 2027 policies page allows arXiv drafts, web posting and talks, so a public preprint is
  no violation; still rename the system for review and never link the submission to the preprint.
- **Leaderboard submissions.** MS MARCO / TREC-style leaderboards show team names and
  dates. Do not cite your own leaderboard row in a way that only the submitting team
  could.
- **Proprietary query logs.** "Queries sampled from our commercial search engine's
  logs in country X" can identify the company. Genericize the description, keep the
  statistics.
- **Self-citations** in third person; **repository links** anonymized (e.g., an
  anonymous.4open.science mirror); **PDF metadata** stripped. Do not omit or blank out an important
  reference in the name of anonymity — the 2027 policy forbids that too.

## Policy gates (SIGIR 2027 full-paper call and policies page)

- **Parallel submission = desk reject**, regardless of how the other venue decides; SIGIR
  2027 refers concurrent submissions (including to another SIGIR 2027 track) to the ACM
  Ethics & Plagiarism Committee.
- **Cross-track double submission inside SIGIR is banned** — e.g., the dataset you
  submit as a Resource paper cannot also be the novel contribution of your full paper.
  Decide which track owns each contribution before the abstract deadline.
- **Generative-AI use must be disclosed** in a dedicated section (e.g. the Acknowledgements): which
  tool, for what, whenever it created text, tables, figures, code, data or citations. Spelling,
  grammar and translation tools are exempt; if in doubt, disclose. An acknowledgement that names a
  person or grant still breaks anonymity, so at review time put only the AI statement there. AI tools
  cannot be authors. SIGIR 2027 adds a **Chair for Integrity and Robustness** running
  automated integrity and robustness checks — assume your PDF will be machine-screened.
- **The reviewer nominee is checked** for a record at SIGIR or related venues (CIKM, ECIR, EMNLP,
  WSDM, WWW, RecSys, SIGIR-AP, CCIR). A team with no qualified nominee may see its paper put into a
  lottery for the remaining review capacity.
- ACM authorship policy applies: the author list is final at the abstract deadline, camera-ready
  included.

## Desk-reject triage

| Trigger | Severity | Can it be fixed after the deadline? |
|---|---|---|
| Over budget (appendix counted in) | Desk reject | No |
| Wrong track's submission venue (OpenReview / EasyChair) | Desk reject or forced withdrawal | Usually no |
| Identity leak (name, log, leaderboard) | Desk reject | No |
| Parallel submission discovered | Desk reject at any time | No |
| Same content in two SIGIR tracks | Both at risk | Only by withdrawing one first |
| Incomplete OpenReview profile | Desk reject | No |
| Unqualified or over-used reviewer nominee | You are asked for another name; otherwise a lottery | Briefly |
| No significance testing on close results | Review-stage damage | Only before the deadline |

## Final-week sequence for a retrieval paper

1. Freeze runs: regenerate every table from versioned run files (TREC-format
   `runs/*.trec`) so the PDF, repository, and any leaderboard entry agree.
2. Re-run the significance script last — copy-pasted p-values from stale runs are a
   classic reviewer catch when the numbers moved.
3. Compress into the page budget by demoting per-query analyses to the repository,
   not by shrinking floats or tampering with `sigconf` spacing.
4. Anonymity sweep: PDF metadata, acknowledgments, repo URL, system name, log
   provenance.
5. Upload to the **correct track group**, complete the AI-disclosure and reviewer-nomination
   fields, and verify the OpenReview abstract matches the PDF abstract.

```bash
# Pre-upload checks that catch the silent killers
pdfinfo paper.pdf | grep -iE "author|creator"        # metadata identity leak
grep -inE "acknowledg|our (system|engine|company)" *.tex  # textual leaks
grep -c "documentclass\[sigconf" main.tex             # right ACM class
pdftotext paper.pdf - | grep -icE "p ?[<=] ?0\.05|t-test|significan"  # stats present?
```

## Abstract-deadline gotchas

The abstract deadline (a week before the PDF for full papers, five days for short papers in
2027) is a harder gate than teams expect; without an abstract there is no submission:

- The author list is frozen there: SIGIR 2027 permits no change "under any circumstances"
  afterwards. Treat title and track as frozen too.
- The abstract text should be the PDF's abstract, not a placeholder — reviewers bid
  on it, and a bait-and-switch abstract draws mismatched expertise.
- Conflicts-of-interest declarations and the reviewer nominee belong to this
  stage; chasing a nominee's consent during PDF week is a self-inflicted crisis.

## What this audit does not cover

Evidence quality lives in `sigir-experiments`; page-budget writing strategy in
`sigir-writing-style` and `sigir-supplementary`; track choice in
`sigir-topic-selection`. If the paper is a dataset or a replication, stop here and
re-route: Resources (6 pages, single-anonymous) and Reproducibility and Replicability (9 pages,
double-anonymous) have their own calls, both abstract February 4 and paper February 11, 2027.
A deployment story goes to the Industry Track (papers up to 10 pages, single-anonymous, abstract
January 14, everything else January 21, 2027).

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue sigir-skills   # from a clone of the AJS repository
```

It reports, with a location for each finding:

- this venue's machine-readable limits, review mode and required statements, when the venue has a
  rules block (`--list-venues`);
- citations ↔ references;
- table and figure numbering, cross-references and standard-error notes;
- abstract numbers traced to the tables;
- placeholders and tracked changes.

**The preflight page check uses the full-paper limit (9 pages).** It will not catch a short paper over 4
pages or a Resource paper over 6, and it wrongly fails a 10-page Industry paper: check those by hand.

With the Research Toolkit pack installed, `rt-submission-readiness` runs the same check as stage 0
of the full pre-submission pipeline (scorecard → referee panel → polish → cover letter). Anything
it lists as *not checked* still needs the manual items below.

## Output format

```text
[SIGIR readiness] Ready / Needs fixes / Wrong track / Not ready
[Track + group] full / short + OpenReview group id
[Budget check] <pages used>/<budget>, appendix-inside-budget confirmed yes-no
[Anonymity risks] <system name / leaderboard / logs / metadata / links>
[Policy gates] parallel-submission, cross-track, AI-disclosure, reviewer-nomination + OpenReview-profile status
[Fix order] <ordered blocking fixes>
[Reopen first] <current track page URL to re-verify dates and budgets>
```
