# Official Source Map - ACM PODC

Access date: 2026-07-09. PODC 2027 call, program committee, conference committee and workshop
call, and the PODC 2026 home page and call **re-verified 2026-12-27** by direct fetch of podc.org.

**Edition status, checked 2026-12-27.** The **PODC 2027 call for papers is published**
(https://www.podc.org/podc2027/call-for-papers/), so this pack now describes **PODC 2027**, the 46th
ACM Symposium on Principles of Distributed Computing, June 21-25, 2027, Reykjavik University,
Iceland. Abstracts are due **February 2, 2027** and full papers **February 8, 2027** (23:59 AoE).
The call changes the 2026 rules in four ways: **submissions are not anonymous**, regular papers are
capped at **15 pages excluding references**, every reviewed submission gets a **rebuttal**, and
**all submissions are posted publicly**. The rebuttal dates, the notification date and the
submission site are still "TBD" or "to be announced", and the AI rules are "under discussion with
ACM and are subject to its approval": recheck the call before submitting. PODC 2026 rules below are
labelled history.

This map records the official and cross-check sources used for PODC-specific facts in this pack.
PODC is the **ACM SIGACT-SIGOPS Symposium on Principles of Distributed Computing**, the flagship
for the *theory* of distributed computing; its calendar, page budget, and review model are decided
per edition. Reopen the current-cycle call for papers, the Important Dates page, and the HotCRP
site before giving submission-ready advice.

## Access method note

**Updated 2026-08-27: `podc.org` answers direct fetches again.** The call for papers, the
program-committee roster, the award announcements and the next-edition page were all read
from the official site on that date, and the facts they carry are no longer second-hand.
`dl.acm.org` is still blocked, so anything resting on the ACM Digital Library (source 6)
still stands on a rendering.

Direct fetches of `podc.org` and `dl.acm.org` failed from the verification gateway on 2026-07-09
(the same block seen when verifying other ACM venues). Official pages were therefore read through
**search-engine renderings of the exact URLs** and cross-checked against dblp, the ACM Digital
Library PODC proceedings, the **DMANET** call-for-papers announcement, wikicfp, and confsearch.
Facts that rested on those renderings were re-read directly on 2026-08-27, 2026-11-24 or 2026-12-27.

Two naming/attribution guards:

- **PODC is not PODS.** `PODS` (`Principles of Database Systems`) is the SIGMOD-week database-theory
  venue. No fact here derives from PODS. Search hits mentioning "PoDC / Proof of Double Committee"
  (a blockchain consensus product) are also unrelated and were discarded.
- **PODC is not DISC.** DISC (the EATCS International Symposium on DIStributed Computing) is the
  *other* distributed-theory flagship; PODC and DISC **share** the Dijkstra Prize and the Doctoral
  Dissertation Award but are distinct conferences with distinct calendars and proceedings (DISC uses
  LIPIcs; PODC uses the ACM proceedings). A famous result may have appeared at DISC, not PODC.

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://www.podc.org/podc2026/call-for-papers/ | PODC 2026 call: scope, lightweight double-blind review, ACM Master template, 10-page-merits budget with unbounded full version, Brief Announcements track (≤5-page submission), arXiv freedom. Read directly 2026-08-27, which additionally pinned the **AI-tools disclosure rule**, the **typesetting alternative to `acmart`**, the **conflict-of-interest definition** and its ToC advocates, the **award-splitting clause**, the **full-version requirement**, and the **cite-all-authors practice** — every one of them previously unread. | 2026-07-09; re-read 2026-08-27 (direct fetch) |
| 1a | https://www.podc.org/podc2026/call-for-papers/ (re-read) | Re-read 2026-11-24 (direct fetch): calendar abstract February 11 / full paper February 16 / notification April 29, 2026 (23:59 AoE); regular papers no page limit, merits within the first 10 pages after the title page; Brief Announcements at most 5 pages; accepted regular papers up to 10 pages and brief announcements up to 3 pages in two-column ACM proceedings format (`\documentclass[sigconf]{acmart}`); lightweight double-blind; AI-use disclosure; conflict-of-interest list of **five** categories (family member or close friend; Ph.D. advisor/advisee or postdoc/undergraduate mentor/mentee within five years; same affiliation; alleged harassment; frequent or recent collaborators within two years); in-person presentation expected and a paid registration required; **ACM Open Access from January 1, 2026: no APC if the corresponding author's institution is in ACM Open, otherwise an APC of $250 (ACM/SIG members) or $350 (non-members)** unless waived. | 2026-11-24 (direct fetch) |
| 2 | https://www.podc.org/podc2026/ | PODC 2026 (45th) home: Royal Holloway, University of London, Egham, England; July 6-10, 2026; co-located with SPAA 2026; camera-ready May 20, 2026 | 2026-07-09; re-read 2026-12-27 (direct fetch) |
| 3 | http://dmatheorynet.blogspot.com/2026/01/dmanet-podc-2026-second-call-for-papers.html | PODC 2026 second CFP (DMANET): abstract 11 Feb 2026, full paper 16 Feb 2026, notification 29 Apr 2026 (all 23:59 AoE). The camera-ready date of 20 May 2026 is on the PODC 2026 home page (source 2), not in this post. | 2026-07-09; re-read 2026-11-24 |
| 4 | https://podc26.hotcrp.com/ | PODC 2026 submission site (HotCRP) | 2026-07-09 |
| 5 | https://www.podc.org/podc2026/program-committee/ | PODC 2026 program committee: Chair **Eric Ruppert** (York University) plus 37 named members. Roster read in full 2026-08-27. | 2026-07-09; read in full 2026-08-27 (direct fetch) |
| 5a | https://www.podc.org/ | PODC 2026 outcomes announced on the front page: **Best Paper** to Kahbod Aeini, Dante Bencivenga, George Giakkoupis and Philipp Woelfel, "Simple and Efficient Randomized Wait-Free Locks"; **Best Student Paper** to Haoran Zhou for "Efficient Counting and Simulation in Content-Oblivious Rings" (with Jérémie Chalopin, Yi-Jun Chang, Giuseppe Antonio Di Luna); **2026 Dijkstra Prize** to Das Sarma, Holzer, Kor, Korman, Nanongkai, Pandurangan, Peleg and Wattenhofer for "Distributed Verification and Hardness of Distributed Approximation". | 2026-08-27 (direct fetch) |
| 5b | https://www.podc.org/podc2026/next-podc/ | Tentative PODC 2027 information: Reykjavik University, Iceland; tentative dates June 21 to 25, 2027; local organisation Magnús M. Halldórsson, Maxime Flin, Alexandre Nolin. | 2026-08-27; re-read 2026-11-24 (direct fetch) |
| 5c | https://www.podc.org/podc2027/ | PODC 2027 edition home: June 21-25, 2027 at Reykjavik University, Iceland. | 2026-11-24 (direct fetch) |
| 5d | https://www.podc.org/podc2027/call-for-papers/ | PODC 2027 call: dates, non-anonymous submissions, 15-page regular papers, 5-page brief announcements, five-submission limit, public posting, AI disclosure, rebuttal for all reviewed submissions, conflict list, publication, registration and APC rules, awards. | 2026-12-27 (direct fetch) |
| 5e | https://www.podc.org/podc2027/conference-committee/ and https://www.podc.org/podc2027/program-committee/ | PODC 2027 committee: Michal Dory (General Chair), Magnús M. Halldórsson (Local Chair), Seth Gilbert (Program Chair), Naama Ben-David (Treasurer), Ajay Singh and Diana Ghinea (Publicity), Quanquan Liu and Alexandre Nolin (Workshops); program committee of 45 names including the chair. | 2026-12-27 (direct fetch) |
| 5f | https://www.podc.org/podc2027/call-for-workshops-and-tutorials/ | PODC 2027 workshops and tutorials: days Monday June 21 and Friday June 25, 2027; first proposals December 15, 2026 (passed), notification January 15, 2027; second proposals February 28, 2027 (AoE), final notification March 14, 2027. | 2026-12-27 (direct fetch) |
| 5g | https://2027.sigmod.org/calls_papers_sigmod_research.shtml | SIGMOD (not PODC) 2027 call, read only because it quotes ACM's 2027 open-access conference rates: $500 (ACM/SIG members) or $750 (non-members). | 2026-12-27 (direct fetch) |
| 6 | https://dl.acm.org/doi/proceedings/10.1145/3732772 | ACM DL PODC 2025 proceedings (used to confirm the ACM two-column proceedings publication model and the conference series). `dl.acm.org` refuses automated fetches (HTTP 403). | 2026-07-09 |
| 7 | https://dblp.org/db/conf/podc/podc2026.html | dblp PODC 2026 record (accepted-paper cross-check) and the PODC proceedings series for exemplar verification | 2026-07-09 |
| 8 | https://www.podc.org/dijkstra/ | Edsger W. Dijkstra Prize in Distributed Computing: joint PODC/DISC, decade-of-impact, presented alternately at PODC and DISC | 2026-07-09 |
| 9 | https://www.podc.org/dissertation/ | Principles of Distributed Computing Doctoral Dissertation Award (created 2012; joint PODC/DISC) | 2026-07-09 |
| 10 | https://spaa.acm.org/ | SPAA 2026 co-location at Royal Holloway, July 6-10, 2026 (confirms the shared venue/dates) | 2026-07-09 |

## Verified PODC 2027 facts used in skills (source 5d, read 2026-12-27)

- **Dates (23:59 AoE):** abstract **February 2, 2027**, full paper **February 8, 2027**; rebuttals
  and notification "TBD"; submission page "To be announced".
- **Scope and criterion** (re-read 2026-12-28): "Papers from all viewpoints, including theory,
  practice, and experimentation, are welcome." The primary criterion is what a submission teaches the
  PODC community about distributed computing. Listed topics include parallel algorithms and
  architectures, blockchain economics, decentralized finance, and cryptographic protocols.
- **Submissions are not anonymous.** Names and affiliations of all authors must be included. All
  authors must be human. An individual may be an author on **at most five regular submissions**.
- **All submissions are made publicly available** by the organizers soon after the submission date
  (details to be determined). The call encourages posting on arXiv as well.
- **Regular papers: at most 15 pages including title and abstract, excluding references.** Extra
  material goes in an appendix, which may be a full version and is read at the committee's
  discretion. Papers must include full proofs and experimental results, where applicable. The importance of the work must be clear within the
  first couple of pages; papers may be rejected if it is not.
- **Brief announcements: at most 5 pages including title, abstract and references**, with a title
  that begins "Brief Announcement: ". A regular paper that is not accepted may be invited as one.
- **Typesetting:** 11-point or larger, single-column, single-spaced, 1-inch margins; or
  `acmart.cls` 1.80 or greater with `\documentclass[acmsmall,nonacm]{acmart}` (no `anonymous`
  option).
- **AI use:** AI tools may help develop and write the paper but cannot be authors. Substantive use
  must be disclosed at submission **and in a section at the end of the paper** (tools, parts
  affected, how they were used); use in the research itself is described as methodology; minor
  copy-editing is exempt. PC members may use AI tools to assist in reviewing, with humans deciding.
  Prompt injection is grounds for rejection. These rules await ACM approval.
- **Rebuttal:** "For all reviewed submissions, authors will have a chance to submit a rebuttal
  responding to the reviews." No length limit or date is stated.
- **Conflicts of interest** are the same five categories as in 2026 (below), with Faith Ellen and
  Idit Keidar as Theory of Computing Advocates.
- **No concurrent submission** of the same material to journals or conferences with proceedings.
- **Publication:** accepted regular papers up to **10** and brief announcements up to **3** pages in
  two-column ACM proceedings format. If more space is needed, a public full version is due by the
  proceedings deadline and must be cited.
- **Presentation and fees:** in-person presentation is expected, with a limited number of exceptions
  approved by the PC chair; one paid registration per accepted paper is required in any case. No APC
  for corresponding authors at ACM Open institutions; otherwise an APC "at a rate specified by the
  ACM". The call prints no figure; ACM's 2027 conference rates are quoted elsewhere as $500 / $750
  (source 5g).
- **Awards:** best paper and best student paper, which the committee may decline or split. No
  presentation award is mentioned. Selected papers go to a *Distributed Computing* special issue and
  up to two to the *Journal of the ACM*.

## Verified 2026 facts (history; superseded by the 2027 call where they differ)

- **PODC 2026 is the 45th ACM Symposium on Principles of Distributed Computing**, jointly sponsored
  by **ACM SIGACT and SIGOPS**, held at **Royal Holloway, University of London, Egham, England**,
  **July 6-10, 2026**, co-located with **SPAA 2026** (sources 1, 2, 10).
- **Calendar (all 23:59 AoE):** abstract registration **11 February 2026**, full-paper submission
  **16 February 2026**, notification **29 April 2026**, camera-ready **20 May 2026**; submission via
  `podc26.hotcrp.com` (sources 2, 3, 4).
- **Review is lightweight double-blind:** submissions must not reveal author identity — no names,
  affiliations, or email addresses anywhere in the submission (source 1). PODC 2027 dropped it.
- **Format is the ACM Master template (`acmart`), two-column proceedings.** Regular submissions have
  **no page limit**, but only the abstract and the **first 10 pages after the title page** are
  guaranteed to be read; material beyond is read at the committee's discretion. Authors are
  encouraged to submit the **full version** (with proofs). Accepted regular papers appear in **≤10
  pages** in two-column ACM proceedings format (source 1).
- **Brief Announcements** are a distinct track: the **submission is at most 5 pages** (including
  title, abstract, and references); accepted Brief Announcements are published at **up to 3 pages**
  in the proceedings (source 1).
- **arXiv/preprint freedom:** authors may post drafts on the web, submit to arXiv, and give talks
  about the work; a preprint is not treated as a dual-submission problem (source 1).
- **Journal invitations:** selected papers are invited to the **Journal of the ACM (JACM)** and to a
  special issue of **Distributed Computing** (reported on the call/series pages).
- **Awards:** every regular paper is eligible for **Best Paper** and **Best Presentation**;
  student-authored papers (full-time students principally responsible) are eligible for **Best
  Student Paper** (source 1, historical CFPs). The **Dijkstra Prize** and the **Doctoral Dissertation
  Award** are held **jointly with DISC** (sources 8, 9).
- **Program Chair: Eric Ruppert** (York University, Canada). The committee is **38 members
  including the chair** (source 5, read in full 2026-08-27) — small enough that conflict
  declarations matter, which is why the call defines them precisely (below).
- **Conflicts of interest are defined, narrowly, in the call** (source 1, read 2026-08-27;
  re-read 2026-11-24): a **family member or close friend**; a Ph.D. advisor or advisee (**no
  time limit**), or a postdoctoral or undergraduate mentor or mentee **within the past five
  years**; a **person with the same affiliation**; a person involved in an alleged harassment
  incident (**the incident need not have been reported**); and frequent collaborators or
  co-authors of a joint publication **within the last two years**. (The family/close-friend
  and same-affiliation categories were omitted from this list before the 2026-11-24 re-read.) Anything outside that list goes to the PC
  chair or to the conference's **Theory of Computing Advocates, Faith Ellen and Idit Keidar**,
  who may be asked to verify a reason confidentially. Do not declare a conflict that is not on
  this list without raising it first — the list is exhaustive by design.
- **AI-tool use must be disclosed in the submission** (source 1, read 2026-08-27): any use
  beyond copyediting or internet search has to have "the nature of the usage" stated, and
  authors remain accountable for the content, including plagiarism and citation. This is a
  disclosure rule, not a prohibition, and it lives in the call rather than in a separate
  policy page.
- **Two typesetting routes, not one** (source 1, read 2026-08-27). Either 11-point-or-larger
  type, single-column, single-spaced, 1-inch margins, letter-size paper; **or** the ACM Master
  template `acmart.cls` **version 1.80 or greater**, declared exactly as
  `\documentclass[acmsmall,nonacm,anonymous]{acmart}`. The `nonacm` and `anonymous` options
  are part of the requirement, not a suggestion — the submission is single-column and
  anonymous, and it is only the *accepted* version that becomes two-column ACM proceedings.
- **If the accepted paper does not fit the 10 proceedings pages, a public full version is
  mandatory** (source 1, read 2026-08-27): it must be available (e.g. on arXiv) **by the
  proceedings due date**, and the proceedings version must refer to it. This is the venue's
  answer to a 10-page cap on a proofs paper, and it is an obligation with a deadline, not an
  option.
- **Cite every author by name.** The call asks authors to avoid "et al." because alphabetical
  author ordering — the norm in this field — turns the abbreviation into a systematic bias
  against everyone after the first name (source 1, read 2026-08-27).
- **The committee may decline or split either award** (source 1, read 2026-08-27). PODC 2026
  did award both: **Best Paper** to Kahbod Aeini, Dante Bencivenga, George Giakkoupis and
  Philipp Woelfel, "Simple and Efficient Randomized Wait-Free Locks"; **Best Student Paper**
  to Haoran Zhou, "Efficient Counting and Simulation in Content-Oblivious Rings", co-authored
  with Jérémie Chalopin, Yi-Jun Chang and Giuseppe Antonio Di Luna (source 5a).

## The proofs-venue model (why there is no artifact track)

PODC evaluates a **model, a theorem, and a proof**. There is **no artifact-evaluation track and no
ACM badge program** at PODC — the analogue of "does the code run" is "does the proof close and are
the model, timing, and failure assumptions stated precisely and honestly." The `podc-experiments`,
`podc-reproducibility`, and `podc-artifact-evaluation` skills are therefore written for a proofs
venue: tight/matching bounds, self-contained proof appendices, checkable assumptions, and — only
where a paper includes them — transparent optional simulations. Do not import an ACM
Available/Functional/Reusable/Reproduced badge workflow; it does not exist here.

## No editor-in-chief; ACM Open Access APC

Like every conference in this collection, PODC has **no standing editor-in-chief**; the rotating
analogue is the per-edition **Program Chair** and program committee, appointed under ACM
SIGACT/SIGOPS (PODC 2027: Program Chair **Seth Gilbert**, source 5e). Proceedings are published by
ACM, and **since January 1, 2026 they are fully Open Access** (source 1a, re-read 2026-11-24):
there is **no APC if the corresponding author's institution participates in ACM Open**; otherwise
each paper owes an APC, unless the authors qualify for an ACM waiver or geographic discount. PODC
2026 charged **$250 for ACM/SIG members or $350 for non-members**; the PODC 2027 call says only "a
rate specified by the ACM" (source 5d). (Before the 2026-11-24 re-read this map said
"there is no APC"; that was wrong for the 2026 call.) A paid conference registration by one author
is required in any case, and papers are expected to be presented in person (exceptions only in
exceptional circumstances, approved by the PC chair).

