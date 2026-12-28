---
name: geb-review-process
description: Use when you need to understand how Games and Economic Behavior (GEB) actually evaluates a paper — the Editor-in-Charge model, anonymous Advisory Editors and referees, desk-reject and acceptance odds — so you can target the right audience and set expectations. Explains the process; it does not draft content.
---

# Review Process (geb-review-process)

## When to trigger

- You want to know who actually decides on your GEB paper before submitting
- You are calibrating expectations on desk-reject odds and timelines
- You are writing a cover letter and need to know who reads it first
- A decision arrived and you want to interpret the roles behind it

## The GEB Editor-in-Charge model (distinctive)

> **Editorial change (November 2026):** the Game Theory Society ended its association with GEB effective November 15, 2026, and all seven Editors, including chief editor Hervé Moulin, resigned after Elsevier declined to renew his contract. Hervé Moulin's statement of 1 December 2026 says Elsevier then reassigned manuscripts to its own staff, titled **Scientific Handling Editors**. Elsevier told Retraction Watch that it remains committed to GEB and is managing the editorial transition; no named successors were found on 2026-12-27. The model below is how the Guide for Authors still words it; **who fills the roles now is 待核实** (ScienceDirect board rendering, Game Theory Society site and searches tried again 2026-12-28; no successor named).
>
> **Paper already under review?** That statement advises authors to download decision letters and referee reports from Editorial Manager, e-mail **geb@elsevier.com** to ask who handles the paper and whether earlier commitments stand, and withdraw only by e-mail to that address with the manuscript number and title, asking for written confirmation.

The model is unusually transparent about *who handles your paper* while keeping evaluators anonymous:

- The **chief editor** assigns each submission to **one of seven Editors**, who becomes the **publicly known "Editor in Charge"** with **final decision authority** on your paper. You can see who holds your paper — unusual among journals.
- The Editor in Charge consults **anonymous Advisory Editors** (roughly **45** before November 2026, per the Game Theory Society page) and referees.
- **Referees and Advisory Editors are anonymous to authors**; the Editor in Charge is not. The Guide calls this a **single anonymized** review process: evaluators see who the authors are.
- GEB was affiliated with the **Game Theory Society** until November 14, 2026; it no longer is.

## The numbers (record of the pre-November-2026 team)

- **~800 submissions per year**, handled by seven Editors plus ~45 Advisory Editors (Game Theory Society page).
- **About one-third of submissions are desk-rejected** — the Editor in Charge will desk-reject papers judged to have no chance of meeting the publication criterion, before refereeing.
- **Roughly 15%** of submitted papers are ultimately published.
- Implication: the **first page and abstract must convince a specialist Editor fast**; clearing the desk screen is a distinct hurdle from passing referees.

## How to use this when submitting

- **Write for the Editor in Charge first.** A game theorist who must see the advance quickly (see geb-contribution-framing, geb-writing-style).
- **Help routing.** A precise contribution and clear sub-field signal which Editor/Advisory Editor fits.
- **Stay neutral on identity.** Referees and Advisory Editors are anonymous; do not speculate about or address them by name.
- **Expect specialist scrutiny.** Nearest-prior-work authors may referee; position honestly (see geb-literature-positioning).

## Anti-patterns

- Treating GEB like a double-blind general journal (the model is single anonymized, and the Editor in Charge is *known*)
- Assuming the pre-November-2026 Editors still handle papers, or addressing a cover letter to them
- Assuming a fast accept; with ~one-third desk-rejected and ~15% published, the screen is hard
- A vague intro that gives the Editor in Charge no fast reason to send it out
- Naming or guessing referees/Advisory Editors in the manuscript


## Review-risk pass for Games and Economic Behavior

Use this as a second-pass capability check. First lock the primitives, equilibrium concept, comparative statics, and proof or experiment boundary; then test whether the manuscript addresses game theorists who ask what the model teaches beyond a clever example.

- **Primary move:** Turn likely reviewer objections into a ledger with response evidence, manuscript location, and the decision-maker who must be convinced first.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against JET for theory abstraction, Theoretical Economics for compact theory contribution, Experimental Economics for experiment-first designs; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Output format

```
【Editor in Charge】named in Editorial Manager? (editors changed 2026-11; confirm) final authority
【Advisory Editor】anonymous; advises the Editor in Charge
【Referees】anonymous; specialists; possibly nearest-prior-work authors
【Model】single anonymized
【Odds】~1/3 desk-rejected; ~15% published (pre-November-2026 record)
【Action】sharpen page 1 for the Editor in Charge → geb-submission
```
