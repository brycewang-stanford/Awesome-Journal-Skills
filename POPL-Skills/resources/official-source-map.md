# Official Source Map - POPL

Access date: 2026-07-08. The POPL 2027 pages (home, papers call and FAQ, dates, organizing
committee, artifact track, HotCRP front page), the POPL 2026 papers track and the SIGPLAN
Republication Policy were **re-verified 2026-12-27** by direct `curl` fetch. Registration fees,
SIGPLAN's APC support, the ACM Policy on Authorship and PACMPL's volume status were
**re-verified 2026-12-28**.

**Edition status, checked 2026-12-27.** The latest published call is **POPL 2027** (54th
edition, January 10-16, 2027, Mexico City). Its submission deadline, July 9, 2026 AoE, **has
passed** and every author-side date in the cycle is over. No POPL 2028 site exists yet
(https://conf.researchr.org/home/POPL-2028 returned HTTP 404 on 2026-12-27). The rules below
are POPL 2027's; do not project its dates onto POPL 2028.

This map records the official sources behind every POPL-specific fact in this pack.
POPL mechanics are re-decided by each edition's chairs and Review Committee; reopen the
current research-papers call, the important-dates page, the artifact-evaluation track,
and the PACMPL journal pages before giving any submission-ready advice.

**Access-method note.** On 2026-12-27 `popl27.sigplan.org`, `popl26.sigplan.org`,
`www.sigplan.org` and `popl27.hotcrp.com` answered direct fetches, so rows dated 2026-12-27
are first-hand. `dl.acm.org` and `www.acm.org` returned HTTP 403, so the PACMPL pages were
**not** read directly, and ACM's open-access wording is taken from the text the POPL 2027 call itself
reproduces. The ACM Policy on Authorship was read on 2026-12-28 in an Internet Archive copy of
2026-11-11 (source 18). Rows that still carry only 2026-07-08 come
from the original pass, which read everything through search-engine renderings and cross-checked
the ACM Digital Library, dblp and mailing-list CFP mirrors.

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://popl27.sigplan.org/track/POPL-2027-popl-research-papers | POPL 2027 research-papers call: submission deadline 11:59 PM July 9, 2026 AoE with no abstract deadline; HotCRP submission at https://popl27.hotcrp.com; at most 25 pages of text excluding bibliography in the PACMPL format (acmart class, acmsmall option, `\documentclass[acmsmall,screen,review,anonymous,nonacm]{acmart}`, single column, 10 pt font, 12 pt line spacing, text block 5.478 in x 13.91 cm wide and 7.884 in / 20.03 cm tall); different formats are grounds for summary rejection; PACMPL does not accept Microsoft Word; author-year or numeric citations; PDF printable on US Letter and A4; all appendices go into the supplementary upload, never the main PDF; full double-blind reviewing as in POPL 2023-2026, replacing the lightweight double-blind process used before then, with author identities revealed only after conditional-acceptance decisions and only for conditionally accepted papers; an optional multi-day author-response period requiring concise replies to specific review points; conditional acceptance with a satisfactory revision due to the Review Committee by the requested deadline on pain of rejection; and artifact evaluation by invitation for conditionally accepted papers. | 2026-12-27 |
| 2 | https://popl27.sigplan.org/ and https://conf.researchr.org/home/POPL-2027 | POPL 2027 identity and venue: the 54th ACM SIGPLAN Symposium on Principles of Programming Languages, Sunday January 10 - Saturday January 16, 2027, Hilton Mexico City Reforma, Mexico City, Mexico; sponsored by ACM SIGPLAN in cooperation with ACM SIGACT and ACM SIGLOG; CPP among the co-hosted conferences; acceptance notification October 5, 2026. | 2026-12-27 |
| 3 | https://popl27.sigplan.org/dates | POPL 2027 important dates, full table: paper deadline July 9, 2026; author response September 7-10, 2026; conditional-acceptance notification October 5; revision deadline October 26; final acceptance notification November 9; camera-ready November 30, 2026; artifact registration October 7, artifact submission October 12, kick-the-tires October 27, final artifact review November 10, 2026. | 2026-12-27 |
| 4 | https://popl26.sigplan.org/ and https://conf.researchr.org/home/POPL-2026 | POPL 2026 anchor edition: the 53rd ACM SIGPLAN Symposium on Principles of Programming Languages, January 11-17, 2026, Le Couvent des Jacobins, Rennes, France, with co-located events including CPP 2026 (January 12-13), PriSC 2026, and RocqPL 2026 (Rocq for Programming Languages — note the Coq-to-Rocq renaming reflected in workshop branding). | 2026-07-08 |
| 5 | https://dl.acm.org/toc/pacmpl/2026/10/POPL | PACMPL Volume 10, Issue POPL (January 2026), published January 8, 2026, 2675 pages — the journal form of POPL 2026; front matter states that authors of accepted papers were invited to present at the symposium. Volume anchor for exemplar checks: Vol 7 = POPL 2023, Vol 10 = POPL 2026. | 2026-07-08 |
| 6 | https://dl.acm.org/journal/pacmpl | PACMPL (Proceedings of the ACM on Programming Languages) as a Gold Open Access journal carrying the papers selected by POPL and its SIGPLAN siblings; author-side APC of 400 USD with SIGPLAN support for authors who cannot pay and ACM Open institutional coverage; ACM fully open access since January 1, 2026. | 2026-07-08 |
| 7 | https://popl26.sigplan.org/track/POPL-2026-artifact-evaluation and https://popl25.sigplan.org/track/POPL-2025-artifact-evaluation | POPL artifact-evaluation criteria: "Artifacts Evaluated - Functional" for artifacts shown to support the paper's claims with documentation sufficient to run them and validate the claims; "Artifacts Evaluated - Reusable" additionally for packaging that enables reuse (documentation, installation, platform compatibility, running on new examples, open licensing / issue tracker); "Artifacts Available" for artifacts archived eternally on a publicly accessible archival repository such as Zenodo or the ACM DL. Proof artifacts are named first-class citizens: Coq or Isabelle proof libraries and plugins are cited as reusable-artifact examples, and proofs claimed reusable must be complete — no `admit` in Coq and no `sorry` in Lean/Isabelle. | 2026-07-08 |
| 8 | https://popl26.sigplan.org/track/POPL-2026-popl-research-papers | POPL 2026 research-papers track: at most 10% of accepted papers designated Distinguished Papers (relevance, originality, significance, clarity); the accepted-papers list shows 92 papers, 8 of them marked Distinguished Paper. | 2026-12-27 |
| 9 | https://dblp.org/db/conf/popl/popl77.html and https://dl.acm.org/doi/10.1145/512950.512973 | Cousot & Cousot, "Abstract Interpretation: A Unified Lattice Model for Static Analysis of Programs by Construction or Approximation of Fixpoints," 4th POPL, Los Angeles, 1977, pages 238-252 — exemplar verification. | 2026-07-08 |
| 10 | https://dblp.uni-trier.de/rec/conf/popl/DamasM82.html | Damas & Milner, "Principal Type-Schemes for Functional Programs," POPL 1982, pages 207-212 — exemplar verification. | 2026-07-08 |
| 11 | https://dl.acm.org/doi/10.1145/263699.263712 and https://dblp.org/db/conf/popl/popl2015.html | Necula, "Proof-Carrying Code," 24th POPL, 1997; and Jung, Swasey, Sieczkowski, Svendsen, Turon, Birkedal & Dreyer, "Iris: Monoids and Invariants as an Orthogonal Basis for Concurrent Reasoning," 42nd POPL, Mumbai, 2015, pages 637-650 — exemplar verification. | 2026-07-08 |
| 12 | https://dl.acm.org/doi/10.1145/3158154 and https://inria.hal.science/inria-00000963v1 | Jung, Jourdan, Krebbers & Dreyer, "RustBelt: Securing the Foundations of the Rust Programming Language," PACMPL 2(POPL), article 66, 2018; and Leroy, "Formal Certification of a Compiler Back-end, or: Programming a Compiler with a Proof Assistant," 33rd POPL, 2006 — exemplar verification, PACMPL-era and Coq-mechanization anchors. | 2026-07-08 |
| 13 | https://popl27.sigplan.org/committee/POPL-2027-organizing-committee | POPL 2027 organizers: General Chair Armando Solar-Lezama; Program Chair Sharon Shoham (Tel Aviv University); Associate Chairs Azadeh Farzan, Justin Hsu, Ori Lahav, Peter Müller, Rayna Dimitrova and Sam Lindley; artifact-evaluation co-chairs Emmanuel Anaya Gonzalez and Calvin Beck; workshops co-chairs Aws Albarghouthi and Alan Schmitt. | 2026-12-27 |
| 14 | https://popl27.sigplan.org/track/POPL-2027-artifact-evaluation | POPL 2027 artifact track: optional, single-blind (reviewers know the authors; no need to anonymize), HotCRP submission; virtual machine recommended (VirtualBox 7.1 or later), plain software acceptable with few dependencies, **Docker "not recommended"**; at most one of Functional / Reusable, plus Available; proofs claimed reusable must be complete (no `admit`, no `sorry`); installation and sanity test about half an hour, evaluation no more than a few hours; paper proofs are not evaluated. | 2026-12-27 |
| 15 | https://popl27.hotcrp.com/ | HotCRP front page: 108 of 585 POPL 2027 submissions accepted. | 2026-12-27 |
| 16 | https://www.sigplan.org/Resources/Policies/Republication/ | SIGPLAN Republication Policy, which the POPL 2027 call makes binding. | 2026-12-27 |
| 17 | https://pldi27.sigplan.org/track/pldi-2027-papers | Sister SIGPLAN call, read only because it quotes the revised ACM Policy on Authorship at length, including the disclosure duty for AI used in the research itself. Its PLDI-specific "AI Use" section rule is not a POPL rule. | 2026-12-27 |
| 18 | https://www.acm.org/publications/policies/new-acm-policy-on-authorship | ACM Policy on Authorship, updated May 14, 2026: when AI is used to conduct research (design, data, coding, analysis, testing, artifacts), "the specific use(s) of AI tools must be described in detail in the methods section of the Work"; AI help with writing needs no disclosure; all authors stay accountable; valid ORCID before eRights. | 2026-12-28 (Internet Archive copy of 2026-11-11) |
| 19 | https://web.cvent.com/event/cd0e1baa-de5f-4028-8a79-02fb6e299408/websitePage:f5f1940b-980e-4398-96f6-3b681ef5e4a3 | POPL 2027 fees, linked from the POPL home page as "the full price list". Tax included; ACM/SIG member / non-member / student member / student non-member: 7-day pass $1,800 / $1,965 / $1,525 / $1,690; 3-day main conference $1,050 / $1,140 / $900 / $990; one workshop day $350 / $380 / $300 / $330. Virtual presentation pass for paper authors $300. It also lists an "Article Processing Fee (Extra Pages)" of $200 per extra page, which the POPL 2027 call does not explain. | 2026-12-28 |
| 20 | https://blog.sigplan.org/2026/07/20/sigplan-budget/ and https://sigplan.org/PACMPL/pacmpl_procedures.pdf | SIGPLAN agreed "to help pay the Article Processing Charge (APC) for anyone who needs financial help and is not covered by ACM Open" (Treasurer's post, July 20, 2026); the PACMPL procedures (version 2.1, 2023-08-23) say the same for authors unable to pay. | 2026-12-28 |
| 21 | https://api.crossref.org/works?filter=issn:2475-1421,from-created-date:2026-06-01 | Crossref's PACMPL records: the newest are Volume 10, Issue OOPSLA2 (October 2026). No POPL 2027 article is registered. | 2026-12-28 |

## Verified facts used in the skills

- POPL 2027 is the 54th ACM SIGPLAN Symposium on Principles of Programming Languages,
  January 10-16, 2027, at the Hilton Mexico City Reforma, Mexico City — sponsored by
  SIGPLAN in cooperation with SIGACT and SIGLOG, with CPP among the co-hosted events.
- The POPL 2027 timetable: one submission deadline, July 9, 2026 at 11:59 PM AoE,
  with **no abstract deadline**; author response September 7-10, 2026; conditional-acceptance
  notification October 5; revision deadline October 26; final acceptance November 9;
  camera-ready November 30, 2026; conference in January 2027.
- Submission runs on HotCRP at `popl27.hotcrp.com`, not OpenReview. Its front page reports
  **108 of 585** submissions accepted for POPL 2027; the accepted list marks 10 of the 108 as
  Distinguished Papers.
- POPL 2027 General Chair: Armando Solar-Lezama. Program Chair: Sharon Shoham.
- Format: no more than **25 pages of text excluding bibliography**, in the PACMPL
  layout — acmart with the acmsmall option, single column, 10 pt font, 12 pt line
  spacing, text block 5.478 in wide by 7.884 in tall. A different format (smaller
  fonts, larger text block) is grounds for **summary rejection**, and Word
  submissions are not supported. The recommended class line is
  `\documentclass[acmsmall,screen,review,anonymous,nonacm]{acmart}`; citations may be
  author-year or numeric; the PDF must print on US Letter and A4.
- **Appendices never go in the main PDF.** "All appendices must be submitted as supplemental
  material." Supplementary material is optional, a single file (PDF or tarball), fully
  anonymized, and reviewers are not required to open it.
- **New for 2027: mechanized proofs at submission.** If mechanized proofs are a main
  contribution, authors are "strongly encouraged" to upload the scripts with the paper;
  proofs not presented at submission may not be presented at author response. Non-standard
  axioms should be made clear in the paper.
- **New for 2027: reserve reviewer.** Unless exempt, at least one senior author per paper is
  listed on the submission form as a reserve reviewer and registers on TPMS; failure may
  result in desk rejection.
- **AI use.** The call relays ACM's updated Policy on Authorship: disclosure of AI use in
  *writing* is no longer required, and authors answer for the reliability and correctness of
  the submission. For other uses it points to the ACM policy (source 18;
  also quoted in the PLDI 2027 call, source 17): when AI is used to conduct the
  research (coding, data, analysis, testing, artifacts), "the specific use(s) of AI tools must be
  described in detail in the methods section of the Work".
- All author conflicts of interest are declared in the HotCRP form.
- POPL 2027 uses **full double-blind** reviewing, continuing the POPL 2023-2026
  practice and explicitly departing from the *lightweight* double-blind process POPL
  used before 2023: reviewers never learn author identities until after
  conditional-acceptance decisions, and then only for the conditionally accepted
  papers. The FAQ says **not** to rename an existing system for anonymity; self-citations are
  in the third person; drafts may be posted on a home page, institutional repository or arXiv,
  but not publicized widely or sent to committee members; external links are discouraged and
  must be anonymized. An earlier workshop paper is cited without author names, attached in
  anonymized form, and mentioned to the Program Chair in the confidential-comments field.
- The review cycle includes an **optional, multi-day author-response period**;
  responses must be concise and address specific points raised in the reviews.
- Decisions are **conditional acceptances**: authors must deliver a satisfactory
  revision to the Review Committee by the requested deadline or risk rejection —
  POPL's version of a shepherded second phase. Authors also submit a short description of the
  changes, and the original reviewers confirm that they are sufficient.
- Since POPL 2018 era, accepted papers appear as **PACMPL, Issue POPL** — a Gold Open
  Access journal issue, not a conference proceedings volume. Volume anchors: Vol 2 =
  POPL 2018, Vol 7 = POPL 2023, Vol 10 = POPL 2026 (published January 8, 2026, 2675
  pages). PACMPL is Gold Open Access. For conferences scheduled in 2027 the call states an
  ACM article processing charge of **$500 for ACM/SIG members and $750 for non-members**,
  nothing to pay for authors at ACM Open institutions, with waivers only in rare cases. The 2026
  rates were $250 and $350 (POPL 2026 track). The older "400 USD, covered by SIGPLAN" figure
  read on 2026-07-08 is superseded. The 2027 call does not mention SIGPLAN paying, but SIGPLAN
  says it helps authors who need it and are outside ACM Open (source 20): ask the chairs.
- Artifact evaluation is optional, by **invitation to authors of conditionally accepted
  papers**, and single-blind (POPL 2027 track): a VM image is recommended, Docker is not. Badges: Artifacts Evaluated - Functional, Artifacts Evaluated - Reusable,
  and Artifacts Available (archival repository such as Zenodo or the ACM DL).
  **Mechanized proofs are first-class artifacts**: Coq/Isabelle proof libraries are
  the track's own examples of reusable artifacts, and reusable proof claims require
  completeness — no `admit` (Coq/Rocq) and no `sorry` (Lean/Isabelle).
- At most 10% of accepted papers are designated **Distinguished Papers** (relevance,
  originality, significance, clarity — POPL 2026 and 2027 calls): 8 of 92 in 2026, 10 of
  108 in 2027. Every submission is judged on significance, originality, relevance, correctness
  and clarity.
- Presentation at the symposium (about 25 minutes) is encouraged but not required for
  publication, and a remote option is provided. POPL 2027 charges $300 for an author's virtual
  presentation pass and $1,050 (ACM/SIG member) for the 3-day main conference (source 19).
- POPL 2026, the most recent completed edition, ran January 11-17, 2026 in Rennes,
  France (Le Couvent des Jacobins), with CPP 2026 on January 12-13 and workshops
  including PriSC and RocqPL; at least one POPL 2026 Distinguished Paper award is
  publicly attested (Moine, Westrick & Tassarotti).
- POPL has no standing editor-in-chief; PACMPL has an editorial board, but Issue POPL
  acceptance decisions come from that edition's POPL Review Committee, whose chairs
  rotate yearly.

## Not published yet (recheck each cycle; state confirmed 2026-12-28)

- **待核实:** the **PACMPL volume number** for Issue POPL 2027. Tried 2026-12-28: `dl.acm.org` (HTTP
  403), https://sigplan.org/OpenTOC/popl27.html (404), Crossref (no POPL 2027 article yet, source 21).
  Vol 11 follows the pattern; confirm it before citing.
- Everything about **POPL 2028**: https://conf.researchr.org/home/POPL-2028 returns HTTP 404.

Settled 2026-12-28: the ACM Policy on Authorship at its own URL (source 18), SIGPLAN's help with
the APC (source 20), and POPL 2027 registration fees (source 19).

## Still cycle-volatile (recheck every year)

Deadlines, the page cap and template version, the HotCRP instance URL, the
double-blind FAQ wording, dual-submission and republication policies, the
author-response format, conditional-acceptance and revision mechanics, artifact badge
criteria and the AE timeline, distinguished-paper mechanics, co-located event lineup,
registration and presentation rules, and the identity of all chairs.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "POPL 2027",
  "verified": "2026-12-28",
  "rules": {
    "main_text_pages_max": {"value": 25, "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers", "note": "POPL 2027 rules (latest published call; deadline July 9, 2026 has passed, no POPL 2028 call yet): 25 pages of text excluding bibliography; appendices are not allowed in the main PDF"},
    "page_limit_includes_references": {"value": false, "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers"},
    "review_mode": {"value": "double-blind", "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers", "note": "full double-blind: identities revealed only after conditional-acceptance decisions; do not rename an existing system"},
    "template": {"value": "\\documentclass[acmsmall,screen,review,anonymous,nonacm]{acmart}: single column, 10 pt font, 12 pt line spacing, 5.478 in x 7.884 in text block", "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers", "note": "a different format is grounds for summary rejection"},
    "file_format": {"value": "PDF, printable on US Letter and A4; no Microsoft Word", "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers"},
    "reference_style": {"value": "author-year or numeric, author's choice; DOIs encouraged", "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers"},
    "portal": {"value": "HotCRP (popl27.hotcrp.com for POPL 2027; closed)", "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers"},
    "separate_upload_statements": {"value": ["conflict_of_interest"], "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers", "note": "PC and external conflicts are declared in the HotCRP form, not in the manuscript"},
    "supplement_policy": {"value": "optional single file (PDF or tarball); all appendices must go here, not in the main PDF; reviewers not required to read it; proof scripts strongly encouraged at submission when mechanized proofs are a main contribution", "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers"},
    "anonymized_supplement_required": {"value": true, "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers"},
    "preprint_policy": {"value": "home page, institutional repository and arXiv posting allowed; no wide publicity or contact with Review Committee members; no concurrent submission (SIGPLAN Republication Policy)", "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://www.acm.org/publications/policies/new-acm-policy-on-authorship", "note": "if AI was used to conduct the research (code, data, analysis, artifacts), ACM policy wants the uses described in the methods section; writing help exempt. read 2026-12-28 in an Internet Archive copy of 2026-11-11; POPL links the policy without quoting it"},
    "llm_policy": {"value": "ACM Policy on Authorship applies: no disclosure required for AI use in writing; authors responsible for reliability and correctness", "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers", "note": "for AI used in the research itself see conditional_statements"},
    "data_code_policy": {"value": "voluntary artifact evaluation, by invitation after conditional acceptance", "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers"},
    "apc": {"value": "none for ACM Open institutions; otherwise $500 (ACM/SIG members) or $750 (non-members) for 2027 conferences; ACM waivers rare; SIGPLAN says it helps authors in need who are outside ACM Open", "source": "https://popl27.sigplan.org/track/POPL-2027-popl-research-papers"},
    "required_statements": {"value": null, "note": "the POPL 2027 call requires no named statement inside the manuscript (read 2026-12-27)"},
    "abstract_words_max": {"value": null, "note": "not stated in the POPL 2027 call (read 2026-12-27)"},
    "submission_fee": {"value": null, "note": "the POPL 2027 call mentions none (read 2026-12-27)"}
  }
}
```