## Still cycle-volatile (verify every year)

- All dates and AoE cutoffs. For PODC 2027 the rebuttal window, the notification date, the
  camera-ready date and the submission site are not announced (read 2026-12-27).
- The review model: lightweight double-blind in 2026, not anonymous in 2027.
- The page budget: no limit with 10 read-guaranteed pages in 2026, a 15-page cap in 2027.
- Whether a rebuttal runs: the 2026 call describes none, the 2027 call gives one to every reviewed
  submission.
- The PODC 2027 AI rules, which are "subject to" ACM approval; changes will be announced before the
  submission deadline.
- How PODC 2027 will post submissions publicly ("Details to be determined").
- The APC figure for 2027 papers (not in the call).
- **Best Presentation** award: named in historical calls but not in the 2026 or 2027 one.
- PODC 2028: nothing on podc.org on 2026-12-27.

Settled 2026-12-27: the PODC 2026 camera-ready date of May 20, 2026 (source 2) and the PODC 2027
paper-call rules (source 5d). The ACM DL proceedings record (source 6) refuses automated fetches, so
no rule here rests on it.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "ACM PODC 2027",
  "verified": "2026-12-27",
  "rules": {
    "main_text_pages_max": {"value": 15, "source": "https://www.podc.org/podc2027/call-for-papers/", "note": "PODC 2027 regular paper, including title and abstract, excluding references; more material may go in an appendix read at the committee's discretion. Brief announcements: at most 5 pages including title, abstract and references. Published versions: 10 and 3 two-column proceedings pages"},
    "page_limit_includes_references": {"value": false, "source": "https://www.podc.org/podc2027/call-for-papers/", "note": "regular papers; the 5-page brief-announcement limit does include references"},
    "review_mode": {"value": "single-blind", "source": "https://www.podc.org/podc2027/call-for-papers/", "note": "submissions are not anonymous: names and affiliations of all authors must be included, and all submissions are posted publicly soon after the deadline"},
    "template": {"value": "11-point or larger, single-column, single-spaced, 1-inch margins; or acmart.cls version 1.80+ with \\documentclass[acmsmall,nonacm]{acmart}", "source": "https://www.podc.org/podc2027/call-for-papers/"},
    "portal": {"value": null, "note": "the PODC 2027 call says the submission page is to be announced (read 2026-12-27); PODC 2026 used HotCRP"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://www.podc.org/podc2027/call-for-papers/", "note": "substantive AI use must be disclosed at submission and in a section at the end of the paper; minor copy-editing exempt"},
    "separate_upload_statements": {"value": ["conflict_of_interest"], "source": "https://www.podc.org/podc2027/call-for-papers/", "note": "authors indicate conflicts during the submission process, not in the manuscript"},
    "llm_policy": {"value": "AI tools may assist but cannot be authors; substantive use must be disclosed (tools, parts affected, how used); AI used in the research is described as methodology; prompt injection is grounds for rejection", "source": "https://www.podc.org/podc2027/call-for-papers/", "note": "policy under discussion with ACM and subject to its approval; recheck before the deadline"},
    "preprint_policy": {"value": "posting on arXiv or another open repository is encouraged; the organizers also make all submissions publicly available", "source": "https://www.podc.org/podc2027/call-for-papers/"},
    "supplement_policy": {"value": "additional material as an appendix to the submission (a full version is allowed), read at the committee's discretion; if an accepted paper needs more than the proceedings pages, a public full version is required by the proceedings due date", "source": "https://www.podc.org/podc2027/call-for-papers/"},
    "apc": {"value": "ACM Open Access: none if the corresponding author's institution is in ACM Open; otherwise an APC at a rate specified by ACM, waivers possible", "source": "https://www.podc.org/podc2027/call-for-papers/", "note": "the PODC 2027 call prints no figure"},
    "abstract_words_max": {"value": null, "note": "not stated in the PODC 2027 call, which asks for a brief abstract (read 2026-12-27)"}
  }
}
```
