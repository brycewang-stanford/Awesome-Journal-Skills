# AAMAS Skills

Twelve agent skills for papers targeting **AAMAS**, the International Conference on Autonomous
Agents and Multiagent Systems - the flagship venue of the International Foundation for
Autonomous Agents and Multiagent Systems (IFAAMAS). The pack focuses on the parts of an AAMAS
submission that matter most for *interaction* research: venue routing between AAMAS and the AI
conferences, OpenReview submission readiness, the 8-page-plus-references main track, the
double-blind rebuttal, IFAAMAS/open-access camera-ready, multiagent reproducibility, and the
distinctive AAMAS track menu (main, AAAI, JAAMAS, Blue Sky Ideas, Demo, Competitions).

Official basis checked on **2026-12-27**: AAMAS 2027 main-track Call for Papers, submission
instructions, author Q&A, Findings, reviewer and track pages, and OpenReview group (all read
directly); AAMAS 2026 pages (read in archive snapshots). The JAAMAS journal and the dblp
`conf/atal` index were last checked on 2026-07-09. See
[`resources/official-source-map.md`](resources/official-source-map.md) for the exact source map,
including how each page was read.

## What makes AAMAS different

AAMAS is not a general AI or machine-learning venue: **agents** must be the research object. Most
of its areas concern **agents interacting**: game-theoretic reasoning, multiagent reinforcement
learning, mechanism design and auctions, negotiation and argumentation, coordination and
teamwork, agent-based simulation, and social choice. The 2027 call also names **single-agent**
learning, planning and scheduling, and knowledge representation and reasoning. A single-agent
paper should say so rather than carry a multiagent label, and a general ML method that uses
agents only as a testbed goes elsewhere. The skills encode that routing (AAMAS vs AAAI / IJCAI /
NeurIPS / ICML) as a first-class decision.

Three structural facts shape everything in this pack, verified for the 2027 cycle unless marked:

- **Format.** Main-track papers are at most **8 pages plus any number of reference pages**; an
  appendix inside the PDF counts toward the 8. There are **no extended abstracts** in 2027: papers
  not selected for the Proceedings are considered for the archival **Findings of AAMAS 2027**
  unless the authors opt out. Blue Sky papers are at most 4 pages plus reference pages.
- **Review.** AAMAS is **double-blind** and runs on **OpenReview** under the `ifaamas.org`
  namespace, with a **rebuttal** window on preliminary reviews. Each submission must name a
  qualified author as **reciprocal reviewer** or declare an exemption. Papers are published
  open-access under CC-BY; in 2026 the reviews of accepted papers were also public.
- **Tracks.** Beyond the main track, AAMAS runs an **AAAI Fast Track** (from the AAAI main track,
  with the AAAI reviews and a response), a **JAAMAS Track** (oral slots for recently published JAAMAS
  journal articles), **Blue Sky Ideas**, **Demo**, and **Competitions** tracks - each with its
  own deadline and rules.

## Track map (AAMAS 2027, verify each cycle)

| Track | What it is for | Format signal | Verify |
| --- | --- | --- | --- |
| Main Technical Track | Original agents/multiagent research | 8 pp + refs; Proceedings or Findings | CFP + submission instructions |
| AAAI Fast Track | Redirecting AAAI main-track papers with no human rating below 5 | One PDF: original, reviews, revised paper in AAMAS format with changes highlighted, ≤2 pp response, relevance statement | AAAI Track CFP |
| JAAMAS Track | Presenting recent JAAMAS journal papers | 2026: 2-page extended abstract + 1 page of refs; no 2027 call posted as of 2026-12-28 | JAAMAS Track CFP |
| Blue Sky Ideas | Visionary, agenda-setting positions | ≤4 pp plus reference pages | Blue Sky CFP |
| Demo Track | Live/interactive agent systems | ≤4 pp in a fixed layout + video ≤5 min; not double-blind | Demo CFP |
| Competitions Track | Benchmarks and agent contests | Competition proposal | Competitions CFP |

## Skills

- `aamas-topic-selection` - decide whether a project is AAMAS-shaped (agents are the research
  object) or better routed to AAAI, IJCAI, NeurIPS, ICML, EC, or a journal such as JAAMAS.
- `aamas-submission` - audit OpenReview readiness, the 8-page-plus-references limit, the
  Findings option, the reciprocal-reviewer duty, double-blind anonymity, supplement zip, track fit, and desk-reject
  triggers.
- `aamas-author-response` - draft a focused, anonymous rebuttal to preliminary reviews without
  new results, identity leaks, or a revised-paper upload the process does not allow.
- `aamas-camera-ready` - prepare the IFAAMAS open-access camera-ready, de-anonymization,
  proceedings metadata, registration, and in-person presentation.
- `aamas-artifact-evaluation` - package multiagent code, environments, opponent/population
  sets, seeds, and logs as anonymous supplementary evidence or a public post-acceptance release.
- `aamas-reproducibility` - strengthen the evidence map for interaction claims: proofs,
  opponent sets, seeds, self-play protocols, compute, and uncertainty on strategic outcomes.
- `aamas-supplementary` - organize proofs, extended game definitions, extra multiagent
  experiments, and the anonymized artifact zip within the size cap.
