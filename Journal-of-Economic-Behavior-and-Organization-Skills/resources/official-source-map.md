# Journal of Economic Behavior and Organization Official Source Map

Primary source map for facts used in the JEBO skill pack. **All sources below re-verified 2026-12-27.**
Items not confirmed from an official page are marked **待核实**.

## Sources and how each was read

The live ScienceDirect pages return HTTP 403 to automated reads, so the current Guide was read in part
through search-engine renderings restricted to sciencedirect.com, and older full text through the
Internet Archive.

| # | URL | What it verifies | Read |
|---|-----|------------------|------|
| 1 | https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors | Current Guide: submission fee, review model, abstract, keywords, Highlights (required), file format, Option C data policy, AI and competing-interest declarations | 2026-12-27, search-engine rendering |
| 2 | https://web.archive.org/web/20261017062157/https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization | Journal home: aims and scope, Editors-in-Chief, APC, timing figures | 2026-12-27, archive snapshot 2026-10-17 |
| 3 | https://web.archive.org/web/20240218040119/https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors | Full text of the **February 2024** Guide: experimental-instructions rule, JEL codes, reference style | 2026-12-27, archive snapshot 2024-02-18 (older edition; used only where labelled) |
| 4 | https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/open-access-options | APC history: USD 3,460 in the archived 2026-03-23 copy, USD 3,640 in the current rendering | 2026-12-27 |
| 5 | https://www.editorialmanager.com/jebo/ | Submission portal (page identifies itself as this journal) | 2026-12-27, live page |
| 6 | https://shop.elsevier.com/journals/journal-of-economic-behavior-and-organization/0167-2681 | Frequency: 12 issues a year; aims and scope | 2026-12-27, live page |

## Verified facts

- **Scope:** theoretical and empirical research on economic decision, organization and behavior and on
  economic change; eclectic as to method, with controlled laboratory experimentation encouraged. (#2)
- **Editors-in-Chief: Daniela Puzzello (Indiana University Bloomington) and Lata Gangadharan (Monash
  University).** (#2) Daniel Houser, listed by this pack until now, is no longer on the masthead shown.
- **Submission fee: US$ 175, non-refundable, for new and unsolicited manuscripts.** A submission is
  considered only after payment, and a paper can be rejected without review after paying. Manuscripts
  moved in through Elsevier's article transfer service do not pay again. (#1, two independent renderings;
  the February 2024 Guide charged US$ 125, #3)
- **Review:** single anonymized; editor screen, then typically at least two reviewers. (#1)
- **Abstract:** at most **250 words**, standing alone; avoid references. (#1)
- **Keywords:** **1 to 7**, in English. (#1)
- **Highlights: required at submission** (#1, two separate renderings on 2026-12-27; the February 2024 Guide
  also called them mandatory, #3). Separate editable file with "highlights" in its name, 3 to 5 bullets of at
  most 85 characters including spaces. (#1)
- **JEL:** the February 2024 Guide asks for up to 6 standard JEL codes (#3); the current section was not
  readable (待核实; tried 2026-12-27: six searches restricted to sciencedirect.com and elsevier.com, live page HTTP 403,
  no newer archive copy).
- **Experimental papers:** the February 2024 Guide says authors **must** upload detailed experimental
  instructions, in the original language and in English, with screenshots for computerized experiments or
  record sheets otherwise, in a **single file separate from the manuscript**, and that submissions without
  them are **returned without an editorial evaluation** (#3). The current wording was not readable (待核实; same
  attempts as for JEL); treat the rule as in force.
- **Research data:** Elsevier **Option C** applies: deposit research data in a relevant repository and cite
  and link it, or state why it cannot be shared; the statement is made during submission and appears with
  the article. (#1)
- **References:** any consistent style at submission; the journal style is applied at proof stage. (#1) The
  February 2024 Guide's style is author-year with **unabbreviated journal names** (#3).
- **Files:** editable Word or LaTeX source; a PDF is not an acceptable source file. (#1)
- **Generative AI:** declared in a new section before the reference list at first submission; AI tools
  cannot be authors. (#1)
- **Competing interests:** the declarations tool must always be completed and its Word file uploaded. (#1)
- **Open access:** hybrid; optional APC **USD 3,640** excluding taxes. (#2, #4)
- **Portal:** Elsevier Editorial Manager. (#5)

## Unverified / volatile items

- Sibling boundary (Experimental Economics, Games and Economic Behavior, Management Science, Journal of
  Public Economics) is this pack's inference from journal scopes, not a JEBO statement.
- Pre-registration: the February 2024 full text (#3) does not mention it, and neither does the current Guide text
  read on 2026-12-27.
- Manuscript-length limit: none appears in the February 2024 full text or in the current Guide text read.
- Fee waivers or student discounts: none was found in the text read; ask the editorial office.
- Exemplar articles must be verified in the official archive or DOI page before being cited as real examples.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Journal of Economic Behavior & Organization",
  "verified": "2026-12-27",
  "rules": {
    "review_mode": {"value": "single-blind", "source": "https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors", "note": "'single anonymized'; read via search-engine rendering (live page HTTP 403)"},
    "abstract_words_max": {"value": 250, "source": "https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors"},
    "keywords_required": {"value": true, "source": "https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors"},
    "keywords_min": {"value": 1, "source": "https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors"},
    "keywords_max": {"value": 7, "source": "https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors", "note": "English keywords"},
    "jel_codes_required": {"value": null, "note": "could not be checked in the current Guide on 2026-12-27 (page unreadable); the February 2024 Guide asked for up to 6 JEL codes"},
    "main_text_pages_max": {"value": null, "note": "no length limit in the February 2024 full text or in the parts of the current Guide readable on 2026-12-27"},
    "required_statements": {"value": null, "note": "no unconditional in-manuscript statement found in the Guide text read on 2026-12-27; see conditional and separate-upload statements"},
    "conditional_statements": {"value": ["ai_use_disclosure", "data_availability"], "source": "https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors", "note": "AI statement before the references if AI tools were used; under Option C, a statement of why data cannot be shared if research data are not deposited and linked"},
    "separate_upload_statements": {"value": ["conflict_of_interest", "highlights"], "source": "https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors", "note": "conflict of interest: Word file from Elsevier's declarations tool; Highlights: separate file, 3-5 bullets of at most 85 characters. Experiments: also a separate instructions file (mandatory in the February 2024 Guide, current wording unreadable)"},
    "submission_fee": {"value": "US$ 175 for new and unsolicited manuscripts; non-refundable; paid before the submission is considered", "source": "https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors"},
    "apc": {"value": "USD 3,640 excluding taxes, only if gold open access is chosen after acceptance", "source": "https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/open-access-options"},
    "reference_style": {"value": "any consistent style at submission; journal style applied at proof stage", "source": "https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors", "note": "author-year with unabbreviated journal names in the February 2024 Guide"},
    "file_format": {"value": "editable Word or LaTeX source files; PDF is not an acceptable source file", "source": "https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors"},
    "data_code_policy": {"value": "Elsevier Option C: deposit research data in a repository and cite/link it, or state why it cannot be shared", "source": "https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors"},
    "llm_policy": {"value": "declare generative-AI use in a section before the references at first submission; AI cannot be an author", "source": "https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors"},
    "portal": {"value": "Elsevier Editorial Manager (https://www.editorialmanager.com/jebo/)", "source": "https://www.editorialmanager.com/jebo/"}
  }
}
```
