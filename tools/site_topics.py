#!/usr/bin/env python3
"""Subject vocabularies for journals that no bibliographic API covers, from their own sites.

``fetch_venue_topics.py`` learns what a venue publishes from Crossref and DBLP. Those know
almost none of the Chinese-language journals, so these competed on their pack's prose alone
against neighbours that had both vocabularies. Their issue lists are public on the journals'
own sites, each built differently: reading them is a maintainer's job done per site, and this
tool takes over once the titles are in one table per journal.

Input: a directory with ``<venue_id>.tsv`` files, columns ``year issue title url``, where
``url`` is the page the title was read from. The tables are not committed, as the Crossref
and DBLP titles are not; what is committed is

* the ranked terms, merged into ``topic-postings.tsv``;
* one row per journal in ``venue-sources.tsv`` (provider ``site``), naming the site;
* ``eval/cn-holdout.tsv``: titles kept out of every vocabulary, to measure the result on.

    python3 tools/site_topics.py --titles DIR    # rebuild those three from the tables
    python3 tools/site_topics.py --evaluate      # offline: score the held-out titles
    python3 tools/site_topics.py --renumber      # offline: after the index changed its order

Chinese words are found the way the scope index finds them (``discover_cjk_vocab``), and are
weighed against the other Chinese journals only: beside 600 English-language venues, 研究 and
影响 would look rare.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import math
import os
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

import fetch_venue_topics as fvt
from match_lib import VenueMatcher
from venue_lib import ROOT, discover_cjk_vocab, tokenize

HOLDOUT = ROOT / "shared-resources/journal-selection/eval/cn-holdout.tsv"
HOLDOUT_COLUMNS = ["title", "true_venue_id", "year", "split"]
# Held out per journal, half to choose settings on (dev) and half to report (test).
HOLDOUT_PER_VENUE = 10
# Below this a journal keeps its prose vocabulary: a few issues are not its subject range.
MIN_TITLES = 60
CUTOFFS = (1, 5, 10, 20)


def title_key(title: str) -> str:
    """A title without case, spaces and punctuation: sites print one with “” or "" or none."""
    return fvt.norm_title(title).replace(" ", "")


def read_titles(directory: Path) -> dict[str, list[dict]]:
    out = {}
    for path in sorted(directory.glob("*.tsv")):
        with path.open(encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
        seen: set[str] = set()
        out[path.stem] = [r for r in rows if r["title"]
                          and not (title_key(r["title"]) in seen
                                   or seen.add(title_key(r["title"])))]
    return out


def draw(title: str) -> str:
    """A fixed random number for a title, so that a rebuild holds out the same ones."""
    return hashlib.sha256(title_key(title).encode("utf-8")).hexdigest()


def split_holdout(titles: dict[str, list[dict]]) -> list[dict]:
    """The same number of titles from every journal; one printed by two journals is no test."""
    printed = Counter(title_key(r["title"]) for rows in titles.values() for r in rows)
    out = []
    for venue_id, rows in sorted(titles.items()):
        own = sorted((r for r in rows if printed[title_key(r["title"])] == 1),
                     key=lambda r: draw(r["title"]))
        out += [{"title": r["title"], "true_venue_id": venue_id, "year": r["year"],
                 "split": "dev" if n % 2 else "test"}
                for n, r in enumerate(own[:HOLDOUT_PER_VENUE])]
    return out


def terms_of(title: str, words: set[str]) -> list[str]:
    """The Chinese words of the discovered vocabulary.

    Latin terms are left out. "ESG" helps a Chinese title a little (0.2 points of dev R@10),
    but it also offers a Chinese-language journal to a paper written in English.
    """
    return [t for t in tokenize(title) if t in words and not t.isascii()]


def derive(corpus: dict[str, list[str]], depth: int = fvt.TOPIC_DEPTH) -> dict[str, list[str]]:
    """venue_id -> terms, ranked by how much more often it uses them than its peers do.

    A term scores ``p * log(p / q)``: ``p`` is its share of this journal's words, ``q`` its
    mean share over all the Chinese journals. The TF-IDF of ``fetch_venue_topics`` asks how
    many journals use a word at all, and among 125 journals of which most print economics,
    nearly all use 农村 or 审计 at some time; what tells them apart is how often. On the dev
    split this took R@10 from 42% to 56%.
    """
    words = discover_cjk_vocab(t for titles in corpus.values() for t in titles)
    counts = {v: Counter(t for title in titles for t in terms_of(title, words))
              for v, titles in corpus.items()}
    shares = {v: {t: k / sum(own.values()) for t, k in own.items()}
              for v, own in counts.items()}
    mean: Counter = Counter()
    for own in shares.values():
        for term, share in own.items():
            mean[term] += share / len(corpus)
    out = {}
    for venue_id, own in shares.items():
        scored = [(-p * math.log(p / mean[t]), t) for t, p in own.items()
                  if counts[venue_id][t] > 1 and p > mean[t]]
        out[venue_id] = [t for _, t in sorted(scored)[:depth]]
    return {v: terms for v, terms in out.items() if terms}


def source_page(rows: list[dict]) -> str:
    """The address all titles from the journal's main site have in common.

    A host is not enough: some platforms carry thirty of these journals.
    """
    hosts = Counter(urlsplit(r["url"]).netloc for r in rows)
    top = hosts.most_common(1)[0][0]
    pages = {r["url"] for r in rows if urlsplit(r["url"]).netloc == top}
    common = os.path.commonprefix(sorted(pages))
    path = re.split(r"[?#\s]", common)[0]
    # Two pages that part in the middle of a name share only the directory above it.
    return path if path != common or len(pages) == 1 else path.rpartition("/")[0] + "/"


def counters() -> tuple[int, int]:
    header = fvt.postings_header()
    return int(header.get("gold-titles-dropped") or 0), int(header.get("titles") or 0)


def command_build(directory: Path, venues: list[dict]) -> int:
    known = {v["venue_id"]: v for v in venues}
    titles = read_titles(directory)
    unknown = sorted(set(titles) - set(known))
    if unknown:
        print(f"no such venue: {', '.join(unknown)}", file=sys.stderr)
        return 1
    thin = {v: len(rows) for v, rows in titles.items() if len(rows) < MIN_TITLES}
    titles = {v: rows for v, rows in titles.items() if v not in thin}
    held = split_holdout(titles)
    with HOLDOUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, HOLDOUT_COLUMNS, delimiter="\t", lineterminator="\n",
                                quoting=csv.QUOTE_NONE, quotechar=None)
        writer.writeheader()
        writer.writerows(held)
    # Also out of the other journals' tables: two of them may print one title.
    drop = {title_key(r["title"]) for r in held} | {title_key(t) for t in fvt.gold_titles()}
    corpus = {v: [r["title"] for r in rows if title_key(r["title"]) not in drop]
              for v, rows in titles.items()}
    topics, sources = fvt.read_postings(venues), fvt.read_sources()
    built_from = fvt.read_built_from()
    dropped, read = counters()
    # A rebuild replaces its own titles in the count rather than adding them again.
    read -= sum(int(s["works"]) for v, s in sources.items()
                if v in titles and s["provider"] == "site")
    for venue_id, terms in derive(corpus).items():
        rows = titles[venue_id]
        site = source_page(rows)
        years = sorted(r["year"] for r in rows)
        topics[venue_id] = terms
        built_from[venue_id] = site
        sources[venue_id] = {"provider": "site", "key": site, "works": len(rows),
                             "issns": sorted(fvt.stated_issns(known[venue_id])),
                             "name": known[venue_id]["display_name"],
                             "rule": f"issue lists {years[0]}-{years[-1]}"}
    fvt.write_sources(sources, venues)
    fvt.POSTINGS.write_text(
        fvt.render_postings(topics, venues, dropped,
                            read + sum(len(rows) for rows in titles.values()), built_from),
        encoding="utf-8")
    print(f"{len(corpus)} journals, {sum(map(len, titles.values()))} titles, "
          f"{len(held)} held out; {len(topics)}/{len(venues)} venues have a vocabulary")
    if thin:
        print(f"too few titles, prose vocabulary kept: {thin}")
    return 0


def command_renumber(venues: list[dict]) -> int:
    dropped, read = counters()
    fvt.POSTINGS.write_text(
        fvt.render_postings(fvt.read_postings(venues), venues, dropped, read,
                            fvt.read_built_from()), encoding="utf-8")
    print(f"{fvt.POSTINGS.name} now follows the order of the current index")
    return 0


def load_holdout() -> list[dict]:
    with HOLDOUT.open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))


def score(rows: list[dict], matcher: VenueMatcher, **filters) -> dict:
    """Share of held-out titles whose own journal is among the first k candidates."""
    ranks = []
    for row in rows:
        ids = [hit.venue["venue_id"] for hit in matcher.rank(row["title"], **filters)]
        ranks.append(ids.index(row["true_venue_id"]) + 1
                     if row["true_venue_id"] in ids else None)
    n = len(ranks) or 1
    return {"n": len(ranks), **{f"R@{k}": sum(r is not None and r <= k for r in ranks) / n
                                for k in CUTOFFS},
            "MRR": sum(1 / r for r in ranks if r) / n}


def command_evaluate(split: str = "test") -> int:
    rows = [r for r in load_holdout() if r["split"] == split]
    for label, matcher in (("prose only", VenueMatcher(topics_path=None)),
                           ("prose + subject", VenueMatcher())):
        result = score(rows, matcher)
        print(f"{label:16s} n={result['n']:<5d}"
              + " ".join(f"R@{k}={result[f'R@{k}']:.1%}" for k in CUTOFFS)
              + f"  MRR={result['MRR']:.3f}")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--titles", type=Path, metavar="DIR",
                       help="rebuild the vocabularies of the journals with a table in DIR")
    group.add_argument("--renumber", action="store_true",
                       help="rewrite topic-postings.tsv in the order of the current index")
    group.add_argument("--evaluate", action="store_true",
                       help="score the held-out titles, with and without the vocabulary")
    parser.add_argument("--split", choices=("dev", "test"), default="test")
    args = parser.parse_args(argv)
    if args.evaluate:
        return command_evaluate(args.split)
    venues = fvt.load_index()
    return command_renumber(venues) if args.renumber else command_build(args.titles, venues)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
