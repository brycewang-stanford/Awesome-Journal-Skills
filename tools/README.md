# Maintenance Tools

These scripts are dependency-free Python tools for repository maintenance. They
are designed to run on a fresh clone of the repository, with no virtualenv and
nothing to install.

**Python 3.9 or newer.** Every tool and the whole unit suite are verified on 3.9,
and CI runs the hard gate on both 3.9 and current Python so the floor stays real —
stdlib-only is worth little if the scripts quietly need last year's syntax.

## Hard Gates

| Tool | Purpose | Typical command |
|------|---------|-----------------|
| [`run_checks.py`](run_checks.py) | Runs the standard local hard gates: the unit suite, a Python syntax check, repository invariants, pack conformance, and the clone audit, plus the generator `--check` runs, the freshness and conference-cycle gates, the subject-vocabulary index check, the retrieval floor and a whitespace check. By default it also runs report-only source-map and root-card audits. CI uses `--skip-reports` so warnings stay advisory and the hard gate stays fast. | `python3 tools/run_checks.py` |
| [`tests/`](tests/) | Offline unit tests for the tools themselves — the text layer (`venue_lib`), the retrieval layer (`match_lib`), the ladder arithmetic (`ladder_ev`), the abstract harvester's declined-vs-absent rule (`fetch_abstracts`), the freshness parser, the ladder's alias matcher, the eval harness's split and coverage rules, the venue-topic resolver's exact-match rules, the documented-count reconciliation, and the hero-asset guard. Stdlib `unittest`, no network, well under a minute (14-19 s when last timed). Apart from a few checks on the committed index itself (`TestCommittedIndex`, every `WRITTEN_NAMES` id), they build their own fixtures rather than reading generated data: a test that reads generated data cannot tell "the code is right" from "the code and the committed output are wrong in the same way", which is precisely the gap the `--check` generators leave. | `python3 -m unittest discover -s tools/tests -t tools` |
| [`audit_repo.py`](audit_repo.py) | Validates repository invariants: skill counts, pack counts, root marketplace coverage, folder layout (`journals/<section>/<Pack>`), plugin metadata, required source maps, frontmatter (names of at most 64 characters), local Markdown links and anchors, the folders in install commands, links to this repository's own pages on GitHub, and external-import policy. | `python3 tools/audit_repo.py` |
| [`clone_audit.py`](clone_audit.py) | Finds likely find-replace skill clones. CI reports near-clones at 0.75 and fails only at 0.90. | `python3 tools/clone_audit.py --threshold 0.75 --fail-threshold 0.90 --top 20` |

## Report-Only Tools

These tools exit 0 by default when they report warnings, and still exit non-zero
for argument or runtime errors. Use `--strict` only when a focused cleanup batch
should fail on warnings.

