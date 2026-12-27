---
name: hpca-submission
description: Use when auditing an HPCA submission for the two-step July gate on HotCRP, the 11-page main-body limit, the IEEE template, double-blind anonymity plus the all-authors reference rule, the AI-use disclosure, artifact-link scrubbing, and final-week sequencing before the paper deadline.
---

# HPCA Submission

Use this for an HPCA paper submission audit. Reopen the current
`20XX.hpca-conf.org` call for papers, the HotCRP portal, and the IEEE template
before giving deadline-ready advice — every cap and date below is a cycle snapshot.

## The two-step July gate

HPCA collects an **abstract-and-conflict registration** roughly a week before the
full paper, both on HotCRP (`hpca<year>.hotcrp.com`). The registration step is not a
placeholder: it finalizes the conflict list and seeds reviewer assignment, so a
missed registration can forfeit the paper slot even if the PDF is ready. For HPCA
2027 **registration closed July 24, 2026 and the paper deadline was July 31, 2026
(AoE)**. Both have passed; no HPCA 2028 call was found on 2026-12-27.

- Register the real title, abstract, authors, topics, and complete per-author
  conflicts by the registration cutoff — not placeholders you plan to fix. In 2027 the
  **title and author list could not change after registration** (author order could; the call
  also let authors email the chairs about a change at least 48 hours before the paper deadline), and
  a title, abstract, or conflict list that does not match the paper risks desk rejection.
- Name a **senior author who may be asked to serve as a light-PC reviewer** (at most 6
  papers), or claim one of the call's exemptions. Late reviews by that author delay the
  release of your own paper's reviews.
- Treat the paper step as a second hard deadline, not an extension of the first.

## Format and anonymity audit

- Apply the call's LaTeX template without margin, font, or spacing hacks. HPCA 2027
  capped the paper at **11 pages excluding references**, with a minimum
  **10pt font and 12pt leading**, captions at 9pt or larger, US Letter, page numbers, and
  a title-page banner with the submission number and confidentiality notice.
- References are **unlimited and uncounted** — but **each reference must list all of
  its authors**, or the paper can be rejected. Never abbreviate an author list with
  "et al." in the bibliography to save space.
- Enforce double-blind: no author names anywhere outside the HotCRP form, scrubbed
  PDF metadata, and fully anonymized artifact links (repositories, dataset hosts).
- Keep references **de-anonymized**: cite your own prior work in the third person,
  but do not remove or blind citations for anonymity. The one exception is your own
  arXiv, CAL, or non-archival workshop version: the paper may ignore it, you declare it
  on the form, and an arXiv version calls for a **modified title** at HPCA.
- Disclose any AI-generated content twice: in the **acknowledgments** (system,
  sections, level of use), and in an appendix titled **"AI use"** placed after the
  references, which does not count toward the page limit. Keep both anonymous. For
  grammar editing the call recommends, but does not require, disclosure.

## Blocking risks

- Missed abstract-and-conflict registration, or an incomplete conflict list.
- Overlength main text or a modified template.
- A reference that omits authors (a stated reject trigger), or a bibliography blinded
  for anonymity.
- Author identity leaking through PDF metadata or a non-anonymized artifact link.
- Headline numbers with no named instrument (simulator/fidelity or machine/state).

## Desk-reject and triage table

| Trigger | Severity at HPCA | Repair window |
|---|---|---|
| Missed registration step | Lost paper slot | None after the cutoff |
| Overlength main text | Breaks the 11-page rule; assume rejection | None after the deadline |
| Template tampering | Breaks the format rules; assume a chair flag | None |
| Reference omits authors | Reject per CFP | Only before the deadline |
| Identity leak in PDF or artifact link | Breaks double-blind; assume rejection | None |
| Missing AI-use disclosure or "AI use" appendix | Policy flag | Fixable before the deadline |

## Final-week sequence for a simulation-plus-silicon paper

1. Freeze the mechanism description and figure set; renumber so reviewers can
   cross-reference.
2. Regenerate every figure from a scripted pipeline so PDF and artifact cannot
   diverge.
3. Verify each bibliography entry lists all authors, then scrub PDF metadata and
   anonymize every artifact URL.
4. Confirm the HotCRP abstract matches the PDF abstract, all fields are filled, and
   status reads **submitted** (not saved).
5. Re-run the registration-vs-paper check: the conflict list from step one still
   matches the author list.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue hpca-skills   # from a clone of the AJS repository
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
[HPCA readiness] Ready / Needs fixes / Not ready
[Gate step] registration / paper
[Blocking checks] <registration/page/template/anonymity/references/AI-disclosure>
[Instrument risk] <one un-anchored number, or none>
[Desk-reject risk] <one issue>
[Fix order] <ordered fixes before the deadline>
```

Recheck the current CFP before trusting any number here: the 11-page cap, the
registration-to-paper gap, and the AI-disclosure wording are all per-edition.
