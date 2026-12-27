---
name: wsdm-camera-ready
description: Use when preparing a WSDM camera-ready after acceptance - de-anonymization order, ACM rights and production into the Digital Library proceedings, CCS concepts and keywords, page-allowance verification, artifact link restoration, and registration/presentation duties at a single-track winter conference.
---

# WSDM Camera-Ready

Turn an accepted WSDM paper into its archival form in the ACM Digital Library.
WSDM proceedings are ACM proceedings (WSDM '26 is DOI 10.1145/3773966; each
edition gets its own volume), so the mechanics run through ACM's standard
production chain. Dates: WSDM 2027 short papers are due January 3, 2027; the full-paper
call still showed the camera-ready date as "TBD" on 2026-12-27, so the acceptance email
controls. The latest published instructions are WSDM 2026's: full papers 9 pages and
short papers 4 pages, **plus unlimited pages for references and ethical considerations
only**, uploaded through a link emailed by the proceedings vendor (scomminc.com),
with a separate ACM rights e-form sent to the lead contact author.

## The order of operations that avoids rework

```text
1. Read the acceptance email twice; extract deadline, page allowance,
   required class options, and the rights-form sender to whitelist.
2. Complete the ACM e-rights form FIRST - it generates the exact
   copyright block and \setcopyright values your LaTeX must carry.
3. De-anonymize: author block, third-person self-citations back to
   first person where natural, acknowledgements and grants restored.
4. Restore real artifact URLs (the anonymous repo becomes the public
   one) and re-run every link.
5. Add/verify CCS concepts and keywords via the ACM CCS tool.
6. Rebuild with the camera-ready class options; check the allowance.
7. Submit through the vendor or ACM system named in the email, with the
   files it asks for; fix validation errors early.
8. Register an author FIRST if the edition sets an earlier date (2027
   Main/Findings: December 17, 2026) and confirm who presents.
```

Steps 2 before 3-6 matters: the rights confirmation dictates copyright text,
DOI string, and reference format, and the production system will bounce the paper
if the rights block is wrong.

## De-anonymization is an editing pass, not a toggle

Removing `anonymous` from the class options is the trivial part. The real work:

- Self-citations written as "Prior work [12] showed..." to hide identity often
  read strangely once names return; decide sentence by sentence whether to
  restore first person.
- The rounded or role-anonymized platform descriptions (see `wsdm-submission`)
  can now be made precise *if* your organization's disclosure review permits it.
  Industry authors: start internal publication approval the day of acceptance -
  it is the most common cause of missed camera-ready deadlines, not LaTeX.
- Acknowledge funders and colleagues; ACM's authorship policy governs who may be
  listed as an author, and the WSDM 2027 call permits no additions or removals after
  the abstract deadline.

## Reviewer-requested changes without a rebuttal record

Because WSDM historically has no rebuttal, there is no author-committed change
list from a discussion phase. The reviews and the SPC meta-review are still a
soft contract: implement the factual and presentational fixes they request, and
keep a one-page internal log of what changed. If the meta-review conditions
acceptance on specific fixes, treat those as hard requirements and make them
findable (a sentence in the right section beats a silent table tweak).

## Production checklist

| Item | Check | Common failure |
|---|---|---|
| Rights form | Completed by the listed corresponding author | Form sat in a spam folder |
| Copyright block | Matches e-rights output exactly | Stale `\setcopyright` from a template |
| Page allowance | Camera-ready cap per the author kit (2026: 9 or 4 pages + unlimited references and ethics) | Assuming an extra page for revisions |
| CCS + keywords | Generated from the CCS tool, pasted as XML/commands | Hand-typed concepts that fail validation |
| Metadata | Title/authors in the form == PDF exactly, including accents | Unicode mismatch breaking DL indexing |
| Artifact links | Public repo resolvable, tagged release, license file | Link still pointing at the anonymous mirror |
| Ethics section | Retained in final form | Deleted to reclaim space |
| ORCID | Required for all authors (2027 call) | One coauthor without an ORCID at deadline |

## Edge cases that eat deadlines

- **Author changes.** The 2027 call rules out authorship changes, "including
  additions or removals", after the abstract deadline. Settle the list in August.
- **Title or abstract changes.** Meta-review-driven retitles are usually fine
  but must be mirrored in the production system's metadata, or the DL landing
  page and the PDF will disagree forever.
- **Preprint posture.** Posting the accepted version to arXiv is common in
  this community, but verify the rights form's language about accepted-version
  posting and embargoes before uploading; the form you signed in step 2
  governs, not habit.
- **Figure regressions.** Recompilation with the publisher's tool
  chain can shift floats and break subfigure references that looked fine
  locally. Recheck every `\ref` in the produced PDF, not your local build.
- **Third-party content.** A screenshot of a platform UI or a licensed
  dataset's example rows may require permission statements at production time;
  the anonymized submission hid the problem, the camera-ready surfaces it.

## Money and presence

- **APC.** Nothing to pay when an ACM Open institution covers the paper; otherwise the
  2027 subsidised rate is $500 (ACM/SIG members) or $750 (non-members), and 2027 is
  the subsidy's final year.
- **Registration covers papers, and students' does not.** Each Main, Findings or Short
  paper needs a 3-Day or 5-Day *Member or Non-member* registration held by one of its
  authors. Student and complimentary registrations cover no papers. One registration
  covers at most two papers, with a Second Paper Fee ($150 Main/Findings, $75 Short).
  Main/Findings authors had to register by December 17, 2026, earlier than the
  early-bird date. No refunds.
- **In person only.** WSDM 2027 has no remote participation. An oral paper needs an
  author on site or may be moved to a poster after email consultation; a poster can in
  exceptional cases be shown by another registered attendee. Papers not presented may
  be removed from the proceedings. Check visa lead times (Hong Kong, February 15-19,
  2027) as soon as the decision arrives.

## Two-week runbook (adjust to the real deadline)

```text
Day 0-1   acceptance email parsed; e-rights kicked off; disclosure
          review opened (industry authors)
Day 2-5   de-anonymization edit pass; meta-review fixes implemented
Day 6-8   artifact goes public: real repo, license, tagged release,
          archival snapshot; links restored in the source
Day 9-11  CCS concepts, ORCID sweep, metadata parity check
Day 12    production submission; validation errors fixed same day
Day 13-14 buffer for the error you did not predict
```

## Output format

```text
[Camera-ready status] on track / at risk (deadline: <from acceptance email>)
[Rights] e-rights done -> copyright block synced: yes / no
[De-anonymization] author block / self-citations / acks / links: done or pending
[Allowance] final page count vs verified cap: pass / over / cap unverified
[Meta-review conditions] <fix -> location implemented>
[Presence] non-student registrant per paper, presenter, visa lead time, disclosure approval status
```
