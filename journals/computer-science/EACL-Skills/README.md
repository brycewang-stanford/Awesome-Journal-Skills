# EACL Skills

Twelve agent skills for papers aimed at the **Conference of the European
Chapter of the Association for Computational Linguistics (EACL)** — the
*ACL-family meeting that carries the community's European identity, held in
and around Europe and the Mediterranean (Athens 2027, Rabat 2026, St. Julian's
2024, Dubrovnik 2023) and traditionally the first *ACL conference of the
calendar year, in early spring.

Like its siblings, EACL runs no submission portal of its own. Papers are
reviewed inside **ACL Rolling Review (ARR)** on OpenReview, then **committed**
to an EACL edition, whose senior area chairs and program chairs sort each
commitment into the main conference, **Findings of ACL: EACL**, or reject.
Every deadline-shaped skill here reasons in that two-step rhythm — ARR cycle
first, EACL commitment second — never in a single "conference deadline."

Official basis checked on **2026-07-09**: the EACL 2027 call for papers
(20th Conference, Athens, Greece, March 9-14, 2027), the ARR CFP and cycle
calendar and Responsible NLP checklist at aclrollingreview.org, the ARR
OpenReview groups, the ACL Anthology's EACL and Findings volumes, and the ACL
Member Portal announcements. At build time the verification gateway blocked
direct fetches of `2027.eacl.org`, `aclrollingreview.org`, and `dblp.org`, so
those pages were read through search-engine renderings of exact official URLs
and cross-checked against the ACL Anthology and the ACL Member Portal; on
2026-12-27 the EACL 2027 and ARR pages were re-read by direct fetch. The full
source trail, access methods, and what the official pages leave unstated are in
[`resources/official-source-map.md`](resources/official-source-map.md).

## What makes an EACL submission different

- **The European Chapter, not the flagship.** EACL is the ACL's European
  regional meeting, sibling to NAACL (Americas) and AACL (Asia-Pacific) and to
  the flagship ACL. It is the natural home for European and neighbouring-region
  language technology, multilingual and lower-resourced-language work, and a
  strong European reviewing community — but scientific scope is all of CL/NLP,
  not a European-topics-only track.
- **Irregular cadence.** EACL does not run every year and its slot moves; there
  was a gap before 2021, then editions in 2023, 2024, and 2026, and the next is
  2027. Never assume an annual EACL — confirm whether an edition exists before
  planning around it.
- **A last eligible ARR cycle, no later fallback.** EACL 2027 required papers to
  enter ARR at latest by the **August 3, 2026 cycle**, so a new paper that
  missed it lost the edition. Papers with reviews and a meta-review from an
  **earlier** ARR cycle could still commit. Timing is the single
  highest-leverage decision in this pack.
- **Paper registration is a deadline of its own.** Main-conference papers for
  EACL 2027 must be registered by **January 11, 2027 (AoE)** or they are removed
  from the program and proceedings.
- **The Limitations section is mandatory** and sits outside the 8-page (long)
  or 4-page (short) content budget, together with unlimited references and
  appendices. Its absence is a desk-reject trigger.
- **The Responsible NLP checklist is part of review.** It is filed at ARR
  submission and misleading answers are desk-rejection grounds; an honest
  Limitations section is explicitly protected, not penalized.
- **Two archival tiers.** Findings of ACL: EACL is a real, Anthology-published
  outcome decided on committed papers together with the main track. The EACL
  2027 call does not mention Findings, but the chairs sorted every valid committed
  paper into Main, Findings or Reject; no page read mentions an opt-in.
- **Open access, but presenting costs money.** Accepted papers land in the ACL
  Anthology under CC BY 4.0 (post-2016 material) with no publication charge. A
  presented EACL 2027 paper needs a conference registration plus a paper
  presentation fee (US$200 in person or US$100 virtual for 1-2 papers); a
  Findings paper that is not presented is exempt.

## Skills

