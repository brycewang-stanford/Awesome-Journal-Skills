---
name: sigir-camera-ready
description: Use when an accepted SIGIR paper must become the ACM Digital Library version of record — de-anonymizing the sigconf source, CCS concepts and keywords, the e-rights form, TAPS source upload and proof checking, restoring real system and dataset names, and the April camera-ready window before the July conference.
---

# SIGIR Camera Ready

SIGIR publishes through ACM: the version of record is produced by ACM's pipeline
(e-rights, then TAPS) from your **source files**, and it appears in the Digital
Library as both PDF and HTML (SIGIR 2025's volume is DOI 10.1145/3726302). For SIGIR
2027 the camera-ready and author-registration deadline is **April 30, 2027** for full, industry,
Resource, Reproducibility and Replicability, Perspectives and Demonstration papers. **Short papers**
register by April 30 but deliver the camera-ready by **May 14, 2027** (sigir2027.org, checked
2026-12-27). Confirm in the acceptance email; the July conference leaves little slack.

## What changes between the reviewed PDF and the record

| Item | Reviewed submission | Version of record |
|---|---|---|
| Document class | `sigconf` + anonymous/review options | `sigconf` with rights commands from TAPS |
| Authors | Hidden | Restored; order frozen **before** e-rights |
| System name | Possibly a review alias | Real name, consistent with the public repo |
| Dataset/log provenance | Genericized for anonymity | As precise as data agreements allow |
| Repository link | Anonymous mirror | Public, licensed, stable (archival DOI best) |
| Acknowledgments | Absent | Restored — and they cost body pages at SIGIR |
| CCS concepts + keywords | Required for review (full, short, Perspectives) | Final; they drive DL search forever |
| Generative-AI disclosure | Dedicated section, anonymous | Kept, updated for any AI use in the revision |
| Figure/table alt text | Optional | Strongly encouraged by the SIGIR 2027 policy |
| Leaderboard references | Scrubbed | Restorable — align run IDs with the paper |

Two SIGIR-specific pressure points hide in that table:

- **Acknowledgments and restored details consume the page budget**, because SIGIR
  counts everything except references inside the limit. SIGIR 2027 gives accepted
  full papers **one extra page** (10 plus references), short papers one (5 plus references) and
  Resource papers one (7 plus references); industry papers stay at 10. The other calls mention no
  extra page (read 2026-12-28). The generative-AI disclosure is outside the limit. Beyond that
  allowance, something you wrote must shrink to make room.
- **The anonymity aliases must be unwound consistently.** A paper that called its
  system "ANON-RANK" in review must not leave one stale alias in a figure caption or
  a run-file name cited in a table. Grep, don't skim.

## The ACM production sequence

1. **e-rights**: the contact author receives ACM's rights form; completing it stamps
   the copyright block, so title and author list must be final first.
2. **TAPS upload**: zip your LaTeX (or Word) source per the instructions in the
   acceptance email. TAPS compiles the DL's PDF and HTML5 — HTML is where homemade
   macros, `\vspace` hacks, and missing figure files fail loudly.
3. **Proofs**: check both renderings. Tables that were hand-tuned for two-column PDF
   are the usual HTML casualties, and IR papers are table-heavy.

```bash
# Sweep before zipping for TAPS
grep -rn "ANON\|anonym" *.tex sections/          # stale review aliases
grep -rn "4open\|anonymous.4open" *.tex          # anonymous mirror still linked?
grep -rn "vspace\|renewcommand{\\\\baselinestretch}" *.tex  # spacing hacks
ls figures/ | wc -l && grep -c includegraphics *.tex        # figure inventory match
```

## Digital Library metadata that outlives the conference

- **CCS concepts**: pick from the ACM taxonomy deliberately (e.g., Information
  systems → Retrieval models and ranking / Evaluation of retrieval results). They are
  the DL's routing layer for your paper's entire life.
- **Keywords**: include the terms IR searchers actually use — task name, collection
  names, method family ("dense retrieval," "learning to rank," "conversational
  search"). Your future citers search the DL and Google Scholar with these.
- **Author name forms**: match each author's existing DL record; inconsistent forms
  split citation identities.
- **ORCID and funding**: attach ORCIDs; format grants the way the funder mandates.
- The abstract in TAPS metadata must equal the PDF abstract — the DL indexes metadata.

## Artifacts at publication time

The camera-ready is the moment review-time artifacts become public commitments:

- Flip the repository public **before** the camera-ready deadline and test it from a
  logged-out browser; the paper will cite it for decades.
- Freeze the exact run files behind every table (`runs/` with a manifest); IR
  replication requests are usually "can you send the run file," and yes should be easy.
- If the paper introduced judgments, topics, or a corpus and it was *not* routed
  through the Resources track, publish it with a license and a datasheet anyway —
  the community treats missing licenses as unusable resources.

## Worked example: absorbing review debts into the budget

An accepted full paper carries two commitments from the review phase: a promised
scope-limitation paragraph and a clarification of the tuning protocol. Camera-ready
also restores acknowledgments (~0.15 pp) and real provenance details (~0.1 pp).
The extra page exists to answer reviewers, and it goes fast, so the arithmetic forces trades:

1. Review commitments land first — they are quasi-contractual and reviewers of
   record may check.
2. The restored acknowledgments displace the weakest analysis sentence-by-sentence,
   not table-by-table: prose compresses, protocol does not.
3. Nothing *new* enters: results and claims not seen by reviewers do not belong in
   the version of record; they belong in the repository changelog or the next paper.

The heuristic: camera-ready pays debts and restores identity; it does not buy new
real estate.

## Registration and presentation

SIGIR 2027 requires at least one author of each paper to register by **April 30, 2027** (listing the
papers they present; one registration can cover several) and to present in person in **San Jose,
California**; no pre-recorded videos (policies page, checked 2026-12-27). Papers without a registered
author risk removal from the proceedings. The **Tianjin satellite** serves people who cannot travel to
the United States: choose it during normal registration at the same fee, first come first served. A
presenter with a visa problem who misses a place is offered special registration where possible, or
remote participation. The fee schedule is not published yet (checked 2026-12-28).

An APC applies to authors outside ACM Open unless waived; SIGIR gives no amount. ACM's 2027
conference rate is $500 (ACM/SIG member) or $750 (non-member). Check your institution's ACM Open status
before e-rights. Read the acceptance email as the controlling document, and
budget for travel and visas early: July is conference high season in the IR calendar.

## Timeline discipline

- Week 0 (decision): settle author order; start e-rights; unwind aliases in source.
- Week 1: TAPS dry run with rights commands stubbed; fix class-file violations.
- Week 2: metadata pass (CCS, keywords, ORCID); repository public; proofs checked.
- Slack: TAPS support queues lengthen as thousands of ACM camera-readies converge —
  finishing a week early is the only reliable mitigation.

## Output format

```text
[Camera-ready status] on-track / blocked-at-rights / blocked-at-TAPS / not started
[Page budget] <pages>/<track allowance> (allowance verified from acceptance email? y/n)
[De-anonymization] aliases unwound y/n, repo public y/n, provenance restored y/n
[Metadata] CCS final / keywords final / ORCIDs attached / abstract == PDF
[Artifacts] run files frozen / license present / archival DOI minted
[Registration] at least one author registered by April 30, 2027? requirement confirmed from acceptance email? y/n (fees: live registration page)
```
