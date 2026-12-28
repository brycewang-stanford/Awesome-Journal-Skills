# Annals of Mathematics Official Source Map

Primary source map for *Annals of Mathematics*-specific facts in this pack. Official pages
**re-verified 2026-12-27**; the guidelines, board, about and authors pages were read again on **2026-12-28** for the
review model. All annals.math.princeton.edu pages and the first page of the EditFlow submission
form were read **directly** (HTTP 200). The form was not opened past its author agreement. Project Euclid's
author-guidelines page returned a bot-check page and was not used.
Re-verify volatile items (current editorial board, AI policy, portal) on the official page before relying on them.

## Official pages
| # | URL | What it verifies | Accessed |
|---|---|---|---|
| 1 | https://annals.math.princeton.edu/ | Official journal home; notice of the new online submission system | 2026-12-27 |
| 2 | https://annals.math.princeton.edu/board | Editorial board; editors' statement on computer-assisted proofs | 2026-12-27 |
| 3 | https://annals.math.princeton.edu/submission-guidelines | Submission guidelines: portal, PDF, languages, AI & LLM policy, abstract, bibliography, figures, no APCs | 2026-12-27 |
| 4 | https://annals.math.princeton.edu/subscriptions | ISSNs, subscriptions, open access to back content | 2026-12-27 |
| 5 | https://annals.math.princeton.edu/about | Publisher and history | 2026-12-27 |
| 6 | https://ef.msp.org/submit/annals | EditFlow submission page: author agreement and closure notice | 2026-12-27 |
| 7 | https://en.wikipedia.org/wiki/Annals_of_Mathematics | Secondary cross-check only | 2026-06-23 (not re-read) |

