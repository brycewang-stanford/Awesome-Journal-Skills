# Simulated Referee — a calibrated AE + referee panel before you submit

After the [`readiness-checklist`](readiness-checklist.md) clears the mechanical bar, this
runs the *substantive* gauntlet: a simulated **Associate Editor desk-screen** plus **2–3
distinct-lens referees calibrated to the venue**, adversarially verified and synthesized
into a referee report, a recommendation, and a prioritized, skill-mapped fix list. The
goal is to surface the decisive objection *before* a real referee does — the single
biggest lever on time-to-publication.

> **A rehearsal, not a verdict.** It predicts the attack surface and the likely decision
> band; it does not replace peer review and never asserts a paper "will" be accepted.

## Calibration (do this first — it is what makes the panel realistic)

Pull the venue's bar from the pack, not from generic intuition:

- **Acceptance/desk-reject reality + mechanics** — `resources/official-source-map.md`.
- **What this venue's referees actually attack** — pack `*-referee-strategy` + the shared
  [`reviewer-objection-checklist`](../empirical-methods/reviewer-objection-checklist.md).
- **The bar for fit / contribution / identification / robustness / exhibits** — the
  pack's corresponding skills.
- **Selectivity setting** — a ~5% top-3 venue desk-screens hard and expects general
  interest; a field journal weighs correctness and incremental contribution. Set the
  panel's strictness accordingly.
- **The review form** — pick the venue family in [`review-forms.md`](review-forms.md)
  (NeurIPS-style, ARR, economics, management, clinical, natural-science flagship, Chinese
  journals). Referees fill *that* form, with its scales and decision vocabulary, and the
  family's three lenses replace the generic ones in the table below.
- **The preflight report** — referees receive the stage-0 JSON so they do not spend their
  report on mechanics, and so a mechanical FAIL the author has not fixed is not mistaken
  for a substantive weakness.

## Roles (give each a distinct lens — do not run identical referees)

| Role | Mandate |
|---|---|
| **Associate Editor (desk-screen)** | Fit & general interest, fatal-flaw scan, contribution vs. closest work; decides desk-reject vs. send-out, then synthesizes the reports |
| **Referee 1 — identification / method skeptic** | Attack the design: selection, exclusion, parallel trends, weak instruments, manipulation, structural assumptions. "Why is this causal?" |
| **Referee 2 — contribution / fit / literature** | Is the delta real and general-interest? Closest papers cited and correctly attributed? "So what, and what's new?" |
| **Referee 3 (optional) — robustness / inference / reproducibility** | Multiple testing, SE/clustering, subsample fragility, data-and-code feasibility. "Does it survive, and can I reproduce it?" |

## Protocol

1. **AE desk-screen.** Against the venue bar: in scope? general-interest enough? any
   fatal flaw? → **desk-reject risk** (low/med/high) with the deciding reason. If a clear
   desk reject, say so and stop before spending referee effort.
2. **Independent referee reports.** Each referee, in its lens, fills the family's form
   plus the template below — independently, so concerns aren't anchored on each other.
   Each referee must read the whole manuscript, not a summary of it, and must quote or
   cite the location of every major concern.
3. **Adversarial verification.** A separate verifier (not one of the referees) takes each
   *major* concern and tries to refute it against the manuscript text. It must pass three
   filters or be downgraded/dropped: **real** (the paper really does or omits this — quote
   the line; a concern the paper already answers elsewhere is dropped), **specific** (names
   the section/table and the mechanism), **addressable** (the author can act on it). Record
   for each concern `verdict: kept | downgraded | dropped` and the reason. This kills the
   plausible-but-unfair objections that waste revision cycles — and it is what keeps the
   panel's false-alarm rate on a clean paper low (see the benchmark).
4. **AE synthesis.** Combine into one decision: **reject / major revision / minor
   revision / lean-accept** (or the family's own band), naming the 1–3 *decisive* issues (the ones that actually move
   the decision), separated from the long tail of minors.
