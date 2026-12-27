---
name: sigmod-supplementary
description: Use when deciding what accompanies a SIGMOD submission beyond the 12 pages, covering the separate appendix PDF, the ban on referencing extended versions, anonymized code and data links that survive multi-round review, and what reviewers actually open during a PACMMOD round.
---

# SIGMOD Supplementary

SIGMOD's supplementary question is shaped by two venue facts: the body is
capped at 12 pages with unlimited pages **only for references**, and the
review cycle — including a possible revision — runs for months under
double-anonymity. Everything that supports the paper from outside the PDF
must therefore stay anonymous far longer than at one-shot conferences. In the
SIGMOD 2028 CFP (read 2026-12-28) an appendix may be uploaded only as a
separate, short PDF, and the paper must not reference an extended version such
as a technical report or a downloadable copy; recheck both rules each cycle.

## The three vehicles

| Vehicle | Carries | Multi-round hazard |
|---|---|---|
| Appendix, separate PDF uploaded in CMT | Essential detail such as proofs | Placed inside the paper PDF it is a desk-reject format violation; a long, scope-expanding one is ignored |
| Extended report (after acceptance only) | Full proofs, complete evaluation | Referencing it in the submission breaks the anonymity rules |
| Anonymized code/data link | Implementation, workloads, scripts | Repo activity revealing identity during revision |

Decide per item, not wholesale. The default discipline: the 12 pages carry
every decision-critical argument; vehicles outside the PDF carry
verification depth, never the contribution itself.

## Anonymous hosting that survives a round

- Use a purpose-made anonymous mirror (fresh account or an anonymization
  service), not a scrubbed view of the real lab repository.
- Freeze it: pushes during the review window leak timezones, usernames in
  commit metadata, and CI badges. Snapshot once, before the deadline.
- Test from a logged-out browser and a second network; institutional
  single-sign-on redirects have unmasked authors before.
- Plan for the revision: if reviewers demand new experiments, you will need
  a *second* frozen snapshot — name the first one `v1` from the start.
- Remember late withdrawal counts as rejection; do not host anything you
  would have to take down in a hurry mid-round.

## What a database reviewer opens, in order

1. The PDF itself — if the 12 pages cannot stand alone, nothing else is
   read charitably.
2. The appendix PDF, when a proof or algorithm detail is contested
   (reviewers are not required to read it);
   mirror the paper's theorem and section numbering exactly so lookup takes
   seconds.
3. The code link, most often to check whether a suspicious number has a
   plausible harness behind it — a README naming which script produces
   which figure answers this without a checkout.
4. Raw logs or datasets, rarely; include them for the ARI future, not for
   review-time persuasion.

## Appendix and extended-report etiquette

- Keep any extended version out of the submission — the CFP bars references
  to technical reports or URLs for downloadable versions of the paper,
  and asks authors not to post to arXiv during review (a preprint already
  online may stay).
- Do not fork content: the appendix supports the paper, never a
  different-numbers sibling. Divergent figures between the two versions is
  a credibility wound reviewers do report.
- Point to the appendix by section ("full proof in Appendix A of the separate
  appendix PDF"); the body must still state the result and stand alone.

## Splitting a systems paper across vehicles

Worked split for a fictional adaptive-indexing engine submission: the body
keeps the architecture, the two headline comparisons, the correctness
argument sketch, and one ablation that carries the mechanism claim. The
appendix PDF holds the full proof of the maintenance-cost bound and little
else. The anonymous repository holds the engine, workload generators with
seeds, per-figure run scripts, and the logs behind the remaining ablations
and per-query latency tables. The repository link goes in the CMT form, and
nothing in the appendix contradicts a number in the body.

```text
Body (12pp):   claim spine + headline evidence + mechanism ablation
Appendix PDF:  proof detail, kept short
Repo snapshot: engine v1 tag + generators + fig-to-script map + extra logs
```

## Size and format practicalities

- Keep any uploaded archive lean: source, scripts, configs, and small
  sample data — not the 200 GB dataset, which belongs behind a fetch
  script with checksums and a stated size.
- Prefer plain tar/zip over exotic formats; a reviewer who cannot open the
  archive in ten seconds will not try twice.
- Put a one-screen INDEX file at the archive root mapping contents to paper
  sections; reviewers grant minutes, not hours.
- SIGMOD 2028 caps the PDF at 10 MB and takes artifacts as an anonymous link
  in the submission form, due by the paper deadline (no shortened links that
  trace who opens them); verify both on the live form.

## Pre-upload sweep

- Grep the archive for names, employers, cluster hostnames, cloud account
  IDs, and internal ticket references.
- Strip notebook execution metadata and PDF producer fields.
- Verify every URL in the PDF resolves to the anonymous mirror, not the
  canonical repo you will publish at camera-ready.

## Camera-ready conversion of the vehicles

Plan the vehicles' afterlife when creating them: at acceptance the appendix
is dropped from the camera-ready, so its content moves to a named tech report
or arXiv posting, the anonymous mirror
retires in favor of the canonical repository, and the paper's URLs all flip
(see `sigmod-camera-ready`). Vehicles built with this flip in mind — clean
history, no baked-in anonymous URLs inside scripts, version tags from day
one —
convert in an hour; vehicles built ad hoc convert over a painful week while
the PACMMOD metadata deadline looms.

## Output format

```text
[Vehicle map] item -> body / appendix PDF / repo, with rationale
[Standalone test] does the 12-page body carry the claim spine alone
[Hosting audit] anonymity, freeze status, logged-out access verified
[Numbering mirror] appendix matches paper theorem/section numbers yes/no
[Sweep findings] identity artifacts found and removed
[Revision reserve] plan for a v2 snapshot if a revision verdict lands
```
