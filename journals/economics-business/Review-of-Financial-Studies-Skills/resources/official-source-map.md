# RFS Official Source Map

Source-of-truth map for the RFS-specific facts encoded in this skill pack. Each row lists an
official (or, where flagged, third-party) URL, what it verifies, and the access date. RFS
policies, editors, and fees change — re-verify against these URLs before relying on a number.

**All access dates: 2026-05-30** unless a row says otherwise. Submission rules, fees, the code
and data policy, statistics and the editorial team were **re-verified 2026-11-23** against the
live sfs.org pages (read directly). The academic.oup.com/rfs pages return HTTP 403 to plain
`curl` from this environment; on 2026-11-23 the Instructions to Authors were read through the
WebFetch tool, and the OUP Registered Reports page returned **HTTP 404**. Changes found on
2026-11-23: a new **Code and Data Sharing Policy** (papers conditionally accepted on/after
1 October 2025) with RFS Data Editors; explicit **anonymous-manuscript, alt-text, no-endnote and
Internet-Appendix-inside-the-PDF** rules on the SFS Guidelines for Submissions; an
**AI-Assistance Author Responsibility Statement**; David Sraer and the two Data Editors on the
masthead; the Registered Reports page is gone (see "Registered Reports" below).

**Submission rules and fees re-verified 2026-12-27**: the sfs.org submit, guidelines, review/refund,
code-sharing and dual-submission pages were read directly with curl, and the OUP Instructions to
Authors through WebFetch. Change found: the first-round fee waiver for **invited dual submissions**
ends. It is waived **through 31 December 2026**, and the normal submission fees apply **from
1 January 2027**. The editorial team and statistics pages were not re-read on that date.

## Primary official sources (academic.oup.com/rfs and sfs.org)

