# ACM CCS Skills

Twelve agent skills for papers targeting **ACM CCS — the ACM Conference on Computer and
Communications Security**, SIGSAC's flagship venue and one of the "big four" of computer
security alongside IEEE S&P, USENIX Security, and NDSS. The pack covers the full arc of a CCS
cycle: deciding whether the security contribution belongs at CCS, building adversary-proof
evidence, packaging the anonymized HotCRP submission, clearing the ethics and disclosure bar,
surviving the two-cycle review and rebuttal, and delivering the ACM camera-ready plus optional
artifact evaluation.

Official basis first checked on 2026-07-08 and **re-verified 2026-12-27** by direct fetch of the
**CCS 2027** Call for Papers, home page, news log, organizing committee and HotCRP site. The pack now
describes **CCS 2027 (Atlanta, USA, October 11-15, 2027)**; first-cycle abstracts are due
**January 11, 2027** and full papers **January 15, 2027** (11:59 PM AoE). CCS 2026 (The Hague,
November 15-19, 2026) has met and is kept as labelled history. The site's news log still calls the
posted call a draft to be finalized, so reopen it before each deadline. The full trail, including
what the organizers have not yet published, is in
[`resources/official-source-map.md`](resources/official-source-map.md).

## What makes CCS different from its siblings

These venue mechanics, verified for CCS 2027, drive most of the advice in the skills —
and most of the mistakes made by authors arriving from another security venue or from ML/theory
conferences:

- **Two review cycles, one conference.** CCS runs a first and a second cycle each year on HotCRP. A
  paper enters one cycle; work rejected in the first cycle **cannot be resubmitted the same
  year**. Cycle choice is a strategic decision, not a formality.
- **Abstract registration is mandatory and comes first.** Title, abstract, author
  list, affiliations, and track are due at the abstract deadline and then frozen; every author's
  ORCID iD is due by then too. In the first CCS 2027 cycle that is only **4 days** before the full paper (7 days in the
  second).
- **A hard 12-page ACM `sigconf` body.** Twelve pages in the unaltered two-column ACM template,
  excluding bibliography and well-marked appendices. Whitespace or margin tampering is a
  desk-reject trigger. The final version of an accepted paper is capped at **15 pages in total**
  (CCS 2027), bibliography and appendices included.
- **R0 triage is new in 2027.** Track chairs reject clearly immature papers shortly after the
  full-paper deadline, so contribution, evaluation, and readability must be evident at once.
- **Anonymized submission with third-person self-citation.** Papers not properly anonymized are
  desk-rejected without review.
- **An "Open Science" appendix is mandatory** (2027): after the body and bibliography, list
  every artifact needed to evaluate the paper and how to reach it, or state that none is needed.
  The anonymous URL must be in the paper and on HotCRP by the full-paper deadline; its content may
  follow within 3 days and must not change after that.
- **An "Ethical Considerations" appendix is required** for work touching human subjects, user
  data, or real-world vulnerabilities — in 2027, after the body and bibliography, outside the
  page count. IRB/ERB approval is neither necessary nor sufficient on its own.
- **AI help with writing needs no disclosure in 2027; AI used in the research does.** Describe
  the latter in the methods section. (CCS 2026 required disclosure of all use.) Fabricated
  references may be desk rejected.
- **No SoK or survey papers** (2026 and 2027).
- **Withdrawal is restricted** after the full-paper stage: exceptional circumstances only, with
  Program Chair approval.
- **Decisions are not binary.** Accept, minor revision (revise within the cycle), or reject.
- **Optional post-acceptance artifact evaluation.** CCS 2026 awarded ACM badges — Artifacts Available,
  Functional, Reusable, and Results Reproduced — printed on the paper's first page; the 2027 call for
  artifacts is not out yet.
- **The reviewers are adversarial.** A SIGSAC PC attacks your threat model, looks for the
  assumption that makes the attack easy, and expects defenses to face an adaptive attacker.

## Skills

