# JET Official Source Map

Primary and authoritative sources behind the Journal of Economic Theory (JET) facts injected into this
skill pack. **All sources below re-verified 2026-12-27.** Re-check before submission: the editor roster
changed during 2026 and is still moving.

## Sources and how each was read

The live ScienceDirect pages return HTTP 403 to automated reads, so the current Guide was read in part
through search-engine renderings restricted to sciencedirect.com, and full pages through the Internet
Archive.

- **https://www.sciencedirect.com/journal/journal-of-economic-theory/publish/guide-for-authors** — current
  Guide for Authors, read 2026-12-27 via search-engine renderings.
- **https://web.archive.org/web/20261017063802/https://www.sciencedirect.com/journal/journal-of-economic-theory**
  — journal home, archive snapshot 2026-10-17 (scope, editors, APC, timing).
- **https://web.archive.org/web/20240225200633/https://www.sciencedirect.com/journal/journal-of-economic-theory/publish/guide-for-authors**
  — full text of the **February 2024** Guide (older edition; used only where labelled).
- **https://www.sciencedirect.com/journal/journal-of-economic-theory** — current journal home, read
  2026-12-27 via search-engine rendering.
- **https://www.editorialmanager.com/jet/** — submission portal, live page read 2026-12-27 (identifies itself
  as Journal of Economic Theory).

## Verified facts

- **Identity:** Elsevier; print ISSN 0022-0531, online ISSN 1095-7235. (home, 2026-10-17)
- **Scope:** original research on economic theory; empirical, experimental, quantitative and computational
  contributions are welcome only when firmly grounded in theory; themes include mechanism design,
  information, finance, matching, decision theory, game theory, political economy, market design,
  macroeconomics and monetary economics. The journal "strives to respond in four months". (home, 2026-10-17)
