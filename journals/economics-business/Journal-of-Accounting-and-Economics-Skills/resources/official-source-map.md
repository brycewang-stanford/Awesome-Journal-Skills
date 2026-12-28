# JAE Official Source Map

Canonical sources for every Journal of Accounting and Economics (JAE) claim made in this skill
pack. Sources were refreshed on **2026-06-20**. Portal, conference call and fee signals
**re-verified 2026-11-24**: the Editorial Manager sites and the 2027 JAE Conference call (EAA/ARC,
read through the site's WordPress JSON endpoint) were fetched live, and the Elsevier submission-fees
page was fetched live. Access note: every ScienceDirect page (Guide for Authors, editorial board,
open-access page) returned an HTTP 403 captcha ("Are you a robot?") to curl, WebFetch and a reader
proxy on 2026-11-24, and the newest Internet Archive capture of the Guide is from 2024-02-20, so the
Guide's rules could not be re-read that day; the Wharton JAE payment page now returns HTTP 404.
**Re-verified 2026-12-27:** the fee, review mode, Highlights, keywords, abstract limit, AI declaration and data policy were read
as search renderings of the live Guide (restricted to sciencedirect.com); the journal home was read in full as the
Internet Archive capture of **2026-10-16**. ScienceDirect itself was not opened. What stayed open is listed under
待核实 below. Live-check the current ScienceDirect
Guide for Authors, editorial-board page, open-access page, and Elsevier submission-fee page before
upload, because fee amounts, mastheads, file labels, and policy wording can change.

## Official JAE / Elsevier sources

- **https://www.sciencedirect.com/journal/journal-of-accounting-and-economics** — ScienceDirect
  journal home. Use as the current journal entry point for scope, metrics, ISSN, article records,
  guide links, open-access route, and editorial-board navigation. Read 2026-12-27 as the capture
  https://web.archive.org/web/20261016204957/https://www.sciencedirect.com/journal/journal-of-accounting-and-economics —
  **Managing Editor Ed deHaan** (Stanford GSB); optional open-access APC **USD 4,780** excluding taxes, no fee on the
  subscription route; 2 days from submission to first decision, 43 days to decision after review, 595 days to acceptance.
- **https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/publish/guide-for-authors** —
  ScienceDirect Guide for Authors. Use as the live source before upload for submission fee,
  double-anonymized review, reviewer minimum, file separation, Highlights, keywords, JEL codes,
  reference style, abstract wording, source-file requirements, declarations, data policy, and
  Article Transfer Service wording.
- **http://web.archive.org/web/20240220203615id_/https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/publish/guide-for-authors** —
  archived official ScienceDirect Guide for Authors capture. Confirms the JAE-specific rules used
  as stable local defaults: double-anonymized review with a minimum of two reviewers, up to six JEL codes,
  Elsevier author-date reference style, numbered sections, elsarticle.cls /
  BibTeX support, and voluntary Elsevier research-data language. Its **USD 650** fee, 2-5 Highlights of 125
  characters and six-keyword cap are **superseded** (see the facts table).
- **https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/about/editorial-board** —
  ScienceDirect editorial-board page. Use as the live source before naming current editors, founding
  editors, associate editors, or board structure.
- **https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/publish/open-access-options** —
  ScienceDirect open-access options page. Use before quoting open-access route, APC, subscription
  route, license, embargo, or author-rights details.
- **https://www.editorialmanager.com/jacec/** — Editorial Manager portal (fetched live 2026-11-24;
  the login page is titled "Journal of Accounting and Economics"; the 2027 JAE Conference call links
  submissions here). Use for live submission and status tracking. **Correction:** the
  `editorialmanager.com/jae/` address this pack used before 2026-11-24 is the Editorial Manager site of
  *The Journal of Adventist Education*, not JAE.

## Official partner / policy sources

- **https://accounting.wharton.upenn.edu/jae-payment/** — Wharton Accounting JAE payment page
  (2026-06-20 reading: fees paid through Elsevier's Submission Start flow; EU authors add applicable
  VAT). Returns **HTTP 404** on 2026-11-24; keep only as a historical pointer.
- **https://eaa-online.org/arc/events/2027-jae-call-for-papers** (also listed as
  https://eaa-online.org/arc/events/2027-journal-of-accounting-and-economics-jae-conference) — 2027 JAE
  Conference call for papers (fetched live 2026-11-24). Confirms: submission deadline **February 26,
  2027**; submission fee **$750**, credit card only; submissions via
  https://www.editorialmanager.com/JACEC/; all conference submissions are formal JAE submissions, R&R
  papers not selected continue in the regular process, and rejected conference papers may not be
  resubmitted; accepted conference papers appear in a special conference issue; **$5,000** attendee-voted
  Best Paper award; attendance by invitation only; sponsored by the **University of Rochester Simon
  Business School**, Charles River Associates, and Cambridge Business Publishers; conference
  October 15-16, 2027 at Simon Business School, Rochester NY.
