# CVPR Skills

Twelve agent skills for papers targeting **CVPR — the IEEE/CVF Conference on Computer
Vision and Pattern Recognition**, computer vision's flagship venue and, by submission
volume, one of the largest peer-reviewed meetings in science. The pack covers the whole
arc of a CVPR campaign: deciding whether a project can survive a 16,000-submission
review machine, building benchmark-grade evidence, clearing the November triple
deadline on OpenReview (with the mandatory LLM Usage Statement), writing the one-page rebuttal, honoring author-side reviewer
duties, and landing the paper in CVF open access and IEEE Xplore.

Official basis **re-verified on 2026-12-27** against the live CVPR 2027 Call for
Papers, Author Guidelines, Dates page, Reviewer Guidelines and Registration page (direct
fetch). The original 2026-07-08 build read the CVPR 2026 pages, the Compute Reporting
Form pages, the `cvpr-org/author-kit` repository, CVF open-access indexes, and official
program/attendance announcements through search-engine renderings (direct fetches were
then blocked with HTTP 403); the full trail — including what the 2027 pages do not state yet —
is in [`resources/official-source-map.md`](resources/official-source-map.md).

**Cycle status:** the pack describes **CVPR 2027 (Seattle, June 20–24, 2027)**. Its
submission window closed November 16, 2026; reviews return January 25, 2027, the
rebuttal runs January 25 – February 1, and decisions land February 25, 2027. CVPR 2026
(Denver, June 3–7, 2026) is kept as the historical scale and program anchor.

## What makes CVPR unlike its siblings

Verified CVPR 2027 mechanics that drive the advice in these skills:

- **Figures count against the cap.** Eight pages *including figures and tables*, with
  free pages only for cited references and the mandatory LLM Usage Statement. Page
  budgeting is figure design.
- **Three deadlines a week apart.** Paper registration with complete OpenReview profiles
  and enrollment for every coauthor (Nov 10, 2026), paper (Nov 16), then the supplement
  (Nov 23). The first one is the silent killer.
- **Authorship is a reviewing contract.** All authors join the reviewer pool, at most 25
  submissions per author, at most one paper per author without an eligible reciprocal
  reviewer (new in 2027), and papers by highly irresponsible reviewers can be
  desk-rejected wholesale.
- **A mandatory LLM Usage Statement** (new in 2027): every paper states its LLM/AI use —
  or that none was used — after the main text; a missing statement is a desk reject, and
  conference-approved LLM tools process submissions during review with no opt-out.
  (The 2026 Compute Reporting Form is not mentioned in the 2027 guidelines.)
- **One page, no attachments.** The rebuttal is a single-page PDF on the official
  template; longer or reformatted responses are not read, and external links are
  banned there as everywhere in review.
- **arXiv is legal, links are not.** Preprinting is explicitly not an anonymity
  violation, but external links that expand content or subvert review are prohibited,
  and papers are media-embargoed until acceptance.
- **Scale as a fact of life.** 2026: 16,092 reviewed submissions, 4,090 acceptances
  (25.42%), ~25,149 reviewers, 909 area chairs, ~12,200 registrants. Publication is
  dual: CVF open access (free, watermarked accepted version) plus IEEE Xplore (version
  of record), with a separate Findings Track proceedings in 2027. No APC; no standing
  editor — chairs rotate each edition.

## Skills

