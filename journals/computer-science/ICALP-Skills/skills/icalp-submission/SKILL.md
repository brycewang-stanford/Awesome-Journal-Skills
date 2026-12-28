---
name: icalp-submission
description: Use when auditing an ICALP (EATCS) Track A or Track B submission for HotCRP readiness, covering the correct-track submission server and (for Track B, since ICALP 2027) the choice of submission round, the no-page-limit full-version format whose first ten pages after the title page must carry the paper, lightweight double-blind anonymity, the mandatory AI methodology section, the fractional per-author submission cap, the no-simultaneous-submission rule, and the February AoE cutoff.
---

# ICALP Submission

Run this audit before uploading to the ICALP HotCRP site. ICALP — the EATCS International Colloquium
on Automata, Languages, and Programming — is a **pure theory venue** publishing open-access in
**LIPIcs**, with **two tracks** on **separate HotCRP servers**. Track A has one February deadline;
since ICALP 2027, **Track B has two rounds** (a September round and the usual February round; a paper
goes to one only). The paper is judged on its **theorems and proofs**, so this audit is about format,
anonymity, and making the first ten pages carry the result, not about a runnable artifact. The rules
below were read on 2026-12-27 by direct fetch of the ICALP 2027 Track A call
(`https://2027.icalp.org/track-a/`) and the Track B round-2 call (`https://2027.icalp.org/track-b/`;
see `resources/official-source-map.md`). The round-1 Track B rules are obsolete and do not apply to
round 2. Treat this as a one-cycle snapshot and reopen the live call.

## Pick the right track first

ICALP has two tracks on **two different HotCRP sites** — submitting to the wrong one is a real,
avoidable failure:

- **Track A — Algorithms, Complexity and Games** → `icalp27-a.hotcrp.com` (exists, not yet open
  on 2026-12-27; ICALP 2026: `icalp26-a.hotcrp.com`).
- **Track B — Automata, Logic, Semantics and Theory of Programming** → `icalp27-b.hotcrp.com` was
  the round-1 server (ICALP 2026: `icalp26-b.hotcrp.com`).

Both calls say the submission server "will be announced before submissions open" — take the address
from the call.

If you are unsure, resolve it with `icalp-topic-selection` before touching HotCRP; the tracks have
different program committees, Track B carries a rebuttal (in each round), and Track A has only
clarification contact.

## Deadlines and rounds

- **ICALP 2027 Track B, round 1:** submissions **15 September 2026** (AoE), rebuttal 5-9 November
  2026, notification 8 December 2026 — now closed. The decision is final: a round-1 reject cannot be
  resubmitted to round 2, and a paper may go to only one round.
- **ICALP 2027 Track A (its only round) and Track B round 2:** submission **10 February 2027** (AoE),
  notification **20 April 2027**. Track B round-2 rebuttal: **1-5 April 2027**.
- **Abstract registration:** neither ICALP 2027 call lists a separate registration deadline (read
  2026-12-27). ICALP 2026 had one three days before the paper — check HotCRP when it opens. If one
  appears, register with the *real* title and abstract; the abstract drives PC bidding.

## Submission cap and reviewing duty (ICALP 2027)

- A submission with *k* authors counts as **1/k** toward each author's cap; each author's total must
  be **at most 2.5**. The cap applies to each track separately, and to PC members too. Track B
  round-1 submissions do not count toward round 2.
- Authors are expected to **contribute to reviewing** in proportion to the papers they submit. Explain
  a well-justified inability (e.g. sick or parental leave) in the submission form; failing to
  contribute without one, or particularly low-quality reviews, risks rejection.

## Format: no page limit, but the first ten pages decide

- **There is no page limit** (ICALP 2026 and ICALP 2027, both tracks). Authors are encouraged
  to submit the **full version**. The submission starts with a **title page**: title, no author
  information, and an abstract.
- Within the **first ten pages after the title page**, the paper must clearly present its merits,
  main contributions, and the key concepts and technical ideas. Everything beyond the abstract,
  references and those ten pages is read **at the committee's discretion**.
- The submission **must provide proofs** that allow the mathematical claims to be verified.
- Typesetting: readable fonts (e.g. 11-point), single column, ample spacing (e.g. single-spaced
  lines and 1-inch margins); pdflatex or similar is mandatory. The **LIPIcs document class is
  recommended** in the ICALP 2027 Track B call (the Track A call does not mention it), and the **camera-ready must follow the LIPIcs
  style** — so most authors write in LIPIcs from the start.
- Do not mistake "no page limit" for "no budget": a result whose case only becomes clear on page 25
  has not been made in the pages every reviewer reads (see `icalp-supplementary`). (The 15-page
  extended-abstract cap was the ICALP 2025 rule; do not apply it.)

## Lightweight double-blind sweep

