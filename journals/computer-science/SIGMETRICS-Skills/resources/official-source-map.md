# Official Source Map - ACM SIGMETRICS

Access date: 2026-07-09; the SIGMETRICS 2027 and 2026 official pages were **re-verified 2026-12-27**
by direct fetch; the 2026 HotCRP front pages and the 2028 address were **re-verified 2026-12-28**. Rows dated 2026-07-09 only were not re-read.

**Edition status, checked 2026-12-27.** The newest published call is **SIGMETRICS 2027** (Atlanta,
Georgia, USA, **June 7-10, 2027**, part of the ACM Federated Computing Research Conference, FCRC). Its
summer and fall deadlines have closed. The **next open deadline is winter: abstract January 4, 2027,
paper January 11, 2027 (AoE)**. No SIGMETRICS 2028 call is published
(`sigmetrics.org/sigmetrics2028/` returns 404). The rules below and in the machine-readable block are
the SIGMETRICS 2027 rules, labelled as such.

This map records the official and cross-check sources used for SIGMETRICS-specific facts in this
pack. ACM SIGMETRICS is the ACM Special Interest Group flagship for **computer-systems performance
measurement, modeling, and evaluation**; its research papers are published as journal articles in
**POMACS (Proceedings of the ACM on Measurement and Analysis of Computing Systems)** on a
**three-deadlines-per-year (summer / fall / winter) rolling model**. Its calendar, page budget,
track list, and review mechanics are decided per edition. Reopen the current-cycle call for
papers and the per-deadline HotCRP sites before giving submission-ready advice.

## Access method note

**Updated 2026-12-27:** `sigmetrics.org` and the `*.hotcrp.com/deadlines` pages now answer direct `curl`
fetches (HTTP 200), so the calls were read first-hand. `call_for_papers.html` on the 2027 site is a
redirect to `pages/cfp.html`, which holds the text. `dl.acm.org` and `acm.org` still returned **HTTP
403** and were not worked around: rows 7, 8, 10, and 11 keep their 2026-07-09 date (search
renderings). Note the acronym neighborhood: SIGMETRICS is **not** IMC (ACM Internet Measurement
Conference, pure network measurement), **not** SIGCOMM/NSDI (networking systems), and **not** SIGMOD
(databases) — no fact here derives from those.

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html | SIGMETRICS 2027 call: dates, five tracks, 20-page limit, appendix rule, three outcomes, reciprocal reviewing, AI disclosure, reproducibility declaration, APC, ethics | 2026-12-27 (direct) |
| 2 | https://www.sigmetrics.org/sigmetrics2027/ | SIGMETRICS 2027 home: Atlanta, June 7-10, 2027, FCRC | 2026-07-09; re-read 2026-12-27 (direct) |
| 3 | https://www.sigmetrics.org/sigmetrics2027/pages/organization.html | SIGMETRICS 2027 chairs; no artifact or reproducibility chair listed | 2026-12-27 (direct) |
| 4 | https://sigmetrics27winter.hotcrp.com/ (also sigmetrics27summer and sigmetrics27fall) | SIGMETRICS 2027 per-deadline HotCRP sites and cutoffs | 2026-12-27 (direct, `/deadlines`) |
| 5 | https://www.sigmetrics.org/sigmetrics2026/call_for_papers.html | SIGMETRICS 2026 call: dates, five tracks, 20-page limit, the same Resubmit wording | 2026-07-09; re-read 2026-12-27 (direct) |
| 6 | https://www.sigmetrics.org/awards.shtml | SIGMETRICS awards | 2026-07-09; re-read 2026-12-27 (direct) |
| 7 | https://dl.acm.org/journal/pomacs | POMACS journal home (Vol 10 N1 = March 2026) | 2026-07-09 (403 on 2026-12-27) |
| 8 | https://dl.acm.org/journal/pomacs/how-to-submit | POMACS submission model: papers enter through the SIGMETRICS deadlines | 2026-07-09 (not re-read) |
| 9 | https://www.sigarch.org/call-contributions/acm-sigmetrics-2026-operational-systems-track/ | Operational Systems Track announcement (2026) | 2026-07-09 (not re-read; the 2027 call covers it) |
| 10 | https://www.acm.org/publications/policies/artifact-review-and-badging-current | ACM Artifact Review and Badging | 2026-07-09 (not re-read) |
| 11 | https://openaccept.org/c/sys/sigmetrics/ and https://dblp.org/db/journals/pomacs/index.html | Historical acceptance statistics; POMACS stream for exemplar verification | 2026-07-09 (not re-read) |
| 12 | https://conferences.sigcomm.org/imc/2027/cfp/ | Sibling check: IMC 2027 has two deadlines and a one-shot revision seen by the same reviewers | 2026-12-27 (direct) |

