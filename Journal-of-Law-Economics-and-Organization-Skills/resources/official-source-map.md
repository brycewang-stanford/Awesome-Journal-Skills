# Journal of Law, Economics, and Organization Official Source Map

Primary source map for facts used in the JLEO skill pack, **re-verified 2026-12-27**. Re-check editors, fees, limits and policies before relying on them.

**How the sources were read (2026-12-27).** academic.oup.com answers automated requests with HTTP 403 (a bot-check page). The substantive author instructions are on **Submission_Online**, not on General_Instructions, which is a near-empty stub. The newest complete archive snapshot of Submission_Online is dated **2023-05-28**; its key rules were therefore checked against **search-engine renderings of the current official page** (searches restricted to academic.oup.com and editorialexpress.com). The Editorial Express entry page was read **directly**.

## Official pages

| Page | Read as | Used for |
|------|---------|----------|
| https://academic.oup.com/jleo/pages/Submission_Online | Archive snapshot 2023-05-28 (https://web.archive.org/web/20230528153316/https://academic.oup.com/jleo/pages/Submission_Online) and search renderings 2026-12-27 | fee, abstract, format, style, data policy, disclosures |
| https://academic.oup.com/jleo/pages/General_Instructions | Archive snapshot 2024-08-25 (stub: licence-form note only) | nothing substantive |
| https://editorialexpress.com/jleo | direct | portal, fee, exemption, upload steps |
| https://academic.oup.com/jleo/pages/why-publish | Archive snapshot 2024-07-09 and search rendering 2026-12-27 | double-anonymized review |
| https://academic.oup.com/jleo/pages/Editorial_Board | Archive snapshot 2025-09-19 | co-editors |
| https://academic.oup.com/jleo | Archive snapshot 2026-12-23 | Editor-in-Chief; vol. 42, issue 3 (November 2026) |
| https://academic.oup.com/jleo/pages/About | Archive snapshot 2025-09-15 | scope |

## Facts used in the skills

| Fact area | What the official pages say |
|-----------|-----------------------------|
| Scope | Law, economics and organization, or a two-way combination; "organization" read broadly to include political science, psychology and sociology; institutions held to be specifically important |
| Publisher | Oxford University Press; three issues a year |
| Editor-in-Chief | **Andrea Prat** (Columbia University), on the December 2026 home page |
| Co-Editors | Robert Akerlof (UNSW), Julia Cagé (Sciences Po), Albert Choi (Michigan), Rocco Macchiavello (LSE), Jeffrey Staton (Emory), Guo Xu (UC Berkeley), as of the September 2025 snapshot |
| Portal | **Editorial Express**, https://editorialexpress.com/jleo; cover letter "if any" |
| Submission fee | **USD 100**, non-refundable, for new manuscripts; by PayPal in the portal; no fee for invited revisions; exempt if **all** authors are from countries on OUP's lists A and B |
| Review | **Double-anonymized** (why-publish page). The submission page gives no anonymization instructions |
| Exclusivity | "only exclusive submissions will be considered" |
| Abstract | "not more than **150** words" |
| JEL codes | "Authors should provide the relevant JEL codes upon submission" |
| File | the portal takes **PDF only**; the OUP page lists PDF, Word or RTF. Double-spaced throughout, 1¼-inch margins, footnotes at the end of the text |
| Style | the style sheet need not be followed at submission, but footnotes and a reference list must be included. The fee paragraph also says a manuscript may be returned unreviewed if it does not "meet the style requirements set out below". Accepted papers: *Chicago Manual of Style*, 15th edition; author-date citations; cases and statutes in Bluebook form |
| Alt text | required for figures, under the caption, preceded by "Alt text:" (rendering) |
| Data policy, passage 1 | condition of publication for original quantitative analysis: datasets, program files and log files accessible on the Internet **within 3 years** of publication, unless a proprietary-data exemption is granted for good cause (snapshot and current rendering) |
| Data policy, passage 2 | authors of accepted empirical, simulation or experimental papers provide data, programs and computational details **prior to publication**, with a PDF ReadMe; proprietary or confidential data are notified to the editor **at submission**; experimental papers attach the original instructions at submission (full text in the 2023 snapshot; the before-publication, ReadMe and notify-the-editor rules also surfaced in search renderings of the current page on 2026-12-27, the experimental-paper rule did not) |
| Disclosure | funding sources named, or stated as none, during submission; author involvement in a court case that the article focuses on is declared in a title-page footnote |
| Preprints | allowed; if accepted, update the preprint with the DOI (2023 snapshot) |
| Colour figures | USD 600 per figure in print (2023 snapshot) |

## Corrections made on 2026-12-27

- **Where the rules are:** General_Instructions -> Submission_Online.
- **Settled that day:** review mode (double-anonymized), submission fee (USD 100), abstract limit (150 words), JEL codes, style sheet, data policy.
- **Data policy:** the pack described OUP/COPE expectations only; JLEO in fact makes release of data and programs a condition of publication.
- **Significance stars:** the pack called them "acceptable house practice at JLEO"; the style sheet has no rule on them, so the claim was removed.