| URL | What it verifies | Access date |
|-----|------------------|-------------|
| https://academic.oup.com/rfs | Journal home; OUP-for-SFS publisher; scope ("significant new research in financial economics ... without undue regard to technical difficulties") | 2026-05-30 |
| https://sfs.org/review-of-financial-studies/submit-a-paper/ | **Submission portal is SFS Editorial Express** (editorialexpress.com/cgi-bin/e-editor/e-submit_v12.cgi?dbase=rfs) — not ScholarOne; submission process and dual-submission handling. Re-verified 2026-11-23: submissions are **returned if the abstract is longer than 100 words and/or the manuscript is not double-spaced**; fee table (below); resubmissions pay the fee (waived when conditionally accepted); 18-month R&R window; the system makes authors confirm the **disclosure policy** (disclosures uploaded in Step 4) and the **code sharing policy** (exemption requests uploaded in Step 4); **AI-Assistance Author Responsibility Statement**: authors take full responsibility for content under the AFA Code of Professional Conduct and Ethics, and AI assistance does not absolve them. Read with curl 2026-12-28: new submissions **suggest a preferred editor**; authors may ask to **avoid particular referees** (no guarantee); no field or rule for suggested referees is described; resubmissions carry **separate letters to the editor and to each referee**, the referee letters anonymous | 2026-12-28 |
| https://sfs.org/review-of-financial-studies/submit-a-paper/submit-a-paper-format/ | Submission checklist (re-verified 2026-11-23): manuscript PDF **anonymous** (no author information or acknowledgments), title, **abstract (limit: 100 words)**, double-spaced (**limit: 28 lines per page**), **font size 11 or larger**, Internet Appendix included and de-identified, **alt text under each figure legend**; separate title page PDF with each author's name, affiliation and email; anonymous replies to referees | 2026-11-23 |
| https://sfs.org/guidelines-for-submissions/ | SFS Guidelines for Submissions (re-verified 2026-11-23; linked as "guidelines" from the submit page): cover page PDF + separate anonymous manuscript PDF; abstract 100 words; 28 lines/page; font ≥ 11; alt text under all figure captions; **no endnotes**; Internet Appendix **inside the manuscript PDF**, never a separate upload, no author names; code/data exemption requests **at the time of submission** (not for licensed non-public data); do not follow OUP's Instructions for Authors at submission ("those guidelines are for accepted papers"); English; **no boilerplate table-of-contents paragraph at the end of the introduction** (read with curl 2026-12-28) | 2026-12-28 |
| https://sfs.org/review-of-financial-studies/code-sharing-policy/ | **Code and Data Sharing Policy** (re-verified 2026-11-23): applies to submissions **conditionally accepted on or after October 1, 2025**; package of data, code and documentation endorsing DCAS v1.0; README with a Data Availability Statement (template README v1.1); raw, analysis and non-public-data rules (pseudo data encouraged); transformation and analysis code; seeds; license file; **RFS Data Editors** verify reproduction of key tables and figures in an RFS virtual environment and publish a report; package published in the **RFS Dataverse**; withholding requests at the time of submission | 2026-11-23 |
| https://sfs.org/dual-submission-policy-update/ | **Announcement of 17 December 2026** (RFS, RAPS and RCFS news): "Beginning January 1, 2027, dual submissions that have been invited to proceed with submission to the Review of Financial Studies, the Review of Asset Pricing Studies, or the Review of Corporate Finance studies, will be subject to the normal submission fees." The RFS submit page agrees: "The first round fee is waived through December 31, 2026; subsequent rounds require the submission fee" and "Beginning January 1, 2027, dual submission fees will no longer be waived." Neither page says what counts for a paper invited in 2026 but uploaded in 2027. Read with curl | 2026-12-27 |
| https://sfs.org/dualsubmissionpolicy/ | SFS Dual Submission Policy (Updated 12.17.26; read with curl): the conference forwards the paper, reviews and decision to the journal **at no charge**; if the editors invite it to proceed, the authors upload it to Editorial Express (fee: see the row above; this page no longer states one); no dual submission while under review at any journal, with more than one conference or journal at once, or after a regular rejection by the same journal | 2026-12-27 |
| https://sfs.org/sfs-cavalcade-north-america-2027/ | SFS Cavalcade North America 2027 call: the dual submission option names **RAPS and RCFS**, not RFS; an editor who does not send the paper out for review may refer it to the other journal or to RFS "for possible review". Conference submission fee $75, no refunds. Read with curl | 2026-12-27 |
| https://sfs.org/sfs-cavalcade-asia-pacific-2026/ , https://sfs.org/sfs-cavalcade-asia-pacific-2027/ and https://sfs.org/sfs-cavalcade-north-america-2026/ | Same dual submission wording as the row above: option with **RAPS and RCFS**, possible referral to RFS. The Cavalcade is therefore not a direct dual-submission route to RFS. Read with curl | 2026-12-27 |
| https://sfs.org/call-for-papers-2026-wefidev-rfs-cepr-conference/ | Example of a conference whose call does name RFS: the 2026 WEFIDEV RFS-CEPR Conference (April 18-19, 2026; submission deadline November 16, 2025, now past) "features optional dual submission to RFS". No open call naming RFS was found on the RFS news page on 2026-12-27 | 2026-12-27 |
| https://sfs.org/new-rfs-submission-fees/ and https://sfs.org/review-of-financial-studies/submit-a-paper/ | **Tiered submission fee (effective 8 July 2024, re-verified 2026-12-27, amounts unchanged; applies to new submissions and R&Rs):** high-income **$400 SFS member / $460 non-member**; middle-income **$260 / $320**; low-income **waived**. Desk-reject refund **$200** (high) / **$130** (mid); **appeal $860**. Waivers: conditionally accepted papers; invited dual submissions, first round, **only through 31 December 2026** (normal fees from 1 January 2027); editor-invited papers outside dual submission, first round, with a cover letter naming the editor who approved the waiver. The 2024 news page (new-rfs-submission-fees) still describes the dual-submission waiver without an end date; the submit page and the December 2026 announcement supersede it. The older flat $260/$320 was the pre-July-2024 schedule and is now the middle-income tier. | 2026-12-27 |
| https://academic.oup.com/rfs/pages/Instructions_To_Authors | Author guidelines (for accepted papers, per the SFS guidelines); **public code-release condition** (code public as a condition of publication; exemption requests to the handling editor, noted on the published paper; deposit in the RFS section of Harvard Dataverse; data encouraged, pseudo data otherwise); **Chicago Manual of Style author-date** system (CMOS 16.4 and 16.90; 15th edition); open-access licence requires an OA charge (no amount stated); $100 per colour figure file; COPE / CrossCheck ethics. Re-read 2026-11-23 via WebFetch (plain curl: HTTP 403) | 2026-11-23 |
| https://academic.oup.com/rfs/pages/General_Instructions | General submission instructions; ethics; code/data policy restatement | 2026-05-30 |
| https://academic.oup.com/rfs/pages/registered_reports | **Registered Reports** track (Stage 1 design review → in-principle acceptance → Stage 2); RFS as the pioneering finance/economics venue for pre-results review. **Returned HTTP 404 on 2026-11-23**; no RFS route is published now, see "Registered Reports" below | 2026-05-30 |
| https://academic.oup.com/rfs/article/27/2/313/1581108 | G. Andrew Karolyi, "Kick-Starting the Review Process," RFS 27(2), 2014 — the editorial framing RFS's Registered Reports / pre-results-review initiative | 2026-05-30 |
| https://academic.oup.com/rfs/pages/dual-submission-with-the-sfs-cavalcade-2024 | **Superseded.** Described RFS dual submission with the 2024 SFS Cavalcade. **Returned HTTP 404 on 2026-12-27**; the 2026 and 2027 Cavalcade pages name RAPS and RCFS instead (rows above) | 2026-05-30 |
| https://academic.oup.com/rfs/pages/Dual_Submission_Policy | General dual-submission prohibition (no concurrent submission at another journal) | 2026-05-30 |
| https://sfs.org/review-of-financial-studies/editorial-team/ | Executive Editor **Tarun Ramadorai** (London School of Economics, 2024–2027; the page lists LSE, not Imperial) — **re-verified 2026-11-23**; Editors Viral Acharya (NYU, from 1 Sep 2025) and Xavier Giroud (Columbia, from 1 Oct 2025) (terms to 2028), Andrey Malenko (Boston College), Anna Pavlova (LBS), Clemens Sialm (UT Austin), **David Sraer (Berkeley, from 1 March 2026)**, Jessica Wachter (Penn); **Data Editors Christoph Scheuch (Humboldt University of Berlin) and Patrick Weiss (Reykjavik University)**, from 1 August 2025; Managing Editor Jaclyn Einstein. Gregor Matvos's editor term ended 1 February 2026 | 2026-11-23 |
| https://academic.oup.com/rfs/pages/Editorial_Board | Editorial board / editor roster (OUP listing) | 2026-05-30 |
| https://sfs.org/ | Society for Financial Studies — governance, membership, SFS family of journals | 2026-05-30 |
| https://sfs.org/cavalcade/ | SFS Cavalcade conference (dual submission to RAPS or RCFS, see above). On 2026-12-27 this address redirected to a 2015 program post; the current index is https://sfs.org/financecavalcades/ | 2026-05-30 |

