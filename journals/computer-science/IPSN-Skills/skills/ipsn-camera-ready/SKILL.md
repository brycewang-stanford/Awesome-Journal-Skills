---
name: ipsn-camera-ready
description: Use when preparing an accepted IPSN-lineage paper for camera-ready, covering de-anonymization, the ACM template, which publisher's rights and metadata rules apply (ACM for SenSys regular papers, IEEE for the last IPSN), integrating required changes without scope creep, permanentizing dataset/firmware links, and the artifact-badge handoff.
---

# IPSN Camera Ready

Use this after acceptance. Settle **which publisher** handles the edition first, because the rules
conflict. IPSN papers appeared in both the ACM Digital Library and IEEE Xplore, but **IPSN 2024 was
published by IEEE**: authors kept the ACM template and had to *remove* the ACM copyright footer, the ACM
Reference Format and the CCS concepts, then uploaded through IEEE CPS. The merged successor publishes
regular papers with **ACM** (open access) and demo/poster abstracts with **IEEE**. Reopen the current
successor author instructions, the decision email, and the artifact/registration pages before advising.

## Camera-ready audit

- **De-anonymize completely:** restore the author block, affiliations, acknowledgements, funding, and
  the real board/testbed/tool names and dataset links that double-blind forced you to hide — and
  restore any lab-logo board photos or scope screenshots you anonymized.
- **Apply the final format:** the ACM template, within the current page budget (SenSys 2027: ≤12 pp
  plus references and appendices; IPSN 2024: ≤12 pp inclusive), two-column 9 pt, with the camera-ready allowances the
  acceptance letter states.
- **Complete the publisher's metadata:** title/abstract, author order, **ORCIDs**, keywords, and the
  **DOI** once assigned. For an ACM-published paper add the **CCS concepts** and the ACM rights text;
  for an IEEE-published one follow the IEEE copyright form and leave the ACM blocks out.
- **Plan the open-access cost:** ACM proceedings are open access since January 1, 2026. Authors outside
  an ACM Open institution pay an APC unless they get a waiver. The SenSys 2027 call gives no
  amount; ACM's general rate for 2027 conferences is USD 500 for ACM/SIG members and USD 750 for
  non-members.
- **Integrate required changes** from the reviews faithfully — without strengthening claims beyond
  what was evaluated (no new "state-of-the-art" the reviewers never saw).
- **Permanentize the dataset/firmware:** replace every anonymized link with a public, licensed,
  DOI-issuing archive (Zenodo / IEEE DataPort / figshare), and update the paper's release statement.
- **Confirm registration and presentation:** one full (non-student) registration per paper by the
  camera-ready deadline, and one author presenting in person at CPS-IoT Week (SenSys 2027).

## De-anonymization sweep

| Anonymized at submission | Restore at camera-ready | Watch for |
|---|---|---|
| Author block, affiliations, ORCID | Full, correctly ordered | Wrong author order breaks the DOI citation |
| Board / testbed / tool names | Real names throughout text, figures, artifact | A leftover placeholder name in a caption |
| Board photos, scope screenshots | Un-blurred with lab context restored | A watermark you forgot to bring back, or one you forgot to remove |
| Dataset / firmware links | Public DOI archive | The old anonymized URL surviving in a footnote |
| Acknowledgements, funding, facilities | Restored | Grant numbers and testbed-facility credits required by funders |
| Self-citations (third person) | Natural first-person where it aids clarity | Over-correcting and double-citing |

## Production checks (use the rows for your publisher)

```text
[Template]   ACM Primary Article Template, current revision; two-column 9 pt; no manual margin edits
[ACM metadata] ACM-published: title, abstract, authors+ORCID, CCS concepts, keywords match the PDF
[IEEE checks]  IEEE-published: ACM footer/reference format/CCS removed; IEEE copyright form done
[References]  complete, consistent, DOIs where available
[Figures]     vector where possible; board photos readable in print; captions self-contained
[Rights]      correct ACM (and/or IEEE) rights statement on the first page
[Links]       every dataset/firmware link resolves from a logged-out browser
```

## Worked example: integrating a required change

The reviewers required reporting per-site false-alarm rates instead of a single pooled number and
adding the measured energy conditions. Camera-ready move: add the per-site table, add one sentence
naming the power-measurement instrument and clock, restore the real board name in the setup figure,
and point the release statement at the now-public DOI-archived dataset — without expanding the
detection claim the reviewers accepted.

## Artifact-badge handoff

The camera-ready and the artifact evaluation are separate deadlines. Do not wait for the artifact
result to finalize the paper, but do make the paper's release statement consistent with the badges
you are pursuing (Available at minimum; Functional and Results Reproduced are the other two in SenSys
2027). Add any badge acknowledgement only per the
current instructions.

## Hedged logistics

- Page allowances, metadata fields, whether the edition lists in ACM DL, IEEE Xplore, or both,
  rights-form mechanics, and exact camera-ready dates change each cycle and across the merger; confirm
  against the decision email and current successor instructions rather than a prior IPSN year.

## Output format

```text
[Camera-ready status] ready / needs fixes / blocked
[De-anonymization] author block / board+testbed names / imagery / links restored? yes/no
[Metadata] publisher identified (ACM / IEEE); its metadata and rights form complete? yes/no
[Reviewer-change map] <required change -> final edit, no scope creep>
[Open science] anonymized dataset/firmware links replaced by DOI archive? yes/no
[Remaining owner] <person -> task>
```
