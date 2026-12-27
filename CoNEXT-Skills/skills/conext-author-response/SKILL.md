---
name: conext-author-response
description: Use when drafting ACM CoNEXT author responses, above all the one-shot "major" revision package (revised paper, cover letter, change-marked version) that must stay double-anonymous, map every "minimum necessary change" to a concrete edit, and survive a single re-review, plus what to do if the PC contacts you although the call describes no rebuttal.
---

# CoNEXT Author Response

Use this after CoNEXT reviews are released. The CoNEXT call describes **one speaking turn**: if you
receive a **one-shot major revision**, a full, journal-style revision package that is re-read exactly
once, "to the extent possible" by the same reviewers. **The 2025, 2026, and 2027 calls and date lists
mention no initial rebuttal** (checked 2026-12-27), so do not plan on one. Everything you send must
respect double-anonymity: the letter itself must not reveal authors, institutions, testbeds, or
repository ownership.

## Triage

- Answer what affects the decision: significance, soundness, measurement quality, baseline fairness,
  clarity, and reproducibility.
- Use evidence that already exists or that the revision will concretely add — never a vague promise.
- Correct factual misreadings first; a reviewer who misread a figure or a testbed setup is often
  persuadable.
- Keep every word anonymous. Do not name your system's real name, your institution, your operator
  partner, a grant, or a private repository, even to strengthen a point.

## If the PC does contact you before a decision

No rebuttal is scheduled, but the PC chairs say they may reach out during review (for example about
ethical questions). Keep any reply short and decision-focused. One decision-critical point per reviewer beats an exhaustive reply.
Concede what is true, correct what is misread, and point to exactly where the answer lives in the
submitted paper or artifact. Do not paste large new results the reviewers cannot verify in the time
they have.

## The one-shot major-revision package (the distinctive CoNEXT move)

A major revision is a genuine, **one-shot** revision against a list of **minimum necessary
changes**. By the revision deadline (CoNEXT 2027: 28 May 2027 for December papers, 12 November 2027
for June papers) you must submit three things:

1. the **revised paper** (authors may be given up to two extra pages to address review comments);
2. a **cover letter** explaining the differences from the original submission;
3. an **additional version with the changes clearly marked**.

The paper remains under review meanwhile: submitting it elsewhere requires withdrawing it first. Your
decision email carries the detailed instructions and overrides this list. The letter is a **change ledger**: for every item on that list (and every
substantive reviewer request), either make the change and show it, or decline it with a reason.

```text
[MNC-1] Minimum-necessary change (quoted briefly)
        -> Action: DONE  | added the real-buffer testbed run, §5.2, Table 3; effect sizes reported
        -> Where: §5.2, Table 3; artifact/testbed/rq2/
[MNC-2] Minimum-necessary change
        -> Action: DECLINED (with reason) | the requested baseline needs operator telemetry we
           cannot release without breaking anonymity/agreement; added a limitation note instead (§6.1)
[R2.1]  Reviewer request (not on the MNC list)
        -> Action: PARTIAL | added the ablation; the larger multi-site deployment is out of scope
           for the revision window and is noted as future work
```

The rule that turns a one-shot revision into an acceptance: **no silent omissions.** A
minimum-necessary change that is neither done nor explicitly declined is exactly what the single
second read punishes. The call says reviewers judge the revision primarily on whether it meets the
listed requirements, so expect each item to be checked against the revised PDF.

## Reviewer pushback patterns

| Pushback | What it signals | CoNEXT-ready response |
|---|---|---|
| "Evaluated in simulation, not on real hardware" | Platform-realism doubt | Add a testbed/deployment run on the real target, or scope the claim and name the gap as a limitation |
| "The baseline is not tuned/fair" | Soundness doubt about the comparison | Re-run with an equal, documented configuration; report the new numbers, or justify the choice |
| "Does this generalize beyond one path/network?" | External-validity limit | Add vantage points or subjects, or scope the claim and name the limit |
| "The measurement is a proxy for the real outcome" | Construct-validity objection | Add the ground-truth subset or bound the proxy; state the residual threat plainly |
| "The artifact does not run / is missing" | Reproducibility gap | Fix and re-anonymize the artifact; describe the run path in the letter |
| "Contribution overlaps prior work X" | Novelty/delta doubt | Sharpen the delta sentence; add the missing comparison |

## Anonymity in the letter (easy to slip)

- Refer to your own prior work in the third person, as in the paper.
- Describe artifact and testbed changes without linking to an identity-revealing repository or an
  internal hostname; use the anonymized location.
- Do not thank a named collaborator, operator partner, or funder inside the response.

## Calibration

- Respond to the criterion the reviewer actually raised, not the one you would rather defend.
- Letter length and format, and the exact revision window, vary by cycle; confirm the current
  instructions before sending.
- The reviewers decide; write the letter as evidence for an advocate, and make
  the revised paper — not the letter — carry the argument.
- Remember it is **one shot**: there is no second revision round, and a rejection bars the paper from every
  CoNEXT deadline for 12 months from its initial submission. Leave nothing on the list unaddressed.

## Output format

```text
[Turn] one-shot major-revision package / reply to a PC query
[Package] revised paper + cover letter + change-marked version present? yes/no
[Priority issue] <reviewer concern>
[Decision dimension] significance / soundness / measurement quality / baselines / clarity / reproducibility
[Change ledger] <minimum-necessary change -> DONE/PARTIAL/DECLINED + where in paper/artifact>
[Anonymity check] <no identity leak in the letter: passed/issues>
```
