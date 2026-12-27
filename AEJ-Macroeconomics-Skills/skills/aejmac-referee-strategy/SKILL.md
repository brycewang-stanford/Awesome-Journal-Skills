---
name: aejmac-referee-strategy
description: "Use when anticipating the objections referees and coeditors will raise on an American Economic Journal: Macroeconomics (AEJ: Macro) manuscript, and calibrating desk-reject and revision odds, before submission. Pre-empts pushback and plans the review; it does not draft the post-decision response letter (use aejmac-rebuttal)."
---

# Referee Strategy (aejmac-referee-strategy)

## When to trigger

- The draft is near-complete and you want to find the holes a referee will exploit
- You are gauging desk-reject risk or whether the paper is "ready"
- You need to decide which robustness checks to run *before* submitting vs. hold in reserve
- You want to pre-empt the predictable macro objections in the paper itself

## How AEJ: Macro review works (re-verified 2026-11-24; re-confirm on the official AEA pages)

- Managed by the **Editor** (Ayşegül Şahin, 检索于 2026-11-24；以官网为准) and **coeditors**. The editorial-policy page still describes **single-blind** review (author known to the referee; referees anonymous to the author), but since fall 2026 the AEA is running a **three-year RCT of author-anonymized review** across the AER, AER: Insights and the four AEJs: every submission must be anonymized (separate title page), and papers in the treatment arm reach referees with no author-identifying information. Do not count on reputation or name recognition reaching the referee.
- **Desk rejection** is possible without referees; editorial decisions weigh the probability of meeting AEJ: Macro standards, **breadth of topic, and interest to the AEJ: Macro audience**.
- After conditional acceptance, the **AEA Data Editor** runs the reproducibility check before publication (see `aejmac-replication-package`).

## The predictable macro objections (pre-empt each in the paper)

| Objection a macro referee raises | Where it lands | Pre-emption |
|---|---|---|
| "The identifying assumption is not defended" (Cholesky ordering, sign set, exclusion) | identification | Argue the assumption economically; show robustness to alternatives (`aejmac-identification`) |
| "The shock is anticipated / endogenous" | identification | Show unpredictability from macro history; use narrative/high-frequency instruments |
| "This is a Great-Moderation / pre-ZLB artifact" | robustness | Sample splits across the breaks, baseline shown alongside (`aejmac-robustness`) |
| "Calibration is undisciplined / free parameters" | theory-model | Source every parameter; targeted + untargeted moments; sensitivity |
| "The counterfactual ignores the Lucas critique" | theory-model | Argue policy-invariance of estimated parameters |
| "SVAR and LP would disagree" | robustness | Run the cross-method check and show agreement |
| "Set-identified results reported as a point" | identification / tables | Report the identified set / median-target with a band |
| "Not broad enough for AEJ: Macro" | topic / positioning | Re-frame for general interest; name the audience (`aejmac-topic-selection`) |
| "Results not reproducible" | replication | Build the openICPSR package early, incl. simulation code |

## Calibrating the odds

- **Desk-reject risk is high when**: breadth is thin (a field-specialist paper), the contribution sentence is missing, or the headline quantity is buried. Fix with `aejmac-topic-selection` / `aejmac-literature-positioning` / `aejmac-writing-style` *before* submitting.
- **R&R is likely when** the question is broad and the result credible but the robustness/identification defense is incomplete — referees will ask for the checks. Pre-running the obvious ones shortens the cycle.
- **Hold-in-reserve strategy**: run the decisive robustness checks before submission; keep a second tier ready to deploy in the response letter rather than front-loading every table.

## Coeditor requests & framing

- Authors may **request one or more specific coeditors** at submission; the editor usually follows requests that fit field, workload, and conflict rules (editorial policy, 检索于 2026-12-28；以官网为准). For a hybrid paper, pick a coeditor who can judge both the theory and the empirical side.
- The guidelines do not mention referee suggestions; if the form asks, name people who span the **theory and empirical** sides.
- State the **broad-interest claim and the headline quantity** plainly in the abstract and introduction, not in a cover letter: the guidelines say a cover letter is not required and should only carry substantive information (coeditor conflicts, data-access limitations).

## Checklist

- [ ] Each predictable macro objection above has a one-paragraph + one-exhibit answer in the paper
- [ ] Desk-reject risk assessed (breadth, contribution sentence, headline visibility)
- [ ] Decisive robustness/identification checks run before submission
- [ ] Second-tier checks identified to hold in reserve for the response
- [ ] Coeditor request considered; referee suggestions, only if the form asks, span the relevant theory/empirical communities
- [ ] Manuscript anonymized per the current submission guidelines (title page separate); nothing in the argument leans on who the authors are

## Anti-patterns

- Submitting before the obvious adversarial robustness check is run
- Relying on author reputation or leaving identifying details in the manuscript (submissions must now be anonymized; some referees will not know who wrote it)
- A paper a desk editor cannot pitch as broad-interest in one sentence
- Front-loading every conceivable robustness table, leaving nothing for the response
- Suggesting only referees from one camp for a hybrid paper, if the form asks for names

## Output format

```
【Top 3 objections this paper invites】1) ... 2) ... 3) ...
【Pre-emption status】answered-in-paper / needs-work for each
【Desk-reject risk】low / medium / high + why
【Run-now vs. reserve checks】...
【Coeditor request】name(s) + field fit, or none
【Next step】aejmac-submission
```
