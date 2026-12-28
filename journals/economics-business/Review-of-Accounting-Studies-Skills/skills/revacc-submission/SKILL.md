---
name: revacc-submission
description: Use when a Review of Accounting Studies (RAST) manuscript is close to submission and needs the Editorial Manager preflight — anonymization for double-blind review, the submission fee and its deadline, file completeness, and format compliance. Runs the preflight; it does not polish prose (revacc-writing-style) or plan the review cycle (revacc-review-process).
---

# Submission Preflight (revacc-submission)

## When to trigger

- The manuscript is finished and you are about to upload to Editorial Manager
- You need to confirm the double-blind anonymization is complete
- You must budget for and schedule the submission fee within its deadline
- You are deciding between the regular journal and the **RAST Conference** submission path
- You need a final completeness check on files, abstract, and formatting

## RAST submission mechanics (verify before relying)

| Item | What to do | Status |
|------|------------|--------|
| Portal | Submit through **Editorial Manager** (editorialmanager.com/rast) | journal notice "as of December 19, 2025" and the London Business School (LBS) RAST page, re-verified 2026-12-27. The "Submit your manuscript" button on the journal home links there too (March 2026 snapshot). The Springer guidelines (Feb 2026 snapshot) still say the journal "recently switched" system and link to SNAPP; the LBS page names SNAPP only for the 2026 conference call |
| Submission fee | **USD $500**, payable **within 7 days** or the manuscript is removed (desk rejection refunds the fee minus a **US$75** admin charge) | journal fee notice + LBS RAST page, re-verified 2026-12-27; pay only after submitting, quoting the submission ID; no fee for resubmissions while the paper is under review |
| Managing Editor | **Lakshmanan (Shiva) Shivakumar** (London Business School) | LBS RAST page, re-verified 2026-12-27; re-verify masthead |
| Review model | **Double-blind** — anonymize the manuscript fully | journal notice (Dec 2025) and Springer guidelines (Feb 2026 snapshot), re-verified 2026-12-27 |
| Abstract limit | **150 words maximum**; 4 to 6 keywords | journal notice and "Abstract—additional information" in the guidelines, re-verified 2026-12-27. The same guidelines page still carries Springer's generic "150 to 250 words" sentence: the journal-specific 150 is the binding one |
| Length | No page or word limit is stated in the guidelines | Feb 2026 snapshot, re-verified 2026-12-27 |
| Conference path | Annual conference; papers **not** accepted for it "may still be considered" for the journal. The 2026 RAST–IASB call closed on May 22, 2026 (conference December 4–5, 2026); no later call was found | LBS RAST page, re-verified 2026-12-27 |

Always re-check fee, abstract limit, length, and editor on the official Springer page (link.springer.com/journal/11142) at submission time.

## Anonymize for double-blind review

Because RAST is double-blind, scrub author identity thoroughly — referees should not be able to infer the authors:

- Remove author names, affiliations, acknowledgements, and funding/grant identifiers from the manuscript file.
- Strip identifying metadata from the document and from any data/code file names.
- Neutralize self-citations ("Smith (2022) shows" not "in our prior work (Smith 2022)"); cite your own working papers without revealing authorship where possible.
- Remove conference/seminar acknowledgements and presentation footnotes that fingerprint the authors.

## File and format completeness

- **Title page** (separate, with author details, acknowledgements, disclosures and funding) vs. **anonymized manuscript** — keep them distinct. The guidelines warn that some of this is now entered in the submission system instead: author contributions and competing interests must be given in the interface, and only that version is published. (The same page still tells authors to put a "Declarations" section before the reference list; follow the interface, and keep anything identifying out of the blind file.)
- **Abstract** of at most 150 words, **4–6 keywords**; the guidelines do not ask for JEL codes.
- **Data availability statement** — required for all original research articles.
- **Ethics approval and informed consent** statements when the research involves human participants (experiments, surveys, interviews).
- **References** in APA (7th ed.) form; footnotes, never endnotes; manuscript in Word or LaTeX source.
- **Tables and figures** placed per the guidelines, self-contained, anonymized (see `revacc-tables-figures`).
- **Online appendix / proofs** for analytical papers; **data provenance** notes for empirical work.
- **ORCID**, **cover letter** (state the contribution and confirm no concurrent submission), and **LLM use** documented in the Methods section (AI-assisted copy editing of human-written text need not be declared; an LLM cannot be an author).
- A reconstructable **data-and-code** trail ready if requested in review (the Springer Nature data policy strongly encourages sharing and requires the statement above, but not a posted package).

## Fee logistics

Budget the **$500 fee** before you submit and pay **within the 7-day window** — a missed payment removes the paper from consideration regardless of quality. No invoice or payment request is sent: submit first, then pay with the submission ID (RAST-D-…). The official pages read on 2026-12-27 mention no fee waiver.

## Checklist

- [ ] Manuscript fully anonymized (names, affiliations, acknowledgements, metadata, self-cites)
- [ ] Separate title page with author details prepared
- [ ] Abstract ≤ 150 words; 4–6 keywords; data availability statement included
- [ ] Tables/figures self-contained and anonymized
- [ ] Analytical proofs / online appendix or empirical provenance trail included
- [ ] Cover letter states the contribution and confirms exclusivity
- [ ] Submission fee budgeted and payable within the deadline
- [ ] Conference vs. regular path chosen deliberately
- [ ] Fee, abstract limit, length, and editor re-verified on the official page

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue review-of-accounting-studies-skills   # from a clone of the AJS repository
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

- **Leaky anonymization:** self-citations or acknowledgements that reveal the authors.
- **Identifying metadata** left in the document or file names.
- **Missing the 7-day fee window**, auto-withdrawing an otherwise strong paper.
- **Trusting cached facts:** quoting last year's fee/limit without re-checking the official page.
- **Wrong path:** submitting to the conference issue when the regular track was intended (or vice versa).

## Output format

```text
【Portal】Editorial Manager (editorialmanager.com/rast)
【Anonymization】names/affil/ack/metadata/self-cites scrubbed? yes/no
【Files】title page / anon manuscript / abstract / keywords / proofs or provenance
【Fee】USD $500 within 7 days budgeted?
【Path】regular journal / RAST Conference issue
【Re-verify】fee + abstract limit + length + editor on official page
【Next skill】revacc-review-process
```
