# Changelog

All notable changes to this repository. Versions apply to the plugin packs, which are
released together — every first-party pack carries the same version so that
`/plugin install` never leaves a user with a mixed-vintage set.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); this
project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.5.1] — 2026-12-29

### Added

- **27 more venues have a subject vocabulary**, 730 of 740 in all: 23 conferences such as CHES, PETS,
  ECIR, ECML PKDD, TEI, RO-MAN and SIGDIAL, and *Chem*, *Laser & Photonics Reviews*, *PMLA* and *Philosophy &
  Public Affairs*. Before, a title alone could hardly reach them. Results on the test papers are level
  (top 10 for 72.0% with title and abstract).

## [1.5.0] — 2026-12-29

### Added

- **The matcher knows what 125 Chinese journals publish.** Their subject vocabularies come from 47,455
  article titles read from the journals' issue lists, or from a public literature platform where a site
  could not be read (`tools/site_topics.py`). On 625 held-out Chinese titles the true journal is in the
  top 10 for 55.2%; on the packs' prose alone it is 27.5%. English results moved by less than 1.5 points
  (`eval/RESULTS.md`).
- **近年选题 in 125 Chinese journal guides**: four to six subjects each journal has printed lately, counted
  from titles, with examples, the source page, the years covered and the years missing.
- **Submission requirements on the website.** The page of each of the 293 venues with a full pack now
  shows its fees, length limits, review mode, AI and preprint policy, required statements, template and
  portal, with the official source and the date it was checked. Items the venue does not state are
  listed as such. The free text is in Chinese on the Chinese pages (`tools/site_rules.zh.json`).
- **Three comparison pages**: fees; length, abstract and keywords; peer review, AI and preprints.

### Changed

- **The pre-submission check reads Chinese manuscripts.** Of 134 errors planted in Chinese LaTeX, Markdown
  and Word files it finds 132 (90 before); on 20 more papers written to break the change, 51 of 56 (30
  before), with 3 findings outside the list of planted errors instead of 55. It now reads numbers next to
  Chinese characters, author-year and full-width citations, 作者简介 and 基金 lines, captions and headings
  without spaces, and says so when the text layer of a PDF is damaged. Results on the English benchmark
  are the same (45 of 47).
- **37 packs have a Chinese README written in Chinese.** The old ones were a template half in English.
- **33 economics and management packs have their own README, worked example and tool list.** The old ones
  were one template with the journal's name filled in. The new worked examples are invented papers, marked
  as such, whose arithmetic and design were refereed by a second reader.
- **37 one-page conference guides have shorter skill names**, such as `ieee-icassp` for
  `ieee-international-conference-on-acoustics-speech-and-signal-processing`. Agents such as Codex drop
  a skill whose name is over 64 characters. Website addresses are unchanged.
- The website finds venues by more of the names people type: a year (`AAAI-26`) or 期刊 after the name, spaces
  between Chinese characters, `T-PAMI`, 柳叶刀, English names of Chinese journals. It says so when a
  filter hides the result or the search data does not load.
- Venue pages show the full name behind an acronym, the Chinese introduction on Chinese pages where the
  pack has one, and short labels for the skills; instructions meant for the agent are left out. Text in
  the other language is marked.

### Fixed

- **103 statements about what Chinese journals print** that their own titles contradict, such as
  a listed subject that no recent title touches. The evidence is in the titles counted above.
- 236 venues of the bundles have the discipline they belong to: the *American Economic Review* was
  `social-science`, *Nature Communications* `communication`.
- About 250 statements such as "the single most common reason for rejection" that no source supports now
  say "a common reason". Statements with official figures behind them, such as CHI's, are unchanged.
- Preregistration advice names OSF Registries, which stay open; OSF projects take no new entries.
- Install commands that name a folder (`marketplace add ./…`, `--plugin-dir ./…`) and commands that run
  `check_repro_package.py` use the paths of the `journals/` layout and of an installed pack.
- Links from one pack to another work after an install: they point to GitHub.
- "Often considered together" and the resubmission ladder no longer take an acronym with another
  meaning for a journal (JEL codes, ASR as speech recognition). ICML and CHI, which had dropped out,
  are back.
- Three names: *Governance*, *Language*, and *IEEE Symposium on Security and Privacy*.

## [1.4.0] — 2026-12-28

### Added

- **A searchable website**, built by `tools/gen_site.py`: type a journal name, acronym or Chinese name and
  get its install command. Each of the 740 venues has its own page in Chinese and in English.

### Changed

- **Packs moved to `journals/<discipline>/<Pack>/`.** The repository root had 513 folders, so the
  README started 24 screens down the page; it now has 9. Install commands and plugin names are
  unchanged. Links to a pack's old folder on GitHub no longer work: open the discipline page or
  `CATALOG.md` instead.
- **The 201 navigation folders at the root are gone.** Their publisher, ISSN, founding year and website
  are now on the discipline pages, from `shared-resources/journal-selection/journal-facts.json`.
  97 of the folders led to a one-page guide without mentioning that the journal has a full pack.
- **README rewritten**, from 2,300 lines to under 200 in each language. The discipline table, the eleven
  discipline pages and `CATALOG.md` are generated from the venue index, so they cannot disagree.
- **New banner and a StatsPAI brand strip** at the top of both READMEs.
- **Both READMEs now show how to run the analysis with StatsPAI**: a runnable example, a
  table from common referee questions to the functions that answer them, and the plugin
  install lines. The header, footer and banners read Stanford REAP × StatsPAI. CoPaper.AI
  is one line at the foot of the page.
- The QJE, 管理世界 and 经济研究 pack READMEs have a short section on running the
  estimates with StatsPAI. No skill changed, and the venue index skips the section, so
  journal matching is unaffected.
- Corrected two outdated statements about StatsPAI: it has 2,000+ functions, not 900+, and
  its JOSS paper is published, not in submission.
- `audit_repo.py` accepts links to the seven other public StatsPAI repositories the
  READMEs now point to, and checks the two StatsPAI logo files.
- **Posters** in `assets/social/` show the current counts and the StatsPAI logo.

### Fixed

- 《管理世界》 shows its cover again, and NeurIPS is no longer listed as "NeurIPS (NIPS)".
- `audit_repo.py` no longer reports folders that git ignores as misplaced.

## [1.3.0] — 2026-12-28

### Added

- **Every paper in the 293 exemplar libraries checked** for existence, authors, venue,
  year, issue and what the library says about it: 2,628 papers, 509 corrections, and 55
  more by a second reader. Papers that belong to another venue were moved to the
  "omitted" lists.
- **`match_venues.py` finds a venue by name**: its Chinese name, acronym or former name.
  Before, 中国工业经济 returned another journal first and `AER` returned nothing. An unknown
  `--discipline` is now reported with the closest labels. Ordinary titles rank as before.
- `venue-index.tsv` has an `aliases` column.
- **Machine-readable venue rules for all 293 single-venue packs** (4400 rules, up from
  163 packs and 2086 rules). The other packs were verified on 2026-12-27, each
  batch by one agent and then by a second one told to refute it. Where a publisher refuses
  automated reads, the source map says which archive snapshot or search rendering was
  used; 18 packs are only partly verified for that reason. The nine multi-venue bundles
  carry no block, because one block cannot describe many venues.
