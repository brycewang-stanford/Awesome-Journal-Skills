# External Tools - ISCA

Access date: 2026-07-08; ISCA 2026 and 2027 surfaces re-opened 2026-12-27.

Surfaces to open, and author-side checks to run, around an ISCA submission.
Every URL below is per-edition or rotating: substitute the target year and
reopen before acting. `iscaconf.org`, HotCRP, SIGARCH, and TCCA answered directly on
2026-12-27; ACM DL refused automated reads (see the note in
[`official-source-map.md`](official-source-map.md)).

## Official surfaces

- Conference site hub (per edition): https://iscaconf.org/ →
  `iscaconf.org/isca<year>/`
- ISCA 2027 Call for Papers: https://iscaconf.org/isca2027/submit/callforpapers.php
- ISCA 2027 submission guidelines: https://iscaconf.org/isca2027/submit/guidelines.php
- ISCA 2026 Call for Papers: https://iscaconf.org/isca2026/submit/callforpapers.php
- ISCA 2026 submission guidelines (page rule, template, blinding):
  https://iscaconf.org/isca2026/submit/guidelines.php
- ISCA 2026 artifact evaluation: https://iscaconf.org/isca2026/submit/artifactevaluation.php
- HotCRP portal (per edition): `isca<year>.hotcrp.com` (2027: https://isca2027.hotcrp.com/)
- Sponsor postings — cross-checks when the site is slow to update:
  https://www.sigarch.org/call-contributions/ and https://ieeetcca.org/
- Proceedings records: https://dblp.org/db/conf/isca/ (publisher-neutral spine),
  plus ACM DL (https://dl.acm.org/conference/isca) and IEEE Xplore depending on
  the edition's publisher.
- Award lineage for exemplars:
  https://www.sigarch.org/benefit/awards/acm-sigarchieee-cs-tcca-influential-isca-paper-award/

## Author-side verification passes

Run each pass against the live pages, in this order, before upload:

1. **Calendar pass** — abstract date, paper date, AoE convention, industry-track
   dates if relevant, rebuttal/revision window. The 2027 pattern (Nov 9/16 →
   Feb 16-Mar 8 → June 5-9 conference) is a template, not a promise.
2. **Format pass** — current page count and what it excludes (2027: 11 pages
   including any appendix, references uncounted), the edition's template (ACM
   `sigconf` in 2027, IEEE in 2026), printable-PDF requirement.
3. **Blinding pass** — the verified rules (no names outside the form;
   clean PDF metadata; fully anonymized artifact links; a different title if the work
   is on arXiv) plus the counter-rule (references never anonymized). Mechanical sweeps live in
   [`../skills/isca-submission/SKILL.md`](../skills/isca-submission/SKILL.md).
4. **Portal pass** — HotCRP account, all form fields, complete per-author
   conflicts, topics chosen deliberately, status = submitted (not saved).
5. **Post-acceptance pass** — camera-ready page and its publisher workflow, AE
   calendar and badge set, registration/attendance obligations. All three vary
   by edition and none was posted for 2027 on 2026-12-27.

## Do not infer

- Do not project ISCA 2027 dates onto ISCA 2028; on 2026-12-27 no 2028 CFP
  existed. "Mid-November" is an expectation to verify, nothing more.
- Do not assume the publisher, template, camera-ready allowance, badge set, or
  attendance policy carries over between editions — the ACM/IEEE alternation
  makes carry-over assumptions worse at ISCA than at single-sponsor venues.
- Do not quote acceptance rates, notification dates, or chair rosters from
  memory or third-party aggregators; if it matters, find it on an official page
  and record URL + date in the source map.
- When official pages conflict, prefer the conference site over sponsor
  cross-posts, and direct chair email over both; record the conflict.
