---
name: hri-supplementary
description: Use when planning the supplementary materials for an ACM/IEEE HRI full paper — above all the video figure that shows the embodied interaction, plus study instruments, artifacts, and separate appendices — deciding what a reviewer must see to judge the interaction versus what belongs outside the 8-page body, all anonymized for double-blind review.
---

# HRI Supplementary Materials

HRI is unusual among conferences in how much the **video** matters. The interaction it studies is
temporal and embodied, and prose cannot convey what a robot's timing, motion, and presence do to a
person. A well-made supplementary **video figure** materially changes how reviewers understand the
contribution. It is **optional**: the HRI 2027 call says videos are "not mandatory" and supplements are
not required. This skill plans the video and the rest of the supplement, and splits content between the
body and the supplement by decision-criticality.

**HRI 2027 limits (read 2026-12-27; re-check each call):** up to three supporting files; video at most
**3 minutes and 300 MB**, MPG/MPEG/MP4; **appendices never inside the main document**; no additional
analyses, results, or clarifying text in an appendix. Breaking the last two is a desk-reject ground.

## The video figure comes first

Treat the video as a first-class artifact, not an afterthought:

- **Show the interaction**, not just the robot: the person and robot together, the conditions being
  compared, and the behavior your contribution designs or studies. A reviewer should *see* the
  difference your paper claims.
- **Keep it short and legible** — a focused clip within the 3-minute limit beats a long unedited
  recording. Caption or narrate
  what to look at.
- **Anonymize it for review** — this is the most-missed double-blind leak. Remove lab/institution logos
  and attire, blur or mute team members who would identify the group, and strip filename/metadata
  that names an author. The robot and the study setup may be shown as they are, even if the
  robot identifies your group. If participants did not consent to public video, use a review-only,
  de-identified cut (see `hri-reproducibility`).
- **Format for reviewers** — a widely playable codec/container and a size the submission portal
  accepts; a video a reviewer cannot open is a video that does not exist.

## The decision-criticality rule

Ask of every piece of content: **could a reviewer reach the accept/reject decision without seeing
this?**

- **No → it belongs in the 8-page body.** The core design, the study design, the primary results and
  their effect sizes, the main figures, and the central limitation must be *in the paper*. The HRI 2027
  call says full papers must stand on their own without the appendix, and decision-critical material hidden
  in an appendix is effectively invisible.
- **Yes → it can go to the supplement.** Full instrument text, tables of supplementary data, apparatus
  figures, and implementation detail live outside the body. **Additional analyses and results may not**:
  HRI desk-rejects papers that use an appendix that way. Put them in the 8 pages or leave them out.

The 8-page budget (incl. figures, excl. references) forces this discipline; use it to keep the body
sharp, not to smuggle the argument into an appendix.

## What the supplement typically holds

- **Video figure** (the centerpiece) and, if relevant, a short **demo** clip.
- **Study instruments** — full questionnaires with items and scoring, interview guides, task
  instructions, consent-form summary.
- **Coding schemes** — codebooks and coding instructions.
- **Tables of supplementary data** — descriptive data behind results the paper already reports, not new
  analyses.
- **Robot-behavior details** — parameters, WoZ protocol specifics, additional apparatus figures.
- **Reproducibility artifact pointer** — the (anonymized) archive of de-identified data and analysis
  code (see `hri-reproducibility`).

## Keep the body self-sufficient

- Every claim that decides the paper must be **supported in the body**; the supplement *enriches*, it
  does not *carry*.
- Reference supplementary items explicitly ("full scale in the supplement," "see supplementary
  video"), so reviewers know they exist — but never make a core inference depend on following the
  link.
- Do not use the supplement to exceed the page limit by relocating essential text; reviewers and
  chairs notice.

## Anonymization sweep for the supplement

Double-blind covers **everything uploaded**, not just the PDF:

- **Video** — faces, voices, logos, on-screen names, file metadata.
- **Data files** — free-text fields, participant identifiers, embedded author metadata.
- **Code/materials** — author names in headers, institution paths, repository owners.
- **Archive** — host behind an anonymizing view; a personal domain both rots and reveals identity.

See `hri-submission` for the mechanical checklist to run on the final files.

## Anti-patterns HRI reviewers flag

- **An interaction nobody can picture** — no video, and no figure sequence that shows it.
- **An appendix pasted into the main PDF**, or new analyses hidden in the supplement (desk reject).
- **A video that leaks identity** (author names, logos, team members) in double-blind review.
- **Decision-critical results only in the supplement**, leaving the body unable to stand alone.
- **An unplayable or oversized video** the portal or reviewer cannot open.
- **Appendix used to dodge the page limit** by relocating essential argument.

## Output format

```text
[Video] needed? shows the interaction/conditions? ≤ 3 min, ≤ 300 MB, MPG/MPEG/MP4?
[Video anonymization] faces/voices/logos/metadata clean for double-blind?
[Body sufficiency] all decision-critical content in the 8 pages? yes/no
[Supplement contents] ≤ 3 files · instruments · coding schemes · artifact + clearance text file · no new results
[Anonymization] video + data + code + archive all swept?
[Fix queue] <ordered>
```