- **Every profile in the nine multi-venue bundles re-checked against official pages**: 661
  journals and conferences, 1,985 corrections by the first agents and 756 more by
  independent verifiers. Each bundle's source map is now a table with one row per venue:
  official URL, how the page was read (directly, archive snapshot, or search rendering)
  and status. No page could be read for three venues (JBES, 《当代经济科学》, 《成都体育学院学报》);
  their rows say so. Word limits and fees may now appear in bundle profiles when they are
  linked and dated.
- **All 201 root journal cards checked** against the same evidence (127 corrections).
  Cards with a field that no official source confirmed keep their old check date.
- **Open facts settled in 223 packs.** Of 1,608 items marked 待核实 or unverified, 204 are
  still open; most of the rest were confirmed or are now recorded as "not stated on the
  official page". 248 facts turned out to be wrong and were corrected; second agents, told
  to refute each result, fixed another 222.
- **Every file of the 293 single-venue packs read against the pack's own dated source map.**
  About 1,700 statements in READMEs, skills, templates and examples disagreed with their
  map and were corrected. Independent checkers then read every diff, repaired the edits
  that were wrong and removed leftovers.
- **Warnings about look-alike sites** in 29 files. Eleven covered journals, among them
  《计算机研究与发展》, 《通信学报》, *Academy of Management Annals* and *PNAS*, have imitation
  sites on public lists of hijacked journals.
- **`blind_acknowledgments`**, an optional rule for venues whose official page lets part of
  the acknowledgments stay in the anonymous file: funding lines without the institution
  (as at 《统计研究》), or an AI-use disclosure. 16 packs set it, and `preflight.py` no longer
  fails such a line there. The 24 benchmark runs on real papers give the same output as
  before.
- **`audit_repo.py`:** a check for SKILL.md frontmatter that a real YAML parser would
  reject.
- **`cycle_audit.py`:** an `awaiting` state (last edition met, map re-read within 60 days,
  no newer call out), and a list of packs whose next edition is announced while their
  rules block still describes the last published call.

### Changed

- **The venue index holds 740 venues, not 758.** 19 journals and conferences were listed
  twice, as a short profile and as a depth pack; 《管理学刊》 had been dropped as if it were
  the SAGE *Journal of Management* and is back.
- **668 bundle profiles read in full** against their source-map row, root card and depth
  pack, then by a second reader. Unsourced claims about rankings and reviewers' habits were
  removed or marked as this repository's own judgement.
- **Conference profiles say what each conference asks for.** Placeholder lines shared by
  155 profiles were replaced from the current calls, and an equally selective conference
  is no longer offered as a fallback.
- **The `--max-stale 0` conference gate moved from `run_checks.py` to the weekly
  `freshness` job.** It depends on the date: as a push check it would have failed every
  build from 2027-01-01 on, with no commit to blame.
- **`preflight.py` reworked against real papers.** On 12 unseen arXiv papers, 3 of its 45
  FAILs were false; the v1.2.0 checker gave 137 of 185 on the same papers. Two trade-offs:
  a code-repository link in a blind manuscript is now a FLAG, not a FAIL, and a few wrong
  numbers can still pass. The "zero false alarms" result holds for the six synthetic
  controls only. Details in `showcase/presubmission-benchmark/RESULTS.md`.
- **18 conference packs moved to their newly published calls**, among them ACL, IJCAI, CCS
  and ICML 2027, whose deadlines fall in January 2027. ICML now charges a submission fee.