- **https://eaa-online.org/arc/events/2025-journal-of-accounting-and-economics-conference-call-for-papers/** —
  EAA / ARC 2025 JAE Conference call for papers. Confirms the annual JAE Conference route,
  Wharton / Charles River Associates / Cambridge Business Publishers sponsorship, economics-based
  research framing, dedicated special conference issue, invitation-only attendance, **USD 650**
  submission fee by credit card, and **USD 5,000** attendee-voted Best Paper award.
- **https://www.elsevier.com/researcher/author/policies-and-guidelines/submission-fees** —
  Elsevier submission-fees policy (fetched live 2026-11-24). Confirms that around 50 Elsevier
  economics, finance, and accounting journals levy submission fees, that a journal's fee is flagged in
  its guide for authors and during submission, and that the monies are reinvested as journal community
  funds.
- **https://www.elsevier.com/researcher/author/tools-and-resources/research-data/data-guidelines** and
  **https://www.elsevier.com/about/policies-and-standards/research-data** — Elsevier research-data
  guidance and policy. Confirms Elsevier's encouragement of data sharing, dataset citation, data
  availability statements, and acceptable explanations when data cannot be shared.
- **https://www.elsevier.com/researcher/author/policies-and-guidelines** — Elsevier author policies
  entry point for ethics, declarations, authorship, similarity checks, AI disclosure, artwork/media,
  and manuscript-preparation policies.

## Facts used in the skills

| Fact | Source URL |
|------|------------|
| JAE is an Elsevier / ScienceDirect accounting-and-economics journal | ScienceDirect journal home |
| **Managing Editor: Ed deHaan (Stanford GSB)** (2026-12-27, journal home, capture of 2026-10-16). **Elizabeth Blankespoor (University of Washington)** is an editor. **John Core is a former editor (2009-2024)** and must no longer be named as current. Rest of the roster: see 待核实 below. | ScienceDirect journal home; search rendering of the ScienceDirect editorial-board page |
| Submission fee: **USD 750** for unsolicited new manuscripts, no fee for resubmissions; the paper is considered only after payment (2026-12-27; this pack recorded USD 650 before) | search rendering of the ScienceDirect Guide for Authors |
| JAE's durable identity is positive / economics-based accounting research in the Watts-Zimmerman tradition | ScienceDirect journal home; archived Guide for Authors; JAE Conference call |
| Scope includes accounting within firms, capital-market information content, financial contracting, monitoring agency relationships, accounting standards, disclosure regulation, and theory of the accounting firm | archived Guide for Authors |
| Submission route is Elsevier Editorial Manager at www.editorialmanager.com/jacec/ (verified live 2026-11-24) | Editorial Manager portal; 2027 JAE Conference call |
| Fee payment uses Elsevier Submission Start; EU authors add applicable VAT (2026-06-20 reading; page now 404) | Wharton JAE payment page |
| Review is double-anonymized; suitable manuscripts go to at least two independent reviewers; editor makes the final decision | double-anonymized: Guide for Authors, search rendering 2026-12-27; the rest: archived Guide for Authors |
| Upload requires anonymized manuscript and separate title page with author details | archived Guide for Authors |
| Highlights are required at submission, **3 to 5** bullets, max **85** characters each including spaces, in a separate editable file with "highlights" in its name | Guide for Authors, search rendering 2026-12-27 |
| **1 to 7** keywords, in English; avoid multi-word phrases joined by "and" or "of" | Guide for Authors, search rendering 2026-12-27 |
| Timing shown on the journal home: 2 days submission to first decision, 43 days submission to decision after review, 595 days submission to acceptance | ScienceDirect journal home, capture 2026-10-16 (read 2026-12-28) |
| JEL classification codes up to six | archived Guide for Authors (2024-02-20); current wording 待核实 |
| Abstract concise and factual, **at most 250 words**, standing alone | Guide for Authors, search rendering 2026-12-27 |
| Generative-AI use in manuscript preparation is declared at first submission, in a new section before the references; AI is never an author; AI-made images are disclosed in the caption; basic grammar, spelling and reference tools are exempt | Guide for Authors, search rendering 2026-12-27 |
| Optional open access: APC **USD 4,780** excluding taxes; the open-access page (capture 2026-04-09) still showed USD 4,180 | ScienceDirect journal home, capture 2026-10-16 |
| Elsevier author-date / Harvard references, numbered sections, and elsarticle.cls / BibTeX support | archived Guide for Authors |
| Research data: Elsevier **Option A** — authors are **encouraged**, not required, to deposit data and cite the dataset, and to state data availability (or why data cannot be shared) at submission; no replication archive is asked for | Guide for Authors, search rendering 2026-12-27; Elsevier research-data policy |
| JAE Conference is an invitation-only annual route with selected papers printed in a dedicated special issue; 2025 call listed a USD 650 fee; the **2027** call (deadline February 26, 2027; sponsor University of Rochester Simon Business School) lists a **USD 750** fee and the USD 5,000 Best Paper award | EAA / ARC JAE Conference calls (2025; 2027 re-verified 2026-11-24) |
| Article Transfer Service / journal transfer can apply to unsuitable submissions | Guide for Authors; Elsevier policy pages |

