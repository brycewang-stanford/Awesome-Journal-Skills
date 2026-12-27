# Official Source Map - ACL

Access date: 2026-07-08 (ARR calendar, CFP and the next edition re-verified live 2026-08-27).
ARR CFP, ARR calendar, the sustainable-reviewing policy and qualifications pages, the ARR
author guidelines and submission checklist, the Responsible NLP checklist, and the ACL 2027
home page, main-conference call and committee page **re-verified 2026-12-27** against the
live pages (direct fetches with curl; full page text read).

This map records the official sources behind every ACL-specific fact in this pack.
ACL runs on ACL Rolling Review (ARR), and both ARR mechanics and per-edition
conference rules change between cycles — reopen the current ARR CFP, the cycle
calendar, and the target conference's calls before giving deadline-sensitive advice.

**Edition status, checked 2026-12-27.** ACL 2026 has met (San Diego, July 2-7, 2026), so
every 2026 figure below is a historical anchor. The live edition is **ACL 2027**, the 65th
Annual Meeting, **Kyoto, Japan, August 17-22, 2027** (tutorials August 17, workshops
August 18-19, main conference August 20-22). The first main-conference call was posted
September 29, 2026 and the **second call on December 10, 2026; the full date list is now
published**. The route in is the **ARR January 2027 cycle, submission deadline January 4,
2027**, and papers reviewed in that cycle *or an earlier one* may be committed by the
**commitment deadline, March 15, 2027**.

### ACL 2027 dates (all 11:59 pm UTC-12, anywhere on Earth)

| Milestone | Date | Stated on |
|---|---|---|
| ARR January 2027 submission deadline (long and short papers) | January 4, 2027 | ACL 2027 call, ARR dates page |
| Reviewer registration (see the conflict note below) | January 6, 2027 | ACL 2027 call, ARR dates page |
| Service-contributor form; Responsible NLP checklist; other metadata | within 48 hours after the submission deadline | ARR dates page, ARR author guidelines |
| OpenReview profile with ORCID, every co-author | at most 1 week after the submission deadline | ARR CFP, ARR dates page |
| Reviews due | February 6, 2027 | ARR dates page |
| Author response | February 14-18, 2027 | ACL 2027 call, ARR dates page |
| Reviews and meta-reviews available | March 9, 2027 | ACL 2027 call, ARR dates page |
| Cycle end | March 12, 2027 | ARR dates page |
| **Commitment to ACL 2027** | **March 15, 2027** | ACL 2027 call, ARR dates page |
| Notification of acceptance | May 7, 2027 | ACL 2027 call |
| Withdrawal deadline | May 21, 2027 | ACL 2027 call |
| Camera-ready deadline | May 21, 2027 | ACL 2027 call |

**Conflict to resolve on the safe side.** The ACL 2027 call labels January 6 "Reviewer
registration deadline for ALL authors", while the ARR author guidelines say "There is no
longer compulsory reviewer registration for all authors" and the ARR dates page ties the
48-hour deadline to the *designated service contributor*. Until the organisers reconcile
them, have every author check the OpenReview console and complete any registration form shown
there by January 6, 2027.

## Access-method note (read first)

**2026-12-27: direct fetches work.** `aclrollingreview.org` and `2027.aclweb.org` answered
direct fetches on 2026-12-27 (as on 2026-11-23 and 2026-08-27), and the ARR CFP, calendar,
author guidelines, submission checklist, sustainable-reviewing announcement, qualifications,
Responsible NLP checklist, the ACL 2027 home page, main-conference call, tutorial call,
workshop list and organising committee were re-read directly on that date. OpenReview itself
was not opened; the January 2027 group URL is the one the ACL 2027 call links. The
rest of this map still carries facts pinned in July 2026 through the channels described
below; where a fact has been re-read directly since, its row says so.

The network gateway used while building this pack returned HTTP 403 for direct
fetches of `2026.aclweb.org`, `aclrollingreview.org`, and `aclanthology.org`.
Facts were therefore verified through two indirect but authoritative channels:

1. **GitHub-source mirrors.** aclrollingreview.org is generated from the public
   repository `github.com/acl-org/aclrollingreview`; its `cfp.md`, `reviewing.md`,
   and `dates.md` were fetched raw from `raw.githubusercontent.com` (which the
   gateway allows) and are the same content the website renders.
2. **Web-search renderings of exact official URLs.** Search-result renderings of
   the ACL 2026 CFP page, the ARR dates page, the Anthology copyright FAQ, and
   OpenReview group pages were used and cross-checked against each other.

