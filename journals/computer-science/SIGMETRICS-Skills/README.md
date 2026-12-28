# ACM SIGMETRICS Skills

Twelve agent skills for papers targeting **ACM SIGMETRICS — the ACM SIGMETRICS International
Conference on Measurement and Modeling of Computer Systems**, the flagship for computer-systems
**performance measurement, modeling, and evaluation**. The pack covers the full arc of a SIGMETRICS
campaign: deciding whether a project is SIGMETRICS-shaped or belongs at IMC, SIGCOMM/NSDI/OSDI, a
learning venue, or a performance journal; building evidence that pairs a **proven bound** with
**validation and measurement**; packaging the double-anonymous `acmsmall` submission across the
**three rolling deadlines**; navigating the **hybrid conference-journal review** with its
**Resubmit** outcome and mandatory shepherding in **POMACS**; and delivering the POMACS
camera-ready plus the artifacts you declared at submission.

Official basis re-read on **2026-12-27** by direct fetch: the SIGMETRICS 2027 and 2026 calls, the
2027 organization page, the three SIGMETRICS 2027 HotCRP sites, and the SIGMETRICS awards page.
`dl.acm.org` and `acm.org` still refuse automated fetches (403), so POMACS-journal and ACM badging
facts keep their 2026-07-09 date. **The next open deadline is SIGMETRICS 2027 winter: abstract 4
January 2027, paper 11 January 2027 (AoE).** The full trail, including what is still unverified, is in
[`resources/official-source-map.md`](resources/official-source-map.md).

> Acronym-collision warning: SIGMETRICS is **not** IMC (ACM Internet Measurement Conference, pure
> network measurement), **not** SIGCOMM/NSDI (networking systems), and **not** SIGMOD (databases).
> No fact in this pack derives from those.

## What makes SIGMETRICS different from its siblings

These venue mechanics, verified for the 2026/2027 cycles, drive most of the advice in the skills —
and most of the mistakes made by authors arriving from IMC, from a systems venue, or from a pure
learning venue:

- **Papers are journal articles on a rolling schedule.** SIGMETRICS research papers publish in
  **POMACS (Proceedings of the ACM on Measurement and Analysis of Computing Systems)**, an
  open-access ACM journal, submitted through **three deadlines a year — summer, fall, winter**. There
  is no single annual deadline; you choose the cycle whose POMACS timing fits.
- **A hybrid conference-journal review with a Resubmit outcome.** First decisions are **Accept with
  Shepherding**, **Resubmit** (near the bar but needing a major revision: the 12-month ban is waived
  and a revision may go to one of the **next three** deadlines, where it is **treated as a new
  submission and may get different reviewers**), or **Reject** (no SIGMETRICS resubmission for 12
  months). It is not a journal R&R with the same referees.
- **Obligations at submission (2027).** Nominate a **senior co-author as a reviewer** (new for
  Fall/Winter, with exemptions), disclose AI/LLM use in the **Methods section**, declare what data and
  code you will release, and attest to ethical compliance.
- **A rigor culture: proofs of performance bounds.** SIGMETRICS papers carry **theorems** — a
  tail-latency bound, a stability condition, a regret rate — validated numerically or empirically.
  Reviewers check proofs and assumptions, not just plots. This is unlike the pure-measurement IMC or
  the systems-building SIGCOMM/NSDI.
- **A theory + measurement + learning + systems blend.** The five tracks — **Theory**, **Measurement &
  Applied Modeling**, **Learning**, **Systems**, and the **Operational Systems Track** — reflect a community that
  prizes stochastic modeling *and* real measurement, often in one paper.
- **The ACM `acmsmall` journal template.** SIGMETRICS 2027 allows **up to 20 pages** of technical
  content (single-column, including tables and figures) **plus unlimited references and an appendix of
  unconstrained length** that may only justify technical correctness — not a
  two-column conference box.
- **Double-anonymous review, with one exception.** Anonymity is expected throughout, except in the
  **Operational Systems Track**, which may reveal the deploying organization or the deployed system.
- **Reproducibility by default.** A seeded simulator that regenerates the figures and matches the
  analysis and pinned measurement provenance are the community's expectations. The call requires a
  release declaration at submission; it describes no artifact track or badges.

## Skills