| Skill | What it does |
| --- | --- |
| [`ccs-topic-selection`](skills/ccs-topic-selection/SKILL.md) | Route between CCS, IEEE S&P, USENIX Security, NDSS, PETS, and crypto venues by threat model and contribution type — not prestige. |
| [`ccs-workflow`](skills/ccs-workflow/SKILL.md) | Run the dual-cycle year: abstract registration, full paper, rebuttal, notification, artifact evaluation, camera-ready, plus the big-four deadline-hopping calendar. |
| [`ccs-writing-style`](skills/ccs-writing-style/SKILL.md) | Put the threat model on the first page, calibrate attack/defense claims, and compress into 12 two-column `sigconf` pages. |
| [`ccs-related-work`](skills/ccs-related-work/SKILL.md) | Cover the big-four and specialist literature plus the CVE/advisory record, and keep self-citation double-blind. |
| [`ccs-experiments`](skills/ccs-experiments/SKILL.md) | Build the attack demonstration, the adaptive-attack defense evaluation, and validated measurements that survive a skeptic. |
| [`ccs-reproducibility`](skills/ccs-reproducibility/SKILL.md) | Map claims to evidence, pin versions and budgets, and justify withheld artifacts honestly. |
| [`ccs-supplementary`](skills/ccs-supplementary/SKILL.md) | Split content between the 12-page body and appendices — including the ethics section — by review status, not convenience. |
| [`ccs-artifact-evaluation`](skills/ccs-artifact-evaluation/SKILL.md) | Package attacks, defenses, and measurements for the ACM badge ladder with one command per headline result. |
| [`ccs-submission`](skills/ccs-submission/SKILL.md) | Final HotCRP audit: abstract registration, page and template checks, anonymity sweep, ethics section, cap, and dual-submission triage. |
| [`ccs-review-process`](skills/ccs-review-process/SKILL.md) | Model the two-cycle pipeline, the decision categories, ethics scrutiny, and where author leverage exists. |
| [`ccs-author-response`](skills/ccs-author-response/SKILL.md) | Map objections onto threat model, evidence, and ethics, and answer with anonymous, evidence-anchored rebuttals for the meta-reviewer. |
| [`ccs-camera-ready`](skills/ccs-camera-ready/SKILL.md) | Convert acceptance into a correct ACM DL entry: de-anonymization, rights forms, badge placement, disclosure timing, and presentation. |

## Resources

| Path | Contents |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Official sources with URLs and access dates; the CCS 2027 calendar; the 2026-to-2027 change table; the list of points not yet published. |
| [`resources/external_tools.md`](resources/external_tools.md) | Live official surfaces plus author-side verification passes to run before upload. |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | Six metadata-verified CCS papers (four Test-of-Time winners) across six contribution types, with self-check questions and an anti-misattribution guide. |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional side-channel abstract and introduction rebuilt to the CCS first-page arc, before → after. |
| [`resources/code/README.md`](resources/code/README.md) | Adapter to the shared reproducibility kit, plus the CCS-specific checks the generic tooling cannot make. |

## Installation and use

As a Claude Code plugin (this directory is a self-contained plugin with its own marketplace
manifest):

```bash
# From a clone of the repository
claude plugin marketplace add ./journals/computer-science/ACM-CCS-Skills
claude plugin install acm-ccs-skills
```

Or use the files directly: each `skills/ccs-*/SKILL.md` is a standalone instruction file whose
frontmatter `description` tells an agent when to trigger it. Typical invocations:

- "Is this side-channel result a CCS paper or an S&P paper?" → `ccs-topic-selection`
- "Audit my draft against the CCS submission rules" → `ccs-submission`
- "Reviews came in — help me plan the rebuttal" → `ccs-author-response`
- "Package my exploit for artifact evaluation" → `ccs-artifact-evaluation`

## Pack structure

```text
ACM-CCS-Skills/
├── .claude-plugin/          # plugin.json + marketplace.json (12 skills declared)
├── README.md                # this file
├── README.zh-CN.md          # 中文说明
├── LICENSE                  # MIT
├── assets/cover.svg         # pack cover
├── skills/
│   └── ccs-<topic>/SKILL.md # 12 skills, one directory each
└── resources/
    ├── README.md            # resource guide + suggested route
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md       # adapter to the shared repro kit
```

## Suggested use

1. **Before writing** — run `ccs-topic-selection`; if the threat model does not fit CCS, this
   pack just saved you a cycle. Skim the exemplars library to see what a durable CCS threat
   model looks like.
2. **While building** — keep `ccs-experiments` and `ccs-reproducibility` open next to the
   codebase; the adaptive-attack triad and version pinning are cheaper to install early than to
   retrofit in deadline week.