- **Editors:** the 2026-10-17 home page shows three **Editors and no Lead Editor**: Pierpaolo Battigalli
  (Bocconi), Yves Zenou (Monash) and Manuel Amador (Minnesota). The archived home page still showed
  **Faruk Gul as Lead Editor on 2026-05-01**
  (https://web.archive.org/web/20260501031540/https://www.sciencedirect.com/journal/journal-of-economic-theory), so the Lead Editor listing ended between those dates. An
  undated search rendering read on 2026-12-27 lists Battigalli, Zenou, Alireza Tahbaz-Salehi and Luciano
  Pomatto instead. Battigalli and Zenou appear in both; treat every other name as **UNVERIFIED** and check
  the live masthead. A second search on 2026-12-28 gave the same undated list, and the archive captures of the
  home (2026-12-16) and board page (2026-09-08) are refusal pages, so this stays open. Marco Ottaviani and Juuso Välimäki, listed by this pack before, appear in neither.
- **Review:** single anonymized; editors assess suitability, then typically at least **two reviewers**;
  editors decide. (Guide)
- **Abstract:** at most **250 words**; avoid references, and any reference cited in the abstract must be
  given in full. (Guide)
- **Keywords:** **1 to 7**, in English. (Guide; the February 2024 Guide allowed at most 6)
- **JEL:** the February 2024 Guide asks for up to 6 standard JEL codes; the current section was not readable
  on 2026-12-27 or 2026-12-28.
- **Highlights:** encouraged; separate editable file, 3 to 5 bullets, at most 85 characters each. (Guide)
- **Author contributions:** corresponding authors are **required to acknowledge co-author contributions using
  CRediT roles**. (Guide; also in the February 2024 text)
- **Research data:** Elsevier **Option C**: deposit research data in a relevant repository and cite and link
  it, or state why it cannot be shared. (Guide)
- **References:** any consistent style at submission; the journal's **author-year** style is applied at
  proof stage. (Guide) Unpublished results and personal communications are "not recommended in the reference
  list, but may be mentioned in the text". (February 2024 Guide)
- **Files:** editable Word or LaTeX source; a PDF is not an acceptable source file. (Guide)
- **Generative AI:** a statement in a new section before the reference list when the paper is first
  submitted; basic grammar, spelling and reference tools are exempt. (Guide)
- **Competing interests and funding:** the declarations tool must always be completed and its Word file
  uploaded; funding sources and any sponsor role must be disclosed. (Guide)
- **Related work:** the February 2024 Guide requires authors to tell the JET editors at submission about any
  submission or publication with non-trivial overlap, supply copies, and explain the differences. The
  current rendering did not surface this passage.
- **SSRN preprint:** optional posting offered during submission (February 2024 Guide; not re-surfaced in the
  current rendering).
- **Evaluators and AI:** reviewers and editors may **not upload an unpublished manuscript** into a
  generative-AI tool; limited support, such as improving the language of a report or a background literature
  search, is allowed. (Guide, two renderings on 2026-12-27) This replaces the blanket ban recorded in June 2026.
- **Submission fee:** none is stated in the Guide text read, in either edition. Elsevier says a journal that
  charges one flags it in its Guide
  (https://www.elsevier.com/researcher/author/policies-and-guidelines/submission-fees).
- **Open access:** hybrid; optional APC **USD 3,190** excluding taxes (home, 2026-10-17). The earlier figure of
  USD 3,130 was correct up to at least May 2026.

## Current operational notes

- Do not address a cover letter to a named Lead Editor; name the subfield instead.
- Treat JET as single anonymized: authors need not anonymize the manuscript.
- Treat data sharing as deposit/cite/link-or-explain when research data exist; pure theorem papers should
  still make any numerical or computational artifact reproducible.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Journal of Economic Theory",
  "verified": "2026-12-27",
  "rules": {
    "review_mode": {"value": "single-blind", "source": "https://www.sciencedirect.com/journal/journal-of-economic-theory/publish/guide-for-authors", "note": "'single anonymized'; read via search-engine rendering (live page HTTP 403)"},
    "abstract_words_max": {"value": 250, "source": "https://www.sciencedirect.com/journal/journal-of-economic-theory/publish/guide-for-authors", "note": "references cited in the abstract must be given in full"},
    "keywords_required": {"value": true, "source": "https://www.sciencedirect.com/journal/journal-of-economic-theory/publish/guide-for-authors"},
    "keywords_min": {"value": 1, "source": "https://www.sciencedirect.com/journal/journal-of-economic-theory/publish/guide-for-authors"},
    "keywords_max": {"value": 7, "source": "https://www.sciencedirect.com/journal/journal-of-economic-theory/publish/guide-for-authors", "note": "English keywords"},
    "jel_codes_required": {"value": null, "note": "could not be checked in the current Guide on 2026-12-27 (page unreadable); the February 2024 Guide asked for up to 6 JEL codes"},
    "main_text_pages_max": {"value": null, "note": "no length limit in the February 2024 full text or in the parts of the current Guide readable on 2026-12-27"},
    "required_statements": {"value": null, "note": "no unconditional in-manuscript statement found in the Guide text read on 2026-12-27; see conditional and separate-upload statements"},
    "conditional_statements": {"value": ["ai_use_disclosure", "author_contributions", "data_availability", "funding"], "source": "https://www.sciencedirect.com/journal/journal-of-economic-theory/publish/guide-for-authors", "note": "AI: if used, before the references; CRediT roles: if there are co-authors; data: Option C explanation if research data are not deposited and linked; funding: if funded"},
    "separate_upload_statements": {"value": ["conflict_of_interest"], "source": "https://www.sciencedirect.com/journal/journal-of-economic-theory/publish/guide-for-authors", "note": "Word file from Elsevier's declarations tool, always completed"},
    "submission_fee": {"value": null, "note": "no submission fee is stated in the Guide text read on 2026-12-27; confirm in Editorial Manager"},
    "apc": {"value": "USD 3,190 excluding taxes, only if gold open access is chosen after acceptance", "source": "https://web.archive.org/web/20261017063802/https://www.sciencedirect.com/journal/journal-of-economic-theory", "note": "archive snapshot of 2026-10-17"},
    "reference_style": {"value": "any consistent style at submission; author-year journal style applied at proof stage", "source": "https://www.sciencedirect.com/journal/journal-of-economic-theory/publish/guide-for-authors"},
    "data_code_policy": {"value": "Elsevier Option C: deposit research data in a repository and cite/link it, or state why it cannot be shared", "source": "https://www.sciencedirect.com/journal/journal-of-economic-theory/publish/guide-for-authors"},
    "llm_policy": {"value": "declare generative-AI use in manuscript preparation in a section before the references at first submission; basic grammar/spelling/reference tools exempt", "source": "https://www.sciencedirect.com/journal/journal-of-economic-theory/publish/guide-for-authors"},
    "portal": {"value": "Elsevier Editorial Manager (https://www.editorialmanager.com/jet/)", "source": "https://www.editorialmanager.com/jet/"}
  }
}
```
