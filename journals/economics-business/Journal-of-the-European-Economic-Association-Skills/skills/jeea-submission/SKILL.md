---
name: jeea-submission
description: Use when running the final pre-submission preflight for the Journal of the European Economic Association (JEEA) via the EEA submission system — EEA membership gate, submission fee, single-blind format, online appendix, alt text, and the data-policy and disclosure declarations. Final checks; it does not draft content.
---

# Submission Preflight (jeea-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on the EEA / JEEA portal
- Unsure which files, fees, and declarations the submission expects
- Confirming the format and required statements are JEEA-compliant
- Checking the membership gate and fee before you reach the payment step

## Process facts (source map refreshed 2026-06-20; rules re-verified 2026-11-23)

- JEEA is the **EEA's general-interest journal**, published by **Oxford University Press** (Online ISSN 1542-4774; Print ISSN 1542-4766). Submission starts through the **EEA member area**; after payment, a "Submit a paper to JEEA" link appears.
- **Membership gate:** the **submitting author must be a current EEA member** to submit *and* to resubmit a revised paper (join/renew via the EEA site).
- **Submission fee:** a **standard submission fee of €100 is in force (introduced Feb 1, 2026; re-verified 2026-06-22)**, paid through the EEA membership profile at submission; **waived if the submitting author and all coauthors are based in low- and middle-income countries** (World Bank classification; contact the EEA central office **before** submitting); non-refundable. Re-confirm the live EEA fee page before paying.
- **Single-blind review:** referees see the authors; manuscript anonymization is **not** required, but keep tone and self-citation professional.
- **Editorial flow:** a **co-editor** reads first and may **desk-reject without review**; otherwise it goes to referees, with a **fast-decision target (≈8 weeks where possible)**.
- **Data & code:** for empirical/simulation/experimental work, JEEA applies **DCAS**; the **JEEA Data Editor verifies replication before formal acceptance**, packages are posted to the **JEEA Zenodo community**, and the package ZIP is submitted through the online data submission platform at Editorial Express (prepare via `jeea-replication-package`).
- **AI / disclosure:** AI use beyond spelling and grammar checks should be explicitly disclosed and precisely described; a "Disclosure Statement" page is uploaded at step 4 of the online form unless every author selects "nothing to disclose"; the paper itself states its sources of financial support; a contribution statement is required for papers with **five or more coauthors**.

## Preflight checklist

### Format & style
- [ ] Manuscript prepared per the current JEEA author guidelines
- [ ] Abstract present and concise; title and affiliations on the title page; keywords and JEL codes ready if the form asks (the guidelines do not state them)
- [ ] Alt text prepared for images, graphs, **and tables** at submission; online appendix uses A, B, etc. labels where needed
- [ ] Figures and tables legible and self-contained; SEs / confidence sets reported rather than significance asterisks (pack advice, not a stated JEEA rule)
- [ ] Online appendix (if any) carries auxiliary results/proofs; the main paper is self-contained
- [ ] References complete and consistent (no format is stated for a first submission; accepted papers must match a recent JEEA issue as closely as possible)

### Files & fees for the EEA portal
- [ ] Main manuscript file ready in the required format
- [ ] **EEA membership confirmed for the submitting author**; submission fee ready (€100) or LMIC exemption applies
- [ ] Online appendix / supplementary files attached if applicable
- [ ] Studies needing ethics review: IRB approval documentation ready; RCT registration number, if registered, in the acknowledgement footnote (registration encouraged, not mandatory)

### Declarations & policy
- [ ] Data-availability statement consistent with DCAS; replication package assembled or in progress (`jeea-replication-package`)
- [ ] "Disclosure Statement" page ready for step 4 of the online form (or "nothing to disclose"); funding sources stated in the paper; contribution statement if five or more coauthors
- [ ] Confirmed the paper is not under review elsewhere; AI not listed as an author
- [ ] For restricted data: exemption / limited-access request stated **now**, in the cover letter at initial submission

## Sequencing the final steps

The order of the last mile matters because two of the gates are administrative, not editorial:

1. **Confirm EEA membership for the submitting author first** — without it you cannot start (or resubmit).
2. **Have the fee ready** (€100) or confirm the LMIC exemption applies to **all** coauthors.
3. **Run the content preflight** (format, alt text, abstract, online appendix).
4. **Confirm the replication package is in progress** (`jeea-replication-package`) — it is not needed to submit, but it gates acceptance, so do not leave it to the end.
5. **Prepare declarations** (data-availability, disclosure/COI, funding) and confirm the paper is not under review elsewhere.

Do not pay the fee before the membership and content checks pass — a failed gate after payment wastes the cycle.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jeea-skills   # from a clone of the AJS repository
```

It reports, with a location for each finding:

- this venue's machine-readable limits, review mode and required statements, when the venue has a
  rules block (`--list-venues`);
- citations ↔ references;
- table and figure numbering, cross-references and standard-error notes;
- abstract numbers traced to the tables;
- placeholders and tracked changes.

With the Research Toolkit pack installed, `rt-submission-readiness` runs the same check as stage 0
of the full pre-submission pipeline (scorecard → referee panel → polish → cover letter). Anything
it lists as *not checked* still needs the manual items below.

## Anti-patterns

- Submitting when the submitting author is not an EEA member (hard gate, also blocks resubmission)
- Exhibits a generalist cannot read, or that show stars instead of magnitudes
- Treating the paper as a field submission with no general-interest hook (desk-reject bait)
- Forgetting the LMIC fee exemption applies only if **all** coauthors qualify
- Leaving the data/code package until acceptance — the Data Editor check gates acceptance
- Assuming the portal anonymizes for you — review is single-blind, but keep tone/self-citation clean

## Output format

```
【Membership + fee】submitting author is EEA member; €100 ready or LMIC exemption? [Y/N]
【Format/style】abstract + title page + alt text ready? [Y/N]
【Online appendix】auxiliary results only; main paper self-contained? [Y/N]
【Data policy】DCAS statement + package in progress? [Y/N]
【Declarations】disclosure / COI / funding prepared? [Y/N]
【Next step】submit via the EEA member-area flow → jeea-referee-strategy for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — 8-section pre-submission self-check
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official EEA / OUP URLs behind every fact
