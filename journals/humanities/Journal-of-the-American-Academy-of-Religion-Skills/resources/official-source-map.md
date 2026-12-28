# JAAR Official Source Map

Primary and authoritative sources behind the JAAR-specific facts injected into this skill pack.
Re-check volatile items (editors, word/abstract caps, open-access charge, book-review contacts, accepted
formats) on the official pages before relying on them — journal pages change.

Author guidelines, style sheet, submission, review, and masthead facts **re-verified 2026-12-27**. How the
sources were read: curl gets a bot-check page from academic.oup.com, but the live pages were read through a
web-fetch reader, and the three style files below were downloaded and read in full. The OUP charges
page needs a journal selector and gave **no JAAR amount**. History and ISSN-portal entries were not
re-read (last read 2026-06-01).

**Main change found:** the current style sheet cites pages with a **comma**, `(Wolf 1996, 33)`, and follows
the **Chicago Manual of Style, 18th edition**. This pack previously taught the colon form `(Wolf 1996: 33)`
and a 15th-edition fallback, both from a 2012 PDF sheet that is still online.

## Official journal, submission & author pages

- **https://academic.oup.com/jaar/pages/Information_To_Authors**
  — JAAR Information to Authors. Verifies: papers **"roughly 8,000-12,000 words in length (including
  references and footnotes)"**; **"An abstract of not more than 150 words must accompany each
  manuscript"**; **double-blind review**; the article must address a question of **"broad and
  fundamental"** interest to the study of religion or it is returned for reframing before review;
  external reviewers get a month and a decision **"may take up to six months"**; manuscripts in English,
  through the online system only; **funding: "authors are required to name their funding sources, or state
  if there are none, during the submission process"**; data and code sharing "strongly encourage[d]"
  where ethically feasible, with public datasets cited in the reference list (no required statement);
  **preprints allowed**, with the record updated on acceptance; authors follow OUP's AI policy; optional
  open access carries a charge that a Read and Publish agreement may cover. Keywords, conflict-of-interest
  statements, alt text, and ORCID are **not mentioned**.
- **https://static.primary.prod.gcms.the-infra.com/static/site/jaar/document/JAARstylesheet.docx?node=722a6b46e1fbb0786b8f** — the
  **current** JAAR Style Sheet (Word file, last modified October 2025), linked from the General Instructions
  page. Verifies: "JAAR generally follows The Chicago Manual of Style 18th Edition"; **in-text citations,
  not footnotes**; `(Allen and Wortham 2012; Wolf 1996, 33)` and `(Clarkson 1995, 45–6)`; "(see Farago
  2006)" in the text, not a note; reference entries such as `Barber, Theodore. 1989.`, books **without place
  of publication**; electronic sources in the reference list, personal communications in footnotes; serial
  comma; elided numbers; singular *they*; American spelling; italics for foreign words not common in
  English; block quotations from five lines; 1-inch margins; no laudatory descriptors for scholars.
- Information to Authors links an **older** Word sheet instead (`style-guide.docx`, April 2017): same comma
  form, but places of publication are given and no fallback manual is named. Where the two differ, this
  pack follows the 2025 file.
- **https://academic.oup.com/DocumentLibrary/jaar/jaar%20author%20style.pdf**
  — "Guidelines for Manuscripts Submitted to the Journal of the American Academy of Religion" (PDF created
  February 2012). Still the source for the **rejection rate of about 90%** (about eight articles per issue,
  thirty-two per year) and the demand that a paper have "a point". Its style section (colon form, dates as
  4 December 1999, Chicago Manual of Style 15th edition) is **superseded** by the Word sheets above.
- **https://academic.oup.com/jaar/pages/Submission_Online**
  — Verifies: ScholarOne at http://mc.manuscriptcentral.com/jaarel; designations **Main Document
  (anonymous)**, Figure, Table, Supplementary File, and **Title Page**; manuscript saved as **.doc, .rtf or
  .ps**, LaTeX discouraged; figures at 1200 d.p.i. (line) and 300 d.p.i. (colour and half-tone). It gives
  no step-by-step instructions for stripping document properties.
- **https://academic.oup.com/jaar/pages/General_Instructions** — link page for the resources above.
- **https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors**
  — OUP AI policy, which JAAR adopts. Verifies: disclose in **both the cover letter and the
  Acknowledgements** (and in the methodology where AI was part of the method); spelling/grammar correction
  and reference formatting need no disclosure; AI must not create or alter primary factual images.

## Scope, owner, publisher, and "why publish"

- **https://academic.oup.com/jaar/pages/why-publish**
  — Verifies: **double-anonymized** peer review; average time to first decision **106 days** in 2022 (no
  newer figure posted); open access and Read and Publish options.
