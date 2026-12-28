---
name: jcp-submission
description: Use when running the final pre-submission preflight for a Journal of Consumer Psychology (JCP) manuscript — manuscript type and length, APA formatting, double-blind anonymization, the open-science / data-materials package, and the Wiley Research Exchange portal. Final checks; it does not draft content.
---

# Submission Preflight (jcp-submission)

## When to trigger

- "Submitting this week" — last check before uploading to JCP
- Unsure which manuscript type your paper is, or whether it fits the length limit
- Confirming APA formatting, anonymization, and the open-science deposit are in order
- Assembling the data/materials/code package and disclosure statements

## Process facts (核验于 2026-12-27；以官网为准)

> **Submission pause.** SCP announced on December 23, 2026 that manuscripts submitted January 1–31, 2027 (new papers and revisions) can be uploaded but will not be assigned or enter review until **February 1, 2027**; no revisions fall due in January. Questions: jcpeditor@myscp.org. Source: https://myscp.org/news/30903/

- JCP is the journal of the **Society for Consumer Psychology (SCP)**, APA Division 23, published by **Wiley** (it migrated from Elsevier). pISSN 1057-7408, eISSN 1532-7663. **Editor-in-Chief: David Wooten through December 31, 2026** (Co-Editors Rajesh Bagchi and Aparna Labroo); **from January 1, 2027, Rajesh Bagchi (Virginia Tech)**, term through 2029, with co-editors Mathew S. Isaac, Anne-Kathrin Klesse, Blakeley B. McShane, and Echo Wen Wan as signed on the December 23, 2026 notice. The incoming team handles all new submissions from January 1, 2027. Submission is via **Wiley Research Exchange**, not ScholarOne: the author guidelines give **https://authors.wiley.com/journal/JCPY**. The old mc.manuscriptcentral.com/jconsumerpsychology address is outdated.
- **Manuscript types**: **Research Article** (≤50 double-spaced pages including abstract, references, tables, and figures); **Research Report** (**<4,000 words** excluding abstract, references, tables, and figures); **Conceptual Review** (≤50 pages, same counting); **Research Dialogue** (by invitation: target articles ≤50 pages, commentaries and rejoinders ≤30).
- **Formatting**: **APA Style**; the author guidelines name the **6th edition** and have not been updated to the 7th. Double-spaced, single column, not justified. **Abstract at most 175 words**; keywords are required but no number is given. Tables follow the references, then figures, with insertion points marked in the text. File in the word processor's native format.
- **Review model**: **double-blind**, typically at least two reviewers. Remove author identifiers from the manuscript, appendices, figures, and tables, and **do not disclose where the data were collected**; restore it after acceptance.
- **Methodological Details Appendix (MDA)**: **required for every empirical manuscript** at submission — full question and scale wording, scenario text, sample stimuli, extra statistical detail.
- **Open science**: JCP is committed to transparency and reproducibility and to APA ethical standards. Authors may **pre-register** with an analysis plan in an independent registry (OSF Registries/AsPredicted); **data sharing is expected**: at first submission you commit to sharing data on request and state who collected and analyzed the data, when, and where; **with a revision you must supply a link to the data stored online**, accessible to the editor and AE. Say at submission if legal or ethical limits prevent sharing.
- **Fees**: subscription-route authors pay no publication fee, and the author guidelines mention no submission fee. An APC applies **only if you choose open access** — **$3,940 USD / £2,630 GBP / €3,320 EUR** per the Wiley funded-access page (search rendering, 2026-12-27; it was $3,570 in June 2026); a Wiley Open Access Account may cover it.
- **Rejected papers**: a manuscript JCP rejected will not be considered again, even revised. A completely new manuscript that grew out of it needs new studies, a new conceptualization, and a new write-up per editor invitation, and the cover letter must give the earlier manuscript number.

## Preflight checklist

### Manuscript type & length
- [ ] Correct type chosen (Article / Report / Review / Dialogue)
- [ ] Research Article ≤50 double-spaced pages **including** abstract/refs/tables/figures
- [ ] Research Report **<4,000 words** excluding abstract/refs/tables/figures
- [ ] Abstract ≤175 words, no references; keywords included

### Format & anonymization
- [ ] **APA Style** throughout (headings, citations, references, statistics, tables/figures)
- [ ] Double-spaced; separate title page with author information, author note, acknowledgments, funding
- [ ] Methodological Details Appendix ready (empirical papers); cover letter ready
- [ ] Manuscript **anonymized** for double-blind review (no author names, no self-identifying citations in the body, no data-collection location, scrubbed file metadata)
- [ ] Effect sizes and CIs reported; tables not asterisk-only

### Open science & disclosures
- [ ] Pre-registration links included where studies were registered; deviations described
- [ ] **Data + materials + analysis code** deposited with a review-accessible (anonymized) link: ResearchBox, or a Dataverse that offers anonymous preview URLs; OSF only for a project you already have (no new OSF projects since 2026-11-16, and all become read-only after 2027-02-19, https://www.cos.io/osf-changes, read 2026-12-28)
- [ ] All conditions and measures disclosed; sample-size determination and exclusion rules stated
- [ ] Ethics/IRB certification; conflicts of interest (write "Conflicts of interest: none" if none); funding, including a statement if there was none; who collected and analyzed the data
- [ ] Confirmed the paper is not under review elsewhere; AI not listed as an author, and AI use disclosed in the Acknowledgments, Methods, or figure captions as [Wiley's AI guidelines](https://www.wiley.com/en-us/publish/article/ai-guidelines/) require

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jcp-skills   # from a clone of the AJS repository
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

- Submitting a one-mechanism finding as a 50-page Article (or four studies as a Report)
- Leaving author-identifying citations or file metadata in a double-blind submission
- Treating open data/materials as a post-acceptance chore instead of preparing it now
- Asterisk-only tables with no effect sizes/CIs (fails the rigor-era bar)
- Going to the old ScholarOne or Elsevier address — submissions go through Wiley Research Exchange
- Uploading an empirical paper without the Methodological Details Appendix

## Output format

```text
【Manuscript type】Article / Report / Review / Dialogue (+ length compliant? abstract ≤175 words? Y/N)
【APA format】headings/citations/stats/exhibits APA-compliant? [Y/N]
【Anonymization】body + metadata scrubbed for double-blind? [Y/N]
【Open science】preregistration links + data/materials/code deposited? [Y/N]
【Disclosures】conditions/measures, exclusions, ethics, COI, funding? [Y/N]
【MDA】Methodological Details Appendix ready (empirical papers)? [Y/N]
【Portal】Research Exchange link opened from the Wiley author page; January 2027 pause considered? [Y/N]
【Next step】submit, then jcp-review-process for what to expect
```
