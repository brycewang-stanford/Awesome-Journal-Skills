# New England Journal of Medicine (NEJM) Official Source Map

Primary source map for NEJM-specific facts in this pack. Official pages first checked **2026-06-23**.
Original Article limits, abstract format and required statements **re-verified 2026-11-23** against the NEJM Author Center pages (#7, #8, #9) and editorial policies (#4). Access-method note: every nejm.org page returns HTTP 403 (Cloudflare bot check) to `curl`, to the WebFetch renderer and to a reader proxy from this environment, and the Internet Archive was offline, so the 2026-11-23 re-check was **read via search-engine rendering** of the official nejm.org pages (search results restricted to nejm.org). No change found against the pack; the masthead and the peer-review model could not be re-read (see UNVERIFIED).
Rules-block review, 2026-12-27: the live site still refuses automated reads (HTTP 403 on #8), so the statement rules were classified from Internet Archive copies of the official pages — article types captured 2025-06-04 (<https://web.archive.org/web/20250604150858/https://www.nejm.org/author-center/article-types>), new manuscripts captured 2025-07-07 (<https://web.archive.org/web/20250707205732/https://www.nejm.org/author-center/new-manuscripts>) and editorial policies captured 2026-07-31 (<https://web.archive.org/web/20260731132825/https://www.nejm.org/about-nejm/editorial-policies>). These captures predate the 2026-11-23 check, so the verification date is unchanged; the limits agree with it. They also settle the cover letter (optional) and fees (none).
Re-verify volatile items (current Editor-in-Chief, APC, submission policy) on the official page before relying on them.

## Official pages
| # | URL | What it verifies | Accessed |
|---|---|---|---|
| 1 | https://www.nejm.org/about-nejm/editors-and-publishers | Masthead: Editor-in-Chief and editorial leadership | 2026-06-23 |
| 2 | https://www.nejmgroup.org/learn-about-nejm-group/leadership/eric-j-rubin/ | NEJM Group leadership profile for Eric J. Rubin | 2026-06-23 |
| 3 | https://www.massmed.org/News/Press-Releases/Eric-J--Rubin,-MD,-PhD,-Named-Editor-in-Chief-of-the-New-England-Journal-of-Medicine-and-NEJM-Group/ | MMS press release: Rubin named EiC; MMS is owner/publisher | 2026-06-23 |
| 4 | https://www.nejm.org/about-nejm/editorial-policies | Editorial/peer-review policies, ethics, authorship; trial registration before onset of enrollment; ICMJE data-sharing statement at submission | 2026-11-23 (search-engine rendering) |
| 5 | https://www.nejm.org/about-nejm/frequently-asked-questions | Submission, access, and open-access FAQs | 2026-06-23 |
| 6 | https://portal.issn.org/resource/ISSN/0028-4793 | ISSN registration for NEJM (print) | 2026-06-23 |
| 7 | https://www.nejm.org/author-center/article-types | Original Article: maximum 2,700 words (excluding abstract, figure legends, table notes); maximum of 5 tables and figures; up to 40 references | 2026-11-23 (search-engine rendering) |
| 8 | https://www.nejm.org/author-center/new-manuscripts | Abstract of not more than 250 words with four labeled paragraphs (Background, Methods, Results, Conclusions) plus trial registration number; references numbered in order of first citation | 2026-11-23 (search-engine rendering) |
| 9 | https://www.nejm.org/author-center/frequently-asked-questions | Author FAQ: online submission only (no email/post/fax); protocol and statistical analysis plan uploaded with trials | 2026-11-23 (search-engine rendering) |

## Verified facts
- **Editor-in-Chief (verified 2026-06-23):** Eric J. Rubin, MD, PhD (Harvard T.H. Chan School of Public Health; Brigham and Women's Hospital). EiC of NEJM and NEJM Group since September 2019. (#1, #2, #3) A 2026-11-23 web search found no announced successor, but the masthead itself could not be re-read.
- **Publisher / owner:** Massachusetts Medical Society (NEJM Group). (#3)
- **APC / fees:** "NEJM does not charge authors any submission or publication fees." Funder open-access mandates are met by depositing the Author Accepted Manuscript (CC BY where the funder requires it), not by a paid gold option. (#4, archive copy captured 2026-07-31.) This replaces an earlier line in this map that described an optional gold OA fee; no official page read for this map states one.
- **ISSN / portal / review model:** ISSN 0028-4793 (print). Single-blind external peer review with editorial board oversight (as recorded 2026-06-23); submission via NEJM's online manuscript system only. (#4, #5, #6, #9)

### Original Article — re-verified 2026-11-23 via search-engine rendering (#7, #8, #4)
- **Length:** maximum 2,700 words, excluding the abstract, figure legends and table notes; maximum of 5 tables and figures; up to 40 references. "Manuscripts far exceeding word-count limits will be returned unread." (#7)
- **Abstract:** not more than 250 words, four labeled paragraphs — Background, Methods, Results, Conclusions — with the trial registration number. (#8)
- **Trial registration (clinical trials only):** trials must be registered in an acceptable registry before the onset of patient enrollment (ICMJE / WHO ICTRP primary registries). (#4)
- **Data sharing:** NEJM follows the ICMJE requirement of a data sharing statement at submission for clinical trials, and a data sharing plan in the trial registration for trials enrolling from 2019; the editorial-policies page states no data-sharing-statement requirement for other studies. (#4)
- **Disclosures / authorship:** ICMJE disclosure form; each author attests to ICMJE authorship criteria before publication. (#4)
- **Trial documents:** protocol and statistical analysis plan submitted with clinical trials (if applicable). (#9)
- **Ethics:** "If applicable, a statement that the research protocol was approved by relevant institutional review boards or ethics committees and that all human participants gave written informed consent." (#8)
- **AI use:** "Authors must disclose at submission of the manuscript whether AI-assisted technologies ... were used to produce the submitted work. If so, both the cover letter and the submitted work should include a description of the technologies used and what was produced." AI cannot be an author. (#4)
- **Cover letter:** optional — "cover letters are not required"; the submission system has a text field for information not in the metadata. (#8)

## UNVERIFIED / 待核实
- Peer-review model (single-blind): recorded 2026-06-23; not re-readable on 2026-11-23 (nejm.org 403; search snippets did not cover it). Kept in the prose, left `null` in the rules block.
- Editor-in-Chief: masthead (#1) not re-readable on 2026-11-23 (403); search found no successor announcement.
- Whether the ICMJE disclosure forms are due at submission or later: search renderings were not conclusive on 2026-11-23, and the archive copies do not say.

## Live-check rules
- Treat the Editor-in-Chief and APC as volatile; re-confirm on the masthead/charges page before submission.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "The New England Journal of Medicine",
  "verified": "2026-11-23",
  "rules": {
    "main_text_words_max": {"value": 2700, "source": "https://www.nejm.org/author-center/article-types", "note": "Original Article; excludes abstract, figure legends and table notes; read via search-engine rendering (nejm.org blocks automated access)"},
    "exhibits_max": {"value": 5, "source": "https://www.nejm.org/author-center/article-types", "note": "tables and figures combined, Original Article"},
    "references_max": {"value": 40, "source": "https://www.nejm.org/author-center/article-types", "note": "Original Article"},
    "abstract_words_max": {"value": 250, "source": "https://www.nejm.org/author-center/new-manuscripts"},
    "abstract_format": {"value": "structured", "source": "https://www.nejm.org/author-center/new-manuscripts", "note": "four labeled paragraphs: Background, Methods, Results, Conclusions; include trial registration number"},
    "required_statements": {"value": ["structured_abstract"], "source": "https://www.nejm.org/author-center/new-manuscripts", "note": "four labeled paragraphs. ICMJE disclosure forms are also required, timing not confirmed as of 2026-11-23"},
    "conditional_statements": {"value": ["trial_registration", "data_availability", "ethics_approval", "informed_consent", "ai_use_disclosure"], "source": "https://www.nejm.org/about-nejm/editorial-policies", "note": "registration number and ICMJE data sharing statement for clinical trials; IRB approval and written consent for human studies; AI description if AI was used. AI use is described in both the cover letter and the submitted work; trials also submit protocol and SAP"},
    "cover_letter": {"value": "optional", "source": "https://www.nejm.org/author-center/new-manuscripts", "note": "cover letters are not required; the submission system has a text field for extra information"},
    "review_mode": {"value": null, "note": "pack records single-blind (2026-06-23); not re-readable on the official pages on 2026-11-23"},
    "reference_style": {"value": "numbered in order of first citation", "source": "https://www.nejm.org/author-center/new-manuscripts"},
    "submission_fee": {"value": "none", "source": "https://www.nejm.org/about-nejm/editorial-policies"},
    "apc": {"value": "none; NEJM charges no submission or publication fees, and funder mandates are met by depositing the accepted manuscript", "source": "https://www.nejm.org/about-nejm/editorial-policies"},
    "llm_policy": {"value": "disclose at submission whether AI-assisted technologies were used; if so, describe them in both the cover letter and the submitted work; AI cannot be an author", "source": "https://www.nejm.org/about-nejm/editorial-policies"}
  }
}
```