## Verified facts
- **Submission portal:** new papers must be submitted online through MSP's EditFlow at https://ef.msp.org/submit/annals. Papers submitted **before August 22, 2026** stay in the older Annals database. (#1, #3, #6)
- **File and language:** the submitted manuscript must be a **PDF**, written in **English, French, or German**. (#3)
- **AI & LLM policy:** "All manuscripts must include an **AI USE DECLARATION**." If an AI tool or LLM contributed an idea or proof, authors should describe it and specify its location in the paper. AI agents cannot be named authors; human authors take full responsibility, including for the accuracy of citations. No position or wording is prescribed. (#3)
- **Required items:** a brief, self-contained abstract of "about **200** words or less" that does not refer to the bibliography, and a bibliography. A paper not in English needs two abstracts, one in its own language and one in English. (#3)
- **References:** complete, with article titles and page ranges; every entry cited in the text; BibTeX preferred. (#3)
- **Format:** LaTeX is encouraged. The `aomart` class (on CTAN) is optional. Source material is requested by email after acceptance; figures are then needed as vector EPS or PDF. (#3)
- **Originality:** no previously published material or theses. The portal agreement adds: not under consideration elsewhere, not a revision of a paper this journal rejected unless the board invited resubmission, and every coauthor aware of the submission. (#3, #6)
- **AI-generated manuscripts:** the portal warns that repeated out-of-scope or substandard submissions, including manuscripts generated largely by AI, may limit an author's ability to submit. (#6)
- **Closure notice (volatile):** the office is closed until 4 January 2027, with submissions processed afterwards; no status queries before 31 January 2027. (#6)
- **APC / fees:** "There are **no article publishing charges (APCs)**." The pages do not mention page charges or a submission fee; an earlier version of this map stated "no page charges", which no page read says. (#3)
- **Preprints and sharing:** authors of accepted papers may post the final accepted version on personal webpages, preprint servers and non-commercial institutional repositories; a CC-BY license may be attached only to that accepted version, not to the published one. (#3)
- **Computer-assisted proofs:** considered for exceptionally important theorems. The human part is refereed traditionally; the computer part is examined for how errors were eliminated or minimized. Authors provide code, documentation and output, which the Annals keeps on its website. (#2)
- **Editorial leadership (verified 2026-12-27):** the journal is run by an **editorial board, not a single Editor-in-Chief**. Editors: Bhargav Bhatt, Fernando Codá Marques, Helmut Hofer, Alexandru D. Ionescu, Nicholas M. Katz, Sergiu Klainerman, Assaf Naor, Zoltán Szabó. Associate Editors: Ian Agol, Frank Calegari, Jacob Fox, Alex Lubotzky, Russell Lyons, Pham Huu Tiep. **Membership rotates.** (#2)
- **Publisher / owner:** published bimonthly by the **Department of Mathematics of Princeton University** with the cooperation of the **Institute for Advanced Study (IAS)**; edited jointly by the two since 1933. (#5) Recent content (2017–2026) is hosted on Project Euclid and older content on JSTOR; subscriptions are handled by the Annals office. MSP supplies the EditFlow submission system; an earlier version of this map called MSP a distribution partner, which no page read supports. (#1, #4, #6)
- **ISSN:** 0003-486X (print) / 1939-8980 (online). (#4)

## Not stated on the official pages
- **Review model:** the submission guidelines, board, about and authors pages do not say whether refereeing is single-blind or anonymized (read 2026-12-28). The earlier "single-blind" label had no official source and has been removed. Ask the editorial office if it matters for your paper.
- **Cover letter, keywords, MSC codes, page or word limits, and review times:** not mentioned in the guidelines. MSC codes are good practice, not a stated rule.

## Live-check rules
- Treat the editorial board membership as volatile; re-confirm the current editors on the official board page before relying on a name. Do **not** assert a single "Editor-in-Chief" — this journal uses a board.
- Re-read the guidelines page each time: the portal changed in August 2026, and the AI policy may be updated.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Annals of Mathematics",
  "verified": "2026-12-27",
  "rules": {
    "abstract_words_max": {"value": 200, "soft": true, "source": "https://annals.math.princeton.edu/submission-guidelines", "note": "'about 200 words or less'; self-contained, no reference to the bibliography; a non-English paper also needs an English abstract"},
    "required_statements": {"value": ["ai_use_disclosure"], "source": "https://annals.math.princeton.edu/submission-guidelines", "note": "every manuscript must include an 'AI USE DECLARATION', whether or not AI was used; describe and locate any idea or proof an AI tool contributed. No position or wording is prescribed"},
    "llm_policy": {"value": "AI USE DECLARATION mandatory in all manuscripts; AI agents cannot be authors; humans take full responsibility for correctness and citations", "source": "https://annals.math.princeton.edu/submission-guidelines"},
    "portal": {"value": "MSP EditFlow (https://ef.msp.org/submit/annals), for all new papers since August 22, 2026", "source": "https://ef.msp.org/submit/annals"},
    "file_format": {"value": "PDF at submission; source material after acceptance; LaTeX encouraged, aomart class optional", "source": "https://annals.math.princeton.edu/submission-guidelines"},
    "language": {"value": "English, French, or German", "source": "https://annals.math.princeton.edu/submission-guidelines"},
    "apc": {"value": "none: 'There are no article publishing charges (APCs)'", "source": "https://annals.math.princeton.edu/submission-guidelines"},
    "reference_style": {"value": "complete references with article titles and page ranges, all cited in the text; BibTeX preferred; no named style", "source": "https://annals.math.princeton.edu/submission-guidelines"},
    "preprint_policy": {"value": "accepted version may be posted on personal pages, preprint servers and non-commercial institutional repositories; CC-BY only on that version", "source": "https://annals.math.princeton.edu/submission-guidelines"},
    "review_mode": {"value": null, "note": "looked for on 2026-12-28: the guidelines, board, about, authors and EditFlow entry pages do not state the blinding model"},
    "main_text_pages_max": {"value": null, "note": "looked for on 2026-12-27: no length limit is stated"},
    "cover_letter": {"value": null, "note": "looked for on 2026-12-27: the guidelines do not mention one; the EditFlow form was not opened past its first page"},
    "keywords_required": {"value": null, "note": "looked for on 2026-12-27: neither keywords nor MSC codes are mentioned in the guidelines"},
    "submission_fee": {"value": null, "note": "looked for on 2026-12-27: the guidelines exclude APCs but do not mention a submission fee"}
  }
}
```