Anything that could not be pinned through those channels is marked 待核实 below.
When you have direct access, prefer opening the official URLs themselves.

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://2026.aclweb.org/ and https://2026.aclweb.org/calls/main_conference_papers/ | ACL 2026 identity (64th Annual Meeting), San Diego, July 2-7, 2026, hybrid format; ARR-based reviewing with conference-side decisions; eligible cycles (ARR October 2025, January 2026); special theme (explainability) with Thematic Paper Award; commitment/notification/camera-ready dates. Historical anchor. | 2026-07-08 (via search renderings) |
| 2 | https://aclrollingreview.org/cfp | Long papers up to 8 content pages, short papers up to 4; unlimited references; unlimited space after the conclusion for the required Limitations section (papers without one are desk rejected) and an optional ethics section; appendices after the references, outside the limit; official ACL style files mandatory and unmodifiable; anonymized submissions, supplements and repository links (violations desk rejected); no anonymity period, with a binding "no non-anonymous preprint" option until meta-reviews; Responsible NLP checklist required; AI writing/coding use disclosed in the checklist with details in the Acknowledgements (grammar/spell checkers exempt), prompt injection desk-rejectable; dual-submission preclusion; text re-use capped at 10% of total tokens; concurrent related submissions must cite each other and be uploaded anonymized; supplements as single .tgz/.zip (software and data separately), no cloud-drive links; author list frozen at the deadline; author profiles due 1 week after the deadline; ethics review via the Ethics Advisory Committee. The **sustainable reviewing policy** (row 2a) replaced the August all-authors reviewing obligation. Resubmission: link the earlier version and give a point-by-point explanation of revisions; a prior meta-review score of 1.5 bars the next cycle and a score of 1 can never be resubmitted. A submission withdrawn more than 48 hours after the deadline must skip the next cycle. Fabricated references and clearly below-bar papers are named desk-reject grounds. | 2026-07-08 (raw GitHub); re-verified 2026-12-27 (direct fetch) |
| 2a | https://aclrollingreview.org/sustainable-reviewing-2026 | Sustainable reviewing policy, effective from the October 2026 cycle: a submission is guaranteed review only if it names a qualified service contributor; one contributor serves at most 2 submissions per cycle and must register within 48 hours after the submission deadline; submissions without one go to a lottery for spare capacity and are desk rejected if not drawn; per-cycle caps of 20 submissions per author and 5 as first or joint-first author; contributors who fail to deliver get the submissions they serve on or co-author desk rejected; all co-authors need full OpenReview profiles with ORCID. **New from the January 2027 cycle:** a contributor qualified only through venues outside the main NLP ones may serve only for submissions in the tracks where they qualify (at least 2 qualifying ACL Anthology publications qualify for all tracks); the FAQ also lists the tracks that qualify for the January 2027 theme track. Resubmissions need a contributor too. The page is marked work in progress. | 2026-12-27 (direct fetch) |
| 2b | https://aclrollingreview.org/qualifications | Who can be a service contributor: PhD holders and senior academics with at least 2 publications in major CL or recognised related venues; doctoral students, and industry researchers with at least a Master's, with at least 3. Bachelor and Master's students do not qualify automatically. Links the qualification checker. | 2026-12-27 (direct fetch) |
| 2c | https://aclrollingreview.org/authors and https://aclrollingreview.org/authorchecklist | Author list and main PDF are final at the submission deadline; metadata **and the Responsible NLP checklist, now a separate form in the author console**, have a 48-hour grace period. Author response: one general response plus one response per review, at most 5K characters each, text only, no links (a link is a desk reject), new results only when small and directly requested. The Acknowledgements section of a submission may contain **only** a disclosure of generative-AI use. The guidelines page says its current version applied until the August 2026 cycle and is being updated, so re-check the response rules when the window opens. It also says a review package can be committed **within 6 months of the meta-review release date**, after which the paper must be updated and re-reviewed, and that authors who want to revise should resubmit without withdrawing. | 2026-12-27 (direct fetch) |
| 2d | https://acl-org.github.io/ACLPUB/formatting.html | \*ACL formatting guidelines that the ARR CFP makes binding: A4 paper; abstract "should be no longer than 200 words", plain text; Limitations after the conclusion and before the references, with no additional experiments, figures or analysis; appendices after the references in the two-column format (single column only for math-heavy sections). | 2026-12-27 (direct fetch) |
| 3 | https://aclrollingreview.org/reviewing (repo: reviewing.md) | Cycle stage structure (submission → reviews → author response → reviewer discussion → meta-review); ≥3 reviewers per paper; AC writes the meta-review; ARR SACs do not make accept/reject recommendations; commitment defined as sending a complete review package to a venue whose program committee decides. | 2026-07-08 (raw GitHub); re-verified 2026-12-27 (direct fetch) |
| 4 | https://aclrollingreview.org/dates | 10-week cycles since May 2025; the 2026 cycles plus the **January 2027 cycle, now fully dated**; the venue-routing table, which now gives ACL 2027 as January 4, 2027 submission and March 15, 2027 commitment. Both are reproduced below. No cycle after January 2027 is listed. | 2026-12-27 (direct fetch) |
| 4a | https://2027.aclweb.org/ | ACL 2027 is the 65th Annual Meeting of the ACL, Kyoto, Japan, August 17-22, 2027 (tutorials Aug 17, workshops Aug 18-19, main conference Aug 20-22); first call for main-conference papers posted September 29, 2026, second call December 10, 2026; complete important-dates list (reproduced above); all deadlines 11:59 pm UTC-12 (AoE). | 2026-12-27 (direct fetch) |
| 4b | https://2027.aclweb.org/organization/ | ACL 2027 organising committee: General Chair Yusuke Miyao (University of Tokyo); Program Chairs David Adelani (McGill), Arianna Bisazza (Groningen), Jan Buys (Cape Town), Ximena Gutierrez-Vasques (UNAM), David Schlangen (Potsdam); Industry Track chairs Sebastian Gehrmann and Natalie Schluter; Ethics chairs Kathleen Fraser and Sunayana Sitaram. Chairs are appointed per edition and rotate yearly. | 2026-12-27 (direct fetch) |
| 4c | https://2027.aclweb.org/calls/main/ | ACL 2027 main-conference call: full date list (reproduced above); submit to ARR via OpenReview (https://openreview.net/group?id=aclweb.org/ACL/ARR/2027/January), then commit to ACL 2027 (commitment link "not available yet"); papers with reviews and a meta-review from the January 2027 cycle or earlier are eligible; SACs and PCs decide; author list cannot change at commitment; dual submissions not allowed; long 8 / short 4 pages, one extra page at camera-ready (9 / 5); double-blind review, reviews not public; Limitations, Responsible NLP checklist and ethics policies per ARR; ACL's sustainable reviewing policy applies from October 2026 (contributors may review up to 5 papers per nominated paper, so up to 10); the separate "LLM agents for NLP" track is removed; theme track **"Homogenization and knowledge collapse in LLMs"** with an anticipated special session and Thematic Paper Award; accepted papers must be presented (in-person or virtual) and need a registered presenting author by the early-registration deadline; non-selected papers automatically considered for Findings of ACL; contacts editors@aclrollingreview.org (ARR) and acl27-pcs@googlegroups.com (commitment). | 2026-12-27 (direct fetch) |
| 4d | https://2027.aclweb.org/calls/tutorials/ | Joint ACL 2027 / EMNLP 2027 call for tutorial proposals (posted December 24, 2026): proposals due February 17, 2027, notification April 7, 2027; proposals are not anonymized. Also states that ACL 2027 is a hybrid conference. | 2026-12-27 (direct fetch) |
| 5 | https://aclrollingreview.org/responsibleNLPresearch/ (repo: responsibleNLPresearch.md) | Responsible NLP checklist sections: A for every submission (limitations + risks), B scientific artifacts, C computational experiments, D human annotators/participants, E AI assistants; checklist used in review; systematically missing sections or justifications are desk-rejected; reviewers instructed not to penalize honesty about limitations. | 2026-07-08 (raw GitHub); re-verified 2026-12-27 (direct fetch) |
| 6 | https://aclrollingreview.org/anonymity/ and https://2024.naacl.org/blog/anonimity/ | ACL removed the anonymity (preprint-embargo) period on January 12, 2024, effective from the February 2024 cycles; submissions must still be anonymized; authors declaring "no non-anonymous preprint" gain award eligibility and priority in borderline decisions, enforced until meta-review release. | 2026-07-08 (search renderings) |
| 7 | https://openreview.net/group?id=aclweb.org/ACL/ARR/2026/January | The ARR January 2026 OpenReview group — the author-side submission location for the cycle that fed ACL 2026; confirms the aclweb.org/ACL/ARR/{year}/{month} group-ID pattern. | 2026-07-08 (search listing) |
| 8 | https://acl-org.github.io/pubdocs/camera-ready-faq.html | General \*ACL camera-ready convention: one additional content page for accepted papers (long ≤9, short ≤5) to address reviewer comments. Now also stated directly in the ACL 2027 call (row 4c). | 2026-07-08 (search rendering); re-verified 2026-12-27 (direct fetch) |
| 9 | https://aclanthology.org/faq/copyright/ | ACL Anthology open access; materials published in/after 2016 licensed CC BY 4.0. | 2026-07-08 (search rendering); re-verified 2026-12-27 (direct fetch) |
| 10 | https://aclanthology.org/venues/findings/ | Findings of the ACL as an archival, Anthology-published acceptance tier distinct from main-conference proceedings. | 2026-07-08 (search rendering) |