- `aamas-review-process` - reason about OpenReview review, the rebuttal, area-chair
  discussion, possibly public reviews, and the mixed game-theory/MARL/systems reviewer pool.
- `aamas-writing-style` - revise for an interaction-first first page, named solution concepts,
  8-page compression, and double-blind wording.
- `aamas-related-work` - position against multiagent, game-theory, and RL literature across
  AAMAS, AAAI, IJCAI, NeurIPS, ICML, and EC, and handle concurrent and prior versions.
- `aamas-experiments` - audit self-play, population-based, and game-theoretic experiments,
  opponent choice, equilibrium/regret metrics, seeds, ablations, and claim-to-evidence fit.
- `aamas-workflow` - manage the calendar from venue fit through abstract, paper, supplement,
  rebuttal, decision, camera-ready, and presentation, with track-specific deadlines.

## Resources

- [`resources/official-source-map.md`](resources/official-source-map.md) - the verified fact
  anchor, with URLs, access dates, the access-method note, and the list of points
  the 2027 pages do not state.
- [`resources/external_tools.md`](resources/external_tools.md) - official IFAAMAS/AAMAS CFP,
  submission, OpenReview, JAAMAS, and proceedings links.
- [`resources/exemplars/library.md`](resources/exemplars/library.md) - five dblp-verified AAMAS
  papers across MARL, security games, negotiation, and multiagent learning, plus a
  sibling-venue omission list.
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md)
  - a fictional before-to-after AAMAS abstract/introduction rewrite.
- [`resources/code/README.md`](resources/code/README.md) - adapter to the shared ML-conference
  reproducibility kit for multiagent experiments.

## How to use

1. **Route first.** Run `aamas-topic-selection` to confirm the agent claim is real and whether it is
   multiagent or single-agent, then `aamas-writing-style` to get it onto the first page.
2. **Build the evidence.** Use `aamas-experiments` and `aamas-reproducibility` with the shared
   code kit to make self-play and game-theoretic results defensible.
3. **Submit clean.** Use `aamas-submission` and `aamas-supplementary` against the current CFP,
   then `aamas-review-process` and `aamas-author-response` for the rebuttal window.
4. **Finish.** Use `aamas-camera-ready` for the IFAAMAS open-access version, and
   `aamas-workflow` to keep every track deadline in view.

## Verified fact anchors (checked 2026-12-27)

These are anchors from the AAMAS 2027 and 2026 cycles, not permanent rules. Each is sourced in
[`resources/official-source-map.md`](resources/official-source-map.md); re-verify before any
deadline-sensitive use.

- AAMAS 2027 is the **26th** edition, **3-7 May 2027** at the JW Marriott Hotel, **Hanoi,
  Vietnam**. Main track (AoE): abstract **1 October 2026**, paper **8 October 2026**, rebuttal
  **20-24 November 2026**, notification **21 December 2026**, camera-ready **25 January 2027**.
- AAMAS 2027 track deadlines: Blue Sky paper **12 November 2026**, AAAI Fast Track
  **11 December 2026**, Demonstrations **27 December 2026**.
- AAMAS 2026 was the **25th** edition, held **May 25-29, 2026** at the Coral Beach Hotel &
  Resort, **Paphos, Cyprus**, under IFAAMAS.
- AAMAS 2026 main-track timetable: abstract **October 1, 2025**, paper **October 8, 2025**, rebuttal
  **November 21-25, 2025**, camera-ready **February 18, 2026** (all AoE).
- AAMAS 2026 track deadlines differed: **AAAI Track November 17, 2025**; **JAAMAS Track January 6, 2026**.
- Main-track papers: **at most 8 pages plus unlimited references** in both cycles; Blue Sky at most
  4 pages plus reference pages. In 2026, 2-page extended abstracts were an acceptance outcome, not
  a submission type; 2027 replaced them with Findings.
- Review is **double-blind** on **OpenReview** (`ifaamas.org/AAMAS/2027/Conference`).
- Supplementary material: a single zip, **not exceeding 25 MB** (both cycles).

## When AAMAS is the wrong home

The most common re-routes the `aamas-topic-selection` skill encodes:

- A **general ML method** that uses an agent environment only as a benchmark → NeurIPS or ICML.
- Broad **AI reasoning, planning, or knowledge representation** with no particular bearing on
  agents → AAAI or IJCAI.
- **Market design, auction theory, or equilibrium computation** with economics as the point →
  EC (Economics and Computation).
- Work needing **journal-length archival treatment** → the JAAMAS journal (or its AAMAS
  presentation track).

Apply the frozen-agent test: if the result survives with the other agents replaced by a static
environment, the claim is single-agent. AAMAS 2027 accepts single-agent learning, planning, and
reasoning papers, so either submit it as one in the matching area or choose another venue.

## Maintenance notes

- Reopen current-cycle official sources before any deadline-sensitive advice; AAMAS rotates
  hosts every year, and a past host's pages can disappear (cross-check archive snapshots, IFAAMAS,
  and OpenReview).
- As of 2026-12-27 the AAMAS 2027 main-track submission window has closed and no AAMAS 2028 call
  was found; treat 2027 rules as the latest published ones, not as 2028 rules.
- Page limits, the Findings option, rebuttal mechanics, supplement size caps, track
  deadlines, the proceedings template, registration, and presentation obligations can all
  change by cycle.
