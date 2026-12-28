# Journal of Economic Geography Official Source Map

Primary source map for facts used in the JEG skill pack, **re-verified 2026-12-27**. Re-check editors, fees, limits and policies before relying on them.

**How the sources were read (2026-12-27).** academic.oup.com and the ScholarOne portal answer automated requests with HTTP 403 (a bot-check page). The author guidelines were read in full from an Internet Archive snapshot dated **2026-02-10**, then compared with **search-engine renderings of the current official page** (four searches restricted to academic.oup.com). The limits agree. The current page has gained an **Economics / Geography section choice and a submission fee** that the February snapshot does not contain.

## Official pages

| Page | Read as | Used for |
|------|---------|----------|
| https://academic.oup.com/joeg/pages/General_Instructions | Archive snapshot 2026-02-10 (https://web.archive.org/web/20260210050714/https://academic.oup.com/joeg/pages/General_Instructions) and search renderings 2026-12-27 | limits, review, declarations, data, style, sections, fee |
| https://academic.oup.com/joeg/pages/Editorial_Board | Archive snapshot 2026-02-11 | Editors and Editorial Board |
| https://academic.oup.com/joeg | Archive snapshot 2026-12-22 | Editors; vol. 26, issue 6 (November 2026); open calls |
| https://academic.oup.com/joeg/pages/About | Archive snapshot 2026-02-12 | aims, two-discipline board |
| https://mc.manuscriptcentral.com/joeg | not readable (HTTP 403); address confirmed from the guidelines | portal |

## Facts used in the skills

| Fact area | What the official pages say |
|-----------|-----------------------------|
| Scope | Economic geography "broadly defined"; Editors and Editorial Board "drawn equally from the two disciplines" (economics and geography); qualitative, quantitative and conceptual work all welcome |
| Publisher | Oxford University Press; six issues a year |
| Editors | **Jorge De la Roca** (USC), **James Faulconbridge** (Lancaster), **Stephen Gibbons** (LSE), **Simona Iammarino** (Gran Sasso Science Institute), **Amanda Ross** (Alabama). The title used is "Editors"; no Editor-in-Chief is listed |
| Section choice (rendering only) | Authors select **Economics** (work primarily situated within economics as a discipline) or **Geography** (work situated within economic geography). Mixed work goes to the section reflecting its main contribution. The editors' classification is final; clearly-Economics work submitted to Geography will be rejected |
| Submission fee (rendering only) | **USD 75** for the Economics section, whether or not the paper is reviewed or accepted; no refunds; payment details taken after submission. No fee for the Geography section was mentioned in the text read |
| Portal and files | ScholarOne, https://mc.manuscriptcentral.com/joeg; editable format such as Word or LaTeX; country in every affiliation |
| Review | **Double-anonymous**; the author's name must be removed from the manuscript |
| Standard article | "should be no more than **8000** words, excluding references". Longer papers may be asked to cut or to move material to an online-only appendix, possibly as a condition of being considered |
| Emerging Voices | at most **5000** words excluding references, tables and figures; at most 4 tables or figures; revisions modest and within 2 months; early-career authors prioritised |
| Abstract and keywords | abstract of no more than **100** words, followed by **four (4)** keywords and JEL codes |
| Declarations | funding sources named, or stated as none, during submission; each author reveals potential conflicts at the point of submission; ORCID iD required for the submitting author |
| Data and code | sharing "strongly encouraged" where ethically feasible; authors are asked immediately after acceptance whether data exist and may indicate so at the end of the article |
| References | Harvard short references in the text; alphabetical list at the end; house style required for revised and accepted manuscripts |
| Figures | consecutive numbering, on separate sheets at the end; colour at least 300 dpi; alt text |
| Preprints | allowed; working papers must be posted before acceptance and not updated after it |
| Other | normally at most two manuscripts per author under review; optional sharing of prior reviews from AER, Econometrica, JEEA, JPE, QJE, REStud and REStat; optional Paperpal Preflight check |

## Corrections made on 2026-12-27

- **Editors:** the pack listed five "Editors-in-Chief" (Harald Bathelt, Kristian Behrens, Neil Coe, Simona Iammarino, William R. Kerr) and called the actual Editors a "co-editor layer". The official board page and the December 2026 home page list De la Roca, Faulconbridge, Gibbons, Iammarino and Ross as **the** Editors, and no Editors-in-Chief. Neil Coe is an Editorial Board member (University of Sydney, not NUS).
- **Submission fee and section choice** added (the fee had been unverified).
- **File format:** the pack accepted an anonymized PDF; the guidelines ask for an editable file.
- **Referee pairing:** "almost always pairs an economist and a geographer" is not an official statement and is now labelled as a planning assumption.
- **"No significance asterisks"** was listed as house style; the guidelines have no such rule. It is now labelled as craft advice.

## Unverified / volatile items

