---
name: ecai-camera-ready
description: Use when preparing the ECAI camera-ready — de-anonymizing, fitting the final version into the page budget, and meeting the publisher's production requirements, which differ by edition, with ECAI 2027 (open access, camera-ready due 27 August 2027, publisher not announced yet), IOS Press FAIA for ECAI 2023-2025, and IJCAI's own proceedings for the joint IJCAI-ECAI 2026.
---

# ECAI Camera-Ready

The camera-ready turns an accepted paper into an archival, open-access publication. **First find
out who publishes the edition**, because that sets the template, the metadata, and the forms:

- **ECAI 2027 (live)** → camera-ready due **27 August 2027 (23:59 AoE)**, six weeks after the 16
  July notification. Proceedings will be open access; "publisher and licence details will be
  announced". **Do not assume FAIA** or prepare its forms until the site says so. Use the ECAI 2027
  LaTeX template.
- **ECAI 2023-2025 (standalone)** → published in **IOS Press FAIA** (Frontiers in Artificial Intelligence and
  Applications), an **open-access book series**. Template **`ecai.cls`**; a **consent-to-publish /
  copyright form** to IOS Press (terms unconfirmed, see below); the paper becomes a numbered chapter in a FAIA volume
  (ECAI 2024 = Vol. 392).
- **IJCAI-ECAI 2026** → published in **IJCAI's own open-access, online-only proceedings**.
  Template **`ijcai.sty`**; IJCAI's license/consent process; the paper indexes under the IJCAI
  proceedings, not FAIA, for that cycle.

Confirm the regime, the exact production instructions, and every deadline on the current author kit
before starting. The ECAI 2027 lines were checked on 2026-12-27; the FAIA and IJCAI details are
earlier-edition practice.

## De-anonymize systematically

The reviewed PDF was double-blind; the camera-ready is not. Reverse every anonymization:

- Restore **author names, affiliations, and ORCIDs** in the template's author block. The author list
  itself was fixed at the abstract deadline (26 April 2027).
- Restore **acknowledgements and funding** statements (removed for review).
- Convert anonymized "prior work [X]" back to proper self-citations.
- Replace anonymized supplement/repository links with the **permanent** ones.

```bash
# Catch leftover anonymization scaffolding
grep -nEi 'anonymous|anonymi|blinded|redacted|\[REDACTED\]|XX+|placeholder' paper.tex | head
grep -nEi 'our prior work \[|removed for (review|blind)' paper.tex | head
```

## Fit the final version into the page budget

Camera-ready is **not** a chance to expand. The ECAI 2027 final-version page allowance is not
published yet; plan on the submission budget (**7 pages** plus 2 for references and an ethics
statement) unless the author kit grants more. Adding author blocks and acknowledgements can push
you over — recover space editorially, not by shrinking the font or margins (the template forbids it
and production will reject it).

- Fold rebuttal-promised clarifications in *minimally* (an assumption list, one surfaced number) —
  camera-ready edits are minor, not a new version.
- Move any overflow to supplementary material **archived in a persistent repository**, not the
  reference pages.

## Template and production checks

**FAIA / `ecai.cls` (ECAI 2023-2025; applies to 2027 only if FAIA is announced):**
- Use the exact `ecai.cls` and the FAIA metadata macros; do not restyle headings or bibliography.
- Embed and subset all fonts (Type 1 / TrueType), no Type 3 fonts; figures at print resolution.
- Provide the paper title, authors, and abstract exactly as they must appear in the IOS Press
  volume front matter and the DOI record.
- Expect a **consent-to-publish / copyright** form from IOS Press even though the volume is open
  access. Its exact name and terms are **unconfirmed** here (no official ECAI page stating them could
  be read on 2026-12-28); use the form in the acceptance e-mail.

**IJCAI / `ijcai.sty` (IJCAI-ECAI 2026):**
- Use the current `ijcai.sty`; keep the ethics statement placement (body or reference pages) as
  submitted, updated only minimally.
- Follow IJCAI's PDF/font requirements and the license/consent step in its author kit.
- Metadata (title/authors/abstract) must match what is entered in the submission system for the
  proceedings index.

```bash
# PDF production sanity (any edition)
pdffonts paper.pdf | grep -i 'Type 3' && echo "FAIL: Type 3 fonts present"
pdfinfo paper.pdf | grep -Ei 'page size|pages'   # confirm A4/Letter per the kit and page count
```

## Open-access specifics

- ECAI proceedings are **open access**, and past editions charged no article-processing fee; the cost
  model is registration and at least one author presenting. The ECAI 2027 call mentions no fee;
  registration prices are not published yet.
- Because the paper is openly readable on publication, the **permanent** links you place (dataset,
  code, proofs) are the version the whole community will use — pin them now
  (`ecai-reproducibility`).
- Register/confirm the **DOI** (FAIA chapters carry DOIs; IJCAI proceedings entries have stable
  URLs). Use the canonical citation string the publisher issues.

## Registration and presentation gate

For ECAI 2027 at least one author must **register by the author-registration deadline and present in
person** in Athens; inclusion in the proceedings depends on it, and exceptions need the program
chairs' prior approval. Registration opens 2 July 2027 and the early rate ends 10 August; the site
gives no separate author-registration date yet, so look for it with the acceptance. Papers are
assigned an oral or a combined poster/spotlight slot. If reviewers raised ethical concerns, the
camera-ready must address them. Artefacts shown to reviewers should be archived in a persistent
repository by publication time.

## Final checklist

```text
[Edition] publisher, licence and template confirmed on the live site (ECAI 2027: announced yet?)
[De-anonymize] authors, affiliations, ORCIDs, acknowledgements, funding, self-cites, links restored
[Budget] within the final-version allowance; overflow in an archive, not the reference pages
[Template] correct .cls/.sty; no margin/font tampering; fonts embedded, no Type 3
[Forms] the announced publisher's licence/consent form submitted
[Metadata] title/authors/abstract match the volume/proceedings record; DOI/citation confirmed
[Presentation] a registered author committed to present by the deadline
```

## Reverify each cycle

- The publisher, licence and template, and the exact production instructions.
- Page size (A4/Letter), font rules, and the copyright/consent form and deadline.
- Whether the ethics statement, supplement, or any AI-disclosure note must be finalized here.
