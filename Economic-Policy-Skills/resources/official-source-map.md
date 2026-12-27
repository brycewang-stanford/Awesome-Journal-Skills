# Economic Policy Official Source Map

Primary source map for facts used in the Economic Policy skill pack, **re-verified 2026-12-27**. The journal relaunched (changes announced from December 2025, first new-format issue in 2026) as *Economic Policy: Papers on European and Global Issues*: online-only from issue 125, two issues a year, and **commissioned papers only**. There is no open submission route, so most "submission" facts below apply to invited authors.

**How the sources were read (2026-12-27).** academic.oup.com answers automated requests with HTTP 403 (a bot-check page), so OUP pages were read as Internet Archive snapshots, dated below. The journal's own site, economic-policy.org, was read directly.

## Official pages

| Page | Read as | Used for |
|------|---------|----------|
| https://academic.oup.com/economicpolicy/pages/author-guidelines | Archive snapshot 2026-04-08 (https://web.archive.org/web/20260408191448/https://academic.oup.com/economicpolicy/pages/author-guidelines) | commissioning, review, declarations, data policy, charges, format |
| https://academic.oup.com/ECONOMICPOLICY/pages/About | Archive snapshot 2026-04-08 | scope, editorial model, verification |
| https://academic.oup.com/economicpolicy | Archive snapshot 2026-12-15 | Managing Editor, board, latest issue (vol. 41, issue 125, Summer 2026) |
| https://economic-policy.org/author-guidelines/ | direct | commissioning, referees, template, alt text, data, contact |
| https://economic-policy.org/author-faq/ | direct, 2026-12-28 | first-draft timeline, embargo on working drafts |
| https://economic-policy.org/changes/ | direct | relaunch: online-only, sole editor, two issues a year |
| https://economic-policy.org/managing-editor/ and https://economic-policy.org/co-chairs/ | direct | editor and Co-Chairs |
| http://www.economic-policy.org/wp-content/uploads/2013/03/Style_instructions_May05.pdf | direct (PDF, May 2005) | legacy style sheet the OUP guidelines still link |

The former OUP page `pages/General_Instructions` has no archive capture after December 2024 and the journal menu now links `pages/author-guidelines`; do not use the old URL.

## Facts used in the skills

| Fact area | What the official pages say |
|-----------|-----------------------------|
| Scope | Research on macro stability, trade, capital flows, money, public finance, labour, climate and technology, "with a distinctly European perspective and global reach" |
| Ownership / publisher | Jointly owned by CEPR, CESifo and Sciences Po; published by Oxford University Press |
| Submission route | "All articles are invited by the Managing Editor"; "unsolicited submissions are not accepted". Invited authors get timelines, format and procedures from the editorial office |
| Managing Editor | **Şebnem Kalemli-Özcan** (Brown University) |
| Co-Chairs | **Clemens Fuest, Moritz Schularick, Charles Wyplosz** |
| Review | OUP: **non-anonymized (open) peer review**; evaluation by the Editorial Board and appointed discussants, then two invited discussants act as referees at the summer or winter conference, with comments "from both academic and policy perspectives". The journal's own site adds "external referees" and "referee reports" |
| Publication | Final papers appear with the discussants' comments within **six months** of the conference |
| Verification | "Before publication, all accepted papers undergo fact-checking and replication" |
| Data policy | Authors of accepted papers are **required** to submit data sets, programs, a full list of sources and replication information; the **journal carries out the replication**; editors may refuse to publish where materials are withheld without justifiable reason. Those who cannot comply give a reason and access information |
| AI | AI tools cannot be authors; AI use "should be disclosed both in cover letters to editors and in the Methods or Acknowledgements section" |
| Conflicts | All authors disclose potential conflicts at the point of submission |
| Funding | Funding sources are named **in the manuscript** |
| First draft | Typically due 8–12 weeks after the invitation; the commissioning contract sets the date (author FAQ, read 2026-12-28) |
| Preprints | **Embargo:** commissioned papers are embargoed until their conference presentation; authors "should not circulate, publish, or post working drafts publicly prior to this point" (author FAQ, read 2026-12-28). OUP's general guidelines otherwise allow preprints; the cover letter discloses related preprints and papers and explains how the submission differs; copies are provided |
| Files | Editable Word or LaTeX, with author affiliations; alt text for every figure under its legend, preceded by "Alt text:"; abstracts in English |
| Charges | No page charges, no colour charges; open access optional under CC BY, CC BY-NC or CC BY-NC-ND (fee, or a Read and Publish agreement) |
| Contact | ep.pegi@economic-policy.org |

**Legacy length guidance.** The 2005 style sheet says that, "unless otherwise specified", the published paper is about 35 journal pages at 460 words per page, asks for a 200-word summary at final-draft stage, UK spelling, few footnotes and a minimum of equations in the main text, with models, derivations and data construction in appendices. It names editors who left long ago and predates the relaunch. It is background only, not a current limit.