- **Fee for the Geography section:** no fee surfaced, but the full current text could not be opened. Confirm in the portal.
- **Fee waivers:** none surfaced.
- **Cover letter:** no rule found in the guidelines read.
- **Author AI-use disclosure:** no author rule found in the guidelines read (the current page says OUP's own screening tools may use generative AI). OUP's publisher-wide policy (<https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors>, read 2026-12-28) covers authors of its journals: disclose generative-AI use at initial submission in the cover letter and the Acknowledgements, and update it at revision; spelling or grammar correction and reference formatting are exempt. A journal's own guidance takes precedence where it conflicts.
- **Open-access charge:** an open-access licence is optional and carries a charge, which a Read and Publish agreement may cover (guidelines, archive 2026-02-10). **The amount is 待核实.** OUP's [charges page](https://web.archive.org/web/20260518115828/https://academic.oup.com/pages/open-research/open-access/charges-licences-and-self-archiving) (archive 2026-05-18) gives journal prices through an interactive form, whose journal list is empty in the archived copy, and in a linked spreadsheet, https://global.oup.com/fdscontent/academic/xls/openaccess/charges.xlsx, which returned an empty response to an automated read on 2026-12-27 and has no archived copy.
- Sibling boundaries (Journal of Urban Economics, Regional Studies, Economic Geography, Journal of International Economics) are inferred from scope.
- Exemplar articles must be verified in the official archive or DOI page before being cited as real examples.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Journal of Economic Geography",
  "verified": "2026-12-27",
  "rules": {
    "main_text_words_max": {"value": 8000, "source": "https://academic.oup.com/joeg/pages/General_Instructions", "soft": true, "note": "standard article, excluding references; longer papers may be asked to cut or move material online, possibly as a condition of review. Emerging Voices: 5,000 words excluding references, tables and figures"},
    "abstract_words_max": {"value": 100, "source": "https://academic.oup.com/joeg/pages/General_Instructions", "note": "standard articles and Emerging Voices"},
    "keywords_required": {"value": true, "source": "https://academic.oup.com/joeg/pages/General_Instructions"},
    "keywords_min": {"value": 4, "source": "https://academic.oup.com/joeg/pages/General_Instructions", "note": "'followed by four keywords'"},
    "keywords_max": {"value": 4, "source": "https://academic.oup.com/joeg/pages/General_Instructions", "note": "'followed by four keywords'"},
    "jel_codes_required": {"value": true, "source": "https://academic.oup.com/joeg/pages/General_Instructions"},
    "review_mode": {"value": "double-blind", "source": "https://academic.oup.com/joeg/pages/General_Instructions", "note": "'double-anonymous': remove the author's name from the manuscript"},
    "submission_fee": {"value": "USD 75 for the Economics section; non-refundable, charged whether or not the paper is reviewed or accepted. No fee mentioned for the Geography section", "source": "https://academic.oup.com/joeg/pages/General_Instructions", "note": "read in search-engine renderings of the current page on 2026-12-27 (live page HTTP 403); confirm in the portal. Clearly-Economics work sent to the Geography section will be rejected"},
    "separate_upload_statements": {"value": ["funding", "conflict_of_interest"], "source": "https://academic.oup.com/joeg/pages/General_Instructions", "note": "funding sources named (or stated as none) and potential conflicts revealed at submission; keep them out of the anonymized file. ORCID iD also required for the submitting author"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors", "note": "AI statement only if generative AI was used, per the OUP-wide policy (see llm_policy)"},
    "portal": {"value": "ScholarOne (https://mc.manuscriptcentral.com/joeg); choose the Economics or Geography section", "source": "https://academic.oup.com/joeg/pages/General_Instructions"},
    "file_format": {"value": "editable file such as Word or LaTeX (not PDF-only); country in every affiliation", "source": "https://academic.oup.com/joeg/pages/General_Instructions"},
    "reference_style": {"value": "Harvard author-year in text, alphabetical list at the end; house style required for revised and accepted manuscripts", "source": "https://academic.oup.com/joeg/pages/General_Instructions"},
    "data_code_policy": {"value": "sharing strongly encouraged where ethically feasible, not required; authors are asked about data immediately after acceptance", "source": "https://academic.oup.com/joeg/pages/General_Instructions"},
    "supplement_policy": {"value": "online-only appendix for non-essential material", "source": "https://academic.oup.com/joeg/pages/General_Instructions"},
    "preprint_policy": {"value": "preprints allowed; working papers posted before acceptance and not updated afterwards", "source": "https://academic.oup.com/joeg/pages/General_Instructions"},
    "cover_letter": {"value": null, "note": "not stated in the guidelines read"},
    "llm_policy": {"value": "OUP policy: disclose generative-AI use at initial submission in the cover letter and the Acknowledgements; spelling/grammar correction and reference formatting exempt", "source": "https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors", "note": "publisher-wide; no author AI-use rule of the journal's own found in the guidelines read"},
    "apc": {"value": null, "note": "open access is optional and charged; the amount is in OUP's online charge form and charges.xlsx, neither readable on 2026-12-27"}
  }
}
```
