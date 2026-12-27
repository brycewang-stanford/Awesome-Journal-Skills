---
name: popl-camera-ready
description: Use when a POPL paper is conditionally accepted — planning the mandatory revision the Review Committee must approve, de-anonymizing for PACMPL Issue POPL, handling ORCID/open-access/APC steps on the ACM side, syncing the paper with its proof artifact, and preparing the January talk.
---

# POPL Camera-Ready and Conditional-Acceptance Revision

POPL does not accept papers; it *conditionally* accepts them. Per the POPL 2027 call
(read 2026-12-27), authors "must submit a satisfactory revision to the Review
Committee by the requested deadline or risk rejection." The camera-ready is therefore
two gates, not one: first satisfy the committee's revision requirements, then produce
the PACMPL Issue POPL journal article. In the 2027 cycle: notification October 5, revision
due October 26, final acceptance November 9, camera-ready November 30, 2026. Your own
notification email controls. The revision goes in with a short description of the changes,
which the original reviewers check.

## Gate 1: the committee revision

- Extract every mandatory item from the meta-review and reviews into a ledger; the
  committee re-checks against its own list, not your memory.
- Anything promised in the author response is now owed. A response that said "we will
  state the well-formedness premise" has created a checkable obligation.
- Keep changes conservative. New theorems or a reworked calculus in revision invites
  re-review skepticism; strengthen statements only where reviewers demanded it.
- Where a fix touches a mechanized proof, re-run the full build and update the
  paper-to-proof correspondence table (`popl-reproducibility`) in the same commit.

## Gate 2: the PACMPL article

Identities unblind only for conditionally accepted papers, so de-anonymization
happens now and should be reviewed as a diff, not retyped:

```bash
git diff submitted..camera-ready -- '*.tex' | grep -E '^\+' | \
  grep -viE 'author|orcid|acknowledg|grant|thanks|email' && \
  echo "WARNING: content drifted beyond identity changes — justify each hunk"
```

| Item | Why POPL-specific care is needed |
|---|---|
| Author block, ORCIDs, affiliations | PACMPL is a journal; metadata errors persist in the ACM DL record forever |
| Acknowledgements and grants | Were deleted for full double-blind; restore from the pre-anonymization commit, not memory |
| Third-person self-citations | Rewrite to first person where it reads naturally, and unmask anonymized citations |
| Rights and open access | PACMPL is Gold OA. The POPL 2027 call: no APC for authors at ACM Open institutions, otherwise $500 (ACM/SIG members) or $750 (non-members) for 2027 conferences, waivers rare. SIGPLAN says it helps authors in need who are outside ACM Open (https://blog.sigplan.org/2026/07/20/sigplan-budget/). Check your institution's ACM Open status early |
| Artifact badge placement | Badges from artifact evaluation print on the published article; coordinate timing with `popl-artifact-evaluation` |
| Citation form | Your own paper is now PACMPL vol(POPL), article N — teach your BibTeX file before others copy it wrong |

## The January clock

Notification lands in early October (October 5, 2026 for POPL 2027) and the
conference runs mid-January (January 10-16, 2027, Mexico City). That quarter must
absorb: the committee revision (three weeks in 2027), artifact evaluation, PACMPL production, visa and
travel arrangements for a January international trip, and the talk. Book the visa
appointment the week of notification; for many nationalities it is the longest pole. The 2027 call encourages but does not require
a talk, and offers a remote option, so a refused visa does not endanger publication. POPL 2027 fees, tax
included, start at $300 for an author's virtual presentation pass and $900 (student member) to
$1,140 (non-member) for the 3-day main conference (Cvent price list, read 2026-12-28).

## Output format

```text
[Conditional-acceptance ledger] <n mandatory items, m done>
[Response debts] <promises from the author response, each with its landing site>
[De-anonymization diff] clean / flagged hunks
[PACMPL metadata] ORCID / affiliations / rights / OA status
[January logistics] visa / registration / talk owner
```