3. **While writing** — `ccs-writing-style` for the body, `ccs-supplementary` for the
   body/appendix/ethics split, `ccs-related-work` for positioning against the big four and the
   CVE record; compare against the worked example's before/after.
4. **Deadline week** — settle the author list and ORCID iDs, register the abstract early, then run `ccs-submission` end to end,
   including the anonymity and template checks and the ethics section.
5. **After submission** — `ccs-review-process` to time expectations, `ccs-author-response` when
   reviews land, then `ccs-camera-ready` and optional `ccs-artifact-evaluation` on acceptance,
   or big-four re-routing on a reject.

## CCS 2027 anchor facts (as posted 2026-12-27; reopen the call before relying on them)

- CCS 2027: **Atlanta, USA, October 11-15, 2027**. All submission deadlines are 11:59 PM AoE (UTC-12).
- First cycle: abstract registration **Jan 11**, full paper **Jan 15**, online artifacts **Jan 18**,
  R0/R1 early rejection **Mar 3**, rebuttal **Mar 15-22**, notification **Apr 14**, camera-ready
  **Jul 5, 2027**.
- Second cycle: abstract registration **Apr 12**, full paper **Apr 19**, online artifacts **Apr 22**,
  R0/R1 early rejection **Jun 2**, rebuttal **Jun 21-28**, notification **Jul 14**, camera-ready
  **Aug 8, 2027**.
- Format: unaltered ACM `sigconf` two-column format · **12-page** main body at submission,
  excluding bibliography, well-marked appendices, and supplementary material · final version
  **at most 15 pages in total**.
- Anonymized submission · author list, title, abstract, affiliations, and track frozen at the
  abstract deadline · ORCID iDs for all authors by then · submission terms acknowledged by all authors
  by the full-paper deadline · Open Science appendix · ethics appendix
  when needed · up to **7 papers per author per cycle** · first-cycle rejects cannot return the
  same year.
- Optional artifact evaluation; accepted papers publish open access in the ACM Digital Library.
  Authors outside ACM Open institutions may need to pay an APC; the CCS call gives no 2027 amount. Another ACM call
  ([EuroSys 2027](https://2027.eurosys.org/cfp.html), read 2026-12-28) quotes ACM's subsidized rate: USD 500 ACM/SIG members,
  750 non-members.

**CCS 2026 (history, closed):** The Hague, November 15-19, 2026. Cycle A abstract Jan 7 / paper
Jan 14 / notification Apr 9; Cycle B abstract Apr 22 / paper Apr 29 / notification Jul 17, 2026. APC
USD 250 ACM/SIG members, 350 non-members (2026 subsidized rate, not a 2027 figure).

## Fact discipline

This pack separates three classes of statement, and the skills keep them distinguishable:

1. **Verified edition-labelled facts** — carry dates/caps and trace to a numbered source in the
   source map (e.g., the 12-page body, the two-cycle structure, the cycle deadlines).
2. **Reported facts** — found only in secondary sources and labeled as such.
3. **Points not stated or not yet published on 2026-12-28** — listed as such in the source map,
   never as facts (e.g., the CCS 2027 rebuttal format, the CCS 2027 call for artifacts).

If you find any statement in the skills that presents class 2 or 3 material as class 1, treat
it as a bug and fix it against the live official pages.

## Maintenance notes

- Every date and cap above is a snapshot of **CCS 2027 as posted on 2026-12-27**; reopen the current
  `sigsac.org/ccs/CCS<year>` CFP and the cycle's HotCRP site before deadline-sensitive advice.
- The source map lists what the official pages did not state on 2026-12-28: the exact rebuttal
  format, the HotCRP submission links, registration pricing and the 2027 call for artifacts. Do not
  state these as facts until they are published.
- CCS chairs and policy re-set every edition and can differ between the two cycles; treat
  editor-style continuity assumptions (carried over from journal packs) as errors here.
- When adding exemplar papers, follow the verification recipe at the end of
  [`resources/exemplars/library.md`](resources/exemplars/library.md) — a famous security result
  is not automatically a CCS paper.

## License

MIT — see [`LICENSE`](LICENSE). 中文版说明见 [`README.zh-CN.md`](README.zh-CN.md)。