- **OSF advice in 81 packs.** The Open Science Framework has taken no new projects since
  2026-11-16, and existing ones become read-only after 2027-02-19
  (https://www.cos.io/osf-changes). Advice to deposit data there now names repositories
  that accept new deposits. Preregistration in OSF Registries continues and is unchanged.
- **Short profiles agree with the depth pack of the same venue** (193 pairs compared).
- **ICALP 2027 needs an AI methodology section in every paper.** Track A and Track B round 2
  both close on 2027-02-10.
- **`fetch_venue_topics.py --harvest` keeps the committed vocabulary** when a venue's title
  list was cut short by an unread page. A full harvest was run and not adopted: on the
  same gold set, R@10 from a bare title was 65.2% with it and 65.4% without.
- **FT50 labels follow the April 2026 revision:** Academy of Management Annals, American
  Sociological Review and Psychological Science added; Human Relations, Journal of
  Business Ethics and Organization Studies removed.
- `gen_venue_index.py` needs about a fifth of the CPU time it did and `clone_audit.py` a
  third; their output is the same.
- UAI moved to its 2027 call. COLM and EMNLP record what is announced for 2027 and keep
  the 2026 rules, labelled as the last published call.

### Fixed

- **Four reported defects in `preflight.py`.** `--online` asks doi.org about a DOI that Crossref does
  not hold, so arXiv, Zenodo and ICPSR DOIs are no longer called unresolvable; it reads a
  `\bibitem` that spans several lines as one entry; `--compare` without `--venue` uses the venue
  of the previous report, and warns when the two runs used different rules; the portal
  checklist prints the note of each rule.
- **Fourteen depth packs were missing from both READMEs**, among them *Harvard Law Review*,
  *Psychological Review* and *Annual Review of Sociology*. The roadmap lists now name all 52
  humanities and social-science packs and all 31 Chinese ones.
- **The Stata, Python and R templates run.** They had never been executed end to end. Run on
  simulated data with a known effect, most Stata files stopped with an error, and several
  gave a biased or mislabelled result: treatment cohorts dated after rows were dropped,
  never-treated units counted as always treated, event-study ends in the base period, IV and
  DML standard errors that ignored the panel, a placebo test without its placebo. All 136
  copies were updated.
- **Method errors in the shared documents**, which every pack carries: the Kleibergen-Paap F
  compared with Stock-Yogo values, `wyoung` listed as a false-discovery-rate tool, functions
  that do not exist, a placebo p-value read wrongly.
- **AAMAS advice** sent single-agent papers elsewhere; the 2027 call takes them.
- **CSSCI statements** for 115 Chinese journals checked against the 2025–2026 list. The index
  no longer labels a journal CSSCI when its pack says it is not listed, and the extended
  edition has its own label.
- `ladder_ev.py` called time to acceptance "time to print" and its note on overlapping bands
  was wrong. `gen_ladder.py` missed "AEJ: Applied" and similar names, and counted a journal's
  name inside a longer one ("AER: Insights") as a mention.
- The evaluation set held five journal names as if they were papers.
- **`preflight.py`, after a second attack with papers it had not seen** (17 LaTeX runs, 31 on
  Word, Markdown and PDF): 116 FAILs instead of 392, 113 of them true, and 199 of 233 planted
  errors found instead of 146. It reads acmart's `anonymous` option, wrapped PDF titles and
  abstracts without a heading, and names the table cells when a number matches only their
  difference.
- **Statement rules that raised a false FAIL** in 13 packs. Statements that are
  conditional (trial registration, AI use) or uploaded separately (Elsevier highlights,
  the JM and JMR title-page declarations, JAMA data sharing) are no longer required in
  every manuscript. The JDE word and exhibit caps, which apply to Short Papers only, no
  longer apply to full articles.
- **Eleven journals were missing from the venue index**, so no search could recommend them:
  each had been taken for another venue. Three share an acronym with a different journal
  (*Journal of Fluid Mechanics* / *Journal of Financial Markets*, and the GEB and JAMS
  pairs), *Chem* and *Joule* share a publisher in parentheses, and six sport-science
  journals named each other in their descriptions. With more candidates to rank, R@10
  from a bare title is 65.8% (was 65.7%).
- **Thirteen Chinese journals were indexed as international**, so `match_venues.py --region
  china` skipped them: ten in computer science (《计算机学报》, 《软件学报》 and others),
  《财贸经济》, 《中国管理科学》 and 《系统工程学报》. `audit_repo.py` now requires the label for
  every pack that states a CN serial number.
- **Bundle routers now name every profile.** In four bundles, 256 profiles were installed but
  never recommended, because the router skill did not list them. `audit_repo.py` now
  checks this.
- **Submission portals that were wrong or unsafe.** The *Journal of Business Venturing* pack
  pointed to a different journal's portal. Several Chinese profiles listed third-party
  juqk.net pages; these now appear only as warnings, next to the entry the sponsor
  confirms. Closed or dead portals were replaced.
- **Two Chinese journals' ISSNs carry someone else's articles in Crossref.** A publisher
  registered as "Future Research Domain" has deposited English articles under the ISSNs of
  《科学学研究》 and 《当代经济科学》. `fetch_venue_topics.py` now refuses that publisher, and
  both profiles warn authors to use the official site only.
- **`fetch_venue_topics.py` could give venues each other's subject vocabularies.** Kept
  vocabularies were read back by row number against the new index, so adding one venue
  shifted all that follow. The committed file was checked and is not affected. Rows are
  now recorded per venue, `--harvest --missing` fetches only the venues without a
  vocabulary, and titles that were HTML-escaped twice no longer add words like "rsquo".
- **Fees that change on 2027-01-01:** QJE introduces a submission fee (US$200 standard), JPE
  raises its fee (seen in search renderings only), and RFS ends its first-round waiver for
  invited dual submissions.
- **The Stata templates could not be run as described.** The instructions in 137 copies led to
  `code/stata/00_master.do`, while the master script looks for the files directly in
  `code/`. The setup steps now match the script; no Stata command changed.
- **Sixteen Chinese packs pointed to skills they do not contain**: the comments in their code
  templates named the `er-*` skills of the 《经济研究》 pack. They now name the pack's own.
- *Journal of Business & Economic Statistics* introduces a submission fee on 2027-01-06. The
  amount could not be read.
- 136 skills whose frontmatter was not valid YAML (an unquoted `: ` or a wrapped line).
- 134 plugin descriptions that contradicted the re-verified source maps, such as JDE "no
  submission fee" (it is USD 50) and RAND's fee (US$200, not US$100).
- 26 links to the 《经济研究》 and 《经济学动态》 sites that returned 404.
- Benchmark defect M3 of the `jama-rct` fixture now deletes the conflict-of-interest
  section; it used to delete a statement JAMA does not require in the manuscript.

## [1.2.0] — 2026-11-23

**The pre-submission release.** The repository already covered most venues an author
might target, but its pre-submission skills were protocols for a model to follow from
memory: nothing read the manuscript, venue rules were prose, and the shared resources
those skills linked to did not exist after `/plugin install`. This release turns them
into a pipeline that runs on the author's file. It also measures the pipeline on a
seeded-defect benchmark and publishes the misses.

### Added — pre-submission polishing

- **`tools/preflight.py`**, a deterministic stage 0 that reads `.tex`, `.md`, `.docx`
  and `.pdf` manuscripts. It checks abstract, word, page and title limits (hard, or
  FLAG-only where the venue words a limit as guidance). It checks double-blind
  anonymization: author block, emails, first-person self-citation in English and
  Chinese, acknowledgments and grant numbers, non-anonymous code links, and PDF/Word
  metadata. It confirms every venue-required statement, and checks citations against
  references (LaTeX keys and `.bib`/`.bbl`, author-year in English and Chinese, numeric),
  with an optional Crossref existence check. It checks exhibit numbering (Arabic and
  Roman), cross-references and standard-error notes. It traces abstract and introduction
  numbers to the tables, and flags placeholders, tracked changes and Word comments.
  Every finding carries a location and the pack skill that owns the fix. Rules the
  venue does not state are reported as *not checked*, never passed.
  - **Re-runs:** `--compare previous.json` turns a re-run into a diff of resolved,
    still-open and new findings (stage 5).
  - **Reference cap:** `references_max` is enforced.
  - **Word:** heading styles are resolved through `styles.xml`, so Chinese-locale Word
    files work.
  - **PDF:** two-column papers are detected from their gutter and extracted in stream
    order. The PDF reader also handles AMA/Vancouver and corporate-author references,
    Chinese headings and references, URLs and table notes broken across lines, and a
    missing citation rendered as "(?)".
- **Machine-readable venue rules.** A `ajs-preflight-rules/1` JSON block at the end of
  each pack's `official-source-map.md` is compiled into
  `shared-resources/submission-readiness/venue-rules.json` by `tools/venue_rules.py`.
  `--check` fails when a block disagrees with its own prose: a number absent from the
  prose, an uncited source, or a different verification date. **163 venue packs** (2086
  rules) were re-verified against their official pages and received blocks: 46 on
  2026-11-23 and 117 on 2026-11-24. They cover economics, finance and econometrics
  (flagships and field journals), management, marketing, accounting, IS/OM, psychology,
  sociology and political science, 59 CS/AI conferences, the science and medicine
  flagships, and twelve Chinese journals.
- **Pipeline documents:** `review-forms.md` gives the review form each venue family
  actually uses, read from the official NeurIPS and ARR pages and CONSORT 2025,
  SPIRIT 2025 and PRISMA 2020. `prose-polish.md` covers the claim-to-evidence audit,
  the first-page test and house style. `cover-letter-and-disclosures.md` covers when
  a venue wants a cover letter and how to draft each statement from facts the author
  supplies.
- **Seeded-defect benchmark:** six synthetic manuscripts across six venue families,
  each with 12 planted defects and a clean twin, in `tools/tests/fixtures/manuscripts/`.
  It is asserted in CI for preflight and measured by hand for the panel; results are in
  `showcase/presubmission-benchmark/`.
  - **Formats:** preflight catches 45/47 with zero false alarms on clean controls as
    source, as PDF (single- and two-column) and as Word.
  - **Panel:** the inline panel keeps 23/24 planted substantive flaws as major. Two
    targeted multi-agent runs caught its one miss, but raised more concerns on a clean
    paper.
  - **Fixture v2:** fixes the genuine errors the panel found in three "clean" fixtures.
- **`tools/vendor_shared.py`:** every shared bundle a pack links to is copied into
  `<Pack>/resources/shared/`, byte-identical across packs and checked in CI. The
  Research Toolkit also carries `resources/preflight/`, with preflight and the compiled
  rules.
- **Weekly live-check**, activated from the copy staged since July. It now targets the
  official pages behind the rules blocks (`live_check_fetch.py --from-rules`).

### Changed

- **`rt-submission-readiness` is now the single pre-submission entry point.** It runs
  preflight → scorecard → referee panel → polish → cover letter and statements →
  re-run diff.
- **`rt-simulated-referee`:** referees fill the venue family's real review form and run
  as independent subagents, and a separate verifier drops unfair concerns.
- **Every depth pack's `*-submission` skill points to the preflight.**
- `rt-desk-reject-risk` takes preflight FAILs as its evidence for format triggers.
- `rt-journal-match` and `rt-ladder-ev` find the repository data in the marketplace
  clone after an install.
- Both READMEs lead with the pre-submission workflow.

### Fixed

- **preflight on multi-file LaTeX** (found in pre-merge review): commented-out
  `\input` lines are no longer expanded; nested paths resolve from the main file's
  directory; the `\thanks`, `\todo` and counter-override checks read included files;
  files that cannot be found are listed as not checked. A directory named by `\input`,
  or a `.docx` with no document part, now exits 2 instead of crashing.

- **Installed packs had dead links.** `claude plugin install` copies only the plugin
  directory, so every skill link into `shared-resources/` was dead for installed users
  (489 links to the execution manual alone). This was confirmed with a clean install in
  an isolated config directory.
- **CI had been red on every weekly run since 2026-10-12.** The quality tripwire read
  the backlog score, which loses currency points every day, so a pack aged past the
  floor with no commit. The tripwire now reads the date-independent `static_score`.
- **Stale or wrong venue facts corrected during re-verification:**
  - Editors-in-chief of 《经济研究》, 《中国工业经济》 and 《世界经济》.
  - AER: Insights editor and its anonymized-review trial; AEJ: Applied likewise
    requires anonymized submissions.
  - AEJ: Applied forbids significance stars; the pack had said they were allowed.
  - QJE abstract limit (250 words) and review mode; REStud and Econometrica review mode.
  - JPE portal: Editorial Manager.
  - RFS data-and-code policy and fees.
  - 《世界经济》 limits had been taken from a different journal's page.
  - ICML, IJCAI, KDD, ACL, COLT, AISTATS, ICSME, IMC, CVPR, NAACL, SIGIR and DAC
    moved to their 2027 editions. DAC 2027 switched to IEEE templates, which settles
    an ACM/IEEE conflict the map had flagged.
  - 9 dead citations repaired, plus IMC's dead link.
  - Second-tranche corrections, for example:
    - JAE's submission portal pointed at a different journal;
    - 《经济学(季刊)》 does charge submission and review fees;
    - 《南开管理评论》 keyword and length limits;
    - MISQ page limits, and JOM's 11-point font rule;
    - the PRL word-count scope and APC;
    - three AEJs now require anonymized submissions;
    - mastheads at Review of Finance, JFQA, JDE, Journal of Econometrics, M&SOM, JAR
      and AMR.
  - Third-tranche corrections, for example:
    - MobiSys is single-blind (the pack told authors to anonymize);
    - IEEE S&P has no Revise outcome; SIGCOMM 2027 drops rebuttals; ICDE has no
      revisions; SIGGRAPH is double-blind;
    - Journal of Management forbids significance stars and first-round supplements;
    - Human Relations excludes exhibits from its word cap;
    - Psychological Review is open review by default; Developmental Psychology and
      JAP require masking;
    - JFM's editors were wrong;
    - USENIX ATC continues as the ACM SIGOPS ATC.
    - 27 more conferences moved to their next edition, among them ICSE 2028, SIGMOD
      2028, OSDI '27, RSS 2027 (extended abstracts due 2026-12-04), Interspeech 2027,
      CSCW 2027 and FAccT 2027.

### Earlier in this release (2026-08 → 2026-09)


Two of the repository's own instruments had stopped working, and neither said so. The
quality scorecard reported a mean of 99.2/100 while measuring almost nothing; the
abstract harvester recorded "no such paper" for papers an API had merely refused to
answer about. Both are fixed here, both now have tests, and the retrieval index turns
out to have been running at a third of a depth nobody had measured.

A third instrument was missing rather than broken. For a conference, "when was this
re-read?" and "is it still true?" are different questions, and only the first was being
asked — so a pack could be a month old, accurate, and entirely about a cycle that closed
before the reader arrived. That is what issue #3 reported, and `cycle_audit.py` now asks
the second question for all 90 conference packs.

The largest change here is not a fix. The matcher had only ever searched one vocabulary
per venue, derived from each pack's own prose — and a pack's prose is about a *process*
while a paper's title is about a *subject*. Asked to connect "Deep Contextualized Word
Representations" to ACL through a vocabulary in which ACL is largely a set of anonymity
rules, it could not, and neither could it for one gold paper in seven. Venues now carry
a second vocabulary built from the titles of the articles they actually published, and
the headline recall moves further in one step than everything else in this release
combined.

### Added

- **A subject vocabulary for every venue the free registries can identify**
  (`tools/fetch_venue_topics.py`, `topic-postings.tsv`, `venue-sources.tsv`). Journals
  resolve through Crossref, conference series through DBLP, and each venue's ranked
  TF-IDF vocabulary is derived from the titles of its own recent articles. `match_lib`
  loads it beside the scope index and merges the two; document frequency is computed per
  file, because a term's rarity among published titles is a different measurement from
  its rarity among editorial prose. **Held-out `test` half: R@10 46.7% → 65.3%,
  R@1 18.1% → 24.4%, MRR 0.269 → 0.374, and any-rank 85.0% → 96.2%** —
  the last number is the one that matters, because it is coverage rather than ranking:
  a seventh of the gold set had been unreachable at any depth. `wrong-lane@10` falls
  6.7% → 4.2% at the same time, which is the direction a *subject* vocabulary
  should move it. `eval/RESULTS.md` now prints the scope-only configuration beside the
  headline so the contribution stays visible rather than being absorbed into it.
- **`audit_repo.check_documented_counts`** — pins every count written into the
  capability docs to the generated file it describes. It was added because all five had
  drifted: a 743-venue index that holds 744, 289 depth packs that are 290, a scope
  vocabulary "300 terms deep" that has been 900 since the depth was measured, and two
  files claiming 1,725 and 1,507 ladder edges against each other and against the 1,511
  rows in `ladder.tsv`. Every occurrence is checked, and a sentence that stops stating
  its count fails rather than passing quietly.
- **`tools/tests/`** — 366 offline unit tests, stdlib `unittest`, under a second, run
  first in `run_checks.py`. `py_compile` was the entire test suite for 200 KB of Python
  that every gate depends on, and the generators' `--check` runs are not a substitute:
  they compare a fresh build against a committed build produced by the same code, so a
  wrong rule reproduces itself and passes. The tests build their own fixtures rather
  than reading the committed index, so a failure means the rule changed.
- **Hero-asset integrity check** (`audit_repo.check_hero_assets`) — pins the five
  images at the top of the READMEs by dimensions and a byte floor.
- **Two more abstract sources** — Europe PMC (near-complete for medicine and the life
  sciences) and arXiv (the CS and physics preprints Crossref misses), asked after
  Crossref and before the opt-in, now-billed OpenAlex. The miss cache records *which*
  source said no, so adding a source re-opens every paper the previous one could not
  find. The harvest completed at **729 term bags, 42% of the gold set** (Crossref 393,
  Europe PMC 91, arXiv 85, plus the 160 rows OpenAlex had produced before it started
  billing), with zero declines recorded as misses.
- **The realistic eval configuration is reported for the first time.**
  `title+abstract` had been withheld at 5% coverage since the eval was built; it now
  covers 381 of the 861 test papers (44%) and scores **R@10 54.9%, MRR 0.339** against
  the bare title's 46.7%. Two things a reader should take from it: an abstract is worth
  about as much as knowing the discipline (55.7%), and its `any-rank` of 100% is a
  query-length artefact — 130 median terms against a 900-deep index reach *something*
  in the true venue almost always — not a solved coverage problem. Coverage is uneven by
  discipline and `RESULTS.md` now says by how much.
- **Dimension-saturation reporting** in the scorecard, so the next dimension to stop
  measuring anything is visible before it flatlines rather than years after.
- **Discipline routing for the abstract sources**, so a biomedical index is not asked
  about a marketing paper and a preprint server is not asked about a 1985 accounting
  paper. Cut the harvest from ~14s per paper to a fraction of that, and stopped
  spending other people's free quota on requests that could only return "no result".
- **`tools/cycle_audit.py` + `.maintenance/CYCLE-CURRENCY.md`** — which *edition* each
  conference pack's source map describes. A journal has a standing masthead; a
  conference's page caps, chairs, tracks and review phases belong to one edition and are
  replaced wholesale by the next call, so freshness and currency come apart for the 90
  conference packs in a way `freshness_audit.py` structurally cannot see. Four states:
  `current`, `due` (this year's edition with no stated date still ahead — a live check,
  not an error), `stale` (a past edition; `--max-stale 0` is a hard gate in
  `run_checks.py`), and `retired` (the map says the venue stopped running, so a last
  edition in the past is correct — `IPSN-Skills` folded into SenSys after its 23rd).
  Edition labels are parsed from each pack's own prose, anchored to the venue's acronym,
  because a second stored copy of a fact is a fact free to drift. Two guards took real
  false positives out: a retirement claim must follow the venue's own name closely — in
  this corpus `OOPSLA-Skills` says two *review outcomes* "were merged into" one and
  `USENIX-Security-Skills` cites a page confirming USENIX **ATC** was discontinued — and
  years inside URLs and inline code spans are ignored, or a note recording that
  `aistats.org/aistats2027/` **404s** would be read as announcing a 2027 edition. That
  last one took two attempts: stripping the URL scheme was not enough, because the
  schemeless path still matches. Prose asserts; a quoted literal does not.
- **`.maintenance/DEAD-LINKS.md`**, generated by `external_link_audit.py --write` —
  the actionable half of the link audit as a queue with the citing files named, so a
  dead `Official` link is visible work rather than a line in a log nobody reruns.

### Changed

- **Retrieval depth 300 → 900.** `KEYWORD_DEPTH` had a comment explaining why the index
  wants a long tail and no measurement of how long. On the `dev` half, R@10 runs
  41.0 / 45.5 / 46.9 / 47.7 / 48.5 at depths 300 / 600 / 900 / 1200 / 2000; 900 is the
  knee. On the held-out `test` half, **R@10 41.5% → 46.5%**, MRR 0.245 → 0.267, and
  **any-rank 72.7% → 85.0%** — a quarter of the corpus had been unreachable at any
  depth. No weighting constant changed; they sit on the same plateau at the new depth.
  The CI recall floor moves 0.36 → 0.42. `scope-postings.tsv` grows 3.3 MB → 7.8 MB.
- **The quality scorecard is now two measurements.** Conformance (pass/fail, the gate)
  and a backlog score (0-100, the ranking). They were one number, and five of its six
  dimensions sat at maximum for 299 of 299 packs, making the score arithmetically
  `94 + freshness(0-6)` and `--min-score 94` a gate that could not fire. The backlog
  score uses only signals that still vary — source-map currency, unresolved-fact load,
  the depth of the pack's *thinnest* skill, its distance below the pack's own average,
  and execution-bridge wiring where a code library exists. Mean 77.6, min 51.5, max
  97.9, and the bottom of the table is a real work queue.
- **`--min-score 94` → `--require-conformance --min-score 40`** in `run_checks.py`.
- **The execution-bridge dimension was scoring the wrong 102 packs.** Wiring credit asks
  how much of a pack reaches `shared-resources/empirical-methods/execution-with-mcp.md`,
  and a pack entered that denominator by shipping *any* code library. But the bridge is
  StatsPAI and Stata — DiD, IV, RDD, DML, synthetic control — so the rule was asking 90
  AI conferences and 10 Chinese CS journals why they had not wired an econometrics stack
  to their PyTorch and EDA work, and docking them up to ten points for the answer. They
  were, between them, every unwired pack in the repository, which is what gave it away:
  all 139 packs that *had* wired it were economics, finance, management, marketing,
  accounting, political science, sociology and psychology. The denominator now also asks
  whether the discipline uses that stack (`venue_lib.uses_econometric_execution`), and
  the two genuinely-eligible packs left unwired — `Chinese-Journal-of-Management-Science`
  and `Language-Linguistic-Society` — were wired rather than excused. Wiring reads
  140/140; the backlog-score mean moves 77.7 → 80.3 because a hundred packs stopped being
  charged for work that was never theirs.
- **`CONFERENCE_DEPTH_PACKS` moved to `venue_lib`**, where the rest of the venue
  classification lives, now that two tools read it.
- **`tools/match_venues.py` marks a candidate it searched over less evidence.** Not every
  venue has a subject vocabulary — Chinese-language journals that neither Crossref nor
  DBLP indexes have none, by design rather than by oversight — and those venues compete
  on prose alone against neighbours that have both. A shortlist that hides that is
  comparing two things it measured differently, so such candidates print with a `°` and
  the tool warns when they make up a third of the list. On the gold set the asymmetry
  does not cost the Chinese venues anything measurable (R@10 unchanged at 70.0%), which
  is a reason to state it plainly rather than a reason to stop stating it.

### Verified

- **The Prop 99 showcase case re-runs to the digit.** Seven weeks after it was
  written, classic SCM returns −18.1934 against a recorded −18.19, ASCM −18.0774
  against −18.08, SDID −17.8985 against −17.90, placebo p 0.02564 against ≈0.026.
  Stated tolerance is ±0.5; observed deviation is zero. One new obstacle recorded in
  the case's own defect section: calling `sdid` the way the recipe specifies now
  raises a type error, and `synth(method="sdid")` is the working path.

### Fixed

- **173 packs told users to install from repositories that do not exist.** Their READMEs,
  `plugin.json` and `marketplace.json` named standalone repos such as
  `brycewang-stanford/ci-skills` that were never created, so the recommended
  `/plugin marketplace add` failed with "Repository not found" (issue #21), and so did
  Option B's `git clone`. Every install line now adds the `awesome-journal-skills`
  marketplace and clones the monorepo into the pack's folder; manifest URLs and 59
  cross-pack links point into the monorepo. `audit_repo.check_own_repo_urls` now fails on
  any `brycewang-stanford/<name>` that is not a known, existing repository.
- **No per-pack `marketplace.json` passed Claude Code's own validator.** All 300 listed
  skills as `skills/x`; `claude plugin validate` accepts only `./skills/x`, so the local
  `marketplace add ./Pack-Skills` route was invalid too. The paths are now prefixed with
  `./`, the audit expects that form, and all 300 validate.
- **`venue-index.tsv` had been stale on `main` since the 2026-09-14 live-check**, which
  edited pack prose without regenerating it. CI had been red since then; regenerated.
- **`cycle_audit` matched a venue's acronym as a suffix.** `edition_years` anchored a
  pack on any occurrence of its venue's name followed by a year, with no left boundary,
  so "EACL 2027" contained "ACL 2027" and `ACL-Skills` was reported as anchored to an
  edition it holds no fact about — by the one check whose purpose is to notice that a
  conference pack describes a closed cycle. `VLDB` read "PVLDB 2018" the same way. A
  preceding letter or digit now disqualifies; a hyphen does not, because "IJCAI-ECAI
  2026" is genuinely an ECAI edition and "-27" is how AAAI writes its own.
- **The venue resolver matched Chinese journals on their translated names.** Six
  resolved on name equality alone and at least three were the wrong journal: 《金融研究》
  (ISSN 1002-7246) matched the Southern Finance Association's *Journal of Financial
  Research* (0270-2592), 《世界经济》 (1002-9621) matched an unrelated *Journal of World
  Economy* (2709-3999), 《中国社会科学》 (1002-4921) matched its own English translation
  edition (0252-9203) — a different serial. A wrong resolution does not rank a venue
  badly; it puts a different venue's subjects in its place. Where a pack states an ISSN
  the candidate must now carry it, an ISSN the pack states is looked up directly before
  any name search, and a Chinese-language venue with nothing to corroborate a name is
  refused outright. `M&SOM` and 《软件学报》 both resolve correctly through the direct ISSN
  lookup the same rule introduced.
- **Two harvest bugs that presented as venues with no articles.** DBLP answers a page
  size above 100 with a closed connection rather than an error, and `urllib.parse.quote`
  leaves "/" alone, so `q=stream:conf/aies:` was refused the same way — between them,
  every conference in the corpus harvested zero titles while its resolution row said it
  was correctly mapped. Crossref's `/journals/{issn}/works` answers only for the ISSN the
  publisher deposited under, so *Nature Plants* resolved on a print ISSN whose journal
  record reports 2,968 DOIs and whose works endpoint returns none. Both failures looked
  from the inside like a venue that simply publishes nothing, which is why `--harvest`
  now ends by naming how many resolved venues came back empty.
- **`assets/banner-en.png` was a bot-check screenshot.** The English README opened with
  a Cloudflare "Performing security verification" page, captured at exactly the
  banner's 2400x860 so every dimension still agreed. Nothing in the repository noticed:
  the file existed, the link resolved, the audit passed. Restored, and guarded.
- **A declining API is no longer recorded as a paper without an abstract.**
  `fetch_abstracts.py` returned `{}` for every 4xx that was not exactly 429 and the
  caller read that as "no such paper" — so when OpenAlex began billing per request and
  answering 403, one run cached 50 false misses, which are skipped forever. Answers are
  now typed `found` / `absent` / `declined`, `retryAfter` is honoured, and a source that
  declines is dropped from the run instead of being asked (and charged for) 1,600 more
  times.
- **Seven discipline rules could never fire.** `venue_lib.DISC` is a substring map,
  first match wins, so a specific key placed after a generic one it contains is dead
  code that hands its venues to the generic rule in silence.
  `International-Organization` never beat `Organization`, so the IR journal was filed
  under management — as were the Journal of Human Resources, the Journal of Economic
  Behavior and Organization, and the Journal of Law, Economics and Organization.
  Separately, `Science-Skills` was a whole-name rule written as a substring one, which
  is how INFORMS' Management Science came to share a discipline with PNAS. Eight depth
  venues reclassified; a test now fails if any rule becomes unreachable again.
- **Nine dead external citations repaired**, each verified against the page that
  replaced it rather than against a URL that merely returns 200 (EATCS Gödel Prize,
  AMA JPP&M, CIKM 2026 policies, SIGCOMM Test of Time, CoNEXT Best Paper, CoRL
  reviewer guide, two INFOCOM author pages, RSS review process). The rest are listed
  in `.maintenance/DEAD-LINKS.md` rather than guessed at.
- **Two "official" venue links pointed at squatters.** `coling.org` and
  `frontiersinai.com` had lapsed and been re-registered; both answered 200, so the
  audit filed them as ordinary redirects and nobody opened them. COLING's official
  anchor was serving an Indonesian online-poker site and ECAI's FAIA proceedings index
  a gambling landing page — repointed to the ACL Anthology COLING venue record and the
  IOS Press FAIA series page, each opened and confirmed to carry the cited fact. The
  redirect table now says out loud that a host change is also what a hijacked
  conference domain looks like.
- **Three live citations were catalogued as dead pages.** SciEngine and CNKI's magazine
  portal answer an unrecognised agent with 404 rather than 403, and the audit believed
  the first answer — sending a maintainer to hunt replacements for
  `sciengine.com/SCIS/home`, `sciengine.com/SSI/home` and CNKI's 《中国社会科学》 page,
  none of which had moved. A 404 is now re-asked once as a browser before it counts; a
  403 still is not, because that is a refusal, not an ambiguous answer.
- **Three of the audit's own "dead links" were its parser.** `URL_RE` matched
  printable ASCII only, truncating every citation with a non-Latin path — three live
  百度百科 citations were reported dead — and elided template URLs
  (`https://arxiv.org/abs/...`) lost their ellipsis to trailing-punctuation stripping.
- **Seven more dead citations repaired, and two of them were hiding a wrong fact.** The
  backlog goes 18 → 11. Chasing `sscp.cssn.cn/gywm/wsld/jmq/` found not a moved page but a
  **change of leadership**: 《中国社会科学》's editor-in-chief is now **李洪雷**, and 金民卿,
  recorded here since June, is no longer on the masthead. The pack had also fused "总编辑"
  with "第七届编委会主任"; after a handover that inference does not carry, so the second role
  is now 待核实 rather than reassigned. Chasing the VIS 2026 review-changes blog post found
  the pack claiming approved reviews are "archived as supplemental material in IEEE Xplore"
  — the live guidelines say publication is **opt-in to an OSF repository** and needs the
  consent of the authors *and every reviewer*, any one of whom can veto it. Also repointed:
  JOM's editorial team (`/editorial-team` → `/team`), JPAM's editor-in-chief and editorial
  board (APPAM restructured `/news/` to `/news-publications/` and now hands the board to
  Wiley), and EuroSys artifact evaluation (moved to the shared `sysartifacts` site). Two
  citations were **narrowed instead of repointed**, because the replacement page does not
  carry the whole claim: EuroSys' AE chair names are 待核实, and COLM's dblp cross-check was
  dropped outright — dblp has no COLM entry, so the link was never going to resolve. The
  remaining 11 are past-event pages, a closed HotCRP instance and a login-gated EasyChair
  URL; they stay in `.maintenance/DEAD-LINKS.md` rather than being repointed at something
  that merely returns 200.
- **`AAAI-Skills` re-anchored to AAAI-27**, the case issue #3 reported. The pack was 65
  days old, accurate, and entirely about AAAI-26 while the AAAI-27 cycle had opened, run
  and closed its 2026-07-28 paper deadline. Every fact re-read from the AAAI-27 pages,
  and three of them had changed rather than moved: the reproducibility checklist is now
  **uploaded separately** from the paper instead of sitting after the references; the
  page rule is stated as a 9-page maximum whose pages 8-9 are references only, with any
  ethics statement inside the 7 content pages; and **all qualified authors are now
  expected to join the reviewer pool** at a light load. The multiple-submission policy
  also grew teeth it did not have — "thin slicing" and "alternative universe" duplicates
  are named. Two AAAI-26 sources are kept deliberately, each labelled on its own row:
  AAAI-27 has published no rebuttal FAQ, and the AI-review pilot FAQ is not re-issued per
  cycle. No AAAI-27 program chairs are recorded — that page still redirects to AAAI-25's
  roster, so the names are 待核实 rather than carried forward.
- **`ICLR-Skills` re-anchored to ICLR 2027 — the one live deadline in the set.** Abstracts
  are due 2026-09-18 and papers 2026-09-25, three weeks after this pass, and ICLR's own
  CFP flags three policies as new. All three desk-reject: a **co-authorship quota** (no
  more than 20 papers, and at most one paper per author where nobody qualifies as a
  reciprocal reviewer — excess submissions are desk-rejected *at random*), a **reciprocal
  reviewing requirement** (authors on 3+ papers review 6; every paper needs an author
  registered to review 3, qualified by an accepted primary-conference paper at a listed
  venue **as of the abstract deadline**, so an accepted NeurIPS 2026 paper does not
  count), and a **mandatory AI use statement** in the paper with a required/recommended
  disclosure task list. Also recorded: OpenReview profiles created without an
  institutional email sit in moderation for up to two weeks, which makes profile creation
  a task for the weeks before the deadline rather than the day of it.
- **Six more conference packs record their edition status**, checked live rather than
  inferred. `CAV-Skills` gains the edition its previous pass could not reach — CAV has
  moved host, and CAV 2027 is the 39th edition, in the Netherlands, with a fixed calendar
  and rules still unannounced. `DAC-Skills` records that DAC 2026 has met and DAC 2027 is
  a save-the-date. `COLT-Skills` records COLT 2027 in Tokyo with every date still "TBD".
  In each case the procedural facts stay the previous edition's **deliberately** — they
  are the most recent rules the venue has actually stated, and replacing them with
  guesses would trade a dated fact for an invented one. `AISTATS`, `ICML` and `PODC` were
  probed and their current anchors are the newest edition pages those venues have
  published; `NeurIPS-Skills` is the open cycle and meets in December.
- Published recall figures in `README.md`, `README.en.md` and `journal-match.md`
  refreshed to the new held-out numbers, including `title+abstract` at **R@10 55.1%**
  over 383 test papers after the harvest was re-run against the free sources.

## [1.1.0] — 2026-08-08

Journal selection stops being a method an agent improvises over a TSV and becomes a
command with a measured error rate. Recall@10 for the true venue, from a bare title,
goes from **27.7% to 41.5%** on a newly held-out half of the gold set.

### Added

- **`tools/match_venues.py`** — step 2 of the journal-match method, executable.
  Ranks all 743 venues against a paper's title and abstract, prints where to read each
  candidate and which terms it matched, and takes `--discipline` (a **prior**, not a
  filter), `--only-discipline`, `--lane` / `--region` / `--venue-type` / `--coverage`,
  `--exclude` for venues that already rejected the paper, and `--json`.
- **`tools/match_lib.py`** — the shared retrieval layer. `match_venues.py` and
  `eval_journal_match.py` both go through it, so the published number now describes the
  code an author actually runs. Previously the harness re-implemented its own keyword
  overlap that nothing else used.
- **`scope-postings.tsv`** — a 300-term-deep inverted index behind the matcher. The
  human-readable `venue-index.tsv` keeps its 40 terms per venue; the term a given paper
  shares with its venue is usually not in the top forty, which was the single largest
  cause of misses.
- **`discipline-adjacency.tsv`** — which disciplines routinely stand in for one another,
  collapsed from the venue graph. A labour paper now reaches general economics and
  public economics automatically instead of relying on the agent to remember to widen.
- **`rt-ladder-ev` + `tools/ladder_ev.py`** — cost a submission *sequence*, not a venue:
  expected months, P(placed), P(ladder exhausted), with a sensitivity band, because
  `p_accept` is a judgement and not a measurement. The sequence is what spends a year.
- **`rt-venue-integrity`** — the escape hatch for the coverage-honesty rule. When the
  right venue is outside the index, a source-by-source verification protocol (indexing,
  publisher, editorial board, fees, retractions) with each finding attributed to a
  primary source. It ships no predatory list and applies no label; it reports checks.
- **`paper-profile.md`** — the five signals of step 1, written once and read by every
  downstream skill instead of each re-deriving them from the manuscript and quietly
  disagreeing.
- **`worked-example.md`** — one paper through all six steps with the tool output pasted
  verbatim (and checked against a fresh run). It shows the parts that matter and are
  easy to leave out of a demo: a plausible-looking candidate that is wrong on inspection
  of its matched terms, and a ladder comparison whose headline probability difference
  does not survive its own sensitivity band.
- **A dev/test split on the gold set**, assigned by a hash of each paper's title. The
  matcher's four weighting constants are tuned on `dev`; every figure in
  `eval/RESULTS.md` is computed on `test`, and both halves are printed side by side.
- **`tools/fetch_abstracts.py`** — resolves gold papers against OpenAlex and commits a
  sorted, stopword-filtered **term bag** per abstract (not the abstract), for the
  realistic `title+abstract` configuration. Network-dependent and therefore never run by
  CI; resumable, and it refuses to record a rate-limit response as "no abstract found".
- **A wrong-lane precision metric** — the share of top-10 slots given to a venue that
  publishes no empirical work, for a paper whose true venue does. Recall alone said
  nothing about the obviously wrong suggestions an author notices first.
- **Weak-evidence and coverage-gap warnings** on the matcher's output. When the leading
  candidates each rest on one or two shared words, or when nothing in the discipline you
  named scored at all, the tool says so instead of presenting a confident-looking
  ranking. The failure it names is real and visible: a paper on a cytosolic DNA *sensor*
  is otherwise offered SenSys, IPSN and PerCom.
- **A discipline-spread discount.** Inverse document frequency asks how many *venues*
  use a term; this asks how many different *subjects* do, and discounts the ones that
  are everywhere. "electrolyte" means something; "sensor", "generation" and "network"
  are words the language reuses. Worth +1.0 R@10 and −0.5 wrong-lane on the held-out
  half, and it is why "Hallmarks of Cancer: The Next Generation" stopped being routed
  by the word *generation*.

### Changed

- **Scope text now covers every skill in a pack**, not only the four "fit" skills. A
  methods skill names the designs a venue accepts and a review-process skill names what
  its referees ask about; both were being discarded. The exemplar library remains
  excluded, since it is the label source for the eval.
- **Chinese scope terms are filtered through a vocabulary discovered from the corpus**
  (recurrence + internal cohesion + boundary entropy) instead of storing every generated
  n-gram. TF-IDF ranks terms; it cannot tell a word from a fragment, and fragments
  scored *well* precisely because they were rare — `融学院主`, sliced out of `金融学院主办`,
  was indexed as though it were a term.
- **Skill slugs, URLs and submission-process boilerplate no longer reach the index.**
  `qje-identification` and `neurips-submission` are the most TF-IDF-distinctive strings
  in a pack and are worthless for matching; they were taking roughly half of every
  English pack's keyword budget. Publisher-format vocabulary (`etoc`, `blurb`, `rrid`,
  `accession`, `star methods`) went with them — neutral on recall, but it was never
  scope vocabulary, and it was most of what the Cell pack had.
- **The retrieval floor in CI rises from 22% to 36%**, measured on the held-out half.
- **The quality scorecard's toolkit size band** widens from 5–10 to 5–14 skills. The
  upper bound had been set to the toolkit's size at the time plus one, so the first
  genuine additions to the lifecycle registered as sprawl.

### Verified

- **The Prop 99 showcase case re-runs to the digit.** Seven weeks after it was
  written, classic SCM returns −18.1934 against a recorded −18.19, ASCM −18.0774
  against −18.08, SDID −17.8985 against −17.90, placebo p 0.02564 against ≈0.026.
  Stated tolerance is ±0.5; observed deviation is zero. One new obstacle recorded in
  the case's own defect section: calling `sdid` the way the recipe specifies now
  raises a type error, and `synth(method="sdid")` is the working path.

### Fixed

- **Two alias-collision bugs in the resubmission-ladder graph.** Venue aliases were
  counted with a plain substring search, so *TAR* matched inside **STAR**D and every
  radiology pack looked adjacent to The Accounting Review, while *ISS* matched inside
  **ISS**N and half the economics packs looked adjacent to ACM ISS. Latin aliases now
  require non-alphanumeric boundaries: **218 spurious edges removed** (1,725 → 1,507),
  and the share of same-discipline edges rose from 51% to 59%.
- **A configuration that covers too little of the eval split is now withheld** rather
  than published beside one that covers all of it.

### Corrections to 1.0.0

- 1.0.0 stated that "CJK keyword extraction no longer emits cross-boundary fragments in
  place of words." That was an overclaim. The change it referred to was a scoring bonus
  for longer n-grams, which makes fragments *rarer* in the ranking but cannot exclude
  them — `融学院主` was still in the shipped index. The vocabulary filter described above
  is what actually excludes them.

## [1.0.0] — 2026-08-03

First stable release. The catalogue, the audits and the cross-journal capability layer
are considered stable enough to depend on; all 299 first-party packs move from `0.1.0`
(and assorted `0.2.0` / `0.3.0`) to a single `1.0.0`.

### Added

- **Venue index covering the whole repository.** `venue-index.tsv` grew from 289 rows
  (depth packs only) to **743 venues** by indexing the discipline bundles' per-venue
  profiles, which previously existed only as prose and so could not be shortlisted or
  ranked. Cross-tier duplicates are resolved by name/acronym identity, not by slug.
- **Richer, retrieval-ready index columns.** `scope_keywords` (TF-IDF over each venue's
  own scope prose), `coverage`, `venue_type`, `profile_path`, and `ranking_labels` —
  the last recorded only where the pack's own text asserts a label, never inferred.
- **`ladder.tsv`** — a 1,725-edge venue-adjacency graph built from the venues each
  pack names as siblings or alternatives, so the resubmission ladder starts from
  evidence rather than improvisation.
- **A measurable floor under journal matching.**
  `shared-resources/journal-selection/eval/` ships a 1,738-paper gold set harvested
  from the packs' own verified exemplar libraries, plus a deterministic harness that
  scores the candidate-generation step (recall@k, MRR, per-discipline breakdown). CI
  enforces a recall floor, so an index regression fails the build.
- **`rt-venue-reframe`** — turns a manuscript framed for one venue into one framed for
  another, diffing contribution claim, introduction arc, evidence bar, house style and
  policy across both venues' packs.
- **`rt-desk-reject-risk`** — scores a draft against the target venue's *own*
  documented desk-reject triggers (456 of 743 venues publish them) and returns a
  cost-ranked fix list.
- **`CATALOG.md` + `catalog.json`** — a browsable and a machine-readable index of every
  venue with its install target, generated from the same index the matcher reads.
- **`.maintenance/FRESHNESS.md` + `tools/freshness_audit.py`** — makes the
  "grounded in official sources" claim auditable by deriving each pack's
  `last_verified` date from its own source-map prose, with age gates available in CI.

### Changed

- All first-party pack versions normalised to `1.0.0` across `plugin.json`, each pack's
  `marketplace.json`, and the root marketplace, via the new `tools/set_version.py`.
- `rt-journal-match` and `rt-workflow` updated for the wider index, the ladder, and the
  two new steps in the lifecycle.
- `tools/gen_venue_index.py` rewritten; shared classification and text-extraction logic
  factored into `tools/venue_lib.py`.

### Verified

- **The Prop 99 showcase case re-runs to the digit.** Seven weeks after it was
  written, classic SCM returns −18.1934 against a recorded −18.19, ASCM −18.0774
  against −18.08, SDID −17.8985 against −17.90, placebo p 0.02564 against ≈0.026.
  Stated tolerance is ±0.5; observed deviation is zero. One new obstacle recorded in
  the case's own defect section: calling `sdid` the way the recipe specifies now
  raises a type error, and `synth(method="sdid")` is the working path.

### Fixed

- Chinese venue display names no longer carry the `《刊名》投稿（slug）` boilerplate.
- CJK keyword extraction no longer emits cross-boundary fragments in place of words.
- Parenthetical acronyms are matched against the venue's own name before being treated
  as an alias — previously "Anesthesiology (ASA)" made every venue mentioning the
  American Sociological Association look adjacent to it.

### Notes

- The venue index still holds **no volatile facts** by design. Fees, acceptance rates,
  turnaround and page limits live in each pack's `resources/official-source-map.md` and
  are read at match time.
- `tier` remains an indicative bucket, not a ranking or a bibliometric claim.

## [0.1.0] — 2026-05 to 2026-07

Initial public development: 299 packs and 4,152 skills across 522 journals and 155+
CS/AI conferences, the nine discipline breadth bundles, the cross-journal
`Research-Toolkit-Skills`, the `shared-resources/` capability layer, and the repository
audit suite (`tools/run_checks.py`) wired into CI.
