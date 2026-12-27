---
name: infocom-camera-ready
description: Use when preparing an accepted IEEE INFOCOM paper for its IEEE Xplore camera-ready, covering de-anonymization, the IEEEtran final format and page budget, the IEEE electronic Copyright Form (eCF), PDF eXpress validation, the author-registration requirement, integrating reviewer-required changes without scope creep, and permanentizing any released artifact links.
---

# INFOCOM Camera Ready

Use this after acceptance. INFOCOM papers publish in the **IEEE INFOCOM Proceedings and IEEE
Xplore**, so the camera-ready is an **IEEE production step** with hard mechanical gates: the IEEE
**electronic Copyright Form (eCF)** and **PDF eXpress** validation, plus an **author-registration**
requirement. Reopen the current Final Paper Submission Guidelines, the decision email, and the
registration page before advising (INFOCOM 2026 final paper: 9 Jan 2026, US ET). As of 2026-12-28
the INFOCOM 2027 final-paper guidelines and camera-ready date were not on the public site; the
mechanics below are the 2026 ones unless marked 2027.

## Camera-ready audit

- **De-anonymize completely:** restore the author block, affiliations, ORCIDs, acknowledgements,
  funding/grant numbers, and the real tool/testbed/repository names that double-blind forced you to
  hide.
- **Apply the final IEEEtran format** within the page budget (10 pages max, ≤9 of text incl.
  appendices) and any camera-ready page allowance the acceptance letter states. The INFOCOM 2027
  registration page lists an additional page charge of **US$100 per page**; how many extra pages are
  allowed was not stated there.
- **Complete the IEEE eCF:** submit the electronic copyright transfer; EDAS auto-directs you to the
  eCF site. Add a first-page copyright notice only as the
  current instructions direct; the 2026 page read does not mention one.
- **Pass PDF eXpress:** run the final PDF through IEEE PDF eXpress to produce an Xplore-compliant
  file, then upload it to EDAS. A PDF that fails PDF eXpress is not published.
- **Meet the author-registration rule:** INFOCOM 2027 requires at least one author (students
  included) to pay a **full-rate** member or non-member registration before the final version is
  uploaded, and the paper must be presented. The 2027 page lists author registration by 27 January at
  US$1,450 (ComSoc member), US$1,500 (IEEE/sister society), US$1,700 (non-member). "One registration
  covers up to three main-conference papers" is the INFOCOM **2026** rule; the 2027 pages read on
  2026-12-28 do not state a ratio.
- **Integrate reviewer-required changes** from the reviews faithfully — without strengthening claims
  beyond what was evaluated.
- **Permanentize any release:** if you released an artifact, replace any anonymized link with a
  public, licensed, DOI-issuing archive and update the paper to point at it. For INFOCOM 2026 the
  suggested wording was a closing sentence in the Conclusion giving public access to code/data.
- **Keep the AI disclosure:** a "Use of AI Disclosure" section required at submission (INFOCOM 2027)
  stays with the paper; update it if the final version used AI tools further.

## De-anonymization sweep

| Anonymized at submission | Restore at camera-ready | Watch for |
|---|---|---|
| Author block, affiliations, ORCID | Full, correctly ordered | Wrong order breaks the Xplore citation |
| Tool / testbed / system name | Real name throughout text, figures, release | A leftover placeholder in a caption |
| Acknowledgements, funding | Restored | Grant numbers required by funders |
| Self-citations (third person) | Natural first-person where it aids clarity | Over-correcting into double-citation |
| Anonymized artifact link | Public archive DOI | The old anonymized URL surviving in a footnote |

## IEEE Xplore production checks

```text
[Template]   IEEEtran, correct preamble; no manual margin/font edits; within the page budget
[eCF]        IEEE electronic copyright form completed via EDAS; page-1 notice only if instructed
[PDF eXpress] final PDF validated through IEEE PDF eXpress and uploaded to EDAS
[Registration] at least one author registered at the full rate; papers-per-registration ratio
             checked (INFOCOM 2026: up to three)
[Metadata]   title, authors+ORCID, abstract, and indexing terms match the final PDF in EDAS;
             author list and order must be identical to the EDAS metadata (INFOCOM 2027 guidelines)
[References] complete and consistent; DOIs where available; within the reference allowance
[Figures]    vector where possible; readable in print; captions self-contained
[Links]      any artifact/data link resolves from a logged-out browser
```

## Worked example: integrating a required change

The reviewers required tuning a baseline and stating an assumption's limit. Camera-ready move:
report the re-tuned baseline's numbers in the existing results table, add one sentence in the system
model justifying the assumption and one in the limits paragraph bounding it, restore the real
simulator/tool name throughout, and point any released package at its now-public DOI archive —
without expanding the claim the TPC accepted.

## Hedged logistics

- The camera-ready date, any purchased-extra-page allowance, the registration-to-papers ratio, and
  eCF/PDF eXpress mechanics change each cycle; confirm against the decision email and the current
  Final Paper Submission Guidelines rather than a prior year.

## Output format

```text
[Camera-ready status] ready / needs fixes / blocked
[De-anonymization] author block / tool name / acks / links restored? yes/no
[IEEE gates] eCF complete? PDF eXpress passed? author registered? yes/no
[Reviewer-change map] <required change -> final edit, no scope creep>
[Release] anonymized link replaced by DOI archive? yes/no/na
[Remaining owner] <person -> task before the final-paper deadline>
```
