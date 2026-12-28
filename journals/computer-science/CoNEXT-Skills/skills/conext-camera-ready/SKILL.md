---
name: conext-camera-ready
description: Use when preparing the camera-ready of an accepted ACM CoNEXT paper for its assigned PACMNET issue — systematically de-anonymizing, completing PACMNET journal metadata and ACM rights/CCS/keywords, permanentizing artifact and DOI links, applying any revision-required changes, settling the open-access charge, and passing ACM production checks.
---

# CoNEXT Camera-Ready

Deliver the camera-ready for the **PACMNET** issue your paper was scheduled into. This is the step
where the double-anonymous manuscript becomes a citable ACM journal article, so two things dominate:
**systematic de-anonymization** and **complete journal metadata**. If your paper went through a
one-shot revision, this is also where you confirm every required change actually landed before the
deadline (CoNEXT 2027 — December cycle: 30 April 2027, after a major revision 30 July 2027; June
cycle: 11 October 2027, after a major revision 21 January 2028).

## De-anonymize systematically

The review copy was scrubbed of identity; the camera-ready must restore it *completely and only
where appropriate*:

```text
[Authors + affiliations]  add the real author block and affiliations
[Acknowledgments]         restore funding, grants, and collaborators
[Self-citation]           switch "prior work [12]" back to first person only where accurate
[System/testbed names]    restore real names of systems, testbeds, deployments
[Artifact links]          swap anonymized URLs for the permanent DOI-issuing archive
[Repository]              point to the real, public repository (not the anon service)
```

Do a dedicated pass: a leftover "Anonymous" or a dead anon-service link in the published article is a
visible production error.

## Complete PACMNET journal metadata

Because CoNEXT publishes in PACMNET, the camera-ready carries **journal** metadata, not just
conference proceedings fields:

- **ACM CCS concepts** and **author keywords** (required for ACM DL indexing).
- The **ACM rights/licensing** block (the e-rights form output) — CoNEXT/PACMNET is open access;
  confirm the exact license and copyright string from your rights form.
- **Author ORCIDs** (the call asks every co-author to obtain one) and correct affiliations.
- **Article processing charge:** ACM publications are fully open access since 1 January 2026. There is
  no charge if the authors' institution is covered by ACM Open; otherwise an APC applies unless
  waived. The CoNEXT open-access page gives the subsidised **2026** PACMNET rates (US$250 with at least
  one ACM/SIG member author, US$350 with none; US$125/US$175 for lower-middle-income countries) and a
  **SIGCOMM APC grant** (apc-grant@sigcomm.org). It does not state 2027 rates — ask before budgeting.
- The **PACMNET volume/issue** assignment (e.g., the cycle-named issue your paper landed in) and any
  article-number/DOI fields the production kit requests.

## Permanentize availability

- Move the artifact from the anonymizing service to a **DOI-issuing archive** (Zenodo/figshare/
  Software Heritage) and cite that DOI in the paper. If you committed to a release at submission,
  availability is checked at the camera-ready deadline; badge candidates must include artifact
  pointers and a description in the final paper.
- If you earned or are pursuing **ACM reproducibility badges**, ensure the badge and the artifact DOI
  are correctly associated (coordinate with the reproducibility committee; see
  [`conext-artifact-evaluation`](../conext-artifact-evaluation/SKILL.md)).
- Replace any placeholder or personal-GitHub link; the published record should point to permanent
  locations.

## Apply revision-required changes

- If the paper came through a one-shot revision, re-check the list of **minimum necessary changes**
  against the final PDF. The CoNEXT call does not describe shepherding; follow the decision email if it
  names a shepherd.
- Do not use camera-ready to quietly expand scope or add claims the reviewers did not see — restrict
  edits to the required changes, de-anonymization, and polish.

## Pass ACM production checks

- Compile with the **required `acmart` version/options** for PACMNET; do not alter margins or fonts.
- Final preparation is **handled directly by Sheridan**, which sends its own detailed instructions
  (CoNEXT 2027 submission page). Follow those, and check embedded fonts, references, and metadata
  yourself first.
- Confirm the paper fits the **final page allowance** (the camera-ready limit may differ from the
  review limit — verify).
- Check figures, especially topology diagrams and CDFs, render correctly in the final PDF.

## Camera-ready checklist

```text
[De-anon]      authors, acks, system/testbed names, artifact links all restored? yes/no
[No leftovers] no "Anonymous", no dead anon-service links? yes/no
[Metadata]     CCS + keywords + rights block + ORCIDs + PACMNET issue/DOI complete? yes/no
[Availability] artifact on a DOI archive; badge association correct? yes/no
[Revision]     required changes confirmed in the final PDF? yes/no/n-a
[Production]   acmart version, ACM PDF checks, page allowance, figures? pass/fail
```

## Output format

```text
[Camera-ready status] ready / blocked
[Cycle + issue] <December | June> cycle -> PACMNET <volume/issue>
[De-anonymization] complete / leftovers: <where>
[Metadata] CCS/keywords/rights/ORCID/DOI status
[Availability] permanent artifact DOI + badge association
[Production] acmart + ACM checks pass? outstanding items with the deadline
```
