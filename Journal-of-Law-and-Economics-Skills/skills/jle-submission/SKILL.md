---
name: jle-submission
description: Use when running the final pre-submission preflight for a The Journal of Law and Economics (JLE) manuscript via the Editorial Manager portal — the single-blind title page, the US$100 submission fee, the 150-word abstract, the per-coauthor JLE disclosure form, and the replication-policy readiness. Final checks; it does not draft content.
---

# Submission Preflight (jle-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on JLE's Editorial Manager site
- Unsure which files, fee, and declarations the JLE submission expects
- Confirming the single-blind front matter (title page with author names) is right — not anonymized
- Confirming the paper is replication-policy-ready should it advance

## Process facts (检索于 2026-12-27；以官网为准 — the live page refuses automated reads, so these come from an archived copy and search renderings; see the source map, and re-confirm on journals.uchicago.edu/journals/jle)

- JLE is published by the **University of Chicago Press** and sponsored by the University of Chicago Booth School of Business and Law School; it is the founding journal of law and economics (since 1958). Submission is through the **JLE Editorial Manager** site.
- **Single-blind review:** authors' identities are visible to referees; referees are anonymous. **Do not anonymize the manuscript.** Include a **title page with every author's name, e-mail address, and affiliation.**
- **Disclosure form (no form, no review):** upload the **JLE disclosure statement form, one per coauthor**, with every submission, revisions included, even when there is nothing to disclose. Only the JLE's own form is accepted, and it also asks whether IRB approval was obtained.
- **AI use:** if a large language model substantially informed, shaped, or wrote the submission (code included), say so briefly in the **acknowledgment footnote** and give the detail in the text or an appendix.
- **Submission fee:** **US$100**, required for all manuscripts **beginning May 1, 2026**; **editorial review does not proceed until the fee is paid**; the fee is **non-refundable**.
- **Editors (November 2026 issue):** Elliott Ash, Matthew Backus, Dennis W. Carlton, Dhammika Dharmapala, Paul Heaton, Richard Holden, Thomas J. Miles, Sam Peltzman, Kevin R. Williams (re-verify the masthead before submission).
- **Citation style:** any reasonable style is fine **at submission**; the Chicago author-date style sheet applies to accepted papers.
- **Cover letter:** optional, but use it to tell the editors if data are proprietary or the data policy cannot be met. It is built into the PDF that referees see, so keep referee suggestions out of it. If you suggest reviewers in the portal, name **at least five** or the list is ignored.
- **Data & replication:** the JLE data policy requires data, programs, and computation details **available for replication before publication**; you need not deposit at submission, but the paper must be buildable into a replication package (`jle-replication-package`).
- **Abstract:** **150 words, strict.** **Format:** double spaced, Word preferred (LaTeX and PDF accepted), each table and figure on its own page.
- **Manuscript length:** the instructions read for this pack (archived 2024-12) state no limit; check the live page.

## Preflight checklist

### Front matter (single-blind)
- [ ] **Title page** with every author's name, affiliation, and contact — manuscript **not** anonymized
- [ ] Abstract is **150 words or fewer**
- [ ] Acknowledgment footnote includes funding and, if an LLM was used substantially, the AI note (JEL codes and keywords are not mentioned in the instructions)

### Format & style
- [ ] Citations and reference list in one consistent style (Chicago author-date saves work after acceptance)
- [ ] Double spaced; each table and figure on a separate page
- [ ] Tables and figures legible with **standard errors and clustering level** reported; notes self-contained
- [ ] Appendix / online appendix prepared and separated from the main paper
- [ ] Live instructions page checked for any length limit; pages numbered

### Files, fee & policy readiness
- [ ] Manuscript and exhibits uploaded as the Editorial Manager site requires
- [ ] **US$100 submission fee** ready to pay (non-refundable; review will not start until paid)
- [ ] Replication package buildable; data-availability statement drafted
- [ ] Restricted/sealed legal data: flagged in the cover letter; access path documented; synthetic extract planned

### Declarations
- [ ] **JLE disclosure statement form uploaded for every coauthor** (interested parties giving ≥ $10,000 over three years; IRB status)
- [ ] Confirmed not under review elsewhere; AI not listed as an author

## What JLE does NOT require (so you don't import a sibling's rules)

Authors coming from AEA or Econometric Society journals often over-prepare in the wrong direction. At JLE:

- **No manuscript anonymization.** The AEJs currently ask for an anonymized manuscript (the AEA is running a trial of double-blind review); JLE is single-blind — leave your name on the title page.
- **No society-membership gate.** Unlike Quantitative Economics (Econometric Society membership) you need not be a member to submit.
- **No openICPSR pre-acceptance pipeline.** Unlike AEA journals, JLE does not run a Data-Editor reproducibility verification through openICPSR; its requirement is documentation and availability for replication before publication — important, but a different process.
- **No CC-BY open-access mandate by default.** JLE is a subscription journal. Gold open access is optional, at the editor's discretion, mainly for authors whose funder requires it ($2,500 for CC BY-NC as last read; confirm with the office).

Confirm each against the current instructions page rather than carrying a habit from another journal.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jle-skills   # from a clone of the AJS repository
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

## Anti-patterns

- **Anonymizing the manuscript** — JLE is single-blind; the title page must carry author names
- Submitting before paying the **US$100 fee** (editorial review will not begin)
- Assuming the fee is refundable, or letting the abstract run past 150 words
- Uploading one joint disclosure letter instead of the JLE form for each coauthor (the paper is not reviewed)
- Exhibits missing standard errors / clustering level
- Treating the replication policy as irrelevant at submission, then scrambling before publication

## Worked vignette (illustrative)

An author about to submit a tort-reform paper runs the preflight and catches three things a JLE desk would flag. First, the manuscript had been anonymized out of habit — wrong for single-blind JLE; the author restores the title page with names and contact. Second, there was one joint conflict-of-interest letter; the author replaces it with a **JLE disclosure statement form for each coauthor**, since the paper would not be reviewed without them. Third, the **US$100 fee** (effective May 1, 2026) was not budgeted; the author confirms payment is ready, since editorial review will not begin until it is paid. The replication package is buildable and the data-availability statement drafted. The abstract runs 190 words, so the author cuts it to the 150-word limit before pressing submit.

## Output format

```
【Front matter】title page named (NOT anonymized) + abstract ≤150 words? [Y/N]
【Style】consistent citations; SEs + clustering in exhibits? [Y/N]
【Length】no limit is stated in the instructions (checked 2026-12-28); live page rechecked? [Y/N]
【Fee】US$100 ready to pay (non-refundable)? [Y/N]
【Replication readiness】package buildable + DAS drafted? [Y/N]
【Declarations】JLE disclosure form per coauthor; AI-use footnote if needed; not under review elsewhere? [Y/N]
【Next step】submit via Editorial Manager → jle-rebuttal after the decision
```

## Last-mile sanity pass

Right before pressing submit, confirm the four items most likely to trigger an avoidable delay: the **title page is present and names every author** (single-blind), the **US$100 fee is queued** (review will not start otherwise), a **JLE disclosure form is attached for each coauthor**, and every **exhibit reports SEs with the clustering level**. Then re-open the live instructions page once more to re-verify anything marked 待核实 — fee mechanics, editors, and the AI rule are the volatile fields.

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — pre-submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official UChicago Press / JLE URLs behind every fact
