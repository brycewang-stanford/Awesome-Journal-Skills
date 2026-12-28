---
name: cscw-camera-ready
description: Use when a CSCW paper is accepted and enters PACMHCI production — executing minor-change conditions, deanonymizing text and artifacts, ACM journal e-rights and TAPS steps, issue assignment, and the separate track of presenting at the next CSCW conference.
---

# CSCW Camera-Ready and Production

Acceptance at CSCW starts two parallel tracks that most venues fuse into one: the
paper becomes a **journal article in PACMHCI** on ACM's production schedule, and
separately the authors are **invited to present at the next CSCW conference**. Keep
the tracks distinct in your planning — the article's publication and the talk's
logistics run on different clocks with different owners.

## Track 1: the PACMHCI article

**Execute the conditions first.** Many acceptances arrive as Conditional Accept
with Minor Changes: a named list verified before the acceptance is final. Treat the
list as a contract — do the items, document where, and resist bundling in
unrequested rewrites that could reopen questions.

**Deanonymization is a build step, not a find-replace.** Reverse every layer the
submission masked:

- Restore authors, affiliations, and the acknowledgements section (people, funders,
  grant numbers) — this is the text most often still missing at the deadline
  because it never existed in any draft.
- Convert third-person self-citations back to first person where natural.
- Re-point anonymized repository links to the public, attributed release
  (`cscw-artifact-evaluation`'s release build), and verify each resolves.
- Revisit setting-level masking deliberately: some community pseudonyms were
  *promised to participants*, not merely required by review — those stay. Your
  consent documents, not the venue, govern what gets unmasked.

**ACM production mechanics.** Expect journal-standard steps: e-rights/copyright
forms, final source preparation through ACM's TAPS pipeline, ORCID for authors, CCS
concepts, and accessibility requirements (alt text, tagged PDFs). The precise
sequence and deadlines for PACMHCI CSCW articles were still 待核实 on 2026-12-27 (ACM's
author pages refused automated reads and the CSCW pages do not describe them) — take
them from the acceptance email and the live ACM author instructions, not from this file
or from CHI-trained habits.

**Open-access fee.** CSCW papers are published under ACM Open. When the corresponding
author's institution does not participate, ACM's subsidized 2027 rate for "Proceedings
of the ACM" articles is **$500** with at least one ACM/SIG member author and **$750**
with none (https://dl.acm.org/journal/pacmpl/open-access, read via search 2026-12-27);
the 2026 rate was $250/$350. No CSCW 2027 page repeats the amount, so confirm it at
acceptance.

**Issue assignment.** Historically CSCW papers appeared in paired annual issues
(e.g., Vol. 8: CSCW1 April 2024, CSCW2 November 2024). Recent CSCW issues carry plain
numbers: V9 N7 (November 2025), V10 N2 (April 2026), V10 N6 (October 2026). The pages
read on 2026-12-27 do not say how rolling acceptances map to issues — confirm your article's volume/issue/article
number when production tells you, then cite yourself accordingly.

## Track 2: the conference presentation

- Acceptance brings an *invitation* to present, not an obligation: accepted
  authors receive email instructions to request a slot, and an acceptance after the
  year's program is set is offered the following year — confirm which conference
  year your paper is assigned to before booking anything. The next edition at check
  time (2026-12-27): CSCW 2027, Philadelphia, PA, USA, October 16-20, 2027 (Loews
  Philadelphia Hotel).
- Registration and attendance obligations (who must register, remote options) were not
  posted when https://cscw.acm.org/2027/attend/ was read on 2026-12-27; recheck the page
  early, because travel budgets and visas move slower than production deadlines.
- Prepare the talk for CSCW's mixed audience: lead with the cooperative practice
  and the concept, not the pipeline; participant-voice slides need the same
  paraphrase discipline as the paper.

## Two-track checklist

| Item | Track | Owner | Verified against |
| --- | --- | --- | --- |
| Minor-change conditions executed and documented | Article | Lead author | Decision letter |
| Deanonymization build (text, links, acknowledgements) | Article | Lead author | Submission-era mask list |
| Consent-bound masks preserved | Article | Ethics owner | Consent forms |
| E-rights, TAPS, ORCID, accessibility | Article | Corresponding author | Live ACM instructions (待核实) |
| Public artifact release live and cited by DOI | Article | Artifact owner | `cscw-artifact-evaluation` |
| Conference-year assignment confirmed | Talk | Any author | Official email |
| Registration/attendance rules checked | Talk | Presenting author | cscw.acm.org/2027/attend/ (recheck; not posted on 2026-12-27) |

## Final sweep

```text
[Conditions]  each acceptance condition → location in final text
[Identity]    authors/acks restored; consent-bound pseudonyms intact
[Links]       every URL and DOI in the final PDF resolves (run a link check)
[Metadata]    title/abstract/author order identical across TAPS, the PDF,
              and the artifact release
[Two clocks]  production deadline and presentation logistics tracked separately
```

The venue facts here (conference dates, issue anchors) were verified 2026-12-27;
production-mechanics items are flagged 待核实 above because ACM instructions
arrive with the acceptance and override anything written down in advance.
