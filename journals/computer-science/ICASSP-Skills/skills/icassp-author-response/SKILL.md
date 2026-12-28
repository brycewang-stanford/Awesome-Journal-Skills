---
name: icassp-author-response
description: Use when drafting an ICASSP rebuttal or author response to reviews, covering the short, optional author-response window, the single-blind setting, answering signal-processing objections from the four-page record in a text that goes to the committee and area chairs and not back to the reviewers, and writing for the technical-committee decision rather than for tone.
---

# ICASSP Author Response

Use this after ICASSP reviews are released. First confirm whether the current cycle even runs a
rebuttal. The 2026 and 2027 paper kits both describe a week-long window before decisions, and the
2027 editorial policies promise **at least one week** for an **optional** rebuttal. The 2027 dates
and length limit were not on the public pages; they come with the reviews.

## What the rebuttal is and is not

- It is a **short reply** to the reviews. The official pages describe no revised-PDF upload at this
  stage; argue from what you already submitted.
- The rebuttal goes to the **technical-committee and area chairs and is not shared with the original
  reviewers**, and chairs may decide how much weight to give it. There is no discussion afterwards.
- ICASSP is **single-blind**, so your identity is known; write professionally and do
  not attempt to re-establish anonymity or drop identifying hints to sway a reviewer.
- The audience is the **area/technical-committee decision**: give whoever aggregates the reviews
  a clean reason to accept, not a point-by-point defense that wins arguments but not the paper.

## Triage before drafting

1. Separate **factual errors in the review** (a metric misread, a missed baseline that is in the
   paper) from **legitimate gaps** (a missing comparison, an unreported condition).
2. Fix the factual errors first with an exact pointer: "Table 2, row 3 already reports this."
3. For real gaps, concede cleanly and scope a **camera-ready** clarification that adds no
   unsupported new claim — the four pages you submitted are the evidence of record.
4. Rank concerns by decision weight; one resolved correctness objection outranks five answered
   style notes.

## Signal-processing reviewer pushback patterns

| Pushback | What it signals | ICASSP-ready fix |
|---|---|---|
| "The baseline is not the current strong method" | Reviewer knows the task's state of the art | Name the specific stronger baseline you did compare, or concede and scope it for camera-ready |
| "Which SNR / condition does this hold at?" | The reported number hides its operating point | Point to the sweep or table cell; if only one condition was tested, say so plainly |
| "Metric is not the one this task uses" | Measurement mismatch (e.g., accuracy where SI-SDR belongs) | Report the field-standard metric if you have it, or explain why yours is defensible |
| "No significance / spread over runs" | One-seed result | Cite the multi-run spread if present; otherwise concede it as a limitation |
| "This is a known result / prior art" | Novelty challenge | Cite the exact delta versus the named prior work in one sentence |

## Drafting pattern

1. Open with the single most decision-critical correction or concession.
2. Anchor each point to an exact location in the submitted paper (table, figure, equation, line).
3. State the signal-processing consequence, not just the fact.
4. Promise only camera-ready wording or clarification fixes that stay within the accepted claim.

## Micro-example

Reviewer objection: the enhancement gain is reported only at one SNR, so the improvement may not
generalize. Reply skeleton:

1. Concede the main table fixes SNR at one value for space.
2. Point to Fig. 3, which already sweeps 0-15 dB and shows the gain persists.
3. Note the trend is monotone, so the single-SNR table is representative, not cherry-picked.
4. Offer one camera-ready sentence stating the operating range explicitly.

## Calibration for a short window

- Reply **early**; ICASSP rebuttal windows are brief and a late, exhaustive reply is worth less
  than a prompt, precise one.
- Do not paste new derivations or fresh result tables the chairs cannot verify against the
  submitted PDF.
- Keep within any stated length/format cap; if none is stated, be concise anyway — committee
  members read many rebuttals in one sitting.

## Output format

```text
[Rebuttal exists?] yes (dates) / no this cycle / unverified
[Priority issue] <reviewer concern>
[Decision dimension] correctness / novelty / evidence / clarity / metric-fit
[Draft response] <ICASSP-ready text, anchored to submitted paper>
[Evidence anchor] <table/figure/equation/line>
[Camera-ready promise] <scoped fix that adds no new claim>
```

## Currency note

The rebuttal rules were read on 2026-12-27 from the ICASSP 2027 paper kit and editorial policies
(see `../../resources/official-source-map.md`). Whether a rebuttal
recurs, and its dates and length, are cycle-specific — verify on the current call before drafting.
