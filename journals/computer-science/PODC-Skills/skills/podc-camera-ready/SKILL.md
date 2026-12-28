---
name: podc-camera-ready
description: Use when preparing an accepted ACM PODC paper for the proceedings — compressing to the 10-page two-column ACM proceedings format without losing the proof map, completing ACM rights/eRights metadata and CCS concepts, and posting the synchronized full version with all proofs to arXiv.
---

# PODC Camera-Ready

Use this after acceptance, toward the camera-ready deadline (not yet announced for PODC 2027; PODC 2026
used **20 May 2026**). One shift defines the work: the paper moves from the **15-page single-column
submission plus appendix** to the **≤10-page two-column ACM proceedings** version, while the *proofs*
migrate to the public full version. Do it without breaking the proof map a reader follows. If more
space is needed than the proceedings allow, the PODC 2027 call makes a public full version (for example
on arXiv) mandatory by the proceedings due date, and the proceedings paper must cite it.

## Check the attribution

PODC 2027 submissions already carry names, so there is no de-anonymization pass. Still check:

```text
[Authors]          names, affiliations, and emails correct in the ACM template header
[Acknowledgements] funding, grants, and thanks added
[AI disclosure]    closing section still accurate after the final edits
[Links]            point to the public full version, code, or author pages
[Metadata]         PDF author/title metadata match the paper
```

A paper carried over from a double-blind draft may still hold "[anonymized]" placeholders or
third-person self-citations; remove them.

## Compress to the proceedings format without losing the proofs

The published regular paper is **≤10 pages** in two-column `acmart` proceedings format — far shorter
than the full-version submission. The compression strategy is *placement*, not deletion:

- Keep in the proceedings: the model box, all theorem statements, the delta over prior bounds, and
  the **proof ideas / key lemmas** — the reader must still see *why* each result holds.
- Move to the **arXiv full version**: complete proofs, routine cases, auxiliary constructions,
  extended related work, optional simulation detail.
- Add an explicit pointer: "Full proofs appear in the full version [arXiv:...]." A proceedings paper
  that just says "proof omitted" with no reachable full version fails the reproducibility contract
  (`podc-reproducibility`).
- Verify every cross-reference ("by Lemma 4.2") resolves in whichever document it points to.

## Post and synchronize the arXiv full version

- Post the **full version with all proofs** to arXiv if it is not public already.
- The arXiv full version and the proceedings paper must state **identical theorems and constants**;
  only proof detail differs. A theorem tightened in one and not the other is a correctness-record
  bug.
- If a reviewer's comment led you to fix a proof, ensure the fix is in *both* the camera-ready and
  the arXiv version.
- The community reads arXiv for the proofs the 10 pages cannot hold, so treat it as the archival
  scientific record, not an afterthought.

## Complete ACM production metadata

- **Open access:** there is no APC if the corresponding author's institution is in ACM Open; otherwise
  the PODC 2027 call requires an APC at a rate ACM sets (no figure in the call) unless waived.
- **ACM rights / eRights:** complete the copyright/licensing form ACM sends after acceptance; paste
  the returned rights block (copyright line, conference string, DOI) into the template exactly.
- **CCS concepts and keywords:** add the ACM Computing Classification System concepts and author
  keywords the template requires.
- **Title/author consistency:** the names and title in the PDF, the rights form, and the submission site must
  match.
- **Reference hygiene:** for canonical results, cite the correct venue — a JACM article vs. a PODC
  edition vs. a DISC paper (see the exemplars library's omissions list); camera-ready is when
  reviewers stop catching these for you.

## Pre-upload checklist

```text
[ ] Real authors/affiliations/emails in; no leftover "[anonymized]" strings
[ ] <=10 two-column proceedings pages; model box + theorems + deltas + proof ideas all retained
[ ] Full proofs in the arXiv full version, reachable by an explicit pointer and exact cross-refs
[ ] arXiv full version and proceedings paper state identical theorems/constants
[ ] ACM rights block, DOI, conference string, CCS concepts, keywords all in place
[ ] Any post-review proof fix propagated to both documents
[ ] Registration for the conference arranged (one author must present in person)
```

## Common failures

- **Proofs deleted, not relocated** — the proceedings paper loses the proof map and no full version
  holds the deleted proofs.
- **Body and arXiv disagree** on a theorem after a post-review fix.
- **Leftover anonymization** — placeholder strings from an older double-blind draft.
- **Missing rights block / CCS concepts** — an ACM production reject at the last moment.
- **Wrong-venue citations** — a canonical result attributed to PODC when it is a journal or DISC
  result.

## Output format

```text
[Attribution] authors/acks/AI disclosure/links/metadata correct; no placeholders left?
[Compression] <=10 proceedings pages; proof ideas retained; full proofs relocated not deleted?
[arXiv sync] full version posted; identical theorems/constants; explicit pointer + exact cross-refs?
[ACM metadata] rights block / DOI / conference string / CCS / keywords complete?
[Presentation] in-person registration arranged?
[Fix queue] <remaining production and sync items before the camera-ready deadline>
```
