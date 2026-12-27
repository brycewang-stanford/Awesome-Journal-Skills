# ACCEPTANCE-2026-12: repository-wide fact check

**Date:** 2026-12-27, second round 2026-12-28 · **Basis:** the owner's request to improve the whole repository with
many agents in parallel; no new journals planned in this work.
**How verified:** official pages for facts, with a second agent told to refute each batch;
local output of the checks in `tools/run_checks.py` for the tools.

## 1. Delivered

| Area | Scope | Corrections (first agent / verifier) |
|---|---|---|
| Single-venue packs with rules (PR #28) | 130 packs re-verified; all 293 now carry a rules block | 1,188 / 416 |
| Multi-venue bundles | 661 profiles in 9 bundles, one source-map row each | 1,985 / 756 |
| Root journal cards | 201 cards | 127 / 16 |
| Conference packs with a new call | 18 packs | see each pack's map |
| Packs the bundle check found stale | 15 packs (fees, portals, frequency, scope) | see each pack's map |
| Plugin descriptions | 300 entries compared with the maps | 134 |
| Open facts (second round) | 1,608 items in 223 packs, 204 still open | 248 / 222 |
| Every file against its own map (second round) | all 293 single-venue packs | 1,708 fixes, 167 map corrections / 272 |
| Breadth profiles against depth packs (second round) | 193 pairs | 130 |
| OSF advice (second round) | 81 packs | 95 |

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

- Done in the second round: the `ANON-ACK` failure on a funding line at 《统计研究》, through the
  rule field `blind_acknowledgments`.
- `preflight.py`: in an acmart file with the `anonymous` option, the class hides the
  acknowledgments block, and with it an AI-use disclosure placed there. Not checked.
- `preflight.py`: a wrong number can pass when comparative wording lets it match the
  difference between any two table cells. Wrapped PDF titles and abstracts without a
  heading are only partly checked.
- JHR shows two submission fees on official pages (US$175 and US$150); the pack keeps 175.
- The official site of 《中国科学院院刊》 carried an injected script on 2026-12-27. The profile
  warns about it.
- Crossref lists English articles from "Future Research Domain" under the ISSNs of
  《科学学研究》 (13) and 《当代经济科学》 (29). The two profiles warn about them and the harvest
  tool refuses that publisher. The journals have not been contacted.
- A full vocabulary harvest was run on 2026-12-28 and not adopted, because recall did not
  improve (R@10 from a bare title 65.2% with it, 65.4% without, on the same gold set). For 27 conferences DBLP stopped
  answering before the last page. Four matched venues have no vocabulary: *Journal of Computer Research and Development*, *Harvard Law
  Review*, *Yale Law Journal* and *Journal of Machine Learning Research*.
- Done after this note was written: Chinese journals labelled `international` in the venue
  index (ten in computer science, plus 《财贸经济》, 《中国管理科学》 and 《系统工程学报》).
- Pages that need a person with a browser: the 2027 fee notices of JPE and JBES, the live
  author guides of the Elsevier, Wiley, Sage and Taylor & Francis journals whose maps say
  "search rendering" or "archive", and the submission systems behind a login.
- Official pages that contradict each other are recorded, not settled: the reviewer
  registration duty at ACL 2027 (the call and ARR differ), the CIKM 2027 dates, the
  open-access licence of 《计算机科学》, and the review model of the *Journal of Applied
  Econometrics*.
- Wiley's Author Compliance Tool (https://authors.wiley.com/asset/ACT.xlsx) lists the review
  model of every Wiley journal. All packs and profiles that match a row were compared with
  it on 2026-12-28; it is a quick source for the next check.