- `eacl-submission` - audit an ARR upload aimed at EACL: content-page budgets,
  the mandatory Limitations section, Responsible NLP checklist, anonymization,
  preprint and resubmission declarations, dual-submission rules, and the
  last-eligible-cycle timing trap.
- `eacl-author-response` - work the in-cycle rebuttal window: triage reviews,
  address the action editor, answer common NLP-reviewer objections, flag
  deficient reviews, and decide respond-now versus revise-for-a-later-venue.
- `eacl-camera-ready` - spend the extra content page, de-anonymize, disclose AI
  assistance, satisfy the meta-review, and ship clean ACL Anthology metadata
  for an EACL or Findings: EACL record.
- `eacl-artifact-evaluation` - package code, data, prompts, model outputs, and
  annotation materials as anonymized OpenReview supplements aligned with the
  checklist, then plan the public post-acceptance release.
- `eacl-reproducibility` - run the Responsible NLP checklist as a claims audit:
  hyperparameters, compute, prompt and decoding disclosure, contamination
  stance, variance reporting, and checklist-to-paper consistency.
- `eacl-supplementary` - split body, Limitations, appendices, and archive so no
  decision-critical content hides where EACL reviewers are not obliged to read.
- `eacl-review-process` - model the ARR-to-EACL pipeline: reviewers, action
  editor, meta-review, commitment, the venue-side decision, ethics escalation,
  and when to route a package to a sibling meeting.
- `eacl-writing-style` - revise for task-first framing, page-one examples,
  scoped LLM-era claims, quantified error analysis, an anonymity-safe voice,
  and 8/4-page compression.
- `eacl-related-work` - position against fast-moving NLP literature:
  Anthology-first citation, Findings attribution, concurrent preprints, and
  freshness sweeps across recent *ACL rounds and European venues.
- `eacl-experiments` - design the evidence: tuned LLM baselines, multilingual
  breadth matched to claims, significance and variance floors, human-eval
  agreement, contamination controls, ablations, and error taxonomies.
- `eacl-workflow` - run the ARR-and-commit calendar: last eligible cycle,
  backward planning, the rebuttal window, the commitment decision, paper
  registration, and camera-ready through Anthology publication.
- `eacl-topic-selection` - route between EACL, ACL, EMNLP, NAACL, AACL, TACL,
  Computational Linguistics, LREC/COLING, COLM, and ML venues; choose long
  versus short; weigh the Findings scenario and the last-cycle constraint.

## Resources

| Path | Contents |
| --- | --- |
| `resources/official-source-map.md` | Verified sources with URLs, access dates, the gateway access-method note, and unstated items |
| `resources/external_tools.md` | Official ARR/OpenReview/EACL/Anthology surfaces plus stage-by-stage author checks |
| `resources/exemplars/library.md` | Five verified EACL main/Findings exemplars by contribution type, with sibling-venue guards |
| `resources/worked-examples/01-introduction.md` | Fictional before/after abstract + introduction in EACL house style |
| `resources/code/README.md` | Pointer to the shared ML-conference reproducibility kit |

## Using the pack

Typical sequence for a new project: `eacl-topic-selection` →
`eacl-experiments` (design phase) → `eacl-writing-style` + the worked example →
`eacl-related-work` → `eacl-reproducibility` + `eacl-artifact-evaluation` →
`eacl-supplementary` → `eacl-submission` before the last eligible ARR deadline →
`eacl-author-response` in the rebuttal window → `eacl-review-process` +
`eacl-workflow` at the commitment decision → `eacl-camera-ready` after
acceptance.

Install as a Claude Code plugin from this directory (marketplace manifest in
`.claude-plugin/`), or load individual `skills/*/SKILL.md` files as needed.

## Verified facts snapshot (re-verified 2026-12-27)

