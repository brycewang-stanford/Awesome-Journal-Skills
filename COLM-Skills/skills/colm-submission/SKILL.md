---
name: colm-submission
description: Use when preparing or auditing a COLM submission on OpenReview — the late-March abstract and full-paper deadlines, the strict 9-page main text, double-blind rules banning acknowledgments and identity links, the Code of Ethics acknowledgment, LLM-usage disclosure, reciprocal-reviewer nomination, and pre-upload risk triage.
---

# COLM Submission

Everything below is the COLM 2026 cycle as read from `colmweb.org` on 2026-07-08 and
re-verified on `colm.cc` (COLM's new site) on 2026-12-27. COLM 2026 is still the
latest published call. COLM 2027 has no call or dates yet, but its admission policy is out and
changes what a submission is; read the next section first.
COLM re-issues its instructions each edition and has already changed details between
2024, 2025, and 2026 — reopen the current submission-instructions page before acting
on any number here.

## COLM 2027: admission to review comes first

From the COLM blog post of December 16, 2026 (source 22 in the source map):

- **Abstracts are due several weeks before full papers.** After the abstract deadline each
  submission is admitted to review or declined; only admitted ones go on.
- **With a credit, admission is expected.** Each paper accepted at COLM 2025 or 2026 earns one
  credit, and current area chairs and organizers get one each. The submission must have an
  author of the credited paper as co-author.
- **Without a credit, it is a random draw** for at least 1,000 open places, out of a total
  review budget of 3,000.
- **At most 5 submissions per author are admitted**, credits or not. Beyond that, papers are
  dropped at random, so choose which five yourself.
- **Admitted papers pay a submission fee.** The amount comes with the call for papers.

Practical order: find out which co-authors hold credits, decide which paper uses each one, count
submissions per author, and prepare a second venue for any paper that relies on the draw.

## The 2026 mechanics

- **Two deadlines five days apart in 2026:** abstract March 26, 2026; full paper March 31,
  2026. The abstract is not decorative — it drives AC and reviewer assignment — so submit the
  real abstract, not a stub you plan to overwrite.
- **Platform:** OpenReview, group `colmweb.org/COLM/2026/Conference`, opened
  February 2026. Every author needs an OpenReview profile with current affiliation
  and publication history *before* the deadline; profile gaps break conflict
  detection and can strand the submission.
- **Format:** a **strict 9-page upper limit on main text**, with unlimited
  additional pages for citations and unlimited appendices (reviewers need not read
  them). Optional ethics and reproducibility statements and an optional
  acknowledgments section (each ≤ 1 page) sit outside the limit — but in the
  *submitted* version there must be no acknowledgments at all, because review is
  double-blind. No author could appear on more than 25 submissions in
  2026; the 2027 limit is 5 admitted to review.
- **Anonymity:** no author names, no acknowledgments, and no links that resolve to
  you — the instructions call out GitHub links explicitly. LM papers leak identity
  through unusual channels; sweep them (next section).
- **Code of Ethics:** every author must read it and explicitly acknowledge it in the
  submission form. Reviewers are encouraged to flag violations, so treat the
  acknowledgment as a real audit, not a checkbox.
- **LLM-usage disclosure:** COLM 2026 adopted the ICLR 2026 LLM policy *minus* minor
  writing/code assistance. Disclose LLM-originated ideas, LLM-written content
  (including references), LLM-generated data or plots, and LLM-based evaluation.
  The disclosure goes in the submitted paper itself, not only in the form. A judge-model evaluation pipeline is disclosable use.
- **Reciprocal reviewing:** there is a per-submission and a per-reviewer
  requirement; an author with 4+ submissions enters the reviewer pool
  automatically, and two submissions cannot lean on the same reciprocal reviewer
  unless nobody else qualifies. Decide the nominee per paper *before* deadline
  night — group-wide, this is a constraint-satisfaction problem, not a form field.

## Where LM papers leak identity

Beyond the obvious author block: Hugging Face model and dataset URLs under your org,
Weights & Biases dashboard links, API keys or org IDs left in config listings, model
names that only your lab uses internally, "our previously released model X"
phrasing, dataset cards naming maintainers, and PDF metadata from your LaTeX
toolchain. Grep before upload:

```bash
# Anonymity + hygiene sweep over the built PDF and the source tree
pdftotext main.pdf - | grep -niE 'huggingface\.co/[a-z0-9-]+|wandb\.ai|github\.com|we (previously|earlier) released|acknowledg' | head
pdfinfo main.pdf | grep -iE 'author|creator|producer'
grep -rniE 'api[_-]?key|org-[A-Za-z0-9]{6,}|hf_[A-Za-z0-9]{20,}' paper-src/ | head
```

Every hit is either a required anonymization fix or a leaked credential — both are
blocking.

## Risk triage before upload

| Finding | Weight at COLM 2026 | Fix path |
|---|---|---|
| Main text spills past page 9 | Strict-limit violation; assume fatal | Move eval configs and extra tables to appendices, never shrink the template |
| GitHub / HF / W&B link resolving to authors | Explicit anonymity breach | Anonymized mirror (e.g., an anonymous repo) or remove until camera-ready |
| Missing or false LLM-usage disclosure | Policy violation with integrity flavor | Disclose accurately; the policy exempts minor assistance, so honesty is cheap |
| Code of Ethics not acknowledged by a co-author | Form incompleteness | Chase co-author acknowledgments days early — you cannot click for them |
| Reciprocal reviewer double-booked across your group's papers | Requirement violation | Reassign nominees across the submission set |
| Placeholder abstract at the March 26 deadline | Misrouted assignment, weak reviewer match | Submit the genuine abstract. COLM removes placeholder abstracts, and after the abstract deadline only minor edits are safe: major changes are desk-rejection grounds |
| Same work under review elsewhere | Dual-submission exposure | Withdraw one venue before the full-paper deadline (March 31 in 2026) |
| Fabricated references | The 2026 chairs desk-rejected around 20 papers for completely fabricated references | Resolve every reference to a real paper before upload |

## Deadline-week order of operations

1. **T-7 days:** freeze the claim set; anything unverified by now gets cut or
   hedged, not rushed.
2. **T-5:** submit the real abstract (March 26 in 2026). Confirm all OpenReview
   profiles and the reciprocal-reviewer assignment.
3. **T-3:** assemble the full PDF on the official COLM template; run the sweep
   commands above on the *built* PDF.
4. **T-2:** collect every co-author's Code of Ethics acknowledgment and LLM-usage
   disclosure input; these require other humans, so they cannot be T-0 tasks.
5. **T-0 (March 31):** upload, then re-download your own submission and read it
   cold — what you download is what reviewers receive.

## The abstract week is a strategy window

The five days between abstract (March 26) and paper (March 31) in 2026 were not
slack — they are the last point where cheap decisions are still available:

- **Title and abstract drive AC and reviewer assignment.** Include the load-bearing
  nouns a matching system needs: the phenomenon, the method family, the
  model classes studied. A cute title with no searchable terms buys you the wrong
  reviewers for four months.
- **Subject-area selections route the paper.** Choose the lane where your weakest
  section will be judged most fairly — an evaluation-critique paper mis-filed
  under "training methods" gets reviewers who ask for training contributions.
- **The withdraw option is real, but no longer free of cost.** Under the 2026 rules an
  abstract cost nothing and could be withdrawn before March 31. In 2027 an abstract may use up
  a co-author's credit or one of their five places, so do not file placeholders. Submitting a paper whose headline experiment
  finished an hour before upload costs a year at this venue.

```text
Abstract-week triage:
  all claims verified            -> proceed; polish
  1-2 claims at risk             -> submit abstract; cut/hedge at-risk claims now
  core claim unverified          -> submit abstract; decide by T-2, not T-0
  core claim failed              -> withdraw; COLM 2027 or the autumn venue
```

## Cycle-volatile items — recheck each edition

- All dates (the March 26 / March 31 pair is a 2026 fact, not a pattern; 2024's
  deadline was in late March too, but COLM has not promised stability).
- The 9-page cap, acknowledgment allowance, and template version.
- The 2027 admission policy, its fee, and how credits are entered in the form.
- LLM-policy wording — 2026's is one edition old and explicitly adapted from
  another venue's; expect revision.
- Reciprocal-reviewing thresholds and mechanics.
- Supplementary and abstract rules (verified 2026-12-27): code/data go in one
  anonymized zip of at most 50 MB or an anonymous URL; after the abstract deadline
  only minor title/abstract edits are allowed, and major changes are
  desk-rejection grounds.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue colm-skills   # from a clone of the AJS repository
```

It reports, with a location for each finding:

- this venue's machine-readable limits, review mode and required statements, when the venue has a
  rules block (`--list-venues`);
- citations ↔ references;
- table and figure numbering, cross-references and standard-error notes;
- abstract numbers traced to the tables;
- placeholders and tracked changes.

With the Research Toolkit pack installed, `rt-submission-readiness` runs the same check as stage 0
of the full pre-submission pipeline (scorecard → referee panel → polish → cover letter). Anything
it lists as *not checked* still needs the manual items below.

## Output format

```text
[COLM submission status] ready / blocked / at risk
[Format] page count vs 9-page cap; template OK?
[Anonymity] clean / leaks: <channel list>
[Policy items] ethics-ack ▢  llm-disclosure ▢  reciprocal-reviewer ▢
[2027 admission] credit holder: <name/none>  submissions per author: <max>  fallback venue: <name>
[Fix queue] <ordered, with owners — co-author items first>
```