## Unverified / volatile items

- **The two data passages disagree on timing** (within 3 years of publication vs. before publication). Plan for the stricter one and ask the editorial office.
- **Manuscript length and keywords:** no rule stated on the pages read.
- **Author AI-use disclosure:** no rule found on the JLEO pages read. OUP's publisher-wide policy (<https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors>, read 2026-12-28) covers authors of its journals: disclose generative-AI use at initial submission in the cover letter and the Acknowledgements, and update it at revision; spelling or grammar correction and reference formatting are exempt. A journal's own guidance takes precedence where it conflicts.
- **Open-access charge:** 待核实. The submission page confirms that an open-access charge applies if an open-access licence is chosen after acceptance, and that a Read and Publish agreement may cover it, but gives no amount. Tried on 2026-12-27 and 2026-12-28: OUP's charges page is blocked live; its archive capture of 2026-05-18 (https://web.archive.org/web/20260518115828/https://academic.oup.com/pages/open-research/open-access/charges-licences-and-self-archiving) is readable but gives prices only through a lookup form and a spreadsheet (charges.xlsx), which is not archived and did not open live. Searches of academic.oup.com did not show the amount. Look it up in that form; stated charges exclude sales taxes.
- Sibling boundaries (Journal of Law and Economics, Journal of Legal Studies, Organization Science, American Law and Economics Review) are inferred from scope.
- Exemplar articles must be verified in the official archive or DOI page before being cited as real examples.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "The Journal of Law, Economics, and Organization",
  "verified": "2026-12-27",
  "rules": {
    "abstract_words_max": {"value": 150, "source": "https://academic.oup.com/jleo/pages/Submission_Online", "note": "'An abstract of not more than 150 words should accompany each manuscript'"},
    "review_mode": {"value": "double-blind", "source": "https://academic.oup.com/jleo/pages/why-publish", "note": "'double-anonymized'; the submission page gives no anonymization instructions, so strip author names, acknowledgments and identifying self-citations yourself"},
    "submission_fee": {"value": "USD 100, non-refundable, for new manuscripts; no fee for invited revisions; exempt if all authors are from countries on OUP lists A and B", "source": "https://editorialexpress.com/jleo", "note": "paid by PayPal inside Editorial Express"},
    "portal": {"value": "Editorial Express (https://editorialexpress.com/jleo)", "source": "https://editorialexpress.com/jleo"},
    "cover_letter": {"value": "optional", "source": "https://editorialexpress.com/jleo", "note": "the upload step reads 'manuscript and cover letter (if any)'; use it to flag proprietary or confidential data"},
    "file_format": {"value": "PDF (the portal takes PDF only; the OUP page also lists Word and RTF); double-spaced including footnotes and references, 1.25-inch margins, footnotes at the end of the text", "source": "https://academic.oup.com/jleo/pages/Submission_Online"},
    "jel_codes_required": {"value": true, "source": "https://academic.oup.com/jleo/pages/Submission_Online", "note": "'Authors should provide the relevant JEL codes upon submission'"},
    "reference_style": {"value": "on acceptance: Chicago Manual of Style 15th edition, author-date, with Bluebook form for cases and statutes; not required at submission, but footnotes and a reference list must be included", "source": "https://academic.oup.com/jleo/pages/Submission_Online"},
    "separate_upload_statements": {"value": ["funding"], "source": "https://academic.oup.com/jleo/pages/Submission_Online", "note": "funding sources named, or stated as none, during submission; keep them out of the anonymized file"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors", "note": "AI statement only if generative AI was used, per the OUP-wide policy (see llm_policy)"},
    "data_code_policy": {"value": "condition of publication for quantitative papers: datasets, programs and log files public within 3 years of publication; another passage on the same page requires them before publication. Exemptions for good cause; notify the editor at submission if data are proprietary or confidential", "source": "https://academic.oup.com/jleo/pages/Submission_Online", "note": "both passages were read in full in a May 2023 archive snapshot and surfaced in search renderings of the current page on 2026-12-27"},
    "preprint_policy": {"value": "preprints allowed; update with the DOI if accepted", "source": "https://academic.oup.com/jleo/pages/Submission_Online", "note": "read in the May 2023 archive snapshot"},
    "main_text_pages_max": {"value": null, "note": "no manuscript length limit stated on the pages read"},
    "main_text_words_max": {"value": null, "note": "no manuscript length limit stated on the pages read"},
    "keywords_required": {"value": null, "note": "not stated on the pages read"},
    "llm_policy": {"value": "OUP policy: disclose generative-AI use at initial submission in the cover letter and the Acknowledgements; spelling/grammar correction and reference formatting exempt", "source": "https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors", "note": "publisher-wide; no author AI-use rule of the journal's own found on the pages read"},
    "apc": {"value": null, "note": "optional open access carries a charge, but the amount is not confirmed: OUP gives it only through a lookup form and a spreadsheet that could not be opened on 2026-12-28"}
  }
}
```
