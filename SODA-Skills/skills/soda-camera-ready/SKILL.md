---
name: soda-camera-ready
description: Use when converting a SODA (ACM-SIAM Symposium on Discrete Algorithms) acceptance into a correct SIAM proceedings entry — following the October final-version instructions, condensing the no-limit submission into the proceedings version, restoring author identity, syncing the arXiv full version, and planning the January talk.
---

# SODA Camera-Ready

For SODA 2027, acceptance notices and final-paper instructions went out in **October
2026**, the final version was due **October 16, 2026 (AoE)**, and the conference runs **January 24-27, 2027 in Philadelphia** (re-checked
2026-12-27 via archived and search-rendered SIAM SODA27 pages). SODA
proceedings are produced through SIAM's publication machinery and appear in the
SIAM Publications Library (`epubs.siam.org`) as "Proceedings of the [year] Annual
ACM-SIAM Symposium on Discrete Algorithms" — e.g., DOI prefix
`10.1137/1.9781611978322` for 2025 and `10.1137/1.9781611978971` for 2026. The
chairs reissue the final-version rules each cycle. For SODA 2027
(https://sites.google.com/view/soda2027cameraready/home, read 2026-12-28):

- PDF and copyright transfer agreement both uploaded on the paper's HotCRP page; hard deadline.
- **No page limit.** All main results claimed in the submission must be included; some proofs may be
  deferred to the full version. A one- or two-page abstract is not permitted.
- A full version on arXiv is strongly encouraged.
- If the title changed since submission, tell SIAM's meetings office.

## The condensation problem

SODA reviews the full version but publishes a proceedings version, so October's
work is usually *compression*, the reverse of page-capped venues where
camera-ready means expansion. Decide early which of the three standard shapes the
final version takes:

| Shape | When to choose it | Cost |
|---|---|---|
| Full paper as the final version | Allowed: SODA 2027 set no page limit | None — reformat only |
| Proceedings version + arXiv full version | The normal SODA outcome | Maintaining two documents that must not drift |
| Proceedings version + journal plan | Results with journal-strength depth (SICOMP, TALG, ACM ToA) | Journal referee round later; note the proceedings appearance |

Rules for the cut:

- Theorem statements never change between versions. If compression forces a
  restatement, something is wrong with the plan, not the theorem.
- Cut proofs bottom-up: routine verifications first, then standard-technique
  lemmas, never the novel-technique core. Each cut gets a pointer: "the proof
  appears in the full version [arXiv:XXXX.XXXXX]."
- Update the arXiv record the same week the proceedings version is finalized, so
  the pointer resolves to the version you actually cite.

## De-anonymization checklist

The submission was lightweight double-blind; the proceedings version is not.
Restore, in one pass:

```text
[ ] Author block: names, affiliations, emails — order agreed by all coauthors
[ ] Funding and grant acknowledgements (agency rules on wording checked)
[ ] AI-use disclosure kept in the Acknowledgements if there was any beyond language editing
[ ] Personal acknowledgements (colleagues, referees if the PC permits)
[ ] Self-citations returned to natural first-person phrasing where clearer
[ ] ORCID / author-metadata fields in whatever form SIAM's system requests
[ ] PDF metadata regenerated — title and authors, not "anonymous submission"
```

Then run the reverse check: no leftover "the authors of [7]" circumlocutions that
now read strangely, no `\ifanon` branches still active.

## SIAM machinery specifics

- Follow the macro/style instructions in the acceptance email exactly; SIAM
  copyediting is format-strict, and the proceedings are typeset from what you
  hand over. For 2027: the single-column
  `siamproceedingsmacros_022425.zip` package from https://www.siam.org/publications/proceedings/, with
  copyright year 2027 in the footer.
- SODA uses a **copyright transfer agreement**: at signing, the author must affirm that no
  copyright transfer agreement permitting publication of a similar paper in a journal or
  elsewhere has been signed (SODA27 submissions page). No open-access option or
  charge is stated on the pages read; SODA 2026 chapters are marked "Full Access" on epubs.siam.org.
- The DOI for your paper will hang off the volume's `10.1137/1.978...` prefix —
  cite the proceedings version by that DOI once live, not by a HotCRP link.

## Version-citation hygiene after publication

Once the proceedings entry exists, three versions of the paper circulate — the
proceedings version, the arXiv full version, and (later, perhaps) a journal
version. Set the citation policy now, because other people's bibliographies
will fossilize whatever you put in front of them first:

```bibtex
@inproceedings{YourKey27,
  author    = {...},
  title     = {...},
  booktitle = {Proceedings of the 2027 Annual ACM-SIAM Symposium
               on Discrete Algorithms (SODA)},
  year      = {2027},
  pages     = {...},           % from the SIAM volume
  doi       = {10.1137/1.978...},
  note      = {Full version: arXiv:XXXX.XXXXX}
}
```

- Announce the canonical citation on the arXiv abstract page ("Appeared in
  SODA 2027; cite the proceedings version").
- If a journal version is planned (SICOMP, TALG, ACM ToA are the community's
  registers of record), say so in the arXiv comments so surveys wait for the
  strongest bound rather than quoting the proceedings one forever
  (`soda-related-work` documents the reader-side of this problem).
- Keep theorem numbering stable across versions where possible; downstream
  papers cite "Theorem 3 of [You]" and renumbering breaks them silently.

## January obligations

- SODA talks are the visible payoff; slots are short. Build the talk around one
  theorem, one picture of the technique, one open problem.
- **All speakers must register**, and SIAM does not permit remote or pre-recorded
  presentations; a speaker who cannot come should find an alternate presenter,
  preferably a co-author (SODA27 pages, checked 2026-12-27).
- Budget the fee, which covers SODA, ALENEX and SOSA. SODA27 standard rates from
  December 22, 2026: $850 ACM/SIAM member, $1070 non-member, $390 student member, $415
  student non-member; post-docs do not get the student rate.
- Coordinate with co-located ALENEX and SOSA schedules if coauthors have papers
  there — the satellite talks share the venue and the audience.

## Deadline map from acceptance to podium

| When (2027 cycle) | Action |
|---|---|
| October 2026 | Read instructions same-day; calendar the final-version due date |
| Acceptance + 1 week | Choose condensation shape; assign the cut list |
| Several days before October 16 | Final version compiled in SIAM format; internal proofread of every theorem statement against the submitted version |
| October 16, 2026 (AoE) | Final version and copyright form on HotCRP; archive the exact source used |
| Same week | Push the updated full version to arXiv; add the "to appear in SODA 2027" note |
| December 2026 | Talk draft; dry run with the group |
| January 24-27, 2027 | Philadelphia |

## Output format

```text
[Camera-ready status] On track / At risk / Blocked
[Condensation plan] <shape chosen; sections cut; full-version pointer>
[Identity restoration] <checklist gaps>
[SIAM process] <instructions followed / items outstanding>
[Talk plan] <one-theorem story, presenter, registration state>
```