## Verified 2027/2026 facts used in skills

- **SIGMETRICS 2027 dates, all 23:59 AoE and hard** (sources 1, 4):
  - **Summer (closed):** abstract **July 3, 2026**, paper **July 10, 2026**, notification September 9,
    2026.
  - **Fall (closed):** abstract **October 2, 2026**, paper **October 9, 2026**, notification December
    9, 2026.
  - **Winter (next open):** abstract **January 4, 2027**, paper **January 11, 2027**, notification
    **March 10, 2027**.
- **SIGMETRICS 2026** met at the University of Michigan, Ann Arbor, USA, **June 8-12, 2026** (the "52nd
  edition" label recorded earlier is on none of the official pages re-read, so it is not repeated here). Papers were due July 29, 2025, October 14, 2025, and January 13, 2026 (source 5).
- **Publication venue is POMACS.** Accepted papers appear in the issue immediately following
  acceptance, so summer and fall acceptances appear before the conference. Authors may opt out with a
  1-2 page extended abstract in Performance Evaluation Review (source 1).
- **Page budget:** up to **20 pages** of technical content in single-column **acmsmall**, including all
  tables and figures, **plus unlimited pages for references**;
  `\documentclass[acmsmall, screen, review]{acmart}`; printable PDF. Papers violating the format are
  returned without review (source 1).
- **Appendix:** allowed in addition, with **unconstrained length**, but only to justify the technical
  correctness of claims in the body; reviewers are not obliged to read it (source 1).
- **Five tracks (2026 and 2027):** Learning; Measurement & Applied Modeling; Systems; Theory; and the
  Operational Systems Track. One track, a second only for strongly interdisciplinary papers, plus one
  or more topics (sources 1, 5).
- **Three first-round outcomes** (sources 1, 5): **Accept with Shepherding**; **Reject**, with no
  resubmission to any SIGMETRICS deadline within **12 months** of the initial submission; and
  **Resubmit**, which waives that ban and lets a revision go to one of the **next three** deadlines,
  where it is "treated the same as a new submission and may be reviewed by a different set of
  reviewers".
- **Reciprocal reviewing (new for Fall/Winter 2027):** every submission nominates one senior co-author
  (assistant-professor-equivalent or higher, at least two related peer-reviewed papers) as a referee.
  No nominee when a suitable co-author exists, or a nominee who does not deliver, means rejection.
  Exempt: papers with a TPC-member co-author or without a senior co-author (source 1).
- **AI/LLM use must be disclosed in the Methods section;** hallucinated or incorrect content leads to
  summary rejection (source 1).
- **Reproducibility declaration at submission:** what data, code, and artifacts will be released and
  where (preferably Zenodo or similar), or why not. Accepted papers should carry a short paragraph in
  the contribution section of the introduction, verified by the shepherd (source 1).
- **Ethics:** authors attest at submission that the work meets their institution's ethical standards;
  an ethics subsection is encouraged when appropriate (source 1).
- **Double-anonymous, non-destructive:** remove names, affiliations, and funding; cite own work in the
  third person; system names may stay if reviewers need them. The Operational Systems Track may name
  the deploying organization or system. arXiv posting is allowed, preferably far from the deadline
  and without wide announcement (source 1).
- **Open access and APC:** fully open access since January 1, 2026. No APC for authors covered by ACM
  Open; otherwise the 2027 subsidised APC is **US$500** for ACM/SIG members and **US$750** for
  non-members, unless waived. Extended abstracts carry no APC (source 1).
- **After acceptance:** the shepherd approves the camera-ready before upload to ACM; at least one
  co-author presents in person; a 3-minute video summary is requested (source 1).
- **Chairs (2027):** General Chairs Jun (Jim) Xu (Georgia Tech) and Zhi-Li Zhang (Minnesota); TPC
  Chairs **Varun Gupta** (Utah), **Longbo Huang** (Tsinghua), and **Mahmut Taylan Kandemir** (Penn
  State) (source 3).
- **Awards:** Achievement Award, Rising Star Research Award, Test of Time Award, Doctoral Dissertation
  Award, Best Paper Award, and the **Kenneth C. Sevcik** Outstanding Student Paper Award (sources 1,
  6).

## The review model (honest reading)

SIGMETRICS calls its process a hybrid of the conference and journal models. The part authors most
often misread is the middle outcome. A **Resubmit** decision is not a conditional accept and not a
journal R&R with the same referees: the revision enters a later deadline as a new submission. The
call uses the words "one-shot revision" once, in its simultaneous-submission paragraph, without
defining a separate procedure; earlier versions of this pack described a one-shot revision to "one of
the two subsequent deadlines" judged by the original reviewers against a closed list, which the 2026
and 2027 calls do not support. The calls describe no author rebuttal and no response-letter format.

## No editor-in-chief in the journal sense

SIGMETRICS has **rotating per-edition General and Program Chairs**, not a standing single
editor-in-chief tied to the conference. POMACS is open access and may charge an APC (above).

## Still cycle-volatile (verify every year)

- Every SIGMETRICS 2028 date and rule: **not published** as of 2026-12-28.
- All deadline dates, the page budget, the appendix rule, and the track list.
- The Resubmit window and how the 12-month bar is counted.
- The reciprocal-reviewing requirement, AI-disclosure wording, and yearly APC rates.
- An **artifact-evaluation track**: none is described on the 2027 site as of 2026-12-27.
- Acceptance rates. **SIGMETRICS 2026 accepted 82 of 479 submissions (about 17%)**, summed from the
  HotCRP front pages read 2026-12-28: summer 24 of 112 (https://sigmetrics26summer.hotcrp.com/), fall
  25 of 155 (https://sigmetrics26fall.hotcrp.com/), winter 33 of 212
  (https://sigmetrics26winter.hotcrp.com/). The 2027 sites show no figures yet. The
  totals count submissions, so a paper sent to two deadlines may appear twice. Older anchor: SIGMETRICS 2018 accepted 54 of 270, read
  2026-07-09 from a third-party tracker.

Settled 2026-12-27: the summer 2027 paper deadline, the full 2027 calendar, the track count, and the
award names.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "ACM SIGMETRICS 2027 (POMACS)",
  "verified": "2026-12-28",
  "rules": {
    "main_text_pages_max": {"value": 20, "source": "https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html", "note": "SIGMETRICS 2027: technical content including all tables and figures; references unlimited; a correctness-only appendix of unconstrained length is extra"},
    "page_limit_includes_references": {"value": false, "source": "https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html"},
    "review_mode": {"value": "double-blind", "source": "https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html", "note": "SIGMETRICS 2027 calls it double anonymous; the Operational Systems Track may name the deploying organization or system"},
    "template": {"value": "single-column acmsmall: \\documentclass[acmsmall, screen, review]{acmart}; no changes to margins, spacing or font sizes", "source": "https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html"},
    "file_format": {"value": "printable PDF", "source": "https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html"},
    "portal": {"value": "HotCRP: sigmetrics27winter.hotcrp.com (abstract 4 January 2027, paper 11 January 2027); one site per deadline", "source": "https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html", "note": "SIGMETRICS 2027: extent of AI/LLM use must be disclosed in the Methods section"},
    "separate_upload_statements": {"value": ["data_availability", "code_availability", "ethics_approval", "conflict_of_interest"], "source": "https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html", "note": "SIGMETRICS 2027, declared as part of the submission process: data/code release plan or why not, ethics attestation, conflicts with program committee members"},
    "llm_policy": {"value": "generative AI permitted; extent of use disclosed in the Methods section; hallucinated or incorrect content is summarily rejected; ACM authorship policy applies", "source": "https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html"},
    "preprint_policy": {"value": "arXiv, personal or institutional posting allowed, preferably far from the deadline; avoid wide announcement", "source": "https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html"},
    "data_code_policy": {"value": "authors must declare at submission what data, code and artifacts will be released and where, or why not; the shepherd verifies a paragraph in accepted papers", "source": "https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html"},
    "supplement_policy": {"value": "appendix of unconstrained length allowed, only to justify technical correctness of claims in the body; reviewers are not obliged to read it", "source": "https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html"},
    "apc": {"value": "US$500 (ACM/SIG members) or US$750 (non-members) for 2027 unless covered by ACM Open or waived; extended abstracts free", "source": "https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html"},
    "required_statements": {"value": null, "note": "the SIGMETRICS 2027 call requires no statement inside every submitted manuscript; see conditional_statements and separate_upload_statements"},
    "abstract_words_max": {"value": null, "note": "not stated in the SIGMETRICS 2027 call as of 2026-12-27; the abstract must be substantive at registration"},
    "keywords_required": {"value": null, "note": "not stated in the call as of 2026-12-27; topics are selected on the submission site"},
    "cover_letter": {"value": null, "note": "not mentioned for submissions in the call as of 2026-12-27"},
    "submission_fee": {"value": null, "note": "not stated in the call as of 2026-12-27"}
  }
}
```