5. **Prioritized fix list, skill-mapped.** Each decisive issue → the exact pack skill (and
   its execution bridge) that fixes it, e.g. *"R1: TWFE under staggered adoption →
   `*-identification` execution bridge → run `callaway_santanna` + `bacon_decomposition`;
   keep the event-study plot with its pre-period estimates in the main text."*

## Referee report template (per referee, after the family's form)

```text
【Lens】identification / contribution / robustness
【One-line summary of the paper as I read it】…
【Recommendation】in the family's own scale or vocabulary (economics: reject / major / minor / accept)
【Major concerns】(verified: real + specific + addressable)
   M1 — concern · where (§/table) · why it matters · what would fix it
   M2 — …
【Minor concerns】…
【What would move me to accept】…
```

## AE synthesis output

```text
【Venue】… (calibrated from pack + source-map)
【Desk-screen】send out / desk reject — deciding reason; desk-reject risk: low/med/high
【Decision band】reject / major / minor / lean-accept, or the family's own band (e.g. ARR Findings)
【Decisive issues (1–3)】each with the owning pack skill + concrete fix
【Secondary issues】…
【Author action plan】ordered: fix decisive issues first; tie each to a skill + tool
【Calibration caveats】where the simulation is uncertain (it is a rehearsal)
```

## Orchestration

- **Inline** (1 agent): play the AE then each referee in turn — fine for a quick read,
  but the referees anchor on each other; label the output "inline panel".
- **Multi-agent** (recommended for a real gauntlet): spawn one subagent per referee with
  the *same manuscript file path* (not a summary), the *calibrated venue bar*, the
  *family's review form* and the *preflight JSON*, and nothing about the other referees.
  Then one verifier subagent receives all major concerns plus the manuscript and returns a
  verdict per concern; then the AE synthesis. Brief each referee like this:

  ```text
  You are Referee 2 (contribution/fit lens) for <venue>. Read <path> in full.
  Venue bar: <pack skills + source-map facts>. Fill review form <family letter> from
  shared-resources/submission-readiness/review-forms.md, then the referee template.
  Every major concern must cite §/table/line and name the owning <prefix>-* skill.
  Mechanics are already covered by the attached preflight report; do not repeat them.
  Do not soften: if a referee at <venue> would raise it, raise it.
  ```

  Distinct lenses + independence + verification are what make it catch more than a
  single read.
- **Choosing between them (measured, see `showcase/presubmission-benchmark/RESULTS.md`).**
  On the seeded benchmark the inline panel kept 23/24 planted flaws as major. The
  multi-agent panel also caught the one it had downgraded. It is more exhaustive in both
  directions, though: on one clean top-3 paper it kept six unplanted major concerns where
  the inline panel had kept two (on an earlier version of that paper). Use inline for a
  quick first pass. Use multi-agent before a flagship submission, when a long list of everything a demanding referee could raise is what the
  author wants. In either case, tell the author how many concerns come with any clean
  paper at that bar.

## Anti-patterns

- **Identical referees.** Three clones of the same skeptic miss the contribution and
  reproducibility failure modes — diversify the lenses.
- **Unfiltered objections.** Passing through vague or unfair concerns wastes revision
  cycles; verify real + specific + addressable first.
- **Generic, venue-blind review.** A top-3 desk-screen and a field-journal review are
  different bars; calibrate from the pack or the report is noise.
- **Verdict theater.** Don't output a fake accept/reject probability; output the decision
  *band* and the decisive issues.

## Hard rules

1. **Calibrate from the pack + source-map**, never from generic memory.
2. **Verify before reporting** — real, specific, addressable.
3. **Map every decisive issue to a skill + (where empirical) its execution bridge**, so
   the author can act immediately.
4. **It's a rehearsal.** State that plainly; never claim acceptance.