| Fact | Value | Source |
| --- | --- | --- |
| Next edition | EACL 2027, 20th Conference of the European Chapter | 2027.eacl.org |
| Dates / place | March 9-14, 2027, Athens, Greece (in-person and virtual presentation) | 2027.eacl.org |
| Reviewing | ACL Rolling Review on OpenReview; EACL commits | EACL 2027 CFP + aclrollingreview.org |
| Eligible ARR cycles | August 3, 2026 at latest; earlier cycles with full reviews could commit | EACL 2027 CFP |
| Commitment deadline | October 11, 2026 (AoE; past) | EACL 2027 CFP |
| Notification / camera-ready | November 12 / November 26, 2026 (past) | EACL 2027 CFP |
| Paper registration | main conference January 11, 2027; workshops February 8, 2027 (AoE) | EACL 2027 registration page |
| Page budgets | long 8, short 4; +1 at camera-ready; refs/appendices unlimited | ARR CFP + EACL 2027 CFP |
| Mandatory section | Limitations (uncounted; desk reject if absent) | ARR CFP |
| Checklist | Responsible NLP checklist | aclrollingreview.org/responsibleNLPresearch |
| Anonymity | anonymized submissions; no anonymity period in ARR from February 15, 2024 | ARR CFP |
| Acceptance tiers | main conference; Findings of ACL: EACL (archival) | ACL Anthology |
| Proceedings | ACL Anthology, open access, CC BY 4.0 (post-2016) | aclanthology.org |
| Prior edition | EACL 2026, 19th, Rabat, Morocco, March 24-29, 2026 | aclanthology.org/2026.eacl-long |

## FAQ

**Is this pack a substitute for the official calls?** No. It encodes the
verified 2027 state plus stable ARR mechanics; every deadline-sensitive fact
must be re-checked against the live ARR and EACL pages, which win conflicts.

**Why the fixation on one cycle?** Because August 2026 was the last ARR cycle
EACL 2027 accepted, the usual *ACL "just resubmit next cycle" fallback did not
exist for a new paper. The pack treats the last eligible cycle as a hard,
unrepeatable gate. Papers with complete reviews from an earlier ARR cycle had a
second route: committing directly.

**My EACL paper was rejected. What now?** The ARR venue table (checked
2026-12-27) lists ACL 2027 as the only upcoming venue still open to a new ARR
submission: January 4, 2027, commitment March 15, 2027 (both AoE). ACL 2027 also
accepts commitments of papers fully reviewed in an earlier ARR cycle. ARR's rules changed in
October 2026 (service contributor, submission caps, ORCID); see
`eacl-submission`.

**Does the pack cover ACL, EMNLP, or NAACL?** The ARR machinery is shared
across the *ACL family, so much pipeline reasoning transfers, but the
calibration, dates, cadence, and regional identity here are EACL's. Use a
sibling pack for a sibling venue when one exists.

**Is EACL only for European-language work?** No. EACL welcomes all of CL/NLP.
Its European identity shapes the community and location, and it is a natural
home for multilingual and lower-resourced-language research, but topical scope
is not restricted by region.

**What if the source map says a fact is "not stated"?** The official page was read on
the given date and is silent. Treat the fact as unknown and ask the program chairs;
the source map lists exactly which facts these are.

## Maintenance notes

- EACL cadence and calendar slot move between editions; never project the 2027
  timing forward. Reopen the target edition's site and aclrollingreview.org/dates
  before any deadline-sensitive advice.
- EACL 2027 facts here (dates, eligible cycles, commitment window, registration fees) are
  current-cycle anchors, not standing rules; the official pages win any conflict.
- Checklist wording, preprint incentives, page policies, review forms, and
  Findings presentation options are all cycle-volatile.
- When adding exemplars, verify the Anthology venue line names an EACL edition
  specifically — the Anthology hosts every sibling venue too, and the shared
  `E`/`eacl` identifiers are easy to confuse.

## License

MIT (see `LICENSE`). This pack is community documentation and is not affiliated
with or endorsed by the ACL or the European Chapter of the ACL.
