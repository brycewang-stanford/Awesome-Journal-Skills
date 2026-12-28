---
name: jar-submission
description: Use when running the final pre-submission preflight for a Journal of Accounting Research (JAR) manuscript — the Wiley Research Exchange portal, double-anonymization, the tiered submission fee and one-week payment window, the article-type choice, and the data-and-code package JAR requires. Checks readiness to submit; it does not handle the post-decision response (jar-rebuttal).
---

# Pre-Submission Preflight (jar-submission)

## When to trigger

- "We're submitting this week" — the last check before hitting submit
- Unsure what the Wiley Research Exchange portal requires
- Verifying double-anonymization and that the fee will be paid in time
- Assembling the data-and-code package JAR posts on acceptance

> Always re-verify current fees, article-type rules, the portal URL, and policy wording on the official Chookaszian Center JAR pages and the Wiley author guidelines before submitting — specifics change. The verified key specs are below; the source map gives each item's read date.

## Verified JAR specs (confirm current values)

- **Submission portal:** Wiley Research Exchange / Atypon Rex at **wiley.atyponrex.com/journal/JOAR** (as of Oct 2, 2023).
- **Tiered submission fee (effective Jan 1, 2023):** **Tier One $750**, **Tier Two $500**, **Tier Three $50**; **all authors must reside in Tier Two/Three countries** to get the lower rate; previously a flat $500. The fee **must be received within one week of submission** or the paper is withdrawn; generally **non-refundable**, but a desk-rejected **non-conforming** submission may receive a **half refund**. A separate **$250 conference-registration fee** and a **$250 survey-proposal reviewer fee** exist.
- **Article types:** (i) **Regular Manuscripts**, (ii) **Surveys/Methodological Contributions** (standing call; separate proposal-review fee), (iii) **Registered Reports** (two-stage) — pick the right track.
- **Submission cap:** at most **four NEW papers per author over a rolling two-year period** (R&R resubmissions excluded).
- **Review:** **double-anonymized** for regular manuscripts (authors anonymize the manuscript).
- **Style:** JAR's own **author-date** house style with the year in square brackets, e.g. Jones and Smith [1992]; author names in capitals in the reference list; the list goes after the appendices and before tables and figures (not APA or numeric).
- **Conflicts of interest:** disclose every author's potential conflicts in the cover letter, the online system and the first footnote, and say so explicitly when there are none (guidelines of May 2023). For the anonymized review file, follow the system's instructions on where that footnote goes.
- **Open access (optional):** USD 4,640 / GBP 2,410 / EUR 2,790 (Wiley price list updated 23 December 2026; Wiley's journal finder shows USD 4,870, so confirm the amount). Preprints are accepted.
- **Data and code:** under the JAR Data and Code Sharing Policy (updated April 2024; re-read 2026-11-24) a separate **data description sheet** (who handled the data, how/when raw data were obtained, proprietary-provider contact) is due **at initial submission**, and any exception must be requested then; the code, a full log file, and sample identifiers are due on acceptance and are posted with the online appendix. Prepare the package now.
- **Pre-registration (new, 2026):** for studies that generate their own data, pre-registration before data collection is strongly encouraged for data collection starting after **July 1, 2026** and **mandatory** for data collection starting after **January 1, 2027** — JAR will not consider primary-data manuscripts without a valid pre-registration from then on.
- **AI:** AI/AIGC tools **cannot be authors**.
- **Abstract:** less than 150 words in the author guidelines of May 2023; whether the April 2024 text keeps the number is 需复核, because the live page refuses automated reads. Up to seven keywords follow the abstract.
- **Length:** the author guidelines state no word or page limit (read 2026-12-28).

## Pre-submission checklist

### Anonymization (double-anonymized)
- [ ] Manuscript file contains **no** author names, affiliations, or acknowledgments
- [ ] Self-citations worded neutrally ("Jones [2021] finds"), not "our earlier study"
- [ ] Acknowledgments/funding/author bios on a **separate title page**, not in the manuscript
- [ ] File metadata scrubbed; file names contain no identifiers

### Fee & eligibility
- [ ] Correct **residency tier** determined for **all** authors (lower rate needs all in Tier Two/Three)
- [ ] Means to **pay within one week** of submission arranged (else the paper is withdrawn)
- [ ] Within the **four-new-papers / two-year** cap (R&Rs excluded)

### Files for Wiley Research Exchange
- [ ] Anonymized main manuscript (text, tables, figures as the portal specifies)
- [ ] Separate title page with all identifying information
- [ ] Cover letter (fit, contribution, not under review elsewhere)
- [ ] Correct **article type** selected (Regular / Survey / Registered Report)
- [ ] Online appendix / supplementary files if applicable
- [ ] Separate **data description sheet** (data handlers, raw-data sources and download dates, proprietary-provider contact) for empirical papers

### Data-and-code package (JAR policy)
- [ ] Top-to-bottom runnable code regenerating every table/figure from raw extracts
- [ ] README documenting sources, screens, vintages, and access dates
- [ ] Terms-of-use respected (academic-research-only; acknowledge the JAR publication and code authors; authors retain copyright)

### References & consistency
- [ ] Every in-text citation appears in the reference list and vice versa
- [ ] Citations follow JAR style (Jones and Smith [1992]) and match the reference list one to one
- [ ] Hypothesis labels, variable names, and table numbers consistent throughout

## Research Exchange operation notes

Create/keep your account and ORCID current; select the article type that routes the paper to the appropriate Senior/Associate Editor; upload anonymized files and the title page in the designated slots; preview the built PDF before final submission. Remember the **fee clock starts at submission**.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jar-skills   # from a clone of the AJS repository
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

- Self-identifying language ("in our 2020 study") left intact.
- Assuming the lower fee tier when a co-author resides in a Tier One country.
- Missing the **one-week payment** window and getting withdrawn.
- "Code available on request" instead of the required posted package.
- Wrong article type (e.g., submitting a Registered Report as a Regular Manuscript).

## Output format

```
【Anonymization】pass / fix: [...]
【Fee & tier】tier determined (all authors); pay-within-a-week arranged? [...]
【Submission cap】within four-new/two-years? [...]
【Article type】Regular / Survey / Registered Report
【Files ready】manuscript / title page / cover letter / supplements: yes/no
【Data-and-code package】runnable + README + terms respected? [...]
【References】citations↔list reconciled; JAR author-date matched: yes/no
【Next step】await decision → jar-review-process; on R&R → jar-rebuttal
```

## Resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official JAR/Chicago Booth/Wiley URLs behind every verified fact (access dates in the map)
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — submission, fee, and reproducibility tooling notes
