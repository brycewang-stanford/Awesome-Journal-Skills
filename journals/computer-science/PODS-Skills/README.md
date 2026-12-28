# PODS Skills

Twelve agent skills for papers targeting **PODS — the ACM SIGMOD/SIGACT Symposium on Principles of
Database Systems**, the database-**theory** symposium held jointly with SIGMOD every year. The pack
covers the full arc of a PODS campaign: deciding whether a project is a *theorem* (PODS) or a *system*
(SIGMOD/VLDB/ICDE) — and PODS versus its sister theory venue ICDT; writing a paper that leads with a
precise model and a precise result; building the analytical evidence a theory reviewer trusts (matching
upper and lower bounds, complete classifications, correctly stated assumptions); packaging the
double-blind EasyChair submission with its complete proof appendix; navigating the
two-cycle calendar and the **revision** submission; and delivering the **PACMMOD PODS-track**
camera-ready plus the full version on arXiv.

Official basis checked on **2026-12-27** by reading the live pages directly: the PODS 2026 (Bengaluru),
PODS 2027 (Huntington Beach) and **PODS 2028 (Seoul)** research calls, dates and committee pages, the
PODS EasyChair page, and the sigmod.org PODS pages. The PACMMOD pages on the ACM Digital Library
refuse automated fetches and were last read on 2026-07-09; the full trail, including what to recheck, is in
[`resources/official-source-map.md`](resources/official-source-map.md).

> Name-collision warning: **PODC** is the ACM Symposium on Principles of *Distributed* Computing, a
> different venue, and **ICDT** is PODS's sister database-theory conference in the EDBT/ICDT federation.
> No fact in this pack derives from confusing them with PODS.

## What makes PODS different from its siblings

These venue mechanics, verified for the 2026-2028 editions, drive most of the advice in the skills — and
most of the mistakes made by authors arriving from a systems-DB flagship or from a pure-theory venue:

- **The contribution is a theorem, not a system.** PODS papers are models, bounds, dichotomies, logic,
  and provably optimal algorithms. A benchmark win belongs at SIGMOD/VLDB/ICDE; PODS reviewers read
  your proofs.
- **Two submission cycles per year.** PODS 2028 takes papers on **Jun 2, 2027** and **Dec 8, 2027**
  (abstracts a week earlier). A paper rejected in the first cycle may not enter the second unless the
  notification invites it. New in 2028: at most 3 papers per author per cycle, 5 over both.
- **A rebuttal, then a revision.** Each cycle has a four-day rebuttal phase, an initial notification, a
  revision submission two weeks later, and a final notification. The PODS calls name no shepherd and no
  minor/major split.
- **Double-blind review.** Author names and institutions are hidden, self-citations are third-person, no
  acknowledgements, grant numbers, or links to the submitted paper; conflicts of interest are listed at
  submission. Posting drafts and giving talks is allowed.
- **The `acmsmall` budget, not sigconf.** `\documentclass[acmsmall,review,anonymous]{acmart}`, up to
  **15 pages excluding references**, plus **unlimited references**, plus a proof **appendix incorporated
  at submission** and read at the committee's discretion: every proof ships with the paper, and the
  15 pages must convince on their own.
- **No artifact evaluation; the "artifact" is the proof.** As a theory venue PODS has no systems
  artifact track and no ACM badges. The analogue is a complete proof appendix and, by community norm, a
  **full version on arXiv**, DOI-linked to the PACMMOD article.
- **Publication in PACMMOD, presented at PODS.** Accepted papers appear in the **PODS track of the
  Proceedings of the ACM on Management of Data** and are invited for presentation at the symposium.

## Skills

