---
name: psychrev-review-process
description: Use when anticipating how a Psychological Review manuscript will be evaluated — open-by-default peer review (masked review on request), the kinds of decisions, article types (full article vs. Theoretical Note), and what reviewers at a theory journal actually probe. Explains the process; it does NOT write the response document (that is psychrev-rebuttal) or run the submission preflight (psychrev-submission).
---

# Understanding the Review Process (psychrev-review-process)

## When to trigger

- Before submitting, to understand what you are walking into
- A decision letter has arrived and you must read it correctly before responding
- You are unsure whether your piece is a full article or a Theoretical Note
- You want to anticipate the theory-specific objections reviewers will raise

## How Psychological Review is reviewed

- **Open (unmasked) review is the default; masked review is an author option.** The APA
  submission guidelines state that open review is the default for this journal, "though masked
  review is an option." If you choose masked review, put authors' names and affiliations only in
  the cover letter and strip identifying clues (grant numbers, IRB institution names,
  self-citations, repository links) from the manuscript. (Re-verified 2026-11-24 on the APA
  submission-guidelines page; 以官网为准.)
- Handled through **Editorial Manager** (editorialmanager.com/rev, 检索于 2026-06；以官网为准).
- Reviewers are drawn from the **modeling/theory tradition** you enter — typically proponents or
  critics of the rival models you must beat. Positioning honestly (`psychrev-literature-positioning`)
  matters precisely because the rivals' authors may review you.
- The editor makes the call. **Elena L. Grigorenko, PhD** (term 2022–2027) takes new manuscripts through
  December 31, 2026; **from January 1, 2027 new manuscripts go to the incoming editor, Timothy Pleskac, PhD**
  (Indiana University; [APA appointments page](https://www.apa.org/pubs/journals/resources/new-journal-editors),
  checked 2026-12-28). The editor's decision rests on weighing whether the theoretical contribution is genuine and general.
- **Reviewer identities stay hidden** unless a reviewer signs the review, and APA typically uses two to three
  reviewers ([APA peer-review page](https://www.apa.org/pubs/journals/resources/peer-review), 2026-12-28;
  an APA-wide statement, not in this journal's own guidelines).
- The journal's [About page](https://www.apa.org/pubs/journals/rev/about) lists a 79.8% rejection rate and 48 days on
  average to first decision (snapshot of 2026-10-12; year not stated).

## Article types (confirm current list on the author page)

- **Theoretical articles** — the main vehicle: a new theory/model, a formal account, or a major
  synthesis that yields new theory. No upper length bound, but texts over **15,000 words** must be
  justified (检索于 2026-06；以官网为准).
- **Theoretical Notes** — shorter commentaries that advance a subfield: critiques of a theoretical
  approach, discussions of published work, or meta-theoretical argument. Pick this type when your
  contribution is a focused theoretical point, not a full new model.
- **Replications** are publishable only when relevant to / embedded in new or enhanced theory, and
  should be mentioned in the abstract (检索于 2026-06；以官网为准).

## What reviewers at a theory journal actually probe

| Reviewer question                                   | Where you should have answered it          |
|-----------------------------------------------------|--------------------------------------------|
| Is this theory or a disguised empirical paper?      | `psychrev-topic-selection`                 |
| Which standing models does it beat, and fairly?     | `psychrev-literature-positioning`          |
| Are the assumptions explicit and the mechanism real?| `psychrev-theory-construction`             |
| Do the predictions *follow*, and could they be wrong?| `psychrev-argument-development`            |
| Is the model identifiable; does a rival mimic it?    | `psychrev-boundary-conditions`             |
| Is the advance new, or a relabel / better fit?       | `psychrev-contribution-framing`            |
| For computational models: is the code available?     | `psychrev-submission`                      |

## Decision types (typical scholarly-journal ladder; confirm specifics)

- **Reject** (often desk-level for empirical papers or insufficient theoretical advance)
- **Major revision** — the common "promising" outcome; the bar rises across rounds
- **Minor revision** — rare on a first decision for a theory paper
- **Accept** — usually only after one or more revision rounds

Multiple rounds are normal at a theory journal; treat a major revision as an invitation to
strengthen the theory itself, not merely to answer comments.

## Checklist

- [ ] Review mode chosen (open by default, or masked on request); if masked, manuscript fully anonymized and author details only in the cover letter
- [ ] Correct article type chosen (full theoretical article vs. Theoretical Note)
- [ ] Anticipated reviewer objections mapped to the skill that should have addressed them
- [ ] If computational: model code prepared for sharing (see `psychrev-submission`)
- [ ] Decision letter (if any) read for the *theoretical* asks, not just surface edits

## Anti-patterns

- Assuming a single round; the bar rises as the theory is pushed harder
- Treating reviewers as outsiders — they are often the rival modelers themselves
- Choosing a full article when the contribution is really a Theoretical Note (or vice versa)
- Reading a major revision as a list of edits rather than a mandate to strengthen the theory
- Leaving identifiability or rival-mimicry unaddressed and hoping reviewers miss it

## Output format

```
【Review model】open (unmasked) by default, masked on request; Editorial Manager; reviewers from the rival tradition
【Article type】theoretical article | Theoretical Note (+ length justification if > limit)
【Anticipated objections】[objection → skill that addresses it] (table)
【Decision read】[if letter present: the theoretical asks beneath the comments]
【Next step】psychrev-submission (preflight) or psychrev-rebuttal (after a revise decision)
```