| Skill | What it does |
| --- | --- |
| [`cvpr-topic-selection`](skills/cvpr-topic-selection/SKILL.md) | Test whether the contribution is a claim about visual data/computation, and route between CVPR, ICCV/ECCV, WACV, 3DV, NeurIPS, SIGGRAPH, and journals. |
| [`cvpr-workflow`](skills/cvpr-workflow/SKILL.md) | Run the campaign calendar from September scope-freeze through the November triple deadline, January rebuttal week, February decisions, and June conference. |
| [`cvpr-writing-style`](skills/cvpr-writing-style/SKILL.md) | Write for the two-pass reviewer: teaser figure, self-contained captions, eight inclusive pages, scoped claims, and responsibility for tool-assisted text. |
| [`cvpr-related-work`](skills/cvpr-related-work/SKILL.md) | Cover the five literature shelves, handle arXiv-speed concurrency, keep self-citations double-blind, and verify that cited "CVPR papers" are CVPR papers. |
| [`cvpr-experiments`](skills/cvpr-experiments/SKILL.md) | Design evidence for the four implicit review questions — works, why, when it fails, what it costs — with matched-baseline fairness and CRF-aligned efficiency reporting. |
| [`cvpr-reproducibility`](skills/cvpr-reproducibility/SKILL.md) | Maintain the recipe ledger, benchmark/split hygiene, seed-honesty at vision compute scale, and CRF consistency. |
| [`cvpr-supplementary`](skills/cvpr-supplementary/SKILL.md) | Split content between the 8-page body and the week-later supplement; package videos as evidence under the no-links rule. |
| [`cvpr-artifact-evaluation`](skills/cvpr-artifact-evaluation/SKILL.md) | Build the sealed anonymous review artifact and the public release, including the dataset-by-camera-ready obligation and license decisions. |
| [`cvpr-submission`](skills/cvpr-submission/SKILL.md) | Final OpenReview audit: profiles, quotas, page cap, LLM Usage Statement, anonymity/link sweep, dual-submission attestation, desk-reject triage, 72-hour sequence. |
| [`cvpr-review-process`](skills/cvpr-review-process/SKILL.md) | Model the 16k-scale pipeline — enrollment, conference-approved LLM tools and the external-LLM ban, discussion, decision tiers (oral/highlight/poster) — and where author leverage exists. |
| [`cvpr-author-response`](skills/cvpr-author-response/SKILL.md) | Triage multiple reviews into one skimmable page for the AC: factual kills first, mini-tables, calibrated concessions. |
| [`cvpr-camera-ready`](skills/cvpr-camera-ready/SKILL.md) | Deliver the version of record: de-anonymization, live links, dataset release, CVF/IEEE dual publication, tier-specific presentation prep. |

## Resources

| Path | Contents |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Ten CVPR 2027-cycle and fourteen CVPR 2026 official sources with access dates, verified 2027 and 2026 facts, the access-method disclosure, the list of items not stated yet, and the machine-readable rules block. |
| [`resources/external_tools.md`](resources/external_tools.md) | Live official surfaces plus five author-side verification passes. |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | Five metadata-verified CVPR papers across contribution types (ResNet, YOLO, PointNet, ImageNet, Latent Diffusion), plus a do-not-misattribute guard list. |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional tracking paper's first page rebuilt for the flip-then-read reviewer, before → after. |
| [`resources/code/README.md`](resources/code/README.md) | Adapter to the shared ML-conference reproducibility kit, plus CVPR-only checks (CRF consistency, video metadata, link ban). |

## Installation and use

As a Claude Code plugin (this directory is a self-contained plugin with its own
marketplace manifest):

```bash
# From a clone of the repository
claude plugin marketplace add ./journals/computer-science/CVPR-Skills
claude plugin install cvpr-skills
```

Or use the files directly: each `skills/cvpr-*/SKILL.md` is a standalone instruction
file whose frontmatter `description` tells an agent when to fire. Typical invocations:

- "Is this a CVPR paper or should it go to WACV?" → `cvpr-topic-selection`
- "Audit my draft against the CVPR page and anonymity rules" → `cvpr-submission`
- "Reviews are out — plan the one-page rebuttal" → `cvpr-author-response`
- "What must be public by camera-ready?" → `cvpr-camera-ready`

## Pack structure

```text
CVPR-Skills/
├── .claude-plugin/           # plugin.json + marketplace.json (12 skills declared)
├── README.md                 # this file
├── README.zh-CN.md           # 中文说明
├── LICENSE                   # MIT
├── assets/cover.svg          # pack cover
├── skills/
│   └── cvpr-<topic>/SKILL.md # 12 skills, one directory each
└── resources/
    ├── README.md             # resource guide + suggested route
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md        # adapter to the shared repro kit
```

