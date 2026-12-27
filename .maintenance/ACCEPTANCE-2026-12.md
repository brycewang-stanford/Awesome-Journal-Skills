# ACCEPTANCE-2026-12: repository-wide fact check

**Date:** 2026-12-27 · **Basis:** the owner's request to improve the whole repository with
many agents in parallel; no new journals planned in this work.
**How verified:** official pages for facts, with a second agent told to refute each batch;
local output of the checks in `tools/run_checks.py` for the tools.

## 1. Delivered

| Area | Scope | Corrections (first agent / verifier) |
|---|---|---|
| Single-venue packs with rules (PR #28) | 130 packs re-verified; all 290 now carry a rules block | 1,188 / 416 |
| Multi-venue bundles | 661 profiles in 9 bundles, one source-map row each | 1,985 / 756 |
| Root journal cards | 201 cards | 127 / 16 |
| Conference packs with a new call | 18 packs | see each pack's map |
| Packs the bundle check found stale | 15 packs (fees, portals, frequency, scope) | see each pack's map |
| Plugin descriptions | 300 entries compared with the maps | 134 |

Preflight on 12 unseen real papers: 3 false of 45 FAILs, against 137 of 185 before
(`showcase/presubmission-benchmark/RESULTS.md`).

## 2. What the evidence does not cover

- Many publishers refuse automated reads. Those facts come from archive snapshots or search
  renderings, and each map says which. 18 single-venue packs are only partly verified.
- The JPE fee rise for 2027 was seen only in search renderings of the official page.
- The FT page with the FT50 list refused automated reads. The April 2026 change was
  confirmed on university library pages.
- A few agents fetched pages on hosts whose robots.txt disallows automated clients
  (uwpress.wisc.edu, jhr.msubmit.net, thelancet.com). The verifiers did not repeat those
  reads; where they mattered, the maps say what was used instead.

## 3. Carried forward

- `preflight.py`: `ANON-ACK` fires on a funding line for 《统计研究》, which allows funding
  information if the school is hidden. This needs a new rule field.
- `preflight.py`: a wrong number can pass when comparative wording lets it match the
  difference between any two table cells. Wrapped PDF titles and abstracts without a
  heading are only partly checked.
- JHR shows two submission fees on official pages (US$175 and US$150); the pack keeps 175.
- The official site of 《中国科学院院刊》 carried an injected script on 2026-12-27. The profile
  warns about it.
- Crossref lists English articles from "Future Research Domain" under the ISSNs of
  《科学学研究》 (13) and 《当代经济科学》 (29). The two profiles warn about them and the harvest
  tool refuses that publisher. The journals have not been contacted.
- Only the seven newly matched venues, and six more with damaged terms, got new subject
  vocabularies. The other 591 were kept as committed; a full harvest is still due. Four
  matched venues have none: *Journal of Computer Research and Development*, *Harvard Law
  Review*, *Yale Law Journal* and *Journal of Machine Learning Research*.
- Ten Chinese computer-science journals (discipline `cs-ai (CN journal)`, e.g. 《计算机学报》)
  have region `international` in the venue index, so region counts and filters miss them.