| Skill | What it does |
| --- | --- |
| [`pods-topic-selection`](skills/pods-topic-selection/SKILL.md) | Route between PODS and its siblings (SIGMOD/VLDB/ICDE systems, ICDT theory, LICS/ICALP, TODS/JACM) using the theorem-vs-system and result-swap tests. |
| [`pods-workflow`](skills/pods-workflow/SKILL.md) | Plan the project across PODS's multiple cycles: abstract-then-paper deadlines, the rebuttal phase, the two-week revision, PACMMOD camera-ready, and the arXiv full version. |
| [`pods-writing-style`](skills/pods-writing-style/SKILL.md) | Lead with a precise model and result, state theorems exactly, match bounds, and keep every proof complete and double-blind within the acmsmall budget. |
| [`pods-related-work`](skills/pods-related-work/SKILL.md) | Position at the level of *results* against PODS/ICDT/logic literature, write delta-first contrast, and keep self-citations double-blind. |
| [`pods-experiments`](skills/pods-experiments/SKILL.md) | Match rigor to the claim: matching lower bounds, dichotomy completeness, correct complexity assumptions, and only-when-needed empirical illustration. |
| [`pods-reproducibility`](skills/pods-reproducibility/SKILL.md) | Make the paper verifiable: a claim-to-proof map, self-contained appendix proofs, honest assumptions and scope, and the arXiv full-version norm. |
| [`pods-supplementary`](skills/pods-supplementary/SKILL.md) | Split body vs. at-submission appendix under the acmsmall budget, honoring PODS's appendix-at-submission rule and double-blind hygiene. |
| [`pods-submission`](skills/pods-submission/SKILL.md) | Final EasyChair audit: cycle choice, author limits, abstract and COI list, acmsmall format, the proof appendix, the anonymity sweep, and desk-risk triage. |
| [`pods-review-process`](skills/pods-review-process/SKILL.md) | Model the pipeline — double-blind review, rebuttal, initial notification, revision, final notification — and where author leverage exists. |
| [`pods-author-response`](skills/pods-author-response/SKILL.md) | Write both turns: the rebuttal that corrects misreadings, and the revision cover letter that maps every required item to a concrete change. |
| [`pods-artifact-evaluation`](skills/pods-artifact-evaluation/SKILL.md) | The PODS analogue of artifact evaluation: formal-claims verification — complete proofs, a claim-to-proof map, and the arXiv full version, not badges. |
| [`pods-camera-ready`](skills/pods-camera-ready/SKILL.md) | De-anonymize, complete PACMMOD metadata, integrate the required fixes, and post + DOI-link the arXiv full version. |

## Resources

| Path | Contents |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Twenty sources with URLs and access dates; verified 2026-2028 facts; the access-method note; the recheck list; the machine-readable rules block. |
| [`resources/external_tools.md`](resources/external_tools.md) | Live official surfaces plus cross-check sources for when the gateway blocks a direct fetch, and author-side verification passes. |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | Five archival-verified PODS papers across five contribution shapes — Test-of-Time and Best-Paper honorees — with self-check questions. |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional dichotomy paper's abstract and introduction rebuilt to the PODS arc, before → after. |
| [`resources/code/README.md`](resources/code/README.md) | Adapter to the shared submission-readiness tooling, reframed for a theory paper (claim-to-proof matrix, proof-appendix checklist) — no code artifact, because PODS has none. |

## Installation and use

As a Claude Code plugin (this directory is a self-contained plugin with its own marketplace manifest):

```bash
# From a clone of the repository
claude plugin marketplace add ./journals/computer-science/PODS-Skills
claude plugin install pods-skills
```

Or use the files directly: each `skills/pods-*/SKILL.md` is a standalone instruction file whose
frontmatter `description` tells an agent when to trigger it. Typical invocations:

- "Is this a PODS paper or should it go to SIGMOD/ICDT?" → `pods-topic-selection`
- "Audit my draft against the PODS research-track rules" → `pods-submission`
- "We got a revision — plan the resubmission" → `pods-author-response`
- "Get my proof appendix and arXiv full version ready" → `pods-artifact-evaluation`

## Pack structure