| Skill | What it does |
| --- | --- |
| [`sigmetrics-topic-selection`](skills/sigmetrics-topic-selection/SKILL.md) | Route between SIGMETRICS and its neighbors (IMC, SIGCOMM/NSDI/OSDI, NeurIPS/ICML, Performance Evaluation/TON/QUESTA) using the rigor test and pick the right track. |
| [`sigmetrics-workflow`](skills/sigmetrics-workflow/SKILL.md) | Plan across the three rolling deadlines, through registration, shepherding, the Resubmit outcome, POMACS publication, and presentation. |
| [`sigmetrics-writing-style`](skills/sigmetrics-writing-style/SKILL.md) | Build the performance-evaluation skeleton: contribution on the first page, stated assumptions, theorems paired with validation, 20-page discipline. |
| [`sigmetrics-related-work`](skills/sigmetrics-related-work/SKILL.md) | Cover the performance-evaluation lanes, write delta-first positioning (tighter bound / weaker assumption / newer data), keep self-citations anonymous. |
| [`sigmetrics-experiments`](skills/sigmetrics-experiments/SKILL.md) | Match evidence to claim: proofs, analysis-vs-simulation agreement, real traces, fair baselines, confidence intervals, learning guarantees, measurement provenance. |
| [`sigmetrics-reproducibility`](skills/sigmetrics-reproducibility/SKILL.md) | Treat proofs and seeded simulators as artifacts: regenerate figures, match the analysis, pin trace provenance, state the reproducibility level honestly. |
| [`sigmetrics-supplementary`](skills/sigmetrics-supplementary/SKILL.md) | Split content by decision-criticality — theorem statements, assumptions, and headline validation stay in the body; full proofs to an appendix. |
| [`sigmetrics-submission`](skills/sigmetrics-submission/SKILL.md) | Final HotCRP audit: choose the deadline, register the abstract + track, acmsmall page budget, required declarations, double-anonymity sweep, desk-risk triage. |
| [`sigmetrics-review-process`](skills/sigmetrics-review-process/SKILL.md) | Model the pipeline — double-anonymous, three outcomes, resubmission to one of the next three deadlines, the 12-month bar — and where author leverage exists. |
| [`sigmetrics-author-response`](skills/sigmetrics-author-response/SKILL.md) | Act on a Resubmit decision: close every reviewer concern in the paper itself, for reviewers who may be new to it. |
| [`sigmetrics-artifact-evaluation`](skills/sigmetrics-artifact-evaluation/SKILL.md) | Package artifacts to the ACM badge standard and meet the release declaration — where a figure must regenerate and match the analysis. |
| [`sigmetrics-camera-ready`](skills/sigmetrics-camera-ready/SKILL.md) | De-anonymize, incorporate the shepherd's required changes, complete POMACS metadata, permanentize artifacts, pass ACM production checks. |

## Resources

| Path | Contents |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Numbered sources with URLs and access dates; verified 2027/2026 facts; the access-method note; what is still unverified; the machine-readable rules block. |
| [`resources/external_tools.md`](resources/external_tools.md) | Live official surfaces (per-deadline HotCRP, POMACS, ACM badging) plus cross-check sources for when the gateway blocks a direct fetch. |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | Four archival-verified SIGMETRICS papers across the venue's three cultures — queueing theory, measurement, learning-with-guarantees — with self-check questions. |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional scheduling study's abstract and introduction rebuilt to the SIGMETRICS arc (theorem + validation), before → after. |
| [`resources/code/README.md`](resources/code/README.md) | Adapter to the shared replication-package tooling, plus the SIGMETRICS-specific checks the generic kit cannot make. |

## Installation and use

As a Claude Code plugin (this directory is a self-contained plugin with its own marketplace
manifest):

```bash
# From a clone of the repository
claude plugin marketplace add ./journals/computer-science/SIGMETRICS-Skills
claude plugin install sigmetrics-skills
```

Or use the files directly: each `skills/sigmetrics-*/SKILL.md` is a standalone instruction file
whose frontmatter `description` tells an agent when to trigger it. Typical invocations:

- "Is this a SIGMETRICS paper or should it go to IMC/NSDI?" → `sigmetrics-topic-selection`
- "Which rolling deadline should we target, and audit my draft" → `sigmetrics-submission`
- "We got a Resubmit decision — plan the revision" → `sigmetrics-author-response`
- "Get this simulator/artifact ready for the ACM badges" → `sigmetrics-artifact-evaluation`