## CVPR 2027 cycle facts (re-verified 2026-12-27)

- CVPR 2027: June 20–24, 2027, Seattle (workshops/tutorials June 20–21; main conference
  June 22–24).
- Deadlines: paper registration + profiles/enrollment Nov 10, 2026 · paper Nov 16 (AoE,
  fixed) · supplement Nov 23 · reviews to authors Jan 25, 2027 · rebuttal Jan 25 – Feb 1 ·
  decisions Feb 25, 2027.
- Format: 8 pages including figures/tables + references and LLM Usage Statement
  overflow; CVPR 2027 author kit with the one-page rebuttal template.
- Registration: every paper needs an AUTHOR registration; one covers up to three papers;
  virtual registrations do not cover a paper
  (https://cvpr.thecvf.com/Conferences/2027/Pricing2).
- Chairs: General Chairs Deva Ramanan and Arun Ross; Program Chairs Alexander Berg,
  Liangliang Cao, Vicky Kalogeiton, Nicu Sebe, Humphrey Shi, Angela Yao.

## 2026-cycle anchor facts (historical snapshot, not permanent rules)

- CVPR 2026: June 3–7, 2026, Colorado Convention Center, Denver (workshops/tutorials
  June 3–4; main conference and expo June 5–7).
- Deadlines: abstract + profiles Nov 6, 2025 · paper + CRF Nov 13 (AoE, fixed) ·
  supplement Nov 20 · reviews to authors Jan 22, 2026 · rebuttal through Jan 29 ·
  discussion Jan 30 – Feb 5 · decisions Feb 20, 2026.
- Format: 8 pages including figures/tables + references-only overflow; official
  author kit at `github.com/cvpr-org/author-kit`; one-page rebuttal template included.
- Scale: 16,092 reviewed submissions; 4,090 accepted (25.42%); ~25,149 reviewers from
  97 countries; 909 ACs; 44,011 authors; ~12,200 registrants. Program trackers report
  141 orals and 578 highlights (treat tier counts as reported).
- Publication: CVF open access + IEEE Xplore; no author-side fee.

## Fact discipline

Three classes of statement are kept distinguishable throughout the pack:

1. **Verified facts** — trace to a numbered source in the source map (e.g., the
   8-page inclusive cap, the Nov 16, 2026 deadline, the LLM Usage Statement; for 2026,
   the CRF's mandatory sections).
2. **Reported facts** — consistent secondary sources, labeled as such (e.g., 2026 oral
   and highlight counts, a 2026 chair name from a university news item).
3. **Items the official pages do not state** — said plainly, with the date the page was
   read (e.g., on 2026-12-27: a supplementary size cap, the camera-ready forms and
   deadline, detailed Findings Track guidelines).

If a skill states class-2/3 material as class 1, treat it as a bug and fix it against
the live official pages.

## Maintenance notes

- Every date, cap, and enforcement rule here is a **CVPR 2027 snapshot** (2026 values
  are labelled history). CVPR policies are rewritten annually by rotating Program
  Chairs — reopen `cvpr.thecvf.com` for the current cycle before deadline-sensitive
  advice.
- The Compute Reporting Form was a 2026 novelty and is absent from the 2027 guidelines;
  the LLM Usage Statement and reciprocal-reviewer quota are the 2027 novelties — assume
  each evolves rather than persists unchanged.
- Reviewer-duty enforcement, LLM policies, and the media embargo hardened recently and
  may harden further; check both Author and Reviewer Guidelines each cycle.
- When adding exemplars, follow the verification recipe at the bottom of
  [`resources/exemplars/library.md`](resources/exemplars/library.md) — famous vision
  papers frequently belong to ICCV/ECCV/ICLR, not CVPR.

## License

MIT — see [`LICENSE`](LICENSE). 中文版说明见 [`README.zh-CN.md`](README.zh-CN.md)。