## Landmark / representative RFS papers (verified on Oxford Academic)

| URL | Paper | Access date |
|-----|-------|-------------|
| https://academic.oup.com/rfs/article/22/6/2201/1592184 | Brunnermeier & Pedersen (2009), "Market Liquidity and Funding Liquidity," RFS 22(6), 2201–2238 | 2026-05-30 |
| https://doi.org/10.1093/rfs/hhp008 | Bollerslev, Tauchen & Zhou (2009), "Expected Stock Returns and Variance Risk Premia," RFS 22(11) | 2026-05-30 |
| https://academic.oup.com/rfs/article/28/3/650/1574802 | Hou, Xue & Zhang (2015), "Digesting Anomalies: An Investment Approach," RFS 28(3) (q-factor model) | 2026-05-30 |

## Background / corroborating (non-primary)

| URL | What it provides | Access date |
|-----|------------------|-------------|
| https://en.wikipedia.org/wiki/The_Review_of_Financial_Studies | Founding 1988; first editor Michael Brennan; OUP-for-SFS; "top-3" finance grouping | 2026-05-30 |

## Verified on official SFS pages (corrects earlier aggregator guesses)

- **Submission system: SFS Editorial Express** (not ScholarOne or Editorial Manager) — sfs.org/review-of-financial-studies/submit-a-paper.
- **Fee (CONFIRMED 2026-06-22, hedge resolved):** the SFS schedule effective **8 July 2024** is tiered by SFS membership and World Bank income band — **$400 SFS member / $460 non-member** for high-income economies (the figure that superseded the older flat $260/$320, now the middle-income tier). Invited dual submissions lose their first-round waiver on 1 January 2027 (last waived day: 31 December 2026). Re-verify the exact current schedule on sfs.org/review-of-financial-studies/submit-a-paper before submitting.
- **Abstract ≤ 100 words; double-spaced, ≤ 28 lines/page, font ≥ 11; anonymous manuscript; alt text under figure captions; no endnotes; Internet Appendix inside the manuscript PDF** (SFS submission-format and Guidelines for Submissions pages, re-verified 2026-11-23). **Chicago Manual of Style author-date** references come from the OUP Instructions to Authors, which SFS says govern accepted papers.
- **AI use:** the SFS submit page makes authors fully responsible for the content but asks for no AI disclosure (re-read 2026-12-28). OUP, which publishes RFS, has a policy for its journals (<https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors>, read 2026-12-28): disclose generative-AI use at initial submission in the cover letter and the Acknowledgements; spelling or grammar correction and reference formatting are exempt; a journal's own guidance takes precedence where it conflicts. SFS does not mention that policy and says the OUP instructions apply to accepted papers, so disclosing on both is this pack's cautious reading, not an SFS rule.
- **Code-release condition** (academic.oup.com/rfs Instructions to Authors), implemented for papers conditionally accepted on/after 1 October 2025 through the SFS **Code and Data Sharing Policy** with Data-Editor reproduction checks.

