# External Tools for Journal of Urban Economics

Official rules are in [`official-source-map.md`](official-source-map.md). The code kit covers DiD, IV, regression discontinuity and DML. Maps, spatial standard errors and quantitative spatial models are not in it.

## Spatial data

| Source | Use it to |
|--------|-----------|
| Parcel or address records | Measure capitalization and place each home on one side of a border |
| Transaction and listing data (CoreLogic, Zillow ZTRAX type, MLS) | Follow prices of the same home over time. Record vendor and vintage; the license decides what you can deposit |
| Establishment-level records | Separate agglomeration from the sorting of productive firms |
| Tract and block data | Check who lives in treated and control areas before the policy |
| Census and administrative microdata in an FSRDC | Work with protected addresses. Write down the approval route for the Read Me file |
| Transit networks and GTFS schedules | Build commuting times and market access |
| Mobility, GPS or phone data | Observe trips. State the provider, the resolution and how you aggregated |
| Boundary files for tracts, school zones and transit lines | Draw the design. Boundaries change, so keep the exact vintage |

## Spatial work

| Tool | Use it to |
|------|-----------|
| GIS software with a stated coordinate system | Compute distances, rings and buffers, and draw the map of the identifying variation |
| Geocoder with version and date recorded | Turn addresses into coordinates that someone else can reproduce; deposit a de-identified crosswalk |
| Conley standard errors (`conley` in [`execution-with-mcp.md`](shared/empirical-methods/execution-with-mcp.md)) | Allow for correlation between neighbors. Report several distance cutoffs beside the naive errors |
| [`05_rdd.do`](code/stata/05_rdd.do) | Estimate a border discontinuity with distance as the running variable, bandwidth checks and a density test |
| [`03_did_modern.do`](code/stata/03_did_modern.do) | Evaluate zones or infrastructure opened at different dates. Add spillover rings yourself |
| [`04_iv.do`](code/stata/04_iv.do) | Run the first stage and weak-instrument tests for a Bartik or historical instrument. Rotemberg weights need separate code |
| The same estimate at tract, block-group and commuting-zone level | Show that the unit of analysis does not drive the result |
| Quantitative spatial model code | Run counterfactuals, with each elasticity tied to a moment and varied |

## Submission and replication

| Tool | Use it to |
|------|-----------|
| [Guide for Authors](https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors) | Re-read the fee and abstract limit, and settle whether JEL codes are required (待核实 in this pack) |
| [Editorial Manager for JUE](https://www.editorialmanager.com/yjuec/default2.aspx) | Submit and pay; the paper is considered only after payment |
| Mendeley Data or ICPSR | Deposit data, code and Read Me after acceptance and before publication. An author's website does not count |
| Cover letter with a data exemption | Ask at first submission if the data are confidential; later requests are refused |
| `python3 tools/preflight.py paper.docx --venue jue-skills` (from the repository root) | Check abstract, keywords and declarations |
| Word and exhibit count for a JUE Insight | Stay within 6,000 words and 5 exhibits, and report the count in the cover letter |
