---
name: jams-submission
description: Use when running the final pre-submission preflight for a Journal of the Academy of Marketing Science (JAMS) manuscript — Springer Editorial Manager portal, double-anonymized blinding, APA style, the blinded title page, data/code availability, and declarations. Checks readiness to submit; it does not handle the post-decision response (jams-rebuttal).
---

# Pre-Submission Preflight (jams-submission)

## When to trigger

- "We're submitting this week" — the last check before pressing submit on Editorial Manager
- Unsure what the Springer portal requires (anonymized file, title page, statements)
- Verifying blinding, APA style, and required declarations are in place
- Confirming the data/code availability statement is prepared

> Always re-verify current limits and required files on the official JAMS submission guidelines (link.springer.com/journal/11747) before submitting — specifics change. Facts below were re-verified 2026-12-27; the Springer site was unavailable that day, so limits come from the journal's own "Instructions for Authors – 2023" PDF (the newest found) and the Academy's pages — see the source map.

## Verified JAMS / Springer specs (confirm current values)

- **Publisher / owner:** Springer, for the **Academy of Marketing Science (AMS)**. ISSN **0092-0703** (print) / **1552-7824** (online); bimonthly.
- **Submission portal:** Springer **Editorial Manager** for JAMS (reached via the journal's "Submit manuscript" link). Online submission only.
- **Review model:** **double-anonymized** (double-blind) — the manuscript file must be fully anonymized; author identities and reviewer identities are mutually concealed.
- **Citation style:** **APA** author–date is JAMS house style (Instructions for Authors; its in-text examples omit the comma: "(Thompson 1990)").
- **Co-Editors-in-Chief:** Stephanie M. Noble and Charles H. Noble (University of Tennessee), named as current editors on the AMS JAMS page (re-verified 2026-12-27; their term began on [June 1, 2024](https://haslam.utk.edu/news/journal-editorship-q-a-with-charles-noble-and-stephanie-noble/); AMS is taking nominations until March 31, 2027 for the 2029–2032 editor term).
- **Abstract:** **up to 150 words**, no undefined abbreviations or unspecified references; the Instructions do not ask for a structured abstract. **4 to 6 keywords.**
- **Length / page limit:** no page or word limit — the Instructions say only that "manuscript length should be reasonable for the contribution offered". 12-point type, double-spaced, 1" margins, numbered pages.
- **Data & code:** the AMS **Research Data and Source Code Policy** requires a **data availability statement** in all original research and strongly encourages depositing data and source code (R, Python, SAS, SPSS syntax); publicly available data must be cited (re-verified 2026-12-27).
- **Fees:** the Instructions for Authors do **not mention a submission fee** (2023 PDF, the newest edition found, read 2026-12-27; the live Springer page could not be opened, so check at submission), and there is no APC on the subscription route; **Open Access (Hybrid OA)** is optional and carries an article-processing charge for accepted articles only — the Springer hybrid OA APC is **£3,090 GBP / $4,990 USD / €3,990 EUR** (plus applicable VAT/local tax) as shown in a search rendering of Springer's page on 2026-12-27 (often covered by Springer transformative agreements). Re-verify the current APC before submission.

## Pre-submission checklist

### Anonymization (double-anonymized)
- [ ] Manuscript file has **no** author names, affiliations, acknowledgments, or funding
- [ ] Self-citations worded neutrally ("prior research (Author, 2020)"), not "our earlier work"
- [ ] File properties/metadata and file names scrubbed of identity
- [ ] Any preregistration or data-repository links anonymized (no identity leakage)

### Format & style
- [ ] **APA** author–date citations; reference list complete and reconciled with in-text cites
- [ ] Abstract ≤ 150 words; 4–6 keywords supplied
- [ ] Tables/figures self-contained, with effect sizes and uncertainty (not stars only)
- [ ] Conceptual model figure matches the hypothesis list
- [ ] Length "reasonable for the contribution offered" (JAMS publishes no page or word limit)

### Files for Editorial Manager
- [ ] Anonymized main manuscript (text + exhibits, or as the portal specifies)
- [ ] **Separate title page** with all authors, affiliations, ORCID iDs (if available), acknowledgments, funding
- [ ] Cover letter (fit to JAMS; contribution to marketing theory and practice; not under review elsewhere)
- [ ] Supplementary/online appendix file(s) for material kept out of the main text

### Declarations & transparency
- [ ] **Data (and code) availability statement** prepared per the AMS policy (the archived guidelines page puts it with the other declarations on the title page)
- [ ] Human-subjects/IRB / ethics approval stated where applicable (on the title page)
- [ ] Conflicts of interest and funding disclosed on the title page, **and** a no-conflict declaration (if there is none) placed immediately before the References section, worded so it does not identify the authors — the Instructions warn that submissions without the relevant declarations "will be returned as incomplete"
- [ ] No concurrent submission; conference/working-paper versions disclosed in the cover letter
- [ ] AI not listed as an author; LLM use documented in the Methods section, and material generative-AI use fully disclosed under the AMS Code of Publishing Ethics
- [ ] Previous review history at other journals disclosed under "Author Comments", with anyone who has seen earlier drafts (JAMS asks for this and says it does not count against the paper)

## Editorial Manager operation notes

- Reach the portal from the journal's "Submit manuscript" link (link.springer.com/journal/11747); keep your account and **ORCID** current.
- Choose **article type, keywords, and area/classifications** carefully — they route the manuscript to the area editor whose domain matches the paper. A mismatch slows review and risks an unsympathetic read.
- Upload the **anonymized manuscript** and the **separate title page** into the slots the system designates; the title page (not the blinded file) carries authors, affiliations, ORCID, funding, and acknowledgments.
- **Preview the system-built PDF** before final submission to confirm exhibits render and no identity leaked into headers, properties, or file names.
- Have the **cover letter** ready in the portal: state fit to JAMS, the theoretical *and* managerial contribution, and that the paper is not under review elsewhere.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jams-skills   # from a clone of the AJS repository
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

- Self-identifying language ("in our 2019 study") or a link that reveals identity in the blinded file
- Wrong (non-APA) citation style straight from a reference manager
- A missing or generic cover letter that omits what the paper adds to marketing theory or practice
- No data availability statement (required), or no thought given to a repository deposit (strongly encouraged)
- Treating the optional OA APC as a mandatory submission fee
- Submitting an abstract longer than 150 words, or quoting a page limit JAMS does not publish
- Generic keyword/area choices that misroute the manuscript to the wrong editor

## Output format

```text
【Anonymization】no identity in file/metadata/links: pass/fix
【Style】APA citations; abstract within limit; keywords: pass/fix
【Files】anon manuscript / separate title page (ORCID) / cover letter / appendix: ready?
【Cover letter】states fit + theory + managerial contribution? yes/fix
【Transparency】data/code availability statement + repo plan: ready?
【Declarations】IRB / COI / funding / no concurrent submission: complete?
【Source check】volatile items (limit, APC, editors) re-verified on the official pages
【Next step】submit via Editorial Manager → jams-review-process
```

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Springer/JAMS URLs and volatile facts
