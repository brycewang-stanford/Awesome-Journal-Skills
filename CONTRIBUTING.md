# Contributing

Awesome Journal Skills is maintained as a multi-pack index. Keep changes narrow,
source-backed, and easy to review.

## Before editing

1. Run `git status --short --branch` and inspect `.maintenance/CLAIMS.md` for
   active lanes.
2. If another agent or contributor is editing a pack, do not touch that pack in
   the same change.
3. Keep third-party packs as external links. Do not vendor upstream repositories
   into this index unless the repository ownership model changes explicitly.

## Safe change boundaries

- Root navigation and metadata: `README.md`, `README.en.md`,
  `.claude-plugin/*.json`, `.github/`, and `tools/`.
- Journal content: `journals/<section>/<Pack>/skills/**`, `resources/**`, templates, and pack
  README files.
- External third-party listings: README links to AER, Nature-family packs,
  `claude-scholar`, and `codex-claude-academic-skills`.

Avoid mixing these boundaries in one PR unless the connection is direct and
documented.

## Required checks

Run the standard local check set before opening a PR:

```bash
python3 tools/run_checks.py
```

For journal-content rewrites, run the clone audit on the affected pack or on
all first-party skills:

```bash
python3 tools/clone_audit.py --bundle Chinese-SocialScience-Journal-Skills --group-all --threshold 0.70
python3 tools/clone_audit.py --threshold 0.75 --fail-threshold 0.90
```

For edits touching Python tooling, also run:

```bash
python3 -m py_compile tools/*.py
```

Always run:

```bash
git diff --check
```

### The two network-dependent generators

Neither runs in CI and neither is needed for a content PR; both are maintainer passes
whose output is committed and read.

```bash
python3 tools/fetch_abstracts.py                      # abstract term bags for the eval
python3 tools/fetch_venue_topics.py --resolve --harvest   # the subject vocabulary
```

**Adding a pack changes the venue ordering**, and `topic-postings.tsv` addresses venues
by row number. `python3 tools/fetch_venue_topics.py --check` (part of `run_checks.py`)
fails the build when the two disagree, `tools/match_venues.py` refuses to run on the
mismatch, and re-running `--resolve --harvest` fixes both. Run
`python3 tools/build_eval_set.py` first: the harvest drops the gold set's titles, so a new
pack's exemplars must already be in it. Responses are cached in
`tools/.cache/` (not committed): on a checkout that already has the cache, add `--missing`
to request only the venues that have no vocabulary yet. On a fresh clone the cache is
empty, so leave `--missing` out and allow for one full pass over every resolved venue —
with an empty cache `--missing` has no document frequencies to work from, so it stops
before fetching or writing anything. A venue no source can be found for is marked `°` in the matcher's output.

## Journal-content quality bar

- Use official journal pages first. If a fact cannot be verified, mark it
  `UNVERIFIED` / `待核实` rather than guessing.
- Do not create find-replace clones. A sibling-journal reader should not be able
  to swap the venue name and have the skill still read correctly.
- Keep skill folder names and frontmatter keys stable unless there is a
  migration plan.
- When adding or removing a `SKILL.md`, update the pack marketplace manifest and
  the `EXPECTED_*` counts in `tools/audit_repo.py` in the same change.
- A pack goes in `journals/<section>/<Pack>/`. The section comes from
  `tools/sections.py`; the audit fails when a pack sits in the wrong one. Do not add
  folders to the repository root.
- Never edit `CATALOG.md`, `journals/README.md` or `journals/<section>/README.md` by hand.
  Run `python3 tools/gen_catalog.py`; it also fills the discipline table in both READMEs.
- Publisher, ISSN, founding year and official site of a journal live in
  `shared-resources/journal-selection/journal-facts.json`. Give each change a source you
  read and update its `checked` date.
- Chinese depth packs must keep `resources/official-source-map.md` so volatile
  submission facts are tied to official sources or explicit `待核实` notes. The
  audit expects each source map to include at least one URL and a visible access
  or check date.
- For source-map cleanup, use `python3 tools/source_map_audit.py` to find files
  with missing URLs, missing check dates, or heavy unresolved-flag loads. The
  tool is report-only unless run with `--strict`.

- **Machine-readable submission rules.** When you re-verify a venue's limits or
  policies, update (or add) the `ajs-preflight-rules/1` JSON block at the end of its
  `official-source-map.md` in the same edit. The block is a compiled view of the prose:
  every number must already appear in the prose, every `source` must be a URL the prose
  cites, and `verified` must equal the newest re-verification date the prose states.
  Validate one map with `python3 tools/venue_rules.py --pack <Pack>`, then regenerate
  with `python3 tools/venue_rules.py --write && python3 tools/vendor_shared.py --write`.
  Include only rules read from an official page that day. A limit the venue words as
  guidance ("about", "preferably no more than") gets `"soft": true`.
  If an official page of a blind-review venue lets part of the acknowledgments stay in the
  anonymous file, add `blind_acknowledgments`: `"funding-without-institution"` or
  `"ai-disclosure-only"`. Leave it out when the page is silent.
