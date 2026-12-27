---
name: geb-replication-and-data-policy
description: Use when planning data and code sharing for a Games and Economic Behavior (GEB) manuscript. GEB applies Elsevier Option C — deposit research data and cite/link it, or state why it cannot be shared — without the AEA-style code verification of AER/Econometrica, so this skill covers what is asked and what is not.
---

# Replication & Data Policy (geb-replication-and-data-policy)

## When to trigger

- You have experimental data, simulation code, or solver inputs and are unsure what GEB requires
- You assumed GEB either ignores data sharing or runs an AEA-style archive check (it does neither)
- You want to make a theory paper's numerical examples reproducible
- An accepted-stage checklist is being assembled

## The GEB data policy — Option C: deposit, or explain

The current Guide for Authors (read 2026-12-27) puts GEB under Elsevier's **Option C** research-data instructions: authors are **required** to deposit research data in a relevant repository and **cite and link** it in the article, or, if that is not possible, to **state why the data cannot be shared**. "Research data" can include software, code, models and protocols. A data statement at submission is encouraged. What the Guide text does **not** describe is an AEA-style step in which a data editor re-runs your code (AER, Econometrica), so do not budget for one. Mendeley Data is supported, and a separate data description can be co-submitted to Data in Brief.

A pure theorem paper with no research data has nothing to deposit; computation should still be reproducible, because it pre-empts referee doubts.

## What to prepare

### For experimental papers
- **Raw and cleaned data** plus the analysis scripts that produce every table and figure.
- **Experiment code** (oTree / z-Tree) and the **instructions** shown to subjects. The March 2024 Guide asks for an **appendix with the verbatim subject instructions** and other instructional materials, translated into English if necessary.
- A **README** describing variables, sessions, treatments, and how to run the pipeline.
- An **IRB / ethics** note where applicable.

### For theory papers with computation
- The **scripts and solver inputs** (e.g., Gambit files, `nashpy`/Python notebooks) that generate every numerical example, figure, and counterexample.
- **Pinned versions** and **reported seeds** so examples regenerate deterministically.
- A short README mapping each script to the corresponding result in the paper.

### Statement and deposit
- Add a **data-availability statement**: the deposit link, or the reason the data cannot be shared.
- Deposit on a stable repository (Mendeley Data, Zenodo, or Dataverse) and cite it.
- Disclose any **generative-AI** use in the dedicated declaration section (separate from data policy, but part of the same transparency package).

## Why a full deposit pays at GEB

The rule asks for data; referees judge reproducibility, so the check mostly
sits with them rather than with an editorial gate:

- **Experimental referees** routinely ask for instructions-to-subjects and
  session structure; deposited oTree/z-Tree code and instructions let you
  answer with a link instead of a rewritten appendix.
- **Theory referees** who doubt a counterexample may recompute it; a Gambit
  file or notebook that regenerates the example turns suspicion into a
  two-minute verification.
- A visible deposit also strengthens the revision round: geb-rebuttal
  responses can cite the exact script rather than describe computations.

## Worked micro-example: the availability statement

- *Weak:* "Data are available from the authors upon reasonable request." —
  unverifiable, and gives a referee nothing to act on.
- *Stronger (deposit):* "Experimental instructions, oTree code, raw
  session data, and the scripts reproducing every table and figure are
  deposited at [repository DOI]; seeds and pinned versions are in the README."
  — checkable today. If ethics or consent limits sharing, state exactly what
  is withheld and why instead of defaulting to on-request language.

## Anti-patterns

- Depositing nothing and saying nothing: Option C asks for one or the other
- Shipping an experiment with no reproducible analysis path
- Numerical examples with no seeds or pinned versions, so referees cannot regenerate them
- A data file with no README or variable documentation
- Confusing Option C (deposit or explain) with the code-verification archives of AER/Econometrica
- An "upon reasonable request" statement standing in for a plan you could deposit today


## Reproducibility pass for Games and Economic Behavior

Use this as a second-pass capability check. First lock the primitives, equilibrium concept, comparative statics, and proof or experiment boundary; then test whether the manuscript addresses game theorists who ask what the model teaches beyond a clever example.

- **Primary move:** Name data, code, environment, disclosure limits, and archive/deposit route; unresolved proprietary or ethics barriers must be explicit.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against JET for theory abstraction, Theoretical Economics for compact theory contribution, Experimental Economics for experiment-first designs; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Output format

```
【Paper type】experimental / computational-theory / pure-theory
【GEB requirement】Option C: deposited and linked, or reason stated
【Prepared】data + code + README + (exp) instructions/IRB? [Y/N each]
【Reproducible computation】seeds + pinned versions + run_all? [Y/N / NA]
【Deposit plan】Mendeley Data / Zenodo / Dataverse + availability statement? [Y/N]
【Next step】geb-review-process or geb-submission
```
