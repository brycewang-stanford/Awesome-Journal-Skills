---
name: pnas-track
description: Use to choose the PNAS submission track — Direct Submission (standard, editor-assigned, peer reviewed) vs Contributed Submission (an NAS member submits their own paper). Covers eligibility, the editor/member role, the discontinued and legacy tracks, and how to pick. Unique to PNAS.
---

# Submission Track Selection (pnas-track)

## Why this skill exists

The **submission track** is PNAS's signature feature and has **no equivalent at Science or Nature**. The track determines who handles the paper, who picks reviewers, and how the published article is labeled. Pick it early — it shapes the entire handling path. Do this right after `pnas-fit`.

## When to trigger

- You are about to start a PNAS submission and must choose a track.
- A co-author or collaborator who is a **member of the U.S. National Academy of Sciences (NAS)** offers to "communicate" or "contribute" the paper.
- You read "Contributed by …" or "Edited by …" on a PNAS paper and need to know what it means for yours.
- You are unsure whether the legacy "Communicated" or "Prearranged Editor" options still apply.

## The tracks

### (a) Direct Submission — the default for most authors

- **Standard route.** Anyone may submit. The manuscript is **assigned to an Editorial Board member by PNAS**, who may pass it to a member editor or guest editor; that editor oversees independent peer review. Review is **single-anonymous**: reviewers see the authors, and reviewer names stay confidential ([policies](https://www.pnas.org/author-center/editorial-and-journal-policies), checked 2026-12-27).
- No NAS member required. This is what most authors use and what `pnas-submission` defaults to.
- The submission must list at least three suggested Editorial Board members, NAS members and qualified reviewers each (`pnas-submission`), but the journal assigns the handling editor.

### (b) Contributed Submission — only via an NAS member

- An **NAS member** may **"contribute"** a paper they are an author on. The member submits the paper with the names of **at least two experts who have agreed to review it** and a short note on their qualifications. An Editorial Board member checks those reviewers and may add others; the **PNAS Editorial Office sends the paper out, manages the review and collects the reports** ([member-contributed page](https://www.pnas.org/author-center/member-contributed-submissions), snapshot and search rendering read 2026-12-27).
- **Strict limit:** an NAS member may contribute **two research manuscripts per year** ([submission page](https://www.pnas.org/author-center/submitting-your-manuscript), checked 2026-12-27). Brief Reports are not eligible, and a paper rejected as a Direct Submission may not be resubmitted as Contributed.
- The member must be an author with a direct, significant role in the work, and is the corresponding author during review. Reviewers must come from different institutions than the authors and each other, and must not have collaborated with the authors in the past **48 months**.
- Review is **open**: reviewers are named, and their names and affiliations are published.
- Published articles are labeled **"Contributed by [Member]."**

### (c) Legacy / discontinued options

- **Prearranged Editor (PE):** historically, a non-member author could ask an NAS member to agree in advance to be the editor before submission, after which the paper went through PNAS's standard review. The current submission page and policies list only Direct and Contributed submissions and do not mention this option (checked 2026-12-27) — **do not plan around it**.
- **"Communicated" submissions (third-party member relays a non-member's paper):** this older track was **discontinued** — do not plan around it.

## How to pick

| Situation | Track |
|-----------|-------|
| No NAS member among the authors | **Direct Submission** |
| An NAS-member author wants standard PNAS-run review | **Direct Submission** (member is just an author) |
| An NAS-member author wants to contribute the paper and has not used up their annual quota, and can secure ≥2 independent reviewers | **Contributed Submission** (eligible) |
| You want the fastest/most controlled handling but have no eligible member | **Direct Submission** (Contributed is not available to you) |
| You are tempted by a legacy track | not listed on the current pages; use **Direct** |

> Contributed is a privilege of the member, bounded by the annual quota and by the independence requirement. It is **not** a way to dodge peer review — PNAS still sends the paper to at least two named reviewers. If reviewer independence is in any doubt, use Direct Submission.

## What the label means to readers

The published article carries its track in the header — "Edited by …" for a Direct Submission handled by the assigned editor, or "Contributed by [Member]" for a Contributed paper. Reviewers, journalists, and downstream readers can see the route. A Contributed paper with weakly independent reviewers attracts scrutiny; Direct Submission with PNAS-run review is the conservative default and carries no such overhead.

## Timing implications

- **Direct:** PNAS assigns the editor and manages review; timeline is standard for the journal and outside your control.
- **Contributed:** the member front-loads the work of finding reviewers who agree in advance; PNAS then runs the review. Do not choose Contributed for speed if the member cannot commit the effort.

## Eligibility & integrity checklist

- [ ] Is any author a current NAS member? (If no → Direct.)
- [ ] If Contributed: has the member used their annual contribution quota (two per year)?
- [ ] If Contributed: can the member secure **≥2 independent** reviewers (other institutions, no collaboration in 48 months)?
- [ ] If Contributed: have the reviewers **agreed** to review, with their qualifications noted for the submission?
- [ ] Cover letter states the chosen track and, for Direct, suggested editors/reviewers (`pnas-submission`).

## Output format

```
【NAS member among authors?】 yes/no (who)
【Track chosen】 Direct / Contributed
【If Contributed】 member: ___ | within annual quota? yes/no | ≥2 independent reviewers secured? yes/no
【Reviewer-independence check】 ok / risk → if risk, switch to Direct
【Why this track】 one line
【Next】 pnas-writing
```

## Anti-patterns

- **Do not** use Contributed Submission to avoid genuine independent review — reviews are still required, and the reviewers are named.
- **Do not** assume a member can contribute unlimited papers — the annual quota is two.
- **Do not** plan around the discontinued "Communicated" track.
- **Do not** let a member contribute when reviewers are recent collaborators — use Direct instead.
- **Do not** leave the track decision to the final submission step; it shapes editor handling.