| Tool | Purpose | Typical command |
|------|---------|-----------------|
| [`source_map_audit.py`](source_map_audit.py) | Reports first-party `resources/official-source-map.md` files with missing source URLs, missing visible check dates, thin content, and heavy unresolved-flag loads. | `python3 tools/source_map_audit.py` |
| [`quality_scorecard.py`](quality_scorecard.py) | Two measurements per pack. **Conformance** is pass/fail and is the gate: both READMEs, a resources README, a source anchor, worked examples, exemplars, a code library or a stated reason there is none, a skill count inside its role's band, every description saying when to use the skill and naming its venue, and every skill carrying a worked block. `--require-conformance` makes it a failing build, and `run_checks.py` runs it that way. **Backlog score** (0-100) ranks what is left to do using only dimensions that still vary across packs: source-map currency, unresolved-fact load, the depth of the pack's *thinnest* skill, how far that skill sits below the pack's own average, and execution-bridge wiring where the bridge's stack is the discipline's stack. That last denominator has two conditions, and it used to have one: a pack needs a code library *and* a discipline whose empirical work runs on StatsPAI/Stata (`venue_lib.uses_econometric_execution`). Shipping code was enough until August 2026, which put 90 AI conferences and 10 Chinese CS journals in the denominator and docked them up to ten points for not wiring a DiD/IV/RDD stack to PyTorch and EDA work — they were, between them, every unwired pack in the repository, which is how the mis-scoping surfaced. It is a ranking, not a standard. The two were one number until August 2026, when five of its six dimensions sat at maximum for 299 of 299 packs and the "quality score" was arithmetically `94 + freshness`; the table now prints its own dimension saturation so the next flatlining dimension is visible before it stops measuring. Roles are distinguished throughout — single-venue `depth` packs, compressed AI-conference `conference` packs, large `breadth` bundles, and the cross-journal `toolkit` — each with its own substance target and structural band. The `unit` and `thin` columns are cross-language: Latin/technical tokens count as one unit and two CJK characters count as one unit. `--top N` shows the packs with the most work left; `--show-skills` names the thinnest files inside each; `--json` for diffing the trajectory over time. | `python3 tools/quality_scorecard.py --top 20 --show-skills` |
| [`external_link_audit.py`](external_link_audit.py) | Reports liveness for external official/publisher/submission URLs cited in first-party Markdown. It is network-dependent and advisory: 404/410 are actionable, while 401/403/429 and timeouts usually need manual recheck. Results are cached under `tools/.cache/`; `--cache-summary --json` reads that cache and URL inventory without making network requests, including current cache coverage and orphaned cache rows. `--write` regenerates `.maintenance/DEAD-LINKS.md`, the actionable half as a queue with each citing file named. URL extraction handles non-ASCII paths (a citation with a Chinese path used to be truncated at the first non-Latin byte and reported dead) and skips elided template URLs such as `https://arxiv.org/abs/...`. | `python3 tools/external_link_audit.py` |
| [`live_check_fetch.py`](live_check_fetch.py) | Fetches the `.maintenance/LIVE-CHECK-URLS.txt` target pages and prints readable page text for source-map re-verification. The build sandbox's egress policy denies most journal/publisher domains, so this is meant to run on a GitHub Actions runner (via the `live-check` workflow) where those domains are reachable; the fetched text lands in the job log for a maintainer or agent to act on. `--from-rules` targets instead the official page behind every value in the machine-readable rules blocks (what preflight enforces); the weekly schedule in `.github/workflows/live-check.yml` runs that mode. Report-only: never edits files or fails the build. | `python3 tools/live_check_fetch.py --from-rules` |

## Updating the inventory tripwires

`audit_repo.py` hard-codes the expected skill, pack and venue counts so accidental
bulk deletions fail CI. When you intentionally add or remove packs, refresh the
`EXPECTED_*` constants (and the counts in both READMEs) in the same commit:

```bash
python3 tools/audit_repo.py --counts   # prints the live numbers to copy in
```

## Generators

The generators accept `--check`, which exits non-zero when the committed output
differs from a fresh build, and `run_checks.py` runs them that way, so a new pack cannot
silently leave the matcher, the ladder, the gold set or the catalog behind. Four rows of
the table are different. `eval_journal_match.py`, `fetch_abstracts.py` and `set_version.py`
have no `--check`; nothing fails when `eval/RESULTS.md` is out of date, so rerun
`eval_journal_match.py --write` after any change to the index, the ladder or the gold set.
`fetch_venue_topics.py --check` compares only the venue ordering, not the vocabulary.
Shared
classification and text-extraction logic lives in [`venue_lib.py`](venue_lib.py) —
edit the `DISC` / `TIER` / `THEORY` / `CHINA` maps there to reclassify a venue, never
the generated files.

Run them in this order; each reads the one above it. `venue_rules.py --write` and then
`vendor_shared.py --write` come last: the second copies the first's output into the
Research Toolkit.

