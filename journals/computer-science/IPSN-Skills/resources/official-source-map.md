# Official Source Map - IPSN (and its SenSys successor)

Access date: 2026-07-09. IPSN site, IPSN calls for papers 2012-2024, IPSN 2024 awards, camera-ready
and committee pages, SenSys 2025/2026/2027 calls and the CPS-IoT Week pages **re-verified
2026-12-27** by direct fetch.

**Venue status, checked 2026-12-27.** IPSN **has stopped as a standalone conference**: IPSN 2024 was
the last edition with its own call. https://ipsn.acm.org/2025/ carries only the steering
committees' announcement of the merger with SenSys and IoTDI, and https://ipsn.acm.org/2026/ returns
HTTP 404. Its work now goes to **SenSys**. The newest published successor call is SenSys 2027, and
**both of its deadlines have passed** (June 5 and November 5, 2026). SenSys 2028 has no page yet
(https://sensys.acm.org/2028/ returns HTTP 404), so do not project dates.

This map records the official and cross-check sources used for IPSN-specific facts in this pack.
IPSN is the ACM/IEEE International Conference on Information Processing in Sensor Networks,
co-sponsored by **ACM SIGBED and IEEE** and run inside **CPS-IoT Week**. Its calendar, page budget,
and track structure were decided per edition. Reopen the current successor (SenSys) call and the
CPS-IoT Week page before giving submission-ready advice.

## Access method note

**Updated 2026-12-27:** `ipsn.acm.org`, `sensys.acm.org`, `ipsn2024.hotcrp.com` and the CPS-IoT Week
hosts now answer a direct `curl` fetch (HTTP 200). `dl.acm.org` (HTTP 403) and `dblp.org` (HTTP 202,
no content) were not readable and keep their 2026-07-09 date. The paragraph below records the
original method.

On 2026-07-09 direct fetches returned **HTTP 403**, so official pages were read through
**search-engine renderings of the exact URLs** and cross-checked. That method wrongly gave IPSN 2024
two tracks; see below. Facts that could not be pinned to a primary source are labeled **待核实**.
Name-collision guard: "IPSN" is also the WHO *International Pathogen Surveillance Network* and an
IEEE *IP-over-Sensor-Network* workshop; neither is this IPSN, and no fact here derives from them.

## Primary and cross-check sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://ipsn.acm.org/2024/cfp.html | IPSN 2024 (23rd) research call: double-blind, ACM primary article template, ≤12 pages inclusive (9 pt, two-column), one call with topic areas and **no IP/SPOTS tracks** | 2026-07-09; re-read 2026-12-27 (direct fetch) |
| 2 | https://ipsn.acm.org/2024/ and https://ipsn.acm.org/2024/organization.html | IPSN 2024 home: Hong Kong, within CPS-IoT Week 2024 (May 13-16, 2024); organizers | 2026-07-09; re-read 2026-12-27 (direct fetch) |
| 3 | https://ipsn2024.hotcrp.com/ | IPSN 2024 research HotCRP site; reports 20 of 93 submissions accepted | 2026-07-09; re-read 2026-12-27 (direct fetch) |
| 4 | https://ipsn.acm.org/2024/awards.html and https://ipsn.acm.org/2024/cameraready.html | IPSN 2024 awards (best paper, best artifact) and camera-ready instructions | 2026-07-09; re-read 2026-12-27 (direct fetch) |
| 5 | https://dl.acm.org/doi/proceedings/10.5555/979-8-3503-6201-5 | "2024 23rd ACM/IEEE International Conference on Information Processing in Sensor Networks (IPSN)" proceedings (IEEE ISBN, in ACM DL) | 2026-07-09 (HTTP 403 on 2026-12-27) |
| 6 | http://ipsn.acm.org/2006/SPOTS06_CFP.pdf ; https://www.cse.wustl.edu/~lu/ipsn07/spots07_cfp.pdf | The IP-track / SPOTS-track split in its early years: SPOTS = Sensor Platforms, Tools and Design Methods; IP = analysis/processing of collected data | 2026-07-09; 2006 PDF re-read 2026-12-27 (the 2007 PDF returned HTTP 403) |
| 6a | https://ipsn.acm.org/2012/cfp.html , https://ipsn.acm.org/2013/cfp.html , https://ipsn.acm.org/2014/cfp.html , https://ipsn.acm.org/2015/cfp.html , https://ipsn.acm.org/2016/cfp.html , https://ipsn.acm.org/2018/cfp.html , https://ipsn.acm.org/2019/cfp.html (and the 2017, 2020-2023 pages) | How the track structure changed year by year; the author-response periods of 2018 and 2019 | 2026-12-27 (direct fetch) |
| 6b | https://ipsn.acm.org/ and https://ipsn.acm.org/2025/ | Series list; the 2025 page is the joint merger announcement, not a call | 2026-12-27 (direct fetch) |
| 7 | https://sensys.acm.org/2025/cfp.html | SenSys 2025 as the first combined event; SenSys/IPSN/IoTDI merger; accepted 2025 papers publish in ACM SenSys proceedings | 2026-07-09; re-read 2026-12-27 (direct fetch) |
| 8 | https://sensys.acm.org/2026/cfp.html | SenSys 2026 = "ACM/IEEE Conference on Embedded Artificial Intelligence and Sensing Systems" (merges SenSys+IPSN+IoTDI); second-deadline paper date 13 Nov 2025 AoE | 2026-07-09; re-read 2026-12-27 (direct fetch) |
| 8a | https://sensys.acm.org/2027/cfp.html , https://sensys.acm.org/2027/cfe.html and https://sensys.acm.org/2027/ | SenSys 2027 call, call for artifacts, and home page: the newest successor rules | 2026-12-27 (direct fetch) |
| 8b | https://sensys.acm.org/2025/awards.html , https://sensys.acm.org/2026/awards.html and https://sensys.acm.org/tot/ | SenSys awards after the merger: no artifact award in 2025 or 2026; Test of Time Awards, including two IPSN 2005 papers in 2025 | 2026-12-27 (direct fetch) |
| 8c | https://conferences.sigcomm.org/imc/2027/cfp/ | ACM's notice on open access for 2027, as printed in another ACM conference call: subsidized APC of USD 500 / 750 for all conferences scheduled for 2027 (ACM's own pages returned HTTP 403) | 2026-12-27 (direct fetch) |
| 9 | https://cps-iot-week2026.inria.fr/ and https://cps-iot-week-2027.sigbed.org/ | CPS-IoT Week 2026 (Saint Malo, France, May 11-14, 2026) and 2027 (Boulder, Colorado) | 2026-07-09; both read 2026-12-27 (direct fetch) |
| 10 | https://dblp.org/db/conf/ipsn/index.html ; https://ieeexplore.ieee.org | dblp IPSN series and IEEE Xplore for exemplar/edition verification and the two-publisher footprint | 2026-07-09 |

## Verified IPSN-lineage facts used in skills

- **IPSN 2024 was the 23rd ACM/IEEE International Conference on Information Processing in Sensor
  Networks**, held in **Hong Kong** within **CPS-IoT Week 2024** (May 13-16, 2024). It used
  **double-blind** review (arXiv reports allowed), the **ACM primary article template** (two-column,
  9 pt), a **≤12-page** budget inclusive of figures, tables, and references, and **HotCRP**
  (`ipsn2024.hotcrp.com`). It accepted **20 of 93** submissions. This was the **last standalone IPSN
  edition** (sources 1-3, 5).
- **The IP and SPOTS tracks are history, not a 2024 or successor field** (sources 1, 6, 6a). The
  **Information Processing (IP)** and **Sensor Platforms, Tools and Design Methods (SPOTS)** tracks
  ran in IPSN's earlier editions, with one TPC co-chair per track in 2012 and 2013. In 2014 the
  tracks served reviewing only. In 2015, the last call that names them, they were "submission focus
  areas" that the whole committee could review. The 2016 call speaks only of "traditional focus areas"
  and adds an IoT track. The 2017-2024 calls do not name IP or SPOTS; 2018 had special tracks on IoT
  and on data and machine learning, and 2019 one on embedded machine learning and computer vision. This map said until
  2026-12-27 that IPSN 2024 had both tracks; its call has none.
- **The split is still a useful way to think.** Analysis and processing of collected data was IP;
  hardware/software platforms and tools was SPOTS. The skills use it as a framing test only.
- **Awards:** IPSN gave a **Best Paper Award** and a **Best Research Artifact Award** (sources 1, 4),
  reflecting a real artifact and deployment culture.
- **Author response:** the 2018 call introduced a response process, repeated in 2019 (dates listed as
  an "Authors' rebuttal period"). It was by invitation: the committee could ask selected papers for a
  short response within roughly 24 hours. The 2024 call names no rebuttal; it says reviewers may anonymously ask
  authors clarifying questions (sources 1, 6a).
- **Sponsorship and publication:** co-sponsored by **ACM SIGBED and IEEE**; proceedings appeared in
  **both the ACM Digital Library and IEEE Xplore** (sources 5, 10). The **2024 proceedings were
  published by IEEE**: authors kept the ACM template but had to remove the ACM copyright footer, the
  ACM Reference Format and the CCS concepts, and uploaded through IEEE CPS (source 4).
- **Co-location:** IPSN ran inside **CPS-IoT Week**, alongside **RTAS, HSCC, ICCPS** (and
  historically IoTDI) (sources 2, 9).

## The merger (the governing fact)

- **SenSys, IPSN, and IoTDI merged.** **SenSys 2025** (CPS-IoT Week 2025, Irvine, May 6-9, 2025)
  was the first combined event; IPSN and IoTDI stopped running as standalone conferences from 2025
  (sources 6b, 7).
- From **2026**, the merged venue is **SenSys — the ACM/IEEE International Conference on Embedded
  Artificial Intelligence and Sensing Systems**. **SenSys 2026** ran within **CPS-IoT Week 2026**
  (Saint Malo, France, May 11-14, 2026) (sources 8, 9).
- **SenSys 2027** is **May 17-20, 2027 in Boulder, Colorado**, with CPS-IoT Week 2027. Paper deadlines
  were **June 5, 2026** and **November 5, 2026** AoE (abstracts May 29 and October 29, 2026); results
  August 31, 2026 and January 28, 2027. Both deadlines have passed (source 8a).

## Successor rules: SenSys 2027 (source 8a)

- **No IP/SPOTS split.** There is one call. The only separate category is Visions, Experiences,
  Tools, Datasets, and Benchmarks, which may be a full or a short paper.
- **Pages:** full papers ≤12 pages, short papers ≤6 pages (that category only). **References and
  optional appendices are unlimited and outside the cap** — unlike IPSN 2024, where references
  counted. Two-column, single-spaced, 9-pt, ACM `acmart.cls`, `sigconf` preferred.
- **Double-blind**, with desk rejection for violations; no acknowledgments; anonymous artifact links;
  preprints allowed.
- **Two deadlines, no rebuttal stage in the published timeline and no major-revision round.** A paper
  rejected at the first deadline may be resubmitted to the second only with a substantive revision
  and a "Response to Reviewers" of no more than 4 pages, placed at the end of the paper as an
  appendix. It is re-reviewed as a new submission.
- **Ethics and AI:** an ethical statement is required for research with human participants (generic
  wording). Under the ACM Policy on Authorship, AI used to conduct the research is described in the
  methods section; AI writing assistance needs no disclosure.
- **Publication cost:** ACM is fully open access since January 1, 2026. Authors at ACM Open
  institutions pay nothing; others pay an APC unless waived. The call gives no amount; ACM's
  2027 conference rate is USD 500 (members) or 750 (non-members) (source 8c). Regular papers
  publish with ACM, demo/poster abstracts with IEEE.
- **Attendance:** one full (non-student) registration per paper and one author presenting in person.
- **Artifact evaluation:** submission December 1, 2026, notification January 15, 2027, for
  conditionally accepted papers; three independent badges (Artifacts Available, Artifacts Evaluated -
  Functional, Results Reproduced); description of at most three pages; remote access for
  hardware-dependent artifacts. The review criteria also name "Artifacts Evaluated – Reusable", but it
  is not among the badges authors apply for. No research-artifact award is mentioned.

## No editor-in-chief; conference cost model

Like every conference in this collection, IPSN had **no standing editor-in-chief**; the rotating
analogue was the per-edition General Chair and TPC Co-Chairs (IPSN 2024: General Chair Yanyong Zhang;
TPC Co-Chairs Brano Kusy and Jeremy Gummeson, not split by track), appointed under CPS-IoT Week, ACM
SIGBED, and IEEE. IPSN's cost model was conference registration; the successor adds the ACM
open-access charge described above.

## Settled and still volatile (re-checked 2026-12-27)

- **SenSys 2028**: nothing is published (https://sensys.acm.org/2028/ returns HTTP 404 and no
  CPS-IoT Week 2028 site was found). Recheck each cycle and do not carry the SenSys 2027 dates forward.
- **Best Research Artifact Award**: not continued so far. The SenSys 2025 and SenSys 2026 awards pages
  list no artifact award, and the SenSys 2027 calls mention none (sources 8a, 8b).
- **APC for authors outside ACM Open**: the SenSys 2027 call gives no amount. ACM's subsidized 2027
  rate is USD 500 for ACM/SIG members and USD 750 for non-members, and ACM's text says it "will
  apply to all conferences scheduled for 2027" (source 8c). The SenSys call adds that ACM SIGMOBILE
  plans to support a small number of papers that need help with the fee.
- **IPSN Test of Time / Impact award**: the IPSN home pages of 2019-2024 and the awards pages of
  2022-2024 list none. **SenSys** has had a Test of Time Award since 2014, and after the merger it
  covers IPSN papers: in 2025 it went to two IPSN 2005 papers, *Telos* and *A scheme for robust
  distributed sensor fusion based on average consensus* (source 8b).
- Removed 2026-12-27 (now verified): the successor's dates, page budget and template; the end of the
  IP/SPOTS split; the absence of a rebuttal or revision round; the badge set; the AI policy; the IPSN
  2024 chairs and overall acceptance count.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree. IPSN no longer takes submissions, so
these are the rules of its successor, SenSys 2027.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "SenSys 2027 (successor to IPSN; last standalone edition IPSN 2024)",
  "verified": "2026-12-27",
  "rules": {
    "main_text_pages_max": {"value": 12, "source": "https://sensys.acm.org/2027/cfp.html", "note": "SenSys 2027 full papers (both deadlines have passed; no 2028 call is out). Short papers in the visions/experiences/tools/datasets/benchmarks category: 6 pages. The last standalone call, IPSN 2024, also allowed 12 pages but counted references"},
    "page_limit_includes_references": {"value": false, "source": "https://sensys.acm.org/2027/cfp.html", "note": "references and optional appendices are unlimited and outside the cap in the successor; IPSN 2024 counted references"},
    "review_mode": {"value": "double-blind", "source": "https://sensys.acm.org/2027/cfp.html", "note": "violations are desk-rejected"},
    "abstract_words_max": {"value": null, "note": "not stated on the SenSys 2027 call as of 2026-12-27"},
    "keywords_max": {"value": null, "note": "not stated on the SenSys 2027 call as of 2026-12-27"},
    "conditional_statements": {"value": ["ethics_approval", "ai_use_disclosure"], "source": "https://sensys.acm.org/2027/cfp.html", "note": "ethics_approval: ethical statement for research with human participants, worded generically. ai_use_disclosure: AI used to conduct the research is described in the methods section; writing assistance needs no disclosure"},
    "template": {"value": "ACM acmart.cls, sigconf option preferred; two-column, single-spaced, 9-pt", "source": "https://sensys.acm.org/2027/cfp.html"},
    "portal": {"value": "HotCRP (SenSys 2027 second deadline: sensys27nov.hotcrp.com, closed)", "source": "https://sensys.acm.org/2027/cfp.html"},
    "preprint_policy": {"value": "preprints such as arXiv are allowed; reviewers are instructed not to search for them", "source": "https://sensys.acm.org/2027/cfp.html"},
    "llm_policy": {"value": "ACM Policy on Authorship: describe AI used in the research in the methods section; AI writing assistance needs no disclosure", "source": "https://sensys.acm.org/2027/cfp.html"},
    "supplement_policy": {"value": "optional appendices of any length in the PDF, outside the page cap; reviewers are not required to read them", "source": "https://sensys.acm.org/2027/cfp.html"},
    "data_code_policy": {"value": "artifact evaluation for conditionally accepted papers; authors may seek any of three independent ACM badges", "source": "https://sensys.acm.org/2027/cfe.html"},
    "apc": {"value": "ACM open access: no charge for authors at ACM Open institutions, otherwise an APC unless waived; ACM's subsidized rate for 2027 conferences is USD 500 (ACM/SIG members) / 750 (non-members)", "source": "https://conferences.sigcomm.org/imc/2027/cfp/", "note": "the SenSys 2027 call (https://sensys.acm.org/2027/cfp.html) states the APC but no amount; the amount is ACM's general 2027 notice, read in the IMC 2027 call"}
  }
}
```