ICALP runs **lightweight double-blind** review: submissions are anonymous and self-references should be
**third person**. In 2027 author names go into the submission system, are visible to the PC chairs, and
may be supplied during the discussion when required; after decisions the PC sees all authors. This is a *lightweight* regime — the goal is an unbiased first read, not making
authorship undiscoverable — but the mechanical leaks still cost you:

```bash
# Mechanical pass on the submission PDF
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'        # scrub identifying metadata
pdftotext paper.pdf - | grep -nEi 'acknowledg|thanks|this work was supported|grant (no|number)' | head
pdftotext paper.pdf - | grep -nEi 'in our (previous|earlier) (work|paper)|as we showed in' | head
pdftotext paper.pdf - | grep -nEi 'github\.com/[a-z0-9-]+|/home/|/Users/' | head
```

The theory-specific leaks: an acknowledgements block, a grant number, "in our previous work [12]"
(rewrite as "in the work of [12]"), and an arXiv/ECCC identifier that de-anonymizes. It is fine for a
full version to exist on arXiv — just do not point at it in a way that breaks the blind.

## The no-simultaneous-submission rule

ICALP forbids **prior publication** and **simultaneous submission** to any other conference or
journal. A paper concurrently under review at STOC, FOCS, SODA, LICS, or a journal is ineligible.
Posting a **full version on arXiv/ECCC/HAL is allowed and encouraged** — that is not "publication."

## AI methodology section (ICALP 2027, both tracks)

**Every paper must include an AI methodology section** explaining how AI tools were used; if none were
used, the section must say so. Authors, PC members and reviewers may all use AI tools, and authors
stay fully responsible for correctness, originality and presentation.

As a condition of submission, authors must **permit AI-assisted reviewing** of the paper, including
third-party AI services. Because such services may breach confidentiality, the calls encourage posting
a preprint on arXiv, HAL or ECCC. (Round 1 of Track B had the opposite reviewer rule — no external AI
tools — and it no longer applies.)

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Merits, contributions and key ideas not clear within the first ten pages after the title page | Weak first read; reviewers need not read further | Restructure so the theorem, its improvement and the proof idea land by page ten |
| Non-standard typesetting (tiny fonts, double column, cramped margins) | Risk of rejection without consideration of merit | Recompile single-column, ~11-point, 1-inch margins (LIPIcs class recommended) |
| No AI methodology section | Missing required section (ICALP 2027, both tracks) | Add it; if no AI tools were used, say so |
| An author's fractional count in one track exceeds 2.5 | Over the submission cap | Withdraw or re-plan submissions before the deadline |
| Track B paper rejected in round 1 resubmitted to round 2 | Not allowed | Route elsewhere (`icalp-topic-selection`) |
| Submitted to the wrong track | Mis-review / reject | Withdraw and resubmit to the correct HotCRP server before the deadline |
| Author identity leaks (metadata, acks, first-person self-cite) | Anonymity violation | Scrub metadata, remove acks, rewrite self-citations in third person |
| Abstract not registered by the earlier date (where the round has one) | No submission slot exists | Nothing fixes this post-AoE — calendar it now |
| Headline theorem has no complete proof anywhere | Soundness-fatal | Write the full proof into the submission (there is no page limit) before upload |
| Same result under review at another venue | Dual-submission violation | Withdraw one venue |

## Final-week order of operations

1. Confirm the **track**, the round (Track B), and the correct HotCRP server.
2. Register title/abstract/authors/conflicts before any registration cutoff the round has.
3. Freeze the first ten pages after the title page; make sure every theorem they state is fully
   proved later in the submission.
4. Run the anonymity + format + AI-methodology sweep on the *final* PDF, not a draft.
5. Flag **student-only authorship** in HotCRP if eligible for the best student paper award, and check
   every author's fractional submission count (at most 2.5 per track).
6. Re-download the uploaded PDF and read it cold to confirm it is the file you meant.

## Reverify each cycle

- Both tracks' exact AoE dates, the Track B round structure (new in ICALP 2027), and the submission
  servers (to be announced on the calls).
- The format (no page limit since ICALP 2026; ten-page first-read rule) and the LIPIcs-class
  recommendation.
- The anonymity wording, the no-simultaneous-submission wording, the AI rules and the
  submission cap — all cycle-volatile (the AI rules changed between the two 2027 rounds).

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue icalp-skills   # from a clone of the AJS repository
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
[ICALP submission status] ready / blocked / needs work
[Track] A (algorithms/complexity/games) / B (automata/logic/semantics; round 1 or 2) — correct server? yes/no
[Registration] title/abstract/authors/conflicts locked by any earlier deadline? yes/no
[Format] title page + abstract; merits clear within the first ten pages; single column ~11pt; LIPIcs class y/n
[AI methodology] section present (including "none used")? yes/no; AI-assisted reviewing accepted by all authors? yes/no
[Cap] each author's sum of 1/k in this track <= 2.5? yes/no
[Anonymity] clean / leaks: <where>
[Proofs] every headline theorem fully proved in the submission? yes/no
[Fix queue] <ordered, with owners and dates before the AoE cutoff>
```