## The ARR calendar and what each cycle commits to (re-verified 2026-12-27)

ARR is a review pipeline, not a conference deadline. A paper is submitted to a *cycle*,
gets reviews, and is then **committed** to a venue whose own program committee decides.
So "the ACL deadline" is really two dates in different months, and which conference a
cycle can reach is fixed by ARR, not chosen by the author.

| Cycle | Submission | Reviewer registration | Reviews due | Author response | Meta-reviews | Cycle end |
|---|---|---|---|---|---|---|
| March 2026 | March 16 | March 18 | April 20 | April 28 - May 4 | May 21 | May 24 |
| May 2026 | May 25 | May 27 | July 2 | July 8 - 14 | July 30 | August 2 |
| August 2026 | August 3 | August 5 | September 7 | September 14 - 24 | October 8 | October 11 |
| October 2026 | October 12 | October 14 | November 16 | November 24 - 30 | December 17 | December 20 |
| **January 2027** | **January 4** | January 6 | February 6 | February 14 - 18 | March 9 | March 12 |

| Venue | Final ARR submission | Commitment |
|---|---|---|
| EMNLP 2026 · AACL 2026 | May 25, 2026 | August 2, 2026 |
| EACL 2027 | August 3, 2026 | October 11, 2026 |
| NAACL 2027 · COLING 2027 | October 12, 2026 | December 23, 2026 |
| **ACL 2027** | **January 4, 2027** | **March 15, 2027** |

