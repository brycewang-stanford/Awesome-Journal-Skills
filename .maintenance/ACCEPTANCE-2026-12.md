# ACCEPTANCE-2026-12: repository-wide fact check

**Date:** 2026-12-27, second and third rounds 2026-12-28 · **Basis:** the owner's request to improve the whole repository with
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
| Bundle profiles read in full (third round) | 668 profiles in 9 bundles | 714 / 403 |
| Shared documents and toolkit skills (third round) | 7 document groups | 106 / 52 |
| Exemplar libraries (third round) | 2,628 papers in 293 packs | 509 / 55 |
| Code templates run on simulated data (third round) | shared version and all pack copies | see CHANGELOG |
| CSSCI statements (third round) | 419 lines, 115 journals | no journal's own status was overstated |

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
- Fixed after this note was written, `preflight.py`: in an acmart file with the `anonymous`
  option the class hides the acknowledgments block. An AI-use disclosure that stands only
  there is now reported as missing from the PDF the reviewers see.
- Fixed after this note was written, `preflight.py`: a number that matches only the
  difference (or relative change) between two table cells is no longer passed in silence.
  The two cells must share a row or column, and the report names them. Wrapped PDF titles are
  joined, and an abstract without a heading is found; findings that rest on such a guess
  are FLAGs, not FAILs.
- `preflight.py` was then attacked on 2026-12-28 with papers no earlier round had used: 17
  LaTeX runs and 31 Word, Markdown and PDF runs. FAILs over those 48 runs went from 392 to 116.
  The 286 that went were false (mostly `\bibitem` options read as citations, and "TBD" as an
  abbreviation of tuberculosis disease); 10 true ones were added. Of the 116 left, 113 are
  true of the file by reading them, and 3 name a reference whose author the conversion to
  Markdown had dropped. Of 233 planted errors that a check could see, 199 are found (146 before).
  Regression tests: `TestSecondAttack`.
- Open in `preflight.py`, because a fix would need guessing:
  - A wrong number passes when the paper prints the same digits somewhere else, or the
    same digits times 100 at or below 1. Whole numbers are tested only in the abstract, from 100
    up and not round; those left out are listed under "NOT checked".
  - Tables and figures that are cited but do not exist are only listed as not checked in a
    PDF, and in any file where no caption of that kind was recognised.
  - An author's name in the text is found only if the hidden author block, the PDF
    metadata or a contributions section names the person. A title page built by hand in LaTeX
    without `\author` is not read as an author block.
  - "(Eurostat, n.d.)" and "(Meyer et al.)" are not read as citations, so their entries are
    flagged as uncited.
  - Published journal layouts: margin text can be counted in the abstract, and author
    affiliations after the reference list can be read as references (FLAGs).
  - A `\newif` switch set inside a class file or a brace group is not followed, nor is the
    `disable` option of `todonotes`.
- Reported on 2026-12-28 and fixed the same day for v1.3.0, in `preflight.py`:
  - `--online` calls a DOI registered with DataCite (arXiv, Zenodo, ICPSR) unresolvable, a
    false FAIL, because it asks only Crossref.
  - `--online` reads only the first line of a `\bibitem` that spans several lines.
  - `--compare` without `--venue` shows the venue's findings as resolved.
  - The portal checklist prints the cover-letter rule without its note.
- The word count of the PDF of arXiv 1602.03837 (about 5,240 against a limit of 3,750 at
  *Physical Review Letters*) was not compared with the journal's own count. The LaTeX attack
  used public repositories, not arXiv sources.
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

## Night of 2026-12-28 to 29 (v1.5.0)

Measured, and how to repeat it:

- Chinese venue matching: `python3 tools/eval_journal_match.py`, rows `zh …`. R@10 55.2% on 625
  held-out titles, 27.5% without the new vocabulary. Settings were chosen on the other 625 titles
  (`python3 tools/site_topics.py --evaluate --split dev`).
- All 47,490 harvested titles were found again on the saved copy of the page they came from. The
  title tables are not in the repository; `venue-sources.tsv` names the page used for each journal.
- Chinese pre-submission check: 132 of 134 planted errors, then 51 of 56 on papers written by a
  second tester. Regression tests: `tools/tests/test_preflight_chinese.py`.

Known limits:

- For 28 of the 125 journals most titles come from a public literature platform, not from the
  journal's own site, because the site refused automated reading. For many of them the titles stop
  in 2024. Each guide says which years are missing.
- 近年选题 counts words in titles. A subject that titles do not name is not counted, and a count says
  nothing about the chance of acceptance. At most six subjects are listed for a journal.
- 《中国农村经济》, 《国际经贸探索》 and 《现代经济探讨》 had too few readable titles and keep their prose
  vocabulary.
- After v1.5.0, 27 more venues got a subject vocabulary (703 to 730 of 740): 22 conferences from
  Crossref, EuroVis from DBLP, and four journals once their ISSN was stated. Ten still have none: *Harvard Law Review*, *Yale
  Law Journal*, *Journal of Machine Learning Research*, *The Burlington Magazine*, COLM, Eurographics,
  Pacific Graphics and the three Chinese journals above.
- The check does not find a missing citation whose author's name is also a common word (高峰, 李文化): it
  says INFO, not FAIL. Table numbers such as 表3-1 and 表一 are listed as not checked.
- Published two-column PDFs are read only in part; the check says so.
- Website search does not know traditional characters.