## Pack structure

```text
SIGMETRICS-Skills/
├── .claude-plugin/                  # plugin.json + marketplace.json (12 skills declared)
├── README.md                        # this file
├── README.zh-CN.md                  # 中文说明
├── LICENSE                          # MIT
├── assets/cover.svg                 # pack cover
├── skills/
│   └── sigmetrics-<topic>/SKILL.md  # 12 skills, one directory each
└── resources/
    ├── README.md                    # resource guide + suggested route
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md               # adapter to shared package tooling
```

## Suggested use

1. **Before writing** — run `sigmetrics-topic-selection`; the rigor gate (is there a theorem, a
   validated model, or a principled measurement?) and the track choice decide the reviewer pool.
   Skim the exemplars to see what durable SIGMETRICS contributions look like.
2. **While building evidence** — keep `sigmetrics-experiments` and `sigmetrics-reproducibility`
   beside the study; assumptions stated at design time and seeds logged at run time cannot be
   retrofitted.
3. **While writing** — `sigmetrics-writing-style` for the body against the worked example,
   `sigmetrics-supplementary` for the body/appendix/artifact split, `sigmetrics-related-work` for
   delta-first positioning.
4. **Deadline weeks** — register the abstract and track before the earlier cutoff, then
   `sigmetrics-submission` end to end on the final PDF and artifact.
5. **After submission** — `sigmetrics-review-process` to calibrate, `sigmetrics-author-response` for
   a Resubmit decision, then `sigmetrics-artifact-evaluation` and `sigmetrics-camera-ready` — or
   the routing table in `sigmetrics-topic-selection` if the decision goes the other way.

## 2026/2027-cycle anchor facts (historical snapshot, not permanent rules)

- SIGMETRICS 2026 was held at the University of Michigan, Ann Arbor, USA (Michigan Union),
  **June 8-12, 2026**. Three deadlines: Summer (paper Jul 29, 2025), Fall (paper Oct 14, 2025),
  Winter (paper Jan 13, 2026), all 23:59 AoE.
- SIGMETRICS 2027 is in **Atlanta, Georgia, USA, June 7-10, 2027**, as part of ACM **FCRC**. Summer
  (paper Jul 10, 2026) and Fall (paper Oct 9, 2026) are closed; **Winter is next: abstract Jan 4,
  paper Jan 11, notification Mar 10, 2027**. No SIGMETRICS 2028 call is published.
- Publication: **POMACS**, open access; an **APC of US$500 (ACM/SIG members) or US$750 (non-members)**
  applies in 2027 unless covered by an ACM Open institution or waived. Review: **double-anonymous**,
  hybrid conference-journal. Decisions: Accept with Shepherding / **Resubmit** / Reject. Template: ACM
  **acmsmall**, ≤20 pages technical content + unlimited references + correctness-only appendix.

## Fact discipline

This pack separates three classes of statement, and the skills are written to keep them
distinguishable:

1. **Verified 2026/2027 facts** — carry dates/budgets and trace to a numbered source in the source
   map (e.g., the three rolling deadlines, the 20-page acmsmall budget, the Resubmit rule).
2. **Reported facts** — read only via secondary renderings and labeled as such (e.g.,
   historical acceptance-rate figures).
3. **Unverifiable-at-check-time items** — explicitly marked "not published" (e.g.,
   any SIGMETRICS 2028 date, SIGMETRICS 2027 acceptance figures).

If any statement presents class 2 or 3 material in class 1 voice, treat it as a bug and fix it
against the live official pages.

## Maintenance notes

- Every date and budget above is a **cycle snapshot**. SIGMETRICS re-decides its three deadline
  dates, page budget, track list, and any artifact track per edition — verify them before anything
  else each cycle.
- SIGMETRICS has **rotating per-edition General and Program Chairs**; POMACS is open access and may
  charge an APC (re-check the yearly rate). Treat continuity assumptions about people as errors even though the *publication* is a
  journal.
- When adding exemplar papers, follow the verification recipe at the end of
  [`resources/exemplars/library.md`](resources/exemplars/library.md) — a familiar
  performance-evaluation tool name is not proof of a SIGMETRICS placement (it may be IMC, SIGCOMM,
  NSDI, or NeurIPS).

## License

MIT — see [`LICENSE`](LICENSE). 中文版说明见 [`README.zh-CN.md`](README.zh-CN.md)。