Read together, the two tables answer the question an author actually has. As of
2026-12-27 the October 2026 cycle has closed and its commitment date to NAACL or COLING
2027 (December 23, 2026) has passed. **January 4, 2027 is the last ARR submission date that
reaches ACL 2027.** Because the ACL 2027 call accepts packages from the January 2027 cycle
"or an earlier ARR cycle", a paper that already has reviews and a meta-review can be
committed by March 15, 2027 without a new submission.

**How old may the package be?** The call sets no age limit, but the ARR author guidelines say
commitment must happen within **6 months** of the meta-review release. Counting back from
March 15, 2027, the August 2026 (meta-reviews October 8) and October 2026 (December 17)
packages qualify, while May 2026 packages (July 30) and older ones do not. Ask
acl27-pcs@googlegroups.com before relying on an older package.

A paper cannot be in an active ARR cycle and committed at the same time. If an October paper is
resubmitted in January, it can be committed only after the January meta-review (March 9); the
authors may then commit either version, but committing the earlier one requires a link to the
later submission and a justification.

## Verified facts used in the skills

- **ACL 2027 is the 65th Annual Meeting**, in **Kyoto, Japan, August 17-22, 2027**
  (tutorials August 17, workshops August 18-19, main conference August 20-22).
  General Chair **Yusuke Miyao** (University of Tokyo); Program Chairs **David Adelani**
  (McGill), **Arianna Bisazza** (Groningen), **Jan Buys** (Cape Town), **Ximena
  Gutierrez-Vasques** (UNAM), **David Schlangen** (Potsdam).
- **ACL 2027 main-conference call** (re-verified 2026-12-27): ARR submission deadline
  **January 4, 2027**; packages from the January 2027 cycle or earlier may be committed by
  **March 15, 2027**; notification **May 7, 2027**; withdrawal and camera-ready deadlines
  **May 21, 2027** (all AoE); long **8** / short **4** pages,
  **one extra page at camera-ready** (9 / 5); double-blind, reviews not public; author
  list frozen at commitment; dual submissions not allowed.