```text
PODS-Skills/
├── .claude-plugin/           # plugin.json + marketplace.json (12 skills declared)
├── README.md                 # this file
├── README.zh-CN.md           # 中文说明
├── LICENSE                   # MIT
├── assets/cover.svg          # pack cover
├── skills/
│   └── pods-<topic>/SKILL.md # 12 skills, one directory each
└── resources/
    ├── README.md             # resource guide + suggested route
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md        # adapter to shared submission-readiness tooling
```

## Suggested use

1. **Before writing** — run `pods-topic-selection`; PODS and SIGMOD share a week but not a bar, and
   PODS and ICDT share a community but not a calendar. Skim the exemplars to see what decade-influential
   PODS contributions look like.
2. **While building the theory** — keep `pods-experiments` and `pods-reproducibility` beside the proofs;
   a matching lower bound and a complete appendix cannot be retrofitted after the deadline.
3. **While writing** — `pods-writing-style` for the body against the worked example,
   `pods-supplementary` for the body/appendix split, `pods-related-work` for result-level positioning.
4. **Deadline weeks** — register the abstract before the earlier cutoff and prepare the COI list, then `pods-submission`
   end to end on the final PDF (body + references + appendix).
5. **After submission** — `pods-review-process` to calibrate, `pods-author-response` for the rebuttal
   and any revision round, then `pods-artifact-evaluation` and `pods-camera-ready` — or the routing
   table in `pods-topic-selection` if the decision goes the other way.

## 2026-2028 anchor facts (historical snapshot, not permanent rules)

- PODS 2028: Seoul, Korea, co-located with SIGMOD, **June 17-23, 2028**. Cycle 1 abstract **May 26**,
  paper **June 2, 2027** (rebuttal Jul 26-29, initial notification Aug 11, revision Aug 25, final
  Sep 1); Cycle 2 abstract **Dec 1**, paper **Dec 8, 2027** (rebuttal Jan 24-27, initial notification
  Feb 9, revision Feb 23, final Mar 1, 2028). Program Chair Sara Cohen. As of 2026-12-27, **Cycle 1 is
  the next open deadline**.
- PODS 2027 is the **46th** edition: Huntington Beach, California, **June 13-18, 2027**. Paper deadlines
  30 May 2026 and **10 Dec 2026** have both passed; Cycle 2 rebuttal Jan 26-29, final notification
  Mar 1, 2027. Program Chair Dan Olteanu.
- PODS 2026 was the **45th** edition: Bengaluru, India, 31 May - 5 June 2026. Program Chair Ke Yi.
- Format: **`acmsmall[review,anonymous]`**, **15 pages excl. references** + unlimited references + an
  at-submission appendix. Review: **double-blind** on **EasyChair**. Publication: **PACMMOD PODS track**.

## Fact discipline

This pack separates two classes of statement, and the skills are written to keep them distinguishable:

1. **Verified facts** — carry dates/budgets and trace to a numbered source in the source map (e.g., the
   two-cycle calendar, the 15-page acmsmall budget, the per-author limits).
2. **Not-yet-published items** — listed for recheck in the source map (the PODS 2028 PC roster and
   the open-access charge for PODS 2028 papers, both unpublished on 2026-12-27).

SIGMOD research-track rules (its rounds, decision categories, and one-year embargo) are not PODS rules.
If any statement here presents them as such, treat it as a bug and fix it against the live PODS call.

## Maintenance notes

- Every date and budget above is a **cycle snapshot**. PODS re-decides its structure per edition —
  including the number and timing of cycles — so verify the cadence before anything else each year.
- PODS has no standing editor-in-chief; the PODS PC Chair rotates per edition. PACMMOD is open access;
  the PODS call states no charge, but authors outside ACM Open should ask about ACM's APC.
- When adding exemplar papers, follow the verification recipe at the end of
  [`resources/exemplars/library.md`](resources/exemplars/library.md) — a familiar result is not proof of
  a PODS placement (many database-theory landmarks are ICDT, LICS, or journal papers).

## License

MIT — see [`LICENSE`](LICENSE). 中文版说明见 [`README.zh-CN.md`](README.zh-CN.md)。