## Verified on official SFS / OUP pages (re-checked 2026-06-21; statistics re-checked 2026-11-23, unchanged)

Figures previously sourced only from a third-party aggregator are now confirmed on the official
Society for Financial Studies statistics/policy pages (the aggregator's ranges were imprecise):

| Fact | Official value | Source |
|------|----------------|--------|
| Acceptance rate | **7.27%** (1 May 2025 – 1 May 2026) | https://sfs.org/rfs-statistics/ |
| First-decision turnaround | **median 30 days, mean 34 days** | https://sfs.org/rfs-statistics/ |
| Resubmission window | **18 months** from an R&R decision; later resubmissions are normally treated as new (need not return to the same editor/referees) | https://sfs.org/review-of-financial-studies/review-policy/ |

- **Registered Reports — no RFS route is published, read 2026-12-27.** The RFS submit page
  (https://sfs.org/review-of-financial-studies/submit-a-paper/) lists no Registered Report submission
  type; the OUP Instructions to Authors do not mention the format; the OUP page
  academic.oup.com/rfs/pages/registered_reports returned HTTP 404 on 2026-11-23. RFS ran special
  calls in the past (e.g. 2018 fintech, 2019 climate finance). Among the SFS journals the live track is
  at **RCFS**: the RCFS Winter Conference 2027 page (https://sfs.org/rcfs-winter-conference-2027/) calls
  for Registered Reports (that call closed on 1 December 2026), and the SFS "Registered Reports Repository" sits under RCFS. The skills treat
  the format as a design discipline and tell users to submit one to RFS only if RFS posts a new call.
- **Gold open-access APC — 待核实:** RFS is a **hybrid** OUP journal; OA is optional and is often
  covered by an OUP "Read & Publish" agreement. The Instructions to Authors (read 2026-12-27) say a
  charge applies and send authors to https://academic.oup.com/journals/pages/open_access/charges ;
  that page shows the amount only through an interactive journal picker, which could not be read, and
  a search of academic.oup.com gave no RFS figure. The aggregator's "~$4,500" is **not** asserted;
  use the picker before relying on an amount.

## Notes

- The exact current membership/fee schedule, abstract limit, and reference edition should be
  re-checked on the official RFS/SFS pages before each submission.
- The Karolyi 2014 editorial title and RFS's exact "first in finance" Registered Reports
  claim are stated cautiously in the skills; the format is history at RFS unless a new call is
  posted (see "Registered Reports" above).

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "The Review of Financial Studies",
  "verified": "2026-12-27",
  "rules": {
    "abstract_words_max": {
      "value": 100,
      "source": "https://sfs.org/guidelines-for-submissions/",
      "note": "submissions with a longer abstract are returned"
    },
    "review_mode": {
      "value": "double-blind",
      "source": "https://sfs.org/guidelines-for-submissions/",
      "note": "manuscript PDF must be anonymous (no author information or acknowledgments); author details in a separate cover page PDF; replies to referees anonymous"
    },
    "submission_fee": {
      "value": "USD 400 SFS member / 460 non-member (high-income); 260 / 320 (middle-income); waived (low-income); same for R&Rs; waived when conditionally accepted; invited dual submissions: first round waived through 2026-12-31, normal fees from 2027-01-01",
      "source": "https://sfs.org/review-of-financial-studies/submit-a-paper/"
    },
    "portal": {
      "value": "SFS Editorial Express",
      "source": "https://sfs.org/review-of-financial-studies/submit-a-paper/"
    },
    "file_format": {
      "value": "PDF; double-spaced, at most 28 lines per page, font size 11 or larger; alt text under every figure caption; footnotes, no endnotes",
      "source": "https://sfs.org/guidelines-for-submissions/"
    },
    "supplement_policy": {
      "value": "Internet Appendix inside the manuscript PDF, clearly marked, no author names; never uploaded separately",
      "source": "https://sfs.org/guidelines-for-submissions/"
    },
    "data_code_policy": {
      "value": "papers conditionally accepted on/after 2025-10-01 deliver a data+code+README package that the RFS Data Editors reproduce; withholding/exemption requests at submission",
      "source": "https://sfs.org/review-of-financial-studies/code-sharing-policy/"
    },
    "reference_style": {
      "value": "Chicago Manual of Style author-date",
      "source": "https://academic.oup.com/rfs/pages/Instructions_To_Authors",
      "note": "OUP Instructions to Authors, which SFS says apply to accepted papers"
    },
    "llm_policy": {
      "value": "authors take full responsibility for content under the AFA Code of Professional Conduct and Ethics; AI assistance does not absolve that responsibility",
      "source": "https://sfs.org/review-of-financial-studies/submit-a-paper/",
      "note": "SFS asks for no AI disclosure; the publisher OUP's policy for its journals asks for generative-AI use to be disclosed in the cover letter and the Acknowledgements at initial submission"
    },
    "language": {
      "value": "English",
      "source": "https://sfs.org/guidelines-for-submissions/"
    },
    "required_statements": {
      "value": [],
      "source": "https://sfs.org/review-of-financial-studies/submit-a-paper/",
      "note": "in-manuscript statements only; disclosure_statement is a separate upload (see separate_upload_statements)"
    },
    "main_text_pages_max": {
      "value": null,
      "note": "not stated on the official pages as of 2026-12-27"
    },
    "jel_codes_required": {
      "value": null,
      "note": "not stated on the official pages as of 2026-12-27"
    },
    "separate_upload_statements": {
      "value": [
        "disclosure_statement"
      ],
      "source": "https://sfs.org/review-of-financial-studies/submit-a-paper/",
      "note": "authors confirm the SFS Disclosure Policy and upload disclosures in Step 4 of Editorial Express"
    }
  }
}
```
