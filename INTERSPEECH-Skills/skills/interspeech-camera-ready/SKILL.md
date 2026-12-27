---
name: interspeech-camera-ready
description: Use when an INTERSPEECH paper is accepted and the camera-ready, registration, and presentation chain begins — de-anonymizing for the ISCA Archive, restoring acknowledgments on the two extra pages, meeting the full-registration coverage requirement for proceedings inclusion, DOI metadata, and oral/poster preparation for the conference week.
---

# INTERSPEECH Camera-Ready

Acceptance at Interspeech starts a tight administrative chain: in the 2027 (São Paulo)
cycle, notification lands 2 June and camera-ready closes **9 June 2027** — one week
(2026, Sydney: 5 June → 19 June, two weeks).
The paper then enters the **ISCA Archive** (www.isca-archive.org), the open-access
proceedings library of the International Speech Communication Association, where
every Interspeech paper since 1987's Eurospeech lineage lives with a
`10.21437/Interspeech.<year>-<number>` DOI. Work from the live acceptance email and
author pages; the steps below are the recurring shape.

## De-anonymization, done in the right order

1. Restore author names, affiliations, and emails exactly as registered in the
   submission portal (CMT) — the 2027 author list was frozen at the submission deadline, so nobody
   can be added now, and affiliations are those at camera-ready time —
   the metadata feeds the Archive entry and the DOI record.
2. Reinstate acknowledgments and funding. Pages 5–6 (9–10 for Long Papers) may hold only the
   acknowledgments, the Generative AI Use Disclosure and the references; keep the disclosure.
3. Convert anonymized self-citations back to first person where it reads naturally.
4. Replace anonymous demo/repository links with the permanent public ones you
   actually intend to maintain (see `interspeech-artifact-evaluation`).
5. Switch the kit to camera-ready mode (`\documentclass[cameraready]{Interspeech27}`), add the
   country to each affiliation, use no company logos, and confirm all fonts are embedded.
6. Name the co-author who fulfilled the 2027 reviewing duty; the policy requires it at
   camera-ready, and papers that do not meet the duty are rejected.

## What may change vs. what may not

| Change | Status at camera-ready |
|---|---|
| Fixes promised in the rebuttal | Expected — reviewers' one leverage point |
| Typos, figure quality, reference completeness | Welcome |
| Author list | Not possible in 2027: frozen at the submission deadline |
| Title | Not addressed on the 2027 pages; ask the chairs |
| New experiments that alter claims | Not sanctioned — the accepted content was reviewed |
| Page count | Same 4 + 2 contract in 2027 (Long Papers 8 + 2) |

## The registration coupling

Interspeech ties proceedings inclusion to registration: **at least one author must
register (author registration) for the paper to appear in the proceedings and be
scheduled**, and an author must present it in person. The 2027 coverage rule changed:
each accepted paper must be covered by a co-author with a **full registration** (a "light"
full rate counts). Student and retired rates do not cover a paper — a student covering one
must pay a full registration. One full registration covers **at most 4 papers**. A no-show
without reasons accepted by the program chairs is removed from the proceedings and the
Archive. The 2027 tiers, fees and cutoffs were not yet published on 2026-12-27 (待核实;
2026 early-bird closed 15 July and standard 16 August).
Budget note: the 2027 pages mention no
article-processing charge and the ISCA Archive is open access, so registration and
travel are the costs to plan for.

## Metadata hygiene for the Archive

- Title/abstract in the portal must match the PDF character-for-character; the
  Archive page, DOI record, and indexing are generated from the metadata.
- Check diacritics and name ordering — speech is a global community and the Archive
  preserves what you type forever.
- Keywords/index terms should use community vocabulary (the terms people search the
  Archive with), not project branding.

## Presentation planning (the part teams forget)

Accepted papers are scheduled as **oral or poster**; at Interspeech the mode is a
program-committee packing decision, not a quality verdict (Long Papers are explicitly
labelled as such in 2027). For São Paulo week (29 August – 2 September 2027):

- Oral: speech slots are short (historically ~15 minutes with questions — confirm
  the program instructions); rehearse audio playback *through the room's chain*,
  and always carry a no-audio fallback slide with spectrograms.
- Poster: print audio QR codes linking to your (now public) sample page; a speech
  poster without listenable audio wastes the medium.
- Check visa lead times for the host country immediately at acceptance — Brazil in
  2027 (Australia in 2026).

## Release checklist tied to this milestone

```text
[ ] Camera-ready PDF uploaded, fonts embedded, metadata matched
[ ] Reviewing co-author named (2027 duty)
[ ] Full (not student) registration covering the paper completed before the cutoff
[ ] Demo page and repository made public and linked in the paper
[ ] Preprint updated/de-anonymized (no anonymity period in 2026 or 2027); after publication
    (cite the Interspeech version with its 10.21437 DOI once assigned)
[ ] Presentation mode confirmed; audio fallback prepared
[ ] Travel/visa started; presenting author named
```

## Recurring camera-ready mistakes at this venue

- Restoring authors in the PDF but forgetting the portal metadata (or vice
  versa) — the Archive publishes the mismatch.
- Acknowledgments spilling past the two extra pages, or landing on
  page 4 and pushing content over the limit.
- Leaving `anonymous.4open.science`-style review links in the final PDF instead
  of the permanent repository.
- Missing the registration cutoff on the assumption that uploading the PDF was
  the whole job — the proceedings entry silently depends on a registered author.
- Citing your own paper's arXiv version in follow-ups forever because nobody
  recorded the 10.21437 DOI when it was assigned.

## The one-week sprint, scheduled (2027: 2 June → 9 June)

| Day (from notification) | Task |
|---|---|
| 0 | Read the meta-review; list promised changes; assign one owner |
| 1–3 | Apply promised fixes; de-anonymize in the order above |
| 4 | Fresh-eyes proofread; font and page check; metadata cross-check |
| 5 | Upload; verify the portal's stored copy; arrange the covering full registration |
| 6–7 | Buffer for a rejected or broken upload — it happens |

## Output format

```text
[Camera-ready status] not started / drafted / uploaded / confirmed
[De-anonymization] names / acks / links / self-citations — done or pending
[Registration] type, holder, deadline vs today
[Archive metadata] match check result
[Presentation] oral or poster, rehearsal state, audio fallback
[Next hard date] <date + what it gates>
```

The dates and rules in this skill are the Interspeech 2027 chain read on the official call,
policy and paper kit (see `resources/official-source-map.md`, re-verified 2026-12-27), with 2026 kept for
comparison; registration tiers for 2027 are still to be published.
