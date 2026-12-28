---
name: sigcomm-camera-ready
description: Use when preparing the final version of an accepted ACM SIGCOMM paper — clearing shepherd approval, checking whether SIGCOMM 2027's PACMNET final format and deadline have been published (the page still shows the 2026 TAPS proceedings rules), de-anonymizing author and deployment identity, appendix-necessity approval, reflow after a class change, and releasing the public artifact by the badge deadline.
---

# SIGCOMM Camera Ready

Use this after acceptance. Reopen the current camera-ready instructions, ACM's production
requirements, and your shepherd's HotCRP thread before finalizing.

**What is and is not known for SIGCOMM 2027 (checked 2026-12-27).** Accepted papers appear in
**PACMNET**, every acceptance is conditional on the shepherd's approval, and the official
publication date is **July 18th, 2027** for papers accepted after a minor revision. The 2027
camera-ready page, however, **still carries the SIGCOMM 2026 text**: a July 3, 2026, 23:59 UTC
deadline, TAPS, and a `\documentclass[sigconf,9pt]{acmart}` proceedings format. That page predates
the move to PACMNET, so the 2027 deadline, page budget, class options and production route are all
unpublished as of 2026-12-28; wait for the updated page or the publication chairs. Authors who accept the invitation to
present must also supply a **video** and an in-person presenter for a small-scale discussion
session.

## Clear the shepherd first

At SIGCOMM the shepherd gates the final version. Before you polish anything:

- Map each review and meta-review concern to a concrete edit and confirm the mapping with the
  shepherd through HotCRP comments — do not assume silence is approval.
- The shepherd also **approves whether any appendix is necessary**; be ready to justify each
  appendix or fold it into the body, and expect to remove one that is not load-bearing.
- Do not strengthen the accepted contribution into something reviewers never evaluated;
  camera-ready is clarification and integration, not a new result.

## De-anonymization sweep

| Anonymized in submission | Restored for camera-ready |
|---|---|
| Author names, affiliations, ORCIDs | Full author block in ACM metadata and PDF |
| Acknowledgments and funding | Restored, spelled out |
| Deployment / system / company names | Real names where the paper's honesty needs them |
| Anonymized artifact links | Public, licensed, citable archive with a DOI |
| Third-person self-citation | Natural first-person where it improves clarity |

Test every restored link from a logged-out browser, and confirm the artifact archive is the
one the paper actually points to.

## Reflow after the class change

Moving `acmart` from the submission options (`sigplan,review` in 2027) to whatever final format
the 2027 instructions name — possibly a different PACMNET layout — changes spacing, and adding the author
block, acknowledgments, and funding lines consumes room the anonymous draft did not use.
Recheck every page break, figure placement, and wide table after the flip; multi-panel
measurement plots and full-width topology figures are the usual overflow culprits. Keep
section, theorem-if-any, and equation numbering stable so the review record stays traceable
to the final text.

## The TAPS pipeline (SIGCOMM 2026 rule — 2027 route not yet published)

SIGCOMM 2026 finals went through the ACM Publishing System, which regenerates the PDF from your
source, so local-only PDF tweaks will not survive:

```text
# TAPS-facing checklist
[ ] Upload BOTH the final PDF and the complete LaTeX/Word source to HotCRP
[ ] acmart.cls (or ACM Word template), unmodified class options
[ ] Correct ACM rights/CCS concepts and keywords entered
[ ] All fonts embedded; figures at publication resolution
[ ] References complete with DOIs; artifact/DOI links live
[ ] Shepherd HotCRP comment recording final-version approval
```

Fix problems in the **source**, recompile, and re-check the TAPS-produced PDF rather than
editing the PDF by hand.

## Release the artifact on its own clock

Artifact evaluation and badge assignment run on a separate schedule from the paper deadline.
Once anonymity no longer applies, publish the code, traces, topologies, and configuration to
a permanent archive with a DOI, and submit to the artifact-evaluation committee for the
badges you can honestly support (see `sigcomm-artifact-evaluation`). A public artifact by the
badge deadline is also what makes a paper eligible for the reproducibility recognition the
venue prizes.

## Output format

```text
[Camera-ready status] Ready / Needs fixes / Blocked
[Shepherd] concerns mapped, appendix necessity, HotCRP approval — status
[Final package] 2027 instructions found yes-no / PDF + source / acmart options / rights / fonts / references
[De-anonymization] authors / funding / deployment names / artifact links
[Artifact] public archive + DOI + AEC submission — status
[Remaining owner] <person -> task>
```
