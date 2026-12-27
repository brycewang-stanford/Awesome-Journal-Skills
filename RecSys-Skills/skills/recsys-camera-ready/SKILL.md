---
name: recsys-camera-ready
description: Use when preparing an accepted ACM RecSys paper for camera-ready, covering ACM two-column de-anonymization and reflow, the ACM Digital Library rights/copyright form, metadata and DOI, integrating reviewer-requested fixes without overreach, releasing the previously-anonymous code/data repository publicly, and registration and presentation obligations.
---

# RecSys Camera Ready

Use this after a RecSys acceptance. Reopen the current camera-ready instructions, the ACM rights
form, the registration page, and the decision email before advising authors. RecSys 2027 Main Track
dates (23:59 AoE, read 2026-12-27): notification June 24, **camera-ready July 8, 2027**, **TAPS
completion and recorded video July 15, 2027**. By July 8 at least one author must be registered and
the presenting author named. Every accepted long and short paper owes the video, whether it is an
oral or a poster. (2026 history: camera-ready July 27, video within one week after.)

If the corresponding author's institution is not in ACM Open, an APC applies unless ACM grants a
waiver, which it calls rare: **$500 ACM/SIG member / $750 non-member at the 2027 subsidised rate**
($250 / $350 in 2026). Check the ACM Open list before the rights form.

## Camera-ready audit

- Convert the anonymous submission to the public proceedings version: names, affiliations,
  acknowledgements, funding, platform names where allowed, and the public repository link.
- Apply the current final-page limit and the ACM two-column template; complete the **ACM rights
  and copyright form** and confirm title/abstract metadata and author order for the DOI.
- **Do not touch the author list.** For 2027 names, order and affiliations have been frozen since
  April 1, 2027, and the call extends that to camera-ready versions.
- Integrate the fixes reviewers asked for without changing the accepted contribution beyond normal
  clarification.
- Keep the methods-section description of any AI use in the research, and collect ORCID iDs for all
  authors, as the 2027 call asks.
- Release the previously-anonymous artifact: replace the anonymized repository mirror with a
  public, licensed, citable archive, and test every link from a logged-out browser.
- Confirm registration and presentation obligations — RecSys 2027 requires at least one author to
  register by July 8 and present **in person**; papers not presented may be removed from the
  proceedings at the Program Chairs' discretion.

## ACM two-column reflow

- Flipping the template from anonymous to camera-ready mode changes spacing; recheck every page
  break, figure placement, and the width of every ranking table after the flip.
- Wide offline/online comparison tables and multi-panel figures often need full-column or
  full-width spans; verify nothing is clipped at a column boundary.
- Material that fit the anonymous body can overflow once the author block, acknowledgements, and
  funding lines return; plan the trim before deadline night.
- Keep table, figure, and section numbering stable so the reviews, clarification, and meta-review
  remain traceable to the final text.

## De-anonymization sweep

| Item stripped for review | Camera-ready action |
|---|---|
| Author block, affiliations | Restore exactly as entered in EasyChair by the abstract deadline |
| Acknowledgements, funding | Reinstate; confirm grant numbers |
| Platform / dataset provenance | Restore only what policy and data agreements allow |
| Anonymous repository mirror | Replace with the public, licensed, DOI-able archive |
| Third-person self-citations | Rewrite to first person where it improves clarity |

## Worked example: landing a reviewer request

The reviews accepted the paper on condition that the equal-budget tuning protocol move from the
appendix into the main text. Camera-ready move: add two sentences to the experimental setup
naming the shared grid and budget, keep the full grid in the appendix, and add one line to the
abstract that the gain is over tuned baselines — without introducing any number the reviewers did
not see.

## Hedged logistics

- The final-page allowance for camera-ready, registration pricing, and ACM rights-form mechanics are
  not stated in the 2027 Main Track call (read 2026-12-28); confirm against the decision email and the
  proceedings instructions rather than a prior year.

## Output format

```text
[Camera-ready status] Ready / Needs fixes / Blocked
[Final package] <PDF / source / bib / ACM rights form / metadata / public artifact>
[Policy checks] <page limit / authors unchanged / APC / TAPS and video / registration / presentation / artifact release>
[Reviewer-change map] <requested fix -> final edit>
[Remaining owner] <person -> task>
```
