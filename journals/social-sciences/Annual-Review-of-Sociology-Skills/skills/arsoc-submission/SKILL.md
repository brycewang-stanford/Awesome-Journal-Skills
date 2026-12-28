---
name: arsoc-submission
description: Use when running the final delivery preflight for a commissioned Annual Review of Sociology (ARSoc) review via the Annual Reviews production system — disclosure statements, reference/format compliance, figure permissions, and the transparency of the coverage account or any meta-analysis the review contains. Final checks; it does not draft content or handle the response letter (arsoc-revision).
---

# Delivery Preflight (arsoc-submission)

## When to trigger

- "Delivering soon" — last check before handing the commissioned review to Annual Reviews
- Unsure which files, declarations, and permissions the production system expects
- Confirming reference style, format, and figure specs are Annual Reviews-compliant
- Verifying transparency obligations for the coverage account and any quantitative synthesis the review reports

## Process facts (检索于 2026-12-27；以官网为准 — re-confirm on the Annual Reviews author pages)

- **Publisher / venue.** ARSoc is published by **Annual Reviews** (nonprofit), founded **1975** (ISSN 0360-0572 print / 1545-2115 online), as an **annual volume**; it is a **review series**, distinct from ASR/AJS (sociology's primary-research flagships), *Sociological Theory* (theory development), and the sister Annual Reviews of Psychology/Economics. Articles are **invitation-led**: "experienced researchers are invited by journals' Editorial Committees to write Annual Reviews articles." There is **no cold-submission portal for unsolicited manuscripts** — your **Production Editor sends the upload URL** before the due date.
- **How a topic gets onto the list / proposing one.** The **Editorial Committee sets the topic list and issues invitations**, and Annual Reviews accepts **emailed review proposals** for this journal (title, authors, CV links, ~150-word abstract, short rationale, no attachments); committees consider them at their annual meeting. See `arsoc-proposal-and-commissioning`.
- **Review/acceptance bar.** Submitted manuscripts are assessed for **accuracy, rigor, and balance** by one or more Editorial Committee members and/or an external reviewer. Publication is contingent on that approval: an invited article can be sent back for revision, moved to the next volume, or rejected.
- **Editors.** Co-editors **Douglas S. Massey & Mary C. Waters** (re-verified 2026-12-27 on the Annual Reviews team page — re-confirm on the Editorial Committee page, editors rotate).
- **Open access / fees.** "**Annual Reviews does not charge any author fees.**" All its journals have published under the library-funded **Subscribe-to-Open (S2O) model** since **2023**. Open access is decided volume by volume: if the subscription threshold is not met, the final article stays behind the paywall. Authors keep copyright and sign an exclusive license.
- **Disclosure (required).** The current policy collects a signed **disclosure of bias form from every author after acceptance**, and the resulting statement is printed in the article; it covers employment, consultancies, boards, holdings, patents, and funding from the past three years. The older author handbook (revised February 2020) also asks authors to disclose financial interests when they submit, so raise a known conflict early. Funding that is not a conflict goes in the Acknowledgments.
- **Generative AI.** AI "should not replace expert authors in initial generation of the article outline/précis and first draft"; it may be used to check completeness and improve readability. **Any use must be noted in the Acknowledgments**, and in the caption when AI made a figure. Annual Reviews runs every submission through an AI-text detector, and AI tools cannot be authors.
- **Preprints.** Authors may post a preprint or the accepted manuscript, with the journal acknowledgment Annual Reviews specifies; typeset proofs may not be posted.
- **Transparency of the review itself.** A pure review reports no new data. The transparency obligation bites on **your coverage account** (a documented, near-PRISMA-style search/selection record, from `arsoc-transparency-and-reproducibility`) and on **any meta-analysis/bibliometric analysis you contribute** — Annual Reviews asks for a data-availability statement where appropriate and FAIR deposit of the data.
- **Reference & format style.** ARSoc uses Annual Reviews' **unnumbered name-and-year (Harvard) style**, under the heading "Literature Cited": (Allen et al. 2009, Zhang 2010), with no comma before the year and an ampersand for two authors. It resembles ASA author-date but differs in detail. The checklist asks for references "formatted per journal specifications", so do conform before delivery. Footnotes are discouraged.
- **Figures / permissions.** One separate, editable or high-resolution file per figure, plus one PDF holding all figures; do not embed them in the text. Obtain permission for any reproduced exhibit, and pay any fee, **before** submitting.
- **Files.** Editable manuscript (Word or TeX), tables at the end or in their own editable file, and a PDF of the whole manuscript; double-spaced, 12-point.
- **Length / abstract limits.** **Abstract: 150 words maximum. Keywords: as many as 6.** Article length has no public number: it is assigned in the **letter of invitation** and includes figures and tables. The maximum number of references comes from your **Production Editor**.
- **Optional elements.** Summary Points (up to 8), Future Issues (up to 8), Terms and Definitions (up to 20), Reference Annotations (up to 10), Related Resources (up to 10), and Sidebars (50–200 words).

## Preflight checklist

### Article & files
- [ ] This is a **commissioned/invited** article delivered in the invited-article workflow (not a cold submission)
- [ ] Manuscript complete; references complete, accurate, and in Annual Reviews' name-and-year style
- [ ] Title page: title, author names, affiliations and emails, ORCIDs if available, corresponding author; up to 6 keywords; abstract of at most 150 words in review style
- [ ] Length within the figure in the invitation letter; reference count within the Production Editor's maximum
- [ ] Figures as separate files plus one combined PDF; reproduced exhibits have permission and attribution
- [ ] Unreviewed sources (preprints, working papers) avoided where possible and labelled as unpublished

### Transparency
- [ ] Coverage account documented (search strategy, inclusion/exclusion, saturation) — near-PRISMA where applicable
- [ ] Any meta-analysis/bibliometrics the review reports: data + code reproducible and depositable (DOI)

### Declarations
- [ ] Potential conflicts of interest known for every author and raised with the editor; ready to sign the disclosure form after acceptance
- [ ] Funding acknowledged
- [ ] Any AI use noted in the Acknowledgments (and in figure captions); AI not listed as an author

### Volatile re-confirms
- [ ] Assigned length and reference maximum, figure specs, disclosure form, S2O/OA status of the volume, current editors — re-checked on the Annual Reviews author pages and in editor correspondence

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue annual-review-of-sociology-skills   # from a clone of the AJS repository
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

- Treating ARSoc like a journal with a cold-submission portal — it is invited; deliver through the commissioned workflow
- Treating S2O open access as a pay-to-publish APC (it is not author-funded under S2O)
- Omitting the conflict-of-interest / bias disclosure Annual Reviews requires
- Asserting a length limit, fee, or editor name from memory rather than the live author pages
- Delivering a meta-analysis with no reproducible data/code, or a review with no documented coverage account

## Output format

```text
【Article type】commissioned/invited review (not cold submission)? Y/N
【References】complete + accurate + name-and-year style? Y/N
【Abstract + front matter】review-style abstract ≤150 words, ≤6 keywords, affiliations? Y/N
【Transparency】coverage account documented; meta-analysis (if any) reproducible? Y/N
【Disclosure】COI / bias disclosure + funding ready; AI use acknowledged? Y/N
【Figures】specs met; permissions secured? Y/N
【Volatile re-confirms】length / style / OA / disclosure / editors checked on Annual Reviews pages? Y/N
【Next step】deliver to Annual Reviews → arsoc-revision after the Committee letter
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight review scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Annual Reviews URLs and volatile facts
