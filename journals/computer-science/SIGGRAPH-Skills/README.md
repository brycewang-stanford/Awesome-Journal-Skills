# SIGGRAPH Skills

Twelve agent skills for papers targeting the **ACM SIGGRAPH Technical Papers program** — the
computer-graphics flagship, and, with its sister conference **SIGGRAPH Asia**, the pair whose
Journal Papers are published as special issues of **ACM Transactions on Graphics (TOG)**. The
pack covers the full arc of a SIGGRAPH campaign: deciding whether a project is SIGGRAPH-shaped or
belongs at Eurographics/EGSR, SGP, SCA, or a vision venue; building **shown** graphics evidence
(teaser, results video, head-to-head comparisons, timings) that survives a domain-expert reviewer;
packaging the **Linklings** submission with its form, paper and upload deadlines; navigating the
single-round review with its **1000-word rebuttal**, Technical Papers Committee meeting, and
**conditional-accept second stage**; and delivering the TOG camera-ready plus a runnable,
replicability-stamp-ready code release.

Official basis first checked on 2026-07-09 and **re-verified on 2026-12-27**: the full **SIGGRAPH
2027** technical-papers call, FAQ, anonymity policy and reviewer instructions (fetched directly); the
SIGGRAPH Asia 2027 announcement; the SIGGRAPH Asia 2026 call (read 2026-11-24, the last published Asia
rules); the ACM SIGGRAPH author instructions and ACM TOG guidelines (these refuse automated fetches,
so those rows rest on an earlier search-engine reading); and the Graphics Replicability Stamp
Initiative. The full trail, including
the edition status and the one item still marked 待核实, is in
[`resources/official-source-map.md`](resources/official-source-map.md).