- **ACL 2027 theme track: "Homogenization and knowledge collapse in LLMs"** — output
  diversity, cultural flattening and knowledge collapse (metrics; causes in training
  data, alignment and decoding; exploration vs. convergence; human vs. model diversity;
  cross-lingual homogenization; ideological polarization). A special session and a
  Thematic Paper Award are anticipated.
- **Presentation (ACL 2027):** accepted papers must be presented to appear in the
  proceedings, with in-person and virtual options; papers without at least one
  registered presenting author by the early-registration deadline may be rejected.
  Papers not selected for the main conference are automatically considered for
  **Findings of ACL**.
- ACL 2026 was the **64th Annual Meeting**, held **July 2-7, 2026 in San Diego,
  California** (hybrid). Historical anchor.
- ACL 2026 reviewing ran through **ARR**, with submissions accepted from the
  **October 2025 and January 2026 cycles**; **commitment deadline March 14, 2026**,
  reviews/meta-reviews to authors by ~March 9-10, **notification April 4, 2026**,
  **camera-ready April 19, 2026**. Final decisions were made by the conference's
  senior area chairs and program chairs, on OpenReview.
- ARR January 2026 cycle submission deadline: **January 5, 2026**; all ARR
  deadlines are 11:59 pm UTC-12 (AoE). ARR moved to **10-week cycles** in May 2025.
- Paper formats: **long = 8 content pages, short = 4**, unlimited references,
  required Limitations section and optional ethics statement outside the count,
  appendices after the references, in the two-column format and outside the count;
  abstract no longer than **200 words** (formatting guidelines, row 2d);
  accepted papers get **one extra content page** (9/5).
- The **Responsible NLP checklist** is mandatory; incorrect/incomplete/misleading
  answers are desk-rejection grounds. Resubmissions must link the prior submission
  and include a change summary with point-by-point responses.
- **AI assistance** (re-verified 2026-12-27): generative AI cannot be an author; use for
  writing or coding, and its scope, must be disclosed in the Responsible NLP checklist
  (section E) with details in the Acknowledgements. In the anonymous submission the
  Acknowledgements section may hold only that disclosure (no people, no grants) and is left
  out when there is no AI use to report; proofreading-only tools (grammar or
  spell checkers) need no disclosure; prompt injections aimed at AI readers may lead to
  desk rejection.
- **Checklist timing** (re-verified 2026-12-27): the Responsible NLP checklist is a separate
  form in the OpenReview author console and, like other metadata, can be completed up to
  **48 hours** after the submission deadline. The author list and the main PDF cannot change
  after the deadline itself.
- **Sustainable reviewing policy** (re-verified 2026-12-27; replaces the August 2026
  all-authors reviewing obligation from the October 2026 cycle on). A submission is
  guaranteed review only if it names a **qualified service contributor**, who may serve
  on at most **2** submissions and must register within **48 hours** after the submission
  deadline. Submissions without one enter a **lottery** for spare capacity; those not
  drawn are desk rejected. Per cycle, an author may appear on at most **20** submissions,
  and at most **5** as first or joint-first author. A contributor who fails to deliver
  gets every submission they serve on or co-author desk rejected and may be temporarily
  disqualified from ARR service. All co-authors need full OpenReview profiles (with
  ORCID), completed at most 1 week after the submission deadline.
- **Resubmission limits** (re-verified 2026-12-27): a prior meta-review score of **1.5** bars
  the next cycle and a score of **1** bars resubmission for good. An older CFP sentence still
  speaks of desk-rejecting score-1 papers returned within 6 months without wholesale
  revision; follow the stricter rule, which the author checklist repeats.
- **Concurrent submissions and text re-use** (re-verified 2026-12-27): concurrent related
  submissions with overlapping authors must cite each other, explain the differences in
  related work, and be uploaded anonymized in the "concurrent submissions" field; re-used
  text from the authors' other publications is capped at **10% of total tokens**.
- The **anonymity period was abolished 2024-01-12**; submissions stay anonymized,
  preprints are permitted, and the binding "no non-anonymous preprint" option (no
  preprint until meta-reviews are released; breaking it is a desk reject) earns
  award/priority incentives.