- **Shared resources are vendored.** Never edit anything under a pack's
  `resources/shared/` or `Research-Toolkit-Skills/resources/preflight/`. Edit the
  original under `shared-resources/` (or `tools/preflight.py`) and run
  `python3 tools/vendor_shared.py --write`; `run_checks.py` fails on stale copies.

## Minimum acceptance bar for a new pack（新 pack 最小验收线）

A new depth pack is mergeable only when ALL of the following hold. This is the
same bar the repo's own maintenance waves are held to:

1. **Structure** — 8–20 skills (12 is the house norm; go past 14 only for a
   deliberately deepened flagship), each a `skills/<name>/SKILL.md` with `name` +
   `description` frontmatter; a pack `README.md` and `README.zh-CN.md`; a
   `.claude-plugin/plugin.json`; registration in the root
   `.claude-plugin/marketplace.json`.
2. **Facts discipline** — `resources/official-source-map.md` with ≥1 official
   URL and a visible check date; every volatile fact (fees, limits, dates,
   acceptance) traces to it or is marked `待核实`/`UNVERIFIED`.
3. **Substance** — every skill body carries real venue-specific guidance
   (target ≈600 substance units/skill for depth packs); descriptions ≥200 chars
   with a "Use when"/使用时机 trigger that names the venue (Latin-script form
   included for Chinese venues).
4. **Not a clone** — `python3 tools/clone_audit.py --threshold 0.75
   --fail-threshold 0.90` reports no pairs involving the pack. A sibling-journal
   reader must not be able to swap the venue name and keep the text.
5. **Empirical packs** — vendor the shared `code/` kit or explain in
   `resources/README.md` why no code applies, and link the shared
   `execution-with-mcp.md` playbook from the analysis-facing skills.
6. **Counters** — bump `tools/audit_repo.py` tripwires and the counts in both
   READMEs in the same commit; `python3 tools/run_checks.py --skip-reports`
   passes end-to-end.
7. **Conformance** — the pack passes every structural requirement on
   `python3 tools/quality_scorecard.py --require-conformance`: both READMEs, a
   resources README, a source anchor, worked examples, exemplars, a code library
   or a stated reason there is none, a skill count inside its role's band, a worked
   block in every skill, and every skill description saying *when* to use it and
   naming its venue. This is the gate CI enforces, and it is pass/fail.
8. **Backlog score** — the same tool also prints a 0-100 score built only from the
   things that still differ between packs: how recently the source map was
   re-read, how many facts it still flags as unconfirmed, how deep the pack's
   *thinnest* skill is, and how much of it reaches the execution layer. It ranks
   remaining work; it is not a standard to hit. CI floors only its date-independent
   part, at 30 (`--min-static-score 30`), purely as a tripwire against a broken pack —
   a new pack landing near the median (≈94 in December 2026, just after a full
   re-check) is healthy, and the score falls as a source map ages.

## How to reuse a pack bundle（如何复用一个 pack bundle）

Everything here is MIT-licensed: you may copy any pack's layout for your own
target venue, in your own repo or as a contribution back. The rules below keep
a replica from becoming the one failure mode this repo audits hardest against —
the find-replace clone.

1. **Reuse structure, not prose.** Copy the file layout (12-skill lifecycle,
   `.claude-plugin/` metadata, bilingual READMEs, `resources/` roles) freely.
   The skill *bodies* must be rewritten around the target venue's real
   workflow; swapping the journal name in existing text is not a replica, it is
   a clone and will be rejected by `tools/clone_audit.py` (0.75 review
   threshold, 0.90 hard fail).
2. **Re-source every volatile fact.** Fees, word/page limits, editor names,
   platforms, policies: each one must trace to the *target* venue's official
   page (URL + access date in `resources/official-source-map.md`) or be marked
   `待核实`. Facts inherited from the source pack are wrong by default.
3. **Contribute back or fork out.** A replica aimed at this repo goes through
   the "Minimum acceptance bar for a new pack" above, counters and all. A
   replica for your own repo has no obligations beyond the MIT license — but
   opening a `bundle-replication-request` issue first gets you a maintainer
   sanity-check on venue fit and a pointer to the closest existing template.
4. **Pick the closest sibling as your base.** Same discipline, same review
   platform, same publication form (conference vs journal, theory vs
   empirical) — the fewer facts you must replace, the fewer you will miss.