## Live-check items before upload

- Reopen the ScienceDirect Guide for Authors before quoting the current fee, required files, Highlights,
  keywords, JEL codes, abstract wording, reference style, declarations, data policy, or transfer-service
  language.
- Reopen the ScienceDirect editorial-board page before naming current editors, coeditors, associate
  editors, founding editors, or board size.
- Reopen the ScienceDirect open-access page before quoting APCs, subscription route, license, embargo,
  or author-rights details.
- Reopen Elsevier's submission-fee and research-data pages before advising on payment routing, VAT,
  data availability statements, dataset citations, or AI / declaration wording.
- Do not state acceptance rates, fixed review timelines, current editorial roster, or a numeric main-text
  length cap unless the current official page provides the value.

## Still open / 待核实 (as of 2026-12-27)

- **Full editor roster.** The home page names only Managing Editor Ed deHaan. Search renderings of the
  editorial-board page agree on Elizabeth Blankespoor and on Core and Michelle Hanlon as former editors
  (2009-2024). Two of them also list Mark Lang (UNC Chapel Hill), Nemit Shroff (MIT) and Joanna Shuang Wu as
  editors; Wayne Guay appears without a role. No capture of that page after 2022 exists. 待核实.
- **JEL codes.** The 2024 archived Guide asks for up to six. No rendering of the current Guide showed its JEL
  section, although 2026 articles carry JEL codes. Supply them; the current rule is 待核实.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Journal of Accounting and Economics",
  "verified": "2026-12-27",
  "rules": {
    "portal": {"value": "Elsevier Editorial Manager (www.editorialmanager.com/jacec/)", "source": "https://www.editorialmanager.com/jacec/"},
    "submission_fee": {"value": "USD 750 for unsolicited new manuscripts; no fee for resubmissions; considered only after payment", "source": "https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/publish/guide-for-authors", "note": "read via search rendering on 2026-12-27; the 2027 JAE Conference call lists the same USD 750"},
    "review_mode": {"value": "double-blind", "source": "https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/publish/guide-for-authors", "note": "'double anonymized': anonymized manuscript and separate title page; read via search rendering on 2026-12-27"},
    "abstract_words_max": {"value": 250, "source": "https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/publish/guide-for-authors", "note": "read via search rendering on 2026-12-27"},
    "keywords_required": {"value": true, "source": "https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/publish/guide-for-authors", "note": "read via search rendering on 2026-12-27"},
    "keywords_min": {"value": 1, "source": "https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/publish/guide-for-authors"},
    "keywords_max": {"value": 7, "source": "https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/publish/guide-for-authors"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/publish/guide-for-authors", "note": "if generative AI was used in preparing the manuscript: a section before the references, at first submission"},
    "llm_policy": {"value": "generative AI may assist but not be an author; use declared in a section before the references at first submission; AI images disclosed in captions; basic grammar/spelling/reference tools exempt", "source": "https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/publish/guide-for-authors"},
    "apc": {"value": "optional open access: USD 4,780 excluding taxes; none on the subscription route", "source": "https://www.sciencedirect.com/journal/journal-of-accounting-and-economics", "note": "read from the Internet Archive capture of 2026-10-16"},
    "data_code_policy": {"value": "Elsevier Option A: encouraged, not required, to deposit data, cite the dataset and state data availability at submission", "source": "https://www.sciencedirect.com/journal/journal-of-accounting-and-economics/publish/guide-for-authors", "note": "read via search rendering on 2026-12-27"},
    "jel_codes_required": {"value": null, "note": "up to six per the 2024 archived Guide; the current Guide's JEL section did not appear in any search rendering on 2026-12-27"},
    "main_text_pages_max": {"value": null, "note": "no limit in the 2024 archived Guide, and none seen in renderings of the current Guide on 2026-12-27"}
  }
}
```