**Edition status (2026-12-27):** the full **SIGGRAPH 2027** call is out (Anaheim, 8-12 Aug 2027).
Deadlines, all 22:00 UTC: **21 January** (form, author list locks), **28 January** (paper), **29
January 2027** (upload, conflicts, and every co-author's review commitment). It replaces the 2026
dual-track choice and 7-page cap with a single track and a 9-page line for Conference acceptance. The
**SIGGRAPH Asia 2027** call (Tokyo, 30 Nov - 3 Dec 2027) is not out.

## What makes SIGGRAPH different from its siblings

These venue mechanics, verified for SIGGRAPH 2027, drive most of the advice in the skills — and
most of the mistakes made by authors arriving from a vision venue (CVPR/ICCV), a visualization
venue (VIS), or a specialized graphics symposium:

- **The bar is a journal article.** Papers accepted as Journal Papers publish as a special issue of **ACM
  Transactions on Graphics (TOG)** — SIGGRAPH 2027 is **TOG Volume 46, Issue 4** — with a journal DOI
  and issue placement; Conference Papers go to the SIGGRAPH Conference Proceedings.
- **One track, two acceptances (new in 2027).** Authors choose no track. Every submission is judged as a
  Journal Paper on a **single 6-point scale** (Strong Reject … Strong Accept). After the rebuttal, the
  committee may instead accept a submission of **at most 9 pages** as a **Conference Paper** when its
  main weakness is insufficient validation or comparisons.
- **Co-authors owe reviews (new in 2027).** Every co-author confirms a review commitment in Linklings by
  29 January 2027; a missing confirmation, or a review not done, desk-rejects the paper.
- **Two cycles a year.** SIGGRAPH North America (deadline ~January, summer conference) and SIGGRAPH
  Asia (deadline ~May, December conference) — a rejected paper is naturally revised for the next
  cycle. Their rules can differ: the last published Asia call (2026) was still dual-track, 7 pages.
- **Double-blind review.** The call states it outright: reviewers do not know the authors, and
  vice versa. Submissions use `\documentclass[acmtog,anonymous,review]{acmart}`, omit
  acknowledgements, keep supplemental anonymous, and respect an **anonymity policy** that bans
  publicity from two weeks before the deadline, 14 January 2027 (arXiv preprints remain allowed).
- **A short, text-only rebuttal.** After reviews, authors get **one turn of ≤ 1000 words, text
  only** (no images, video, or URLs) to correct factual errors — then a **Technical Papers Committee
  meeting** decides, and **conditionally accepted** papers pass a **second-stage** committee
  verification.
- **The ACM `acmart` path, journal format.** The required class is **`acmart` ≥ 2.21** in the unaltered
  `acmtog` format. There is **no page limit**; ≤ 9 pages excluding references (figures and tables
  count, no appendix in the PDF) keeps the Conference outcome open. Submission is via **Linklings**.
- **The supplemental video is primary evidence.** Motion, temporal coherence, and rendering
  artifacts do not survive as stills; reviewers watch the results video, so it is a first-class
  deliverable (with rights cleared on every frame).
- **Community-run replicability, not ACM badges.** The graphics equivalent of artifact evaluation is
  the **Graphics Replicability Stamp (GRSI)** and **Code Replicability in Computer Graphics
  (CRCG)** — volunteers rebuild your code and reproduce your results, archived via Software
  Heritage — earned after acceptance, independent of review.

## Skills

| Skill | What it does |
| --- | --- |
| [`siggraph-topic-selection`](skills/siggraph-topic-selection/SKILL.md) | Route between SIGGRAPH, SIGGRAPH Asia, direct-to-TOG, and siblings (CVPR/ICCV, CHI/UIST, Eurographics/EGSR/SGP/SCA/HPG/I3D), and decide whether to stay within 9 pages, using the visual-result, capability-axis, and model-swap tests. |
| [`siggraph-workflow`](skills/siggraph-workflow/SKILL.md) | Plan backward from the deadline across the two annual cycles, through the form, paper and upload steps, the rebuttal, the committee decision, the conditional-accept second stage, TOG camera-ready, and in-person presentation. |
| [`siggraph-writing-style`](skills/siggraph-writing-style/SKILL.md) | Build the SIGGRAPH first-page arc: a teaser that carries the paper, a graphics contribution on a measurable axis, shown results, and acmart length discipline. |
| [`siggraph-related-work`](skills/siggraph-related-work/SKILL.md) | Cover the graphics literature lanes (rendering, geometry, animation, simulation, imaging, learning-for-graphics), position by capability delta, and attribute correctly across SIGGRAPH/SA/TOG/EG/EGSR/SGP/SCA. |
| [`siggraph-experiments`](skills/siggraph-experiments/SKILL.md) | Match shown evidence to the graphics claim: faithful head-to-head comparisons, quality metrics with visuals, ablations, and timings on stated hardware at matched quality. |
| [`siggraph-reproducibility`](skills/siggraph-reproducibility/SKILL.md) | Build result-reproducibility: deterministic regeneration, pinned scenes/meshes/weights and hardware, honest tolerances, and a runnable code+asset release. |
| [`siggraph-supplementary`](skills/siggraph-supplementary/SKILL.md) | Craft the supplemental package — above all the results video — and split evidence between the paper body and the supplemental by decision-criticality. |
| [`siggraph-submission`](skills/siggraph-submission/SKILL.md) | Final Linklings audit: the three deadlines, acmart ≥ 2.21, the 9-page Conference line, the review commitment, the representative image and results video, desk-risk triage. |
| [`siggraph-review-process`](skills/siggraph-review-process/SKILL.md) | Model the pipeline — single 6-point scale, primary/secondary/tertiary reviewers, rebuttal, committee meeting, conditional accept + second stage, Journal-or-Conference decision — and where author leverage exists. |
| [`siggraph-author-response`](skills/siggraph-author-response/SKILL.md) | Write the ≤ 1000-word, text-only rebuttal that corrects factual errors for the pivotal reviewer, and plan the conditional-accept change list. |
| [`siggraph-artifact-evaluation`](skills/siggraph-artifact-evaluation/SKILL.md) | Pursue the Graphics Replicability Stamp (GRSI/CRCG): deterministic result reproduction, shipped assets, Software Heritage archiving — not the ACM badge scheme. |
| [`siggraph-camera-ready`](skills/siggraph-camera-ready/SKILL.md) | Clear the conditions, complete ACM TOG journal metadata and rights/DOI, finalize the results video and representative image, and permanentize code/data links. |

## Resources

| Path | Contents |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Numbered sources with URLs and access dates; verified SIGGRAPH 2027 facts; the last published SIGGRAPH Asia rules; the access-method note; the open and volatile list. |
| [`resources/external_tools.md`](resources/external_tools.md) | Live official surfaces plus cross-check sources for when the gateway blocks a direct fetch, and author-side verification passes. |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | Five archival-verified SIGGRAPH papers across five contribution shapes (1997-2022), with self-check questions and sibling-venue guardrails. |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional real-time cloud-rendering paper's teaser, abstract, and introduction rebuilt to the SIGGRAPH arc, before → after. |
| [`resources/code/README.md`](resources/code/README.md) | Adapter to the shared reproducibility tooling, plus the SIGGRAPH-specific checks (results video, deterministic regeneration, assets, timings) the generic kit cannot make. |

## Installation and use

As a Claude Code plugin (this directory is a self-contained plugin with its own marketplace
manifest):

```bash
# From a clone of the repository
claude plugin marketplace add ./journals/computer-science/SIGGRAPH-Skills
claude plugin install siggraph-skills
```

Or use the files directly: each `skills/siggraph-*/SKILL.md` is a standalone instruction file whose
frontmatter `description` tells an agent when to trigger it. Typical invocations:

- "Is this a SIGGRAPH paper or should it go to Eurographics/CVPR?" → `siggraph-topic-selection`
- "Audit my draft against the SIGGRAPH technical-papers rules" → `siggraph-submission`
- "We have the reviews — draft the 1000-word rebuttal" → `siggraph-author-response`
- "Get this code ready for the Graphics Replicability Stamp" → `siggraph-artifact-evaluation`

## Pack structure

```text
SIGGRAPH-Skills/
├── .claude-plugin/               # plugin.json + marketplace.json (12 skills declared)
├── README.md                     # this file
├── README.zh-CN.md               # 中文说明
├── LICENSE                       # MIT
├── assets/cover.svg              # pack cover
├── skills/
│   └── siggraph-<topic>/SKILL.md # 12 skills, one directory each
└── resources/
    ├── README.md                 # resource guide + suggested route
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md            # adapter to shared reproducibility tooling
```

## Suggested use

1. **Before writing** — run `siggraph-topic-selection`; SIGGRAPH overlaps with vision and with the
   graphics symposia, so choosing venue, cycle, and length matters. Skim the exemplars library to see
   what decade-influential SIGGRAPH contributions look like.
2. **While building results** — keep `siggraph-experiments`, `siggraph-supplementary`, and
   `siggraph-reproducibility` beside the work; the results video and faithful baseline comparisons
   cannot be improvised in the final week.
3. **While writing** — `siggraph-writing-style` for the teaser and first-page arc against the worked
   example, `siggraph-related-work` for capability-delta positioning.
4. **Deadline weeks** — complete the submission form (authors lock) before its earlier deadline, get
   every co-author's conflicts and review commitment into Linklings, then run
   `siggraph-submission` end to end on the final PDF, video, and representative image.
5. **After submission** — `siggraph-review-process` to calibrate, `siggraph-author-response` for the
   rebuttal and any conditional-accept revision, then `siggraph-camera-ready` and
   `siggraph-artifact-evaluation` — or the routing table in `siggraph-topic-selection` if the paper
   goes to the next cycle.

## Cycle anchor facts (snapshots, not permanent rules)

- **SIGGRAPH 2027** (checked 2026-12-27): **Anaheim Convention Center, Aug 8-12, 2027**. Form **21 Jan
  2027**, paper **28 Jan 2027**, upload + conflicts + review commitment **29 Jan 2027** (all 22:00 UTC);
  rebuttal **8-15 Mar**, decisions **5 Apr**, revised paper **4 May**, final version **11 May**,
  publication **23 Jul 2027** as **TOG Vol. 46, Issue 4**. APC outside ACM Open: USD 500 member / 750
  non-member as stated in the call.
- **SIGGRAPH Asia 2027**: Tokyo, Nov 30 - Dec 3, 2027; Technical Papers call not published.
- SIGGRAPH 2026 (historical) was the **53rd** ACM SIGGRAPH conference: **Los Angeles Convention Center, July
  19-23, 2026**. Technical Papers submission form **15 Jan 2026**, paper **22 Jan 2026**, upload and
  conflicts **23 Jan 2026** (all 22:00 UTC); rebuttal **5-12 Mar 2026**; **1,177** submissions,
  **327** accepted (132 Journal, 195 Conference); published as
  **TOG Vol. 45, Issue 4**.
- SIGGRAPH Asia 2026 (historical): **Kuala Lumpur, Malaysia, Dec 1-4, 2026**; Technical Papers form **5 May
  2026**, full paper **12 May 2026**, upload 13 May 2026 (23:59 AoE); dual-track, 7 pages.
- SIGGRAPH 2027 review: single-round,
  **double-blind** with at least four full reviews, on a **6-point scale**, with a **≤ 1000-word text-only rebuttal**,
  a **Technical Papers Committee meeting**, and **conditional acceptance + second-stage**
  verification. Format: **acmart ≥ 2.21**; no page limit, **≤ 9 pages** for Conference acceptance.
  Portal: **Linklings**.

## Fact discipline

This pack separates three classes of statement, and the skills are written to keep them
distinguishable:

1. **Verified facts** — carry an edition, dates/budgets and trace to a numbered source in the source map
   (e.g., for SIGGRAPH 2027: the 9-page Conference line, the 1000-word rebuttal, the acmart ≥ 2.21
   requirement).
2. **Reported facts** — read only via secondary renderings and labeled as such (e.g., the SIGGRAPH 2025
   submission and acceptance figures).
3. **Unverifiable-at-check-time items** — explicitly marked 待核实 (now only whether the subsidised APC
   covers TOG papers in 2027).

If any statement presents class 2 or 3 material in class 1 voice, treat it as a bug and fix it
against the live official pages.

## Maintenance notes

- Every date and budget above is a **cycle snapshot**. SIGGRAPH runs **two conferences a year** and
  re-decides its structure per edition — verify which cycle, and its exact **UTC** cutoffs, before
  anything else.
- The conference is run by a rotating **Technical Papers Chair** and **Technical Papers Committee**,
  not a standing editor-in-chief — even though Journal Papers are TOG articles. Do not conflate
  the conference path with ACM TOG's rolling direct-submission stream (which has its own EiC).
- When adding exemplar papers, follow the verification recipe at the end of
  [`resources/exemplars/library.md`](resources/exemplars/library.md) — a familiar method name is not
  proof of a SIGGRAPH placement (many debuted at Eurographics, SGP, SCA, or UIST).

## License

MIT — see [`LICENSE`](LICENSE). 中文版说明见 [`README.zh-CN.md`](README.zh-CN.md)。