- **https://academic.oup.com/jaar/pages/About** — Verifies: international **quarterly**; ISSN 0002-7189
  (print) and 1477-4585 (online); scholarly articles on the full range of world religious traditions and on
  method; a large book review section; American Academy of Religion / Oxford University Press.
- **https://aarweb.org/news-publications/aar-publications/write-for-us/** — AAR's own page: describes JAAR
  and sends authors to the OUP guidelines. It states no membership requirement for submitting.
- **https://academic.oup.com/jaar/pages/Editorial_Board** — Editor **Andrea R. Jain** (Indiana
  University–Purdue University Indianapolis); Managing Editor Jacob Boss; Book Reviews Editor **Ting Guo**
  (University of Toronto).
- **https://academic.oup.com/jaar/pages/book_reviewer_guidelines**
  — Verifies: JAAR **does not accept unsolicited book reviews** and **does not publish book reviews from
  graduate students**; reviewing guidelines come from the Book Review Editor by email; no length is given.

## History & identifiers

- **https://aarweb.org/about-aar/history-of-the-aar/** and
  **https://en.wikipedia.org/wiki/Journal_of_the_American_Academy_of_Religion** (read 2026-06-01) — lineage:
  **Journal of the National Association of Biblical Instructors (1933)** → **Journal of Bible and
  Religion** → **Journal of the American Academy of Religion**.

## Live-check / 需复核 items

- **Open-access APC amount:** behind OUP's journal selector; not readable. 需复核 at
  https://academic.oup.com/journals/pages/open_access/charges.
- **AAR membership requirement for submission:** none is stated on the JAAR or AAR pages read on
  2026-12-27; neither page says in so many words that membership is not required.
- **Book review length:** not published; ask the Book Review Editor.
- **ScholarOne prompts** (keywords, declarations): not checked (login required).

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Journal of the American Academy of Religion",
  "verified": "2026-12-27",
  "rules": {
    "total_words_max": {"value": 12000, "soft": true, "source": "https://academic.oup.com/jaar/pages/Information_To_Authors", "note": "article: 'roughly 8,000-12,000 words' including references and footnotes"},
    "abstract_words_max": {"value": 150, "source": "https://academic.oup.com/jaar/pages/Information_To_Authors", "note": "'not more than 150 words must accompany each manuscript'"},
    "review_mode": {"value": "double-blind", "source": "https://academic.oup.com/jaar/pages/Information_To_Authors", "note": "upload a 'Main Document (anonymous)' and a separate Title Page"},
    "separate_upload_statements": {"value": ["funding"], "source": "https://academic.oup.com/jaar/pages/Information_To_Authors", "note": "name funding sources, or state there are none, during the submission process; keep them out of the anonymous main document"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors", "note": "only if generative AI was used: cover letter and Acknowledgements; spelling/grammar correction and reference formatting exempt"},
    "reference_style": {"value": "Chicago Manual of Style 18th edition with JAAR conventions: in-text author-date with a comma before the page, e.g. (Wolf 1996, 33); alphabetized reference list; no citation-only footnotes", "source": "https://static.primary.prod.gcms.the-infra.com/static/site/jaar/document/JAARstylesheet.docx?node=722a6b46e1fbb0786b8f"},
    "file_format": {"value": ".doc, .rtf or .ps; LaTeX discouraged", "source": "https://academic.oup.com/jaar/pages/Submission_Online"},
    "language": {"value": "English", "source": "https://academic.oup.com/jaar/pages/Information_To_Authors"},
    "portal": {"value": "ScholarOne (http://mc.manuscriptcentral.com/jaarel)", "source": "https://academic.oup.com/jaar/pages/Submission_Online"},
    "data_code_policy": {"value": "sharing data and code strongly encouraged where ethically feasible; no statement required; cite public datasets in the reference list", "source": "https://academic.oup.com/jaar/pages/Information_To_Authors"},
    "preprint_policy": {"value": "allowed; update the preprint record with the published DOI after acceptance", "source": "https://academic.oup.com/jaar/pages/Information_To_Authors"},
    "llm_policy": {"value": "follow OUP's AI policy: disclose generative-AI use in the cover letter and Acknowledgements; no AI creation or alteration of primary factual images", "source": "https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors"},
    "apc": {"value": null, "note": "optional open access carries a charge, but the amount could not be read on 2026-12-27 (OUP's charges page needs a journal selector)"},
    "submission_fee": {"value": null, "note": "no submission fee is mentioned on the JAAR author pages (read 2026-12-27)"},
    "keywords_required": {"value": null, "note": "not mentioned on the JAAR author pages (read 2026-12-27); ScholarOne prompts not checked"}
  }
}
```