## Corrections made on 2026-12-27

- Data policy: the pack said EP runs no pre-acceptance verification and that the bar is only "where possible". The current guidelines require submission of data and programs for accepted papers and pre-publication replication by the journal.
- The claim that a summary of the panel discussion is published with the paper was removed; the current pages mention only the discussants' comments.
- The earlier note that authors "may signal interest via the editorial office" was removed: no official page describes such a route. The pack's networking advice is labelled as advice.
- Alt text specification settled (it had been open).

## Unverified / volatile items

- **No word, abstract, keyword or JEL rule** appears on the public pages; invited authors receive a template.
- **Open-access charge:** 待核实. Tried again on 2026-12-27: OUP's charges page (https://academic.oup.com/pages/open-research/open-access/charges-licences-and-self-archiving) opens but shows amounts only in a journal-selection form, its older charges page is archived only as a bot check, and searches of oup.com show no figure for this journal. The journal's own guidelines say authors at institutions with a Read & Publish agreement pay no individual charge.
- Data deposit location and README format: not specified on the public author guidelines (https://economic-policy.org/author-guidelines/, read 2026-12-27; OUP guidelines, archive 2026-04-08).
- Sibling boundaries (AEJ: Economic Policy, Journal of Public Economics, IMF Economic Review, World Bank Economic Review) are inferred from scope, not stated by the journal.
- Exemplar articles: bibliographic details of the five in `resources/exemplars/library.md` were read in the DOI records on 2026-12-27. Check any added paper the same way.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Economic Policy",
  "verified": "2026-12-27",
  "rules": {
    "review_mode": {"value": "open", "source": "https://academic.oup.com/economicpolicy/pages/author-guidelines", "note": "'non-anonymized peer review (also known as open peer review)': do not anonymize; author affiliations belong in the file. Papers are commissioned, then discussed by two invited discussants"},
    "portal": {"value": "none for unsolicited papers: every article is commissioned by the Managing Editor and unsolicited submissions are not accepted; invited authors get instructions from the editorial office (ep.pegi@economic-policy.org)", "source": "https://economic-policy.org/author-guidelines/"},
    "required_statements": {"value": ["funding"], "source": "https://academic.oup.com/economicpolicy/pages/author-guidelines", "note": "funding sources must be named in the manuscript"},
    "separate_upload_statements": {"value": ["conflict_of_interest"], "source": "https://academic.oup.com/economicpolicy/pages/author-guidelines", "note": "all authors disclose potential conflicts at the point of submission, including any role on the journal; placement in the manuscript is not specified"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://academic.oup.com/economicpolicy/pages/author-guidelines", "note": "only if AI was used: disclose in the cover letter AND in the Methods or Acknowledgements section"},
    "data_code_policy": {"value": "required for accepted papers: data sets, programs, full source list and replication information; the journal replicates before publication and may refuse a paper that withholds them without justifiable reason", "source": "https://academic.oup.com/economicpolicy/pages/author-guidelines"},
    "llm_policy": {"value": "AI tools cannot be authors; AI use disclosed in the cover letter and in Methods or Acknowledgements", "source": "https://academic.oup.com/economicpolicy/pages/author-guidelines"},
    "file_format": {"value": "editable Word or LaTeX, with author affiliations; alt text directly under each figure legend, preceded by 'Alt text:'", "source": "https://academic.oup.com/economicpolicy/pages/author-guidelines"},
    "template": {"value": "journal template and style guidance supplied at commissioning", "source": "https://economic-policy.org/author-guidelines/"},
    "preprint_policy": {"value": "commissioned papers are embargoed until their conference presentation: no public working draft before then; otherwise preprints are allowed, related ones are disclosed in the cover letter, and the preprint is updated with the DOI after publication", "source": "https://economic-policy.org/author-faq/", "note": "embargo from the journal's author FAQ, read 2026-12-28; the general preprint terms are in https://academic.oup.com/economicpolicy/pages/author-guidelines"},
    "main_text_words_max": {"value": null, "note": "not stated on the current guidelines; a linked May 2005 style sheet expects about 35 published journal pages, but it predates the 2026 relaunch - follow the commissioning template"},
    "abstract_words_max": {"value": null, "note": "not stated; the guidelines only require an abstract in English"},
    "keywords_required": {"value": null, "note": "not stated on the official pages"},
    "jel_codes_required": {"value": null, "note": "not stated on the official pages"},
    "submission_fee": {"value": null, "note": "not stated on the official pages; papers are invited, and there are no page or colour charges"},
    "apc": {"value": null, "note": "amount not found on 2026-12-27: OUP's charges page shows it only in a journal-selection form; no individual charge for authors covered by a Read & Publish agreement"}
  }
}
```