| Tool | Purpose | Typical command |
|------|---------|-----------------|
| [`gen_venue_index.py`](gen_venue_index.py) | Regenerates `shared-resources/journal-selection/venue-index.tsv` — the stable index of all 740 venues (293 depth packs + 447 breadth-bundle profiles, cross-tier duplicates resolved by name/acronym identity) — **and** `scope-postings.tsv`, the 900-term-deep inverted index the matcher searches. Emits stable fields only (names and aliases / coverage / type / discipline / tier / lane / region / derived `scope_keywords` / pointers) — never volatile fees or acceptance, which stay in each pack's `official-source-map.md`. `ranking_labels` records only labels a pack's own text asserts. | `python3 tools/gen_venue_index.py` |
| [`gen_ladder.py`](gen_ladder.py) | Regenerates `ladder.tsv`, the venue-adjacency graph behind the resubmission ladder, from the venues each pack names as siblings or alternatives, plus `discipline-adjacency.tsv`, the same graph collapsed by discipline (which widens the matcher's discipline prior). Candidate adjacency, not a ranking. A name counts only where it stands for the venue itself: not inside a longer venue name (`AER: Insights` is not the AER) and not as an adjective (`AER-style`). A venue the packs write differently from its index name (`AEJ: Applied` for *AEJ Applied Economics*) needs a line in `WRITTEN_NAMES`; colon and ampersand spellings are covered. Outside a venue's own section its acronym counts only in a pack that also writes its name (ASR is speech recognition to Interspeech); `NEEDS_NAME` and `OTHER_MEANINGS` hold the exceptions. Most disciplines have no adjacency row: they hold one or two venues, and a pair needs three edges. | `python3 tools/gen_ladder.py` |
| [`build_eval_set.py`](build_eval_set.py) | Harvests the `(paper → venue)` gold set from the depth packs' verified exemplar libraries into `eval/gold-set.tsv`, assigning each paper to a `dev` or `test` split by a hash of its title. | `python3 tools/build_eval_set.py` |
| [`fetch_abstracts.py`](fetch_abstracts.py) | Resolves gold papers against Crossref, then Europe PMC, then arXiv, and stores a sorted, stopword-filtered **term bag** per abstract (not the abstract) in `eval/abstract-terms.tsv`, powering the realistic `title+abstract` configuration. No single free source covers this gold set: Crossref is broad but only where the publisher deposited an abstract, Europe PMC is near-complete for medicine and the life sciences, arXiv reaches the CS and physics preprints that Crossref misses. OpenAlex has the best coverage of the four but **meters usage** against a daily budget ([$1 a day free with a key, $0.10 without](https://help.openalex.org/access/example-costs/), read 2026-12-28; the script sends no key) and declines once it is spent, so it is opt-in via `--source all`. The invariant that matters: a source that *declines* (401/402/403/429/5xx/timeout) has said nothing about the paper and is never cached as a miss — folding a decline into "no abstract" is how a throttled run quietly produces a small, biased corpus that looks complete. **Network-dependent, so it is never run by CI** — its output is committed and CI reads the file. Resumable: rerun to fill gaps. | `python3 tools/fetch_abstracts.py` |
| [`fetch_venue_topics.py`](fetch_venue_topics.py) | Builds the **subject** half of the venue vocabulary: `venue-sources.tsv` (which bibliographic source each venue resolved to, and by which rule) and `topic-postings.tsv` (a ranked TF-IDF vocabulary per venue over the titles of articles it actually published). It exists because the scope index is derived from prose about a *process* while a query is about a *subject*, so a venue whose scope terms are all review mechanics was unreachable from any paper title. Free sources by venue type — Crossref for journals, DBLP for conference series — with OpenAlex opt-in on the same reasoning as `fetch_abstracts.py` (its free daily budget is small). Resolution is **exact after normalisation or it does not happen**: a fuzzy venue match does not degrade a ranking, it fills a venue's vocabulary with another venue's subjects, and the rule that fired is recorded per row so a wrong mapping is reviewable. Gold-set titles are dropped from the harvest and the count is published in the postings header. **Network-dependent, so CI never runs the harvest** — `--check` is offline and only verifies that the committed postings still describe the current venue ordering. After adding a pack, `--missing` fetches only the venues without a vocabulary; it weighs them against the cached titles of the others, so it stops with an error when `tools/.cache/` holds fewer than half of those. | `python3 tools/fetch_venue_topics.py --resolve --harvest` |
| [`eval_journal_match.py`](eval_journal_match.py) | Scores the matcher's candidate-generation step against that gold set (recall@k, MRR, wrong-lane precision, per-discipline) and writes `eval/RESULTS.md`. It goes through `match_lib.py`, so it measures the code `match_venues.py` runs rather than a private re-implementation. Reported on the held-out `test` half; `--min-recall-at-10` is the CI floor that turns an index or matcher regression into a failing build. | `python3 tools/eval_journal_match.py --write` |
| [`gen_catalog.py`](gen_catalog.py) | Regenerates every list of venues a reader browses: `CATALOG.md`, `journals/README.md`, the eleven `journals/<section>/README.md` pages, the discipline table in both root READMEs, and `catalog.json`. The sections are defined in [`sections.py`](sections.py). | `python3 tools/gen_catalog.py` |
| [`gen_site.py`](gen_site.py) | Builds the searchable website (one page per venue, Chinese and English) from the same data. Nothing is committed; `.github/workflows/pages.yml` publishes it. Styles and the search script are in [`site/`](site/). The short names of skills shown on a venue page are in [`skill_labels.py`](skill_labels.py); a new kind of skill needs a line there. | `python3 tools/gen_site.py`, then `python3 -m http.server -d _site` |
| [`freshness_audit.py`](freshness_audit.py) | Regenerates `.maintenance/FRESHNESS.md` by **parsing** each source map's own access/verification dates (no second copy to drift). `--max-age-days` / `--max-unknown` turn it into a gate; the weekly CI job runs it advisory. | `python3 tools/freshness_audit.py --write` |
| [`cycle_audit.py`](cycle_audit.py) | Regenerates `.maintenance/CYCLE-CURRENCY.md`: for each of the 90 conference packs, **which edition** its source map describes. Freshness and currency are different properties for a conference, and only one of them was being checked — a conference's page caps, chairs, tracks and review phases belong to one edition (AAAI-26, CCS 2027) and are replaced wholesale by the next call, so a pack can be re-read last month, be accurate, and still describe a cycle that closed before the reader arrived. That is what issue #3 reported. The edition label is **parsed** from the pack's own prose, anchored to the venue's acronym (aliases in `venue_lib.CONFERENCE_ALIASES`) so "CCS 2027" reads as an edition and a copyright year does not. Five states: `current`, `due` (this year's edition, no stated date still ahead — a live check, not an error), `awaiting` (a past edition, but the map was re-read within 60 days and no newer call was out), `stale` (a past edition nobody has re-checked; `--max-stale 0` is the gate in the weekly `freshness` job, kept out of `run_checks.py` because it depends on the date), and `retired` (the map itself says the venue stopped running, as `IPSN-Skills` does — a last edition in the past is then correct). It also lists packs whose prose names a newer edition than their rules block. Like the freshness dashboard, it stores only stable fields so CI can byte-check it. | `python3 tools/cycle_audit.py --write` |
| [`venue_rules.py`](venue_rules.py) | Validates the machine-readable rules block (`ajs-preflight-rules/1`) at the end of each pack's `official-source-map.md` and compiles all of them into `shared-resources/submission-readiness/venue-rules.json`, which preflight reads. The block is a compiled view of the prose, so `--check` fails when a numeric limit does not appear in the prose, a source URL is not cited in the prose, or the block's `verified` date differs from the date the freshness parser reads from the prose. The optional key `blind_acknowledgments` records what an official page lets stay in a *blind* manuscript: `funding-without-institution` (funding lines, the authors' institution hidden) or `ai-disclosure-only` (an acknowledgments section that holds only the AI-use disclosure). Without it every acknowledgment or grant is an `ANON-ACK` FAIL. `--pack <dir>` validates one map while authoring. | `python3 tools/venue_rules.py --write` |
| [`vendor_shared.py`](vendor_shared.py) | `claude plugin install` copies only the plugin directory, so every `../../../shared-resources/…` link was dead for installed users. This copies each shared bundle a pack links to into `<Pack>/resources/shared/<bundle>/` (byte-identical across packs, links leaving the bundle made absolute), rewrites the pack's links, commands and link labels to the copy, makes its links to other packs absolute, and gives the Research Toolkit `resources/preflight/` (preflight + compiled rules). Edit the originals, never the copies; `--check` fails until they are regenerated. | `python3 tools/vendor_shared.py --write` |
| [`set_version.py`](set_version.py) | Writes one version across every manifest a pack owns plus the root marketplace — the four places `audit_repo.py` requires to agree. | `python3 tools/set_version.py --set 1.0.0` |

## Author-Facing Tools

Unlike everything above, these are run *by an agent while helping an author*, not by a
maintainer. They read only committed data and make no network calls.

| Tool | Purpose | Typical command |
|------|---------|-----------------|
| [`preflight.py`](preflight.py) | **Stage 0 of the pre-submission pipeline** (`Research-Toolkit-Skills/skills/rt-submission-readiness`). Reads the author's manuscript — `.tex` (with `\input` and `.bib`), `.md`, `.docx` (tracked changes, comments, document properties) or `.pdf` (via poppler's `pdftotext`/`pdfinfo`, paragraphs rebuilt across line breaks) — and checks it against the target venue's compiled rules: abstract/word/page/title limits (hard, or FLAG-only where the venue words the limit as guidance), keyword counts, structured-abstract headings, double-blind anonymization (author block, emails, first-person self-citation, acknowledgments/grants — except what the venue's `blind_acknowledgments` rule lets stay, where a visible school name or thanks to people still fails —, non-anonymous code links, file metadata), every venue-required statement, citations ↔ references (LaTeX keys, author-year in English and Chinese, numeric), exhibit numbering/cross-references/standard-error notes (Arabic and Roman numerals), abstract and introduction numbers traced to the tables (×100, rounding and — for explicit comparisons only — within-table differences), placeholders and tracked changes. `--online` checks references exist on Crossref (a decline is never reported as a miss; working papers, arXiv and theses are reported as grey literature). `--compare previous.json` turns a re-run into a diff: resolved, still open, new. A rule the venue does not state is listed under *not checked*, never passed. Exit 1 on NO-GO. Measured on the seeded-defect benchmark in `tests/fixtures/manuscripts/` (see `showcase/presubmission-benchmark/`). | `python3 tools/preflight.py paper.pdf --venue "Journal of Finance"` |
| [`match_venues.py`](match_venues.py) | Step 2 of the journal-match method: rank the 740 indexed venues against a paper's title and abstract. `--discipline` is a prior (widened by `discipline-adjacency.tsv`), not a filter; `--only-discipline` hard-filters, `--exclude` drops venues that already rejected the paper, `--json` pipes. Prints where to read each candidate and which terms it matched, so a nonsense hit is visible as one, and warns when the leading candidates rest on one or two words or when nothing in the named discipline matched at all. A text that is only a venue's name (English or Chinese) or acronym lists that venue first as `exact name`; an unknown `--discipline` exits 2 with the closest labels. Retrieval only — the recommendation still comes from reading each venue's pack. | `python3 tools/match_venues.py --title "..." --abstract "..." --discipline finance` |
| [`ladder_ev.py`](ladder_ev.py) | Step 6: cost a submission *sequence*. Given each rung's `p_accept` and months-to-decision, returns expected months, P(placed), P(ladder exhausted), and a sensitivity band — because `p_accept` is a judgement, not a measurement. Months stop at acceptance; production time is not included. The band scales every `p_accept` together, so overlapping bands do not make two ladders a tie: compare them at the same end. | `python3 tools/ladder_ev.py --rung "A:0.06:4.5" --rung "B:0.2:3.0"` |
| [`match_lib.py`](match_lib.py) | Not a CLI: the shared retrieval layer both `match_venues.py` and `eval_journal_match.py` go through. The weighting constants live here and are tuned on the gold set's `dev` half only. | — |

## Asset Rendering (Node)

Unlike the Python maintenance scripts above, [`render_posters.mjs`](render_posters.mjs)
is a Node + Playwright helper for regenerating poster/social images from an HTML
deck. It screenshots every `<article class="poster" id="poster-NN">` in the deck
to PNG at native 1080×1920, saved at 2× (2160×3840), and is meant to be re-run
after editing the HTML to refresh the exported PNGs.

```bash
node tools/render_posters.mjs                       # default AJS Xiaohongshu deck
node tools/render_posters.mjs <deck.html>           # custom HTML, PNGs next to it
node tools/render_posters.mjs <deck.html> <outDir>  # custom output dir
```

Requires a global Playwright (`npm i -g playwright`); the script resolves it from
the global module root automatically. If no Chromium is cached, run
`npx playwright install chromium` once.

## Python Syntax Check

Run this after editing any script in this directory:

```bash
python3 -m py_compile tools/*.py
```
