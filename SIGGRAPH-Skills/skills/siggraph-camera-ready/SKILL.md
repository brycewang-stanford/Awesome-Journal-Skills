---
name: siggraph-camera-ready
description: Use when preparing the final version of a conditionally accepted SIGGRAPH / SIGGRAPH Asia Technical Paper for publication in ACM Transactions on Graphics or the SIGGRAPH Conference Proceedings, covering the second-stage committee verification, TOG journal metadata and DOI, ACM rights and CCS concepts, final results video and representative image, and permanent code/data links.
---

# SIGGRAPH Camera-Ready

A SIGGRAPH accept is a **conditional** accept: your paper is not done until a Technical Papers
Committee member has verified the final version in the **second reviewing process**. The output is
an **ACM Transactions on Graphics (TOG)** journal article (SIGGRAPH 2027 = TOG Vol. 46, Issue 4) or,
for a Conference Paper acceptance, a paper in the SIGGRAPH 2027 Conference Proceedings; plan it as a
production task, not a cleanup. Facts below trace to the SIGGRAPH 2027 call
(`resources/official-source-map.md`, re-verified 2026-12-27). SIGGRAPH 2027 dates, 22:00 UTC: decisions
5 April, **revised paper 4 May**, **final version 11 May**, Fast Forward video 18 June, publication 23
July 2027.

## Clear the conditions first

Conditional acceptance came with required changes. Before any production polish:

- Turn every condition from the decision and reviews into a concrete edit, and keep a change map
  the second-stage reviewer can follow.
- Re-run and re-render anything a condition touched — a corrected artifact means a **re-rendered
  video and re-generated figure**, not a caption edit.
- Do not smuggle in unrequested new results that could reopen the review; deliver the conditions,
  strengthen the writing, stop.

## TOG journal metadata and rights

A Journal Paper publishes as a TOG article, so complete the journal apparatus (a Conference Paper needs
the same rights and metadata, with the proceedings reference instead of volume and article number):

- **ACM rights form** (eRights) — obtain the correct copyright/permission block and DOI, and paste
  the exact rights text and DOI into the paper.
- **ACM CCS concepts** and author keywords — required TOG metadata; pick concepts that match the
  contribution, not a generic list.
- **ACM Reference Format** citation and the correct **TOG volume/issue/article-number/month**;
  the article number replaces page ranges in the journal.
- **ORCIDs** and confirmed author order and affiliations — the author list was locked at the form
  deadline; only correct affiliation/spelling, not membership.

## Format and length at final

- Recompile against the **current `acmart` (>= 2.21)** class in the journal (`acmtog`) format the
  final version requires; do not modify the class file.
- The final PDF drops the `anonymous,review` options, adds names, affiliations and the
  acknowledgements you omitted for review, and is unnumbered — reflow figures and the teaser in the
  double-column `acmtog` layout, check that no figure crosses the margin, and confirm all fonts embed.
- Length at final (SIGGRAPH 2027 call): **Conference** papers are **at most 10 pages plus references** —
  the 9 submission pages plus one page only for author list, affiliations, copyright and
  acknowledgements, with no other new content; required changes must fit in the 9 pages. **Journal**
  papers may change length only with the referee's approval, and extensions beyond one page are
  unlikely.
- Delivery differs by acceptance type: Conference papers go through ACM's TAPS (LaTeX or Word source);
  Journal papers go to the Publication Chair for ACM. Neither camera-ready goes back through Linklings;
  the 4 May revised paper does.
- Open access: since 1 January 2026 ACM publishes everything open access. No APC if the
  corresponding author's institution is in ACM Open (use the institutional e-mail); otherwise the
  SIGGRAPH 2027 call states a subsidised **USD 500 (ACM/SIG member) / 750 (non-member)** for 2027
  conferences (2026: 250 / 350). ACM's price list limits the 2027 subsidy to conference proceedings and
  PACM and returns journal articles to list price (USD 1,300 / 1,800), so a Journal (TOG) paper may cost
  the higher amount: neither page settles which rate applies (待核实, tried 2026-12-27), so ask before
  budgeting.

## The final media are part of the publication

- **Representative image** — supply the high-resolution final still the program and DL will use.
- **Final supplemental video** — re-encode at the required resolution/codec; caption it; ensure it
  matches the accepted (revised) results, and that you hold rights to every frame.
- **Keep promises about code and data** — anything promised in the paper or rebuttal must be public before
  publication (the 2027 FAQ says by 1 July 2027), or the paper can be withdrawn.
- **Permanentize code/data links** — replace any review-time placeholder with a stable archive
  (Zenodo DOI or Software Heritage) so the published article's links do not rot; this also sets you
  up for the Graphics Replicability Stamp (see `siggraph-artifact-evaluation`).

## Production checklist

```text
[Conditions] every required change made and mapped for the second-stage reviewer? yes/no
[Class] acmart >=2.21, acmtog final format, unmodified .cls, fonts embedded
[Rights] ACM eRights done; DOI + rights block pasted; ACM Reference Format present
[Metadata] CCS concepts, keywords, ORCIDs, TOG vol/issue/article number correct
[Media] high-res representative image + final results video (rights cleared)
[Links] code/data on a permanent archive (DOI/Software Heritage), not a personal URL
[Proof] re-read the compiled journal PDF cold; watch the final video end to end
```

## Presentation duties (SIGGRAPH 2027)

One author presents in person in Anaheim (8-12 August 2027) at the Full Conference registration level,
and takes part in Papers Fast Forward on 8 August. If a verifiable barrier prevents travel, a deferral
to SIGGRAPH Asia 2027 must be requested by **19 April 2027**, two weeks after decisions.

## Common camera-ready failures

- Treating conditional accept as unconditional and skipping a required change — the second-stage
  reviewer can hold the paper.
- Shipping a review-quality video with the journal article, or one that no longer matches the
  revised results.
- Missing or wrong TOG article number / rights block — a production-desk bounce.
- Un-embedded fonts or an outdated acmart class at final.
- Leaving a personal GitHub link that will break, instead of a DOI-bearing archive.

## Output format

```text
[Camera-ready status] ready / blocked
[Conditions cleared] yes/no + change map link
[TOG metadata] rights/DOI/CCS/article-number all set? yes/no
[Media] final image + video rights-cleared and results-consistent? yes/no
[Archive] permanent code/data DOI in place? yes/no
[Blocking items] <ordered>
```