- **Findings of ACL** is a real archival acceptance tier published in the ACL
  Anthology; the **Anthology** is open access, CC BY 4.0 for post-2016 materials,
  with no author fees (ACL's cost model is conference registration).
- ACL 2026 ran a special **theme track on explainability** with a Thematic Paper
  Award, plus separate industry, demo, and student-research-workshop tracks with
  their own deadlines (industry: submissions Feb 14, notification Apr 12, 2026).

## Marked 待核实 (could not be pinned)

- ACL 2027 registration fees and the early-registration deadline; the industry, demo and
  student-research-workshop calls (the pages exist on 2027.aclweb.org but were empty
  placeholders on 2026-12-27); the ACL 2027 commitment form link ("not available yet" in the
  call); and any ARR cycle after January 2027. Do not back-fill these from the 2026 edition.
- Whether every author, or only the service contributor, must register by January 6, 2027
  (see the conflict note under the ACL 2027 dates).
- ACL 2026 registration fees, in-person presentation requirements per track, and
  the Findings presentation options actually offered in San Diego.
- The exact ARR review-form fields and score scales in force for current cycles.
- The ARR October 2025 cycle's exact submission date (the calendar page has since rolled
  forward and now shows March 2026 onward, so the January 5, 2026 date is also no
  longer on it; both stand on the July 2026 reading).
- ACL 2026 award outcomes (best/outstanding/thematic papers) — announced at the
  conference days before this pack's access date.

## Cycle-volatile by construction

Cycle dates and count per year, commitment windows per conference, checklist
wording, review-form structure, reviewing-obligation rules, preprint-incentive details,
page policies, and theme tracks all change between editions. The 2026 facts above are
historical anchors, not standing rules.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "ACL 2027 (via ACL Rolling Review)",
  "verified": "2026-12-27",
  "rules": {
    "main_text_pages_max": {"value": 8, "source": "https://aclrollingreview.org/cfp", "note": "ACL 2027 long papers; short papers 4 content pages. Limitations, optional ethics section, references and appendices are outside the count; camera-ready gets one extra page (9 / 5)"},
    "page_limit_includes_references": {"value": false, "source": "https://aclrollingreview.org/cfp", "note": "unlimited references"},
    "review_mode": {"value": "double-blind", "source": "https://2027.aclweb.org/calls/main/", "note": "ACL 2027 via ARR; anonymized PDF, supplements and repository links; non-anonymous preprints allowed"},
    "required_statements": {"value": ["limitations"], "source": "https://aclrollingreview.org/cfp", "note": "Limitations section after the conclusion, before the references (desk reject if missing); an ethics section is encouraged, not required"},
    "separate_upload_statements": {"value": ["reproducibility_checklist"], "source": "https://aclrollingreview.org/authors", "note": "Responsible NLP checklist: a separate OpenReview form in the author console, due within 48 hours after the submission deadline"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://aclrollingreview.org/cfp", "note": "when generative AI was used for writing or coding: checklist section E, details in an Acknowledgements section that holds nothing else in the anonymous submission"},
    "anonymized_supplement_required": {"value": true, "source": "https://aclrollingreview.org/cfp", "note": "software and data each as a single .tgz/.zip; anonymized repositories only, no cloud-drive links"},
    "template": {"value": "Official ACL style files (acl-org/acl-style-files), unmodified; other conferences' templates not allowed", "source": "https://aclrollingreview.org/cfp"},
    "portal": {"value": "OpenReview: ARR January 2027 cycle (submission January 4, 2027, 11:59 pm AoE), then commitment to ACL 2027 by March 15, 2027 AoE", "source": "https://2027.aclweb.org/calls/main/"},
    "preprint_policy": {"value": "No anonymity period; non-anonymous preprints allowed. Choosing the binding 'no non-anonymous preprint' option (no preprint until meta-reviews) earns award eligibility and borderline priority; breaking it is a desk reject", "source": "https://aclrollingreview.org/cfp"},
    "llm_policy": {"value": "Generative AI cannot be an author; writing or coding use and its scope must be disclosed in the Responsible NLP checklist with details in the Acknowledgements; proofreading-only tools exempt; prompt injection may lead to desk rejection", "source": "https://aclrollingreview.org/cfp"},
    "supplement_policy": {"value": "Appendices after the references in the same PDF (not counted, reviewers need not read them); software and data as separate single .tgz/.zip archives", "source": "https://aclrollingreview.org/cfp"},
    "abstract_words_max": {"value": 200, "soft": true, "source": "https://acl-org.github.io/ACLPUB/formatting.html", "note": "formatting guidelines: 'should be no longer than 200 words'"},
    "submission_fee": {"value": null, "note": "not stated on the official pages as of 2026-12-27; ACL 2027 registration fees not yet published"}
  }
}
```
