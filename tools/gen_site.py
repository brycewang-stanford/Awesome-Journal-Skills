#!/usr/bin/env python3
"""Build the searchable website: one page per venue, in Chinese and in English.

Moving packs into ``journals/<section>/`` took each journal's own page off the repository
root, and those pages were what search engines sent people to. The site gives every venue
an address again (``/j/<venue_id>/``, ``/en/j/<venue_id>/``) and puts a search box in front
of all of them. Everything shown comes from files already in the repository, so there is
nothing to edit here when a venue changes.

The output is not committed; ``.github/workflows/pages.yml`` builds and publishes it.

Usage:  python3 tools/gen_site.py [--out _site]
        python3 -m http.server -d _site 8000     # then open http://localhost:8000
"""

from __future__ import annotations

import argparse
import csv
import html
import json
import os
import re
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

from gen_catalog import EXTERNAL_PACKS, REPO, SELECTION, label, load, order
from sections import SECTIONS
from site_rules import TEXT as RULE_TEXT, Rules, load_chinese, load_rules, prose
from venue_lib import ROOT

SITE = "https://brycewang-stanford.github.io/Awesome-Journal-Skills/"
# Proves to Google Search Console that the site is ours; public by design. Removing it ends access.
GOOGLE_VERIFICATION = "GO2lNykhbqaGRzkOxENS9Ixwv2vs41HMwSD4Jo9uvS4"
STATIC = Path(__file__).resolve().parent / "site"
STATSPAI = "https://github.com/brycewang-stanford/StatsPAI"
ADD = f"/plugin marketplace add {REPO}"
MARKER = ".ajs-site"          # written into every build, so that only a build is ever replaced
RELATED = 8                   # neighbouring venues listed on a venue page
HERO_COVERS = ["nature", "quarterly-journal-of-economics", "cell", "management-world", "science", "econometrica",
               "nejm", "economic-research", "journal-of-political-economy", "physical-review-letters", "lancet",
               "american-sociological-review", "journal-of-finance", "nature-physics", "pnas", "sociological-studies"]
# Pages that set one kind of rule side by side, and the rows of site_rules each one shows.
COMPARE = {"fees": ["fee", "apc"], "length": ["length", "abstract", "keywords"], "review": ["review", "llm", "preprint"]}
# Sections of a guide that instruct the agent and tell a human reader nothing.
AGENT_ONLY = {"When to trigger", "Output format", "触发时机", "输出格式"}

TEXT = {
    "zh": {
        "lang": "zh-CN", "root": "", "other": "en", "other_name": "English",
        "site": "Awesome Journal Skills",
        "home_title": "{n} 本期刊与会议的投稿 Skill · Awesome Journal Skills",
        "home_desc": "输入刊名，拿到安装命令。{n} 本期刊与会议各有一份投稿 Skill，供 Claude Code 等 AI Agent 使用：选题、识别、写作、投稿到回复审稿。",
        "h1": "本期刊与会议，每一本都有自己的投稿 Skill",
        "search": "输入刊名、缩写或中文名", "try": "试试", "tries": ["QJE", "管理世界", "NeurIPS", "Nature Medicine"],
        "all": "全部", "journal": "国际期刊", "china": "中文期刊", "conference": "学术会议",
        "filter": "筛选类型", "browse": "按学科浏览", "venues": "本刊/会",
        "none": "没有找到这本刊。", "none_help": "不确定投哪本，可以用跨刊工具包选刊；想要的刊还没有，请告诉我们。",
        "none_match": "选刊工具包", "none_issue": "建议新增期刊", "found": "找到 {n} 个", "more": "再显示一些",
        "depth": "完整流程包", "breadth": "单页指南",
        "depth_long": "完整流程包，{n} 个 skill", "breadth_long": "单页指南，1 个 skill",
        "install": "安装", "copy": "复制", "copied": "已复制",
        "add": "第一次用，先添加仓库", "install_note": "在 Claude Code 里依次运行，每次一条。",
        "bundle_note": "这份指南装在合集 {p} 里，同一合集的其他刊会一起装上。",
        "ask": "装好后这样问",
        "ask_depth": "用 {s} 评估我这份稿子离 {v} 的发表标准还差什么，下一步该做什么。",
        "ask_breadth": "用 {s} 判断我这份稿子适不适合投 {v}，还要改什么。",
        "external": "完整流程包在单独的仓库里", "skills": "包里有什么", "facts": "期刊资料",
        "fact": {"publisher": "主办/出版", "founded": "创刊", "issn": "ISSN", "frequency": "周期",
                 "standing": "收录/地位", "official": "官网", "checked": "核验日期"},
        "verify": "费用、篇幅和截止日期会变，投稿前请以官网为准。",
        "sources": "官网来源记录", "github": "在 GitHub 查看", "related": "常一起考虑的刊",
        "desc_depth": "{v} 投稿 Skill：{n} 个 skill 覆盖选题、写作、投稿到回复审稿。附安装命令、期刊资料和官网来源。",
        "desc_breadth": "{v} 投稿指南：选题定位、证据门槛、写作体例和常见拒稿原因。附安装命令。",
        "title": "{v} 投稿 Skill", "title_rules": "{v} 投稿要求与投稿 Skill",
        "desc_rules": "{v}投稿要求（核验于 {d}）。{s}。附官网来源和投稿 Skill 安装命令。",
        "rules": "投稿要求", "rules_note": "据官网整理，核验于 {d}。投稿前请再看一眼官网。",
        "rules_edition": "这里是 {e} 的规则，", "compare": "投稿要求对照", "compare_link": "和其他刊对照",
        "compare_title": {"fees": "期刊投稿费与版面费一览", "length": "期刊与会议篇幅、摘要、关键词要求一览",
                          "review": "期刊与会议审稿方式、AI 使用、预印本规定一览"},
        "compare_short": {"fees": "投稿费、版面费与开放获取费", "length": "篇幅、摘要与关键词", "review": "审稿方式、AI 使用与预印本"},
        "compare_desc": "{n} 本期刊与会议的{x}，按学科排列，据官网整理。点刊名看说明和官网来源。",
        "compare_dash": "“–”表示没有查到这项规定。",
        "venue": "期刊/会议", "section_title": "{s}：{n} 本期刊与会议的投稿 Skill",
        "home": "首页", "by": "由 {a} 团队（{b}）维护", "guide_note": "", "start": "三步上手",
        "steps": ["搜到你的目标期刊", "复制安装命令，在 Claude Code 里运行", "把稿子交给它，问下一步该做什么"],
        "missing_title": "没有这个页面", "missing": "页面可能已经移动。请从首页搜索刊名。",
    },
    "en": {
        "lang": "en", "root": "en/", "other": "zh", "other_name": "中文",
        "site": "Awesome Journal Skills",
        "home_title": "Submission skills for {n} journals and conferences · Awesome Journal Skills",
        "home_desc": "Type a journal name, get the install command. {n} journals and conferences each have their own submission skill for Claude Code and other AI agents.",
        "h1": "journals and conferences, each with its own submission skill",
        "search": "Journal name or acronym", "try": "Try", "tries": ["QJE", "Nature Medicine", "NeurIPS", "APSR"],
        "all": "All", "journal": "International journals", "china": "Chinese journals", "conference": "Conferences",
        "filter": "Filter by type", "browse": "Browse by discipline", "venues": "venues",
        "none": "No venue by that name.", "none_help": "Not sure where to submit? The toolkit ranks venues for you. If yours is missing, tell us.",
        "none_match": "Journal-matching toolkit", "none_issue": "Suggest a venue", "found": "{n} found", "more": "Show more",
        "depth": "Full pack", "breadth": "One-page guide",
        "depth_long": "Full pack, {n} skills", "breadth_long": "One-page guide, 1 skill",
        "install": "Install", "copy": "Copy", "copied": "Copied",
        "add": "First time only: add the repository", "install_note": "Run them in Claude Code, one at a time.",
        "bundle_note": "This guide ships in the {p} bundle, so the other venues in that bundle are installed with it.",
        "ask": "Then ask",
        "ask_depth": "Use {s} to tell me how far this draft is from what {v} expects, and what to do next.",
        "ask_breadth": "Use {s} to tell me whether this draft fits {v} and what to change.",
        "external": "The full pack has its own repository", "skills": "What is in the pack", "facts": "Journal facts",
        "fact": {"publisher": "Publisher", "founded": "Founded", "issn": "ISSN", "frequency": "Frequency",
                 "standing": "Standing", "official": "Website", "checked": "Checked"},
        "verify": "Fees, length limits and deadlines change. Check the official site before you submit.",
        "sources": "Official sources used", "github": "View on GitHub", "related": "Often considered together",
        "desc_depth": "Submission skill for {v}: {n} skills from topic choice and writing to submission and referee responses, with the install command and official sources.",
        "desc_breadth": "Submission guide for {v}: fit, evidence bar, house style and common reasons for desk rejection, with the install command.",
        "title": "{v} submission skill", "title_rules": "{v}: submission requirements and skill",
        "desc_rules": "{v} submission requirements, checked {d}. {s}. With official sources and an AI submission skill.",
        "rules": "Submission requirements", "rules_note": "From the official pages, checked {d}. Look again before you submit.",
        "rules_edition": "These are the rules of {e}. ", "compare": "Compare requirements", "compare_link": "Compare with other venues",
        "compare_title": {"fees": "Journal submission fees and page charges compared",
                          "length": "Word, page and abstract limits of journals and conferences",
                          "review": "Peer review, AI and preprint policies of journals and conferences"},
        "compare_short": {"fees": "Submission fees, page and open-access charges", "length": "Length, abstract and keywords",
                          "review": "Peer review, use of AI and preprints"},
        "compare_desc": "{x} for {n} journals and conferences, by discipline, from the official pages. Open a venue for details and sources.",
        "compare_dash": " A dash means no rule was found.",
        "venue": "Venue", "section_title": "{s}: submission skills for {n} journals and conferences",
        "home": "Home", "by": "Maintained by the {a} team at {b}", "start": "Three steps",
        "steps": ["Find your target journal", "Copy the install command and run it in Claude Code",
                  "Hand over your draft and ask what to do next"],
        "guide_note": "This guide is written in Chinese, the language the journal publishes in.",
        "missing_title": "Page not found", "missing": "It may have moved. Search for the journal from the home page.",
    },
}

esc = html.escape


# ---------------------------------------------------------------- markdown

_INLINE = re.compile(
    r"`(?P<code>[^`]+)`"
    r"|\[(?P<text>(?:[^\[\]]|\[[^\]]*\])+)\]\((?P<href>[^()\s]*(?:\([^()\s]*\)[^()\s]*)*)\)"
    r"|<(?P<auto>https?://[^>\s]+)>"
    r"|\*\*(?P<bold>.+?)\*\*"
    r"|(?<![\w*])\*(?P<em>[^*\s](?:[^*]*[^*\s])?)\*(?![\w*])"
    r"|(?P<bare>https?://[^\s<>()\[\]`|，。；、）》」]+[^\s<>()\[\]`|，。；、）》」.,;:])")


def target(href: str, source: str) -> str:
    """Absolute address of a link written in the repository file ``source``."""
    if re.match(r"(https?:|mailto:)", href):
        return href
    path, _, anchor = href.partition("#")
    full = os.path.normpath(os.path.join(os.path.dirname(source), path)) if path else source
    return f"{REPO}/blob/main/{full}" + (f"#{anchor}" if anchor else "")


def inline(text: str, source: str = "") -> str:
    out, last = [], 0
    for m in _INLINE.finditer(text):
        out.append(esc(text[last:m.start()], quote=False))
        last = m.end()
        if m["code"]:
            out.append(f"<code>{esc(m['code'], quote=False)}</code>")
        elif m["text"]:
            out.append(f'<a href="{esc(target(m["href"], source))}">{inline(m["text"], source)}</a>')
        elif m["bold"]:
            out.append(f"<strong>{inline(m['bold'], source)}</strong>")
        elif m["em"]:
            out.append(f"<em>{inline(m['em'], source)}</em>")
        else:
            url = m["auto"] or m["bare"]
            out.append(f'<a href="{esc(url)}">{esc(re.sub(r"^https?://(www[.])?", "", url).rstrip("/"))}</a>')
    return "".join(out) + esc(text[last:], quote=False)


_ITEM = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)")


def render_list(lines: list[str], source: str) -> str:
    """A list and whatever is indented under its items."""
    indent = len(_ITEM.match(lines[0])[1])
    tag = "ol" if _ITEM.match(lines[0])[2][0].isdigit() else "ul"
    items: list[list[str]] = []
    for line in lines:
        m = _ITEM.match(line)
        if m and len(m[1]) <= indent:
            items.append([m[3]])
        else:
            items[-1].append(line)
    out = []
    for first, *rest in items:
        split = next((i for i, line in enumerate(rest) if _ITEM.match(line)), len(rest))
        text = " ".join([first, *(line.strip() for line in rest[:split])]).strip()
        check = re.match(r"\[[ xX]\]\s+", text)
        out.append(f"<li>{inline(text[check.end():] if check else text, source)}"
                   + (render_list(rest[split:], source) if rest[split:] else "") + "</li>")
    return f"<{tag}>{''.join(out)}</{tag}>"


def markdown(text: str, source: str) -> str:
    """The subset of Markdown the guides use, as HTML. Raw HTML lines are dropped."""
    lines, out, i = text.strip("\n").split("\n"), [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or re.match(r"\s*(<[a-z/!]|---+\s*$)", line):
            i += 1
        elif line.lstrip().startswith("```"):
            end = next((j for j in range(i + 1, len(lines)) if lines[j].lstrip().startswith("```")), len(lines))
            out.append(f"<pre><code>{esc(chr(10).join(lines[i + 1:end]), quote=False)}</code></pre>")
            i = end + 1
        elif line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            out.append(f"<h{level}>{inline(line.lstrip('# '), source)}</h{level}>")
            i += 1
        elif line.startswith("|"):
            end = next((j for j in range(i, len(lines)) if not lines[j].startswith("|")), len(lines))
            rows = [[c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", row.strip()[1:].rstrip("|"))]
                    for row in lines[i:end] if not re.fullmatch(r"[|\s:-]+", row)]
            cells = ["".join(f"<{t}>{inline(c, source)}</{t}>" for c in row)
                     for t, row in zip(["th"] + ["td"] * len(rows), rows)]
            out.append('<div class="scroll"><table>' + "".join(f"<tr>{c}</tr>" for c in cells) + "</table></div>")
            i = end
        elif _ITEM.match(line):
            end = i + 1
            while end < len(lines) and (_ITEM.match(lines[end]) or lines[end].startswith("  ")
                                        or (not lines[end].strip() and end + 1 < len(lines)
                                            and lines[end + 1].startswith("  "))):
                end += 1
            out.append(render_list([x for x in lines[i:end] if x.strip()], source))
            i = end
        else:
            quote = line.startswith(">")
            end = i + 1
            while end < len(lines) and lines[end].strip() and not re.match(r"(#|\||```|\s*<[a-z/!])", lines[end]) \
                    and not _ITEM.match(lines[end]) and lines[end].startswith(">") == quote:
                end += 1
            body = inline(" ".join(x.lstrip("> ") if quote else x.strip() for x in lines[i:end]), source)
            out.append(f"<blockquote><p>{body}</p></blockquote>" if quote else f"<p>{body}</p>")
            i = end
    return "\n".join(out)


def front_matter(path: Path) -> tuple[dict, str]:
    _, head, body = path.read_text(encoding="utf-8").split("---\n", 2)
    fields = dict(re.findall(r"^(name|description):\s*(.+)$", head, re.M))
    return {k: v.strip().strip("\"'") for k, v in fields.items()}, body


def parts(body: str) -> list[tuple[str, str]]:
    """(H2 heading, text) for every section."""
    pieces = re.split(r"^## (.+)$", body, flags=re.M)
    return [(h.strip(), t) for h, t in zip(pieces[1::2], pieces[2::2])]


def guide_body(row: dict) -> str:
    """What a venue page says about the venue, from the guide or the pack's README."""
    if row["coverage"] == "breadth":
        source = row["profile_path"]
        _, body = front_matter(ROOT / source)
        kept = [(h, t) for h, t in parts(body) if h not in AGENT_ONLY]
    else:
        source = f"{row['pack_dir']}/README.md"
        kept = [(h, t) for h, t in parts((ROOT / source).read_text(encoding="utf-8"))
                if re.search(r"\bWhy\b|特色|为什么", h)][:1]
    return "\n".join(f"<h2>{inline(h, source)}</h2>\n{markdown(t, source)}" for h, t in kept)


# ------------------------------------------------------------------- pages

def png_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()[16:24]
    return int.from_bytes(data[:4], "big"), int.from_bytes(data[4:], "big")


def initials(name: str) -> str:
    words = re.findall(r"[A-Za-z]+", name)
    return "".join(w[0] for w in words if w.lower() not in {"of", "the", "and", "for", "in", "on", "a"}).upper()


def short(row: dict) -> str:
    return f"《{row['name_zh']}》" if row["name_zh"] else row["acronym"] or row["display_name"]


def mark(row: dict) -> str:
    """A few characters that stand for the venue where a cover would be the size of a stamp."""
    return row["name_zh"][:4] or (row["acronym"] or initials(row["display_name"]) or row["display_name"])[:5]


def cover(row: dict, up: str, eager: bool = False, stamp: bool = False) -> str:
    """The cover image, or the short name set as a cover for a venue that has none."""
    if not row["cover"] and stamp:
        return f'<span class="cover blank">{esc(mark(row))}</span>'
    if not row["cover"]:
        text = row["name_zh"] or row["acronym"] or row["display_name"]
        size = " long" if len(text) > (6 if row["name_zh"] else 9) else ""
        return f'<span class="cover blank{size}" aria-hidden="true">{esc(text)}</span>'
    width, height = png_size(ROOT / "assets/covers" / f"{row['cover']}.png")
    return (f'<img class="cover" src="{up}covers/{row["cover"]}.png" alt="" width="{width}" height="{height}"'
            f'{"" if eager else " loading=lazy"}>')


def page(lang: str, path: str, title: str, description: str, body: str, *, crumbs: list[tuple[str, str]] = (),
         script: bool = False, noindex: bool = False) -> str:
    """A whole page. ``path`` is its address below the language root, '' for the home page."""
    t = TEXT[lang]
    up = "../" * (t["root"] + path).count("/")
    other = TEXT[t["other"]]
    trail = "".join(f'<a href="{up}{t["root"]}{href}">{esc(name)}</a><span aria-hidden="true">/</span>'
                    for name, href in crumbs)
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": name, "item": f"{SITE}{t['root']}{href}"}
        for i, (name, href) in enumerate(crumbs, 1)]}
    head = "" if noindex else "".join([
        f'<link rel="canonical" href="{SITE}{t["root"]}{path}">\n',
        *(f'<link rel="alternate" hreflang="{TEXT[x]["lang"]}" href="{SITE}{TEXT[x]["root"]}{path}">\n' for x in TEXT),
        f'<link rel="alternate" hreflang="x-default" href="{SITE}en/{path}">\n',
        f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n' if crumbs else ""])
    if not path and not noindex:
        head += f'<meta name="google-site-verification" content="{GOOGLE_VERIFICATION}">\n'
    by = esc(t["by"]).format(a=f'<a href="{STATSPAI}">StatsPAI</a>',
                             b='<a href="https://reap.fsi.stanford.edu/">Stanford REAP</a>')
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
{'<meta name="robots" content="noindex">' + chr(10) if noindex else ''}{head}<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:image" content="{SITE}static/banner-{lang}.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}static/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{up}static/style.css">
<script src="{up}static/app.js" defer></script>
</head>
<body{' class="home"' if script else ''}>
<header class="bar"><a class="brand" href="{up or './'}{t['root']}">{t['site']}</a>
<nav><a href="{up}{other['root']}{path}" lang="{other['lang']}" hreflang="{other['lang']}">{t['other_name']}</a><a href="{REPO}">GitHub</a></nav></header>
<main>
{f'<nav class="crumbs">{trail}</nav>' if trail else ''}
{body}
</main>
<footer><p>{by}</p><p>{esc(t['verify'])}</p></footer>
</body>
</html>
"""


def copyable(text: str, t: dict) -> str:
    return (f'<div class="copy"><pre><code>{esc(text, quote=False)}</code></pre>'
            f'<button type="button" data-done="{t["copied"]}">{t["copy"]}</button></div>')


def kind(row: dict) -> str:
    return "conference" if row["venue_type"] == "conference" else "china" if row["region"] == "china" else "journal"


def venue_item(row: dict, lang: str, up: str) -> str:
    t = TEXT[lang]
    return (f'<li><a class="venue" href="{up}{t["root"]}j/{row["venue_id"]}/">{cover(row, up)}'
            f'<span class="name">{esc(label(row))}</span><span class="form">{t[row["coverage"]]}</span></a></li>')


def home(rows: list[dict], lang: str) -> str:
    t = TEXT[lang]
    up = "../" * t["root"].count("/")
    total = Counter(r["section"] for r in rows)
    hero = "".join(f'<img src="{up}covers/{name}.png" alt="" height="190" width="{round(190 * w / h)}">'
                   for name in HERO_COVERS for w, h in [png_size(ROOT / "assets/covers" / f"{name}.png")])
    cards = []
    for section in sorted(SECTIONS, key=lambda s: -total[s]):
        here = sorted((r for r in rows if r["section"] == section),
                      key=lambda r: (not r["cover"], not (r["cover"] or r["name_zh"] or r["acronym"]), order(r)))
        covers = "".join(cover(r, up, stamp=True) for r in here[:5])
        cards.append(f'<li><a href="{up}{t["root"]}s/{section}/"><span class="fan">{covers}</span>'
                     f'<strong>{esc(SECTIONS[section][lang == "en"])}</strong>'
                     f'<span class="count">{total[section]} {t["venues"]}</span></a></li>')
    tries = " ".join(f'<button type="button" data-try="{esc(x)}">{esc(x)}</button>' for x in t["tries"])
    chips = "".join(f'<label><input type="radio" name="kind" value="{k}"{" checked" if not k else ""}>'
                    f'<span>{t[k or "all"]}</span></label>' for k in ("", "journal", "china", "conference"))
    topics = "".join(f'<li><a href="{up}{t["root"]}rules/{x}/">{esc(t["compare_short"][x])}</a></li>' for x in COMPARE)
    strings = {k: t[k] for k in ("depth", "breadth", "found", "copy", "copied")}
    body = f"""<section class="hero">
<h1><b>{len(rows)}</b> <span>{esc(t['h1'])}</span></h1>
<form role="search" class="search" action="{up or './'}{t['root']}"><label class="hidden" for="q">{esc(t['search'])}</label>
<input id="q" name="q" type="search" placeholder="{esc(t['search'])}" autocomplete="off" spellcheck="false" autofocus></form>
<p class="tries">{t['try']} {tries}</p>
<div class="strip" aria-hidden="true">{hero}</div>
</section>
<section id="results" hidden data-root="{up}" data-lang="{t['root']}" data-text="{esc(json.dumps(strings, ensure_ascii=False))}">
<div class="tools"><fieldset class="chips"><legend class="hidden">{t['filter']}</legend>{chips}</fieldset><p id="count" role="status"></p></div>
<ul id="hits" class="hits"></ul>
<div id="add"><p>{t["add"]}</p>{copyable(ADD, t)}</div>
<button type="button" id="more" hidden>{t['more']}</button>
<div id="none" hidden><h2>{t['none']}</h2><p>{t['none_help']}</p>
<p><a href="{REPO}/tree/main/Research-Toolkit-Skills">{t['none_match']}</a> · <a href="{REPO}/issues/new/choose">{t['none_issue']}</a></p></div>
</section>
<section id="browse"><h2>{t['browse']}</h2><ul class="sections">{''.join(cards)}</ul>
<h2>{t['compare']}</h2><ul class="compare">{topics}</ul>
<h2>{t['start']}</h2><ol class="steps">{''.join(f'<li>{esc(s)}</li>' for s in t['steps'])}</ol></section>"""
    n = len(rows)
    return page(lang, "", t["home_title"].format(n=n), t["home_desc"].format(n=n), body, script=True)


def section_page(section: str, rows: list[dict], lang: str) -> str:
    t, name = TEXT[lang], SECTIONS[section][lang == "en"]
    here = [r for r in rows if r["section"] == section]
    path = f"s/{section}/"
    up = "../" * (t["root"] + path).count("/")
    body = [f'<h1>{esc(name)}</h1><p class="lead">{len(here)} {t["venues"]}</p>']
    for k in ("journal", "china", "conference"):
        part = sorted((r for r in here if kind(r) == k), key=order)
        if part:
            body.append(f'<h2>{t[k]} <span class="count">{len(part)}</span></h2><ul class="grid">'
                        + "".join(venue_item(r, lang, up) for r in part) + "</ul>")
    title = t["section_title"].format(s=name, n=len(here))
    return page(lang, path, f"{title} · {t['site']}", title, "\n".join(body), crumbs=[(t["home"], "")])


def compare_page(topic: str, rows: list[dict], lang: str, rules: dict[str, Rules]) -> str:
    """One kind of rule for every venue whose rules are recorded."""
    t = TEXT[lang]
    path = f"rules/{topic}/"
    up = "../" * (t["root"] + path).count("/")
    columns, listed, body, jump = COMPARE[topic], 0, [], []
    heads = "".join(f"<th>{esc(x)}</th>" for x in [t["venue"], *(RULE_TEXT[lang]["row"][c] for c in columns)])
    for section in sorted(SECTIONS, key=lambda s: -sum(r["section"] == s for r in rows)):
        lines = []
        for row in sorted((r for r in rows if r["section"] == section and r["venue_id"] in rules), key=order):
            found = rules[row["venue_id"]]
            if any(found.stated(c) for c in columns):
                cells = "".join(f'<td data-name="{esc(RULE_TEXT[lang]["row"][c])}">'
                                + (prose(found.row(c)[0]) if found.stated(c) else "–") + "</td>" for c in columns)
                lines.append(f'<tr><th scope="row"><a href="{up}{t["root"]}j/{row["venue_id"]}/#rules">{esc(label(row))}</a></th>{cells}</tr>')
        if lines:
            listed += len(lines)
            jump.append(f'<a href="#{section}">{esc(SECTIONS[section][lang == "en"])}</a>')
            body.append(f'<section id="{section}"><h2>{esc(SECTIONS[section][lang == "en"])} <span class="count">{len(lines)}</span></h2>'
                        f'<table class="wide"><thead><tr>{heads}</tr></thead><tbody>{"".join(lines)}</tbody></table></section>')
    title, short_title = t["compare_title"][topic], t["compare_short"][topic]
    lead = t["compare_desc"].format(n=listed, x=short_title)
    others = " ".join(f'<a href="../{x}/">{esc(t["compare_short"][x])}</a>' for x in COMPARE if x != topic)
    return page(lang, path, f"{title} · {t['site']}", lead,
                f'<h1>{esc(title)}</h1><p class="lead">{esc(lead)}{esc(t["compare_dash"])}</p>'
                f'<p class="links">{t["compare"]}{RULE_TEXT[lang]["colon"]}{others}</p>'
                f'<nav class="links">{" ".join(jump)}</nav>' + "\n".join(body),
                crumbs=[(t["home"], "")])


def venue_page(row: dict, lang: str, by_id: dict[str, dict], related: list[str], content: str, rules: Rules | None) -> str:
    t, name, fact = TEXT[lang], label(row), row["facts"]
    path = f"j/{row['venue_id']}/"
    up = "../" * (t["root"] + path).count("/")
    full = row["coverage"] == "depth"
    skills = sorted((ROOT / row["pack_dir"] / "skills").glob("*/SKILL.md")) if full else []
    where = row["pack_dir"] if full else str(Path(row["profile_path"]).parent)
    ask = t["ask_depth" if full else "ask_breadth"].format(s=row["skill"], v=short(row))
    section = SECTIONS[row["section"]][lang == "en"]

    form = t["depth_long"].format(n=len(skills)) if full else t["breadth_long"]
    body = [f'<div class="head">{cover(row, up, eager=True)}<div><h1>{esc(name)}</h1><p class="lead">{form}</p>',
            f'<p>{inline(fact["summary"])}</p>' if fact else "",
            f'<p class="links"><a href="{REPO}/tree/main/{where}">{t["github"]}</a>'
            + (f' <a href="{REPO}/blob/main/{row["source_map"]}">{t["sources"]}</a>' if row["source_map"] else "")
            + (f' <a href="#rules">{t["rules"]}</a>' if rules else "") + "</p></div></div>",
            f'<section class="install"><h2>{t["install"]}</h2><p>{t["add"]}</p>{copyable(ADD, t)}',
            f'<p>{t["install_note"]}',
            "" if full else " " + esc(t["bundle_note"]).format(p=f"<code>{row['plugin']}</code>"),
            f'</p>{copyable("/plugin install " + row["plugin"], t)}{copyable("/reload-plugins", t)}'
            f'<h2>{t["ask"]}</h2>{copyable(ask, t)}']
    if row["venue_id"] in EXTERNAL_PACKS:
        repo, url = EXTERNAL_PACKS[row["venue_id"]]
        body.append(f'<p>{t["external"]}: <a href="{url}">{repo}</a></p>')
    body.append("</section>")
    if rules:
        edition = t["rules_edition"].format(e=rules.venue) if re.search(r"\d", rules.venue) else ""
        body.append(f'<section class="rules" id="rules"><h2>{t["rules"]}</h2>'
                    f'<p class="count">{esc(edition + t["rules_note"].format(d=rules.checked))}</p>{rules.table()}'
                    f'<p class="links">{t["compare_link"]}{RULE_TEXT[lang]["colon"]}'
                    + " ".join(f'<a href="{up}{t["root"]}rules/{x}/">{esc(t["compare_short"][x])}</a>' for x in COMPARE)
                    + "</p></section>")
    if fact:
        cells = "".join(f"<div><dt>{t['fact'][k]}</dt><dd>{inline(fact[k])}</dd></div>" for k in t["fact"] if fact.get(k))
        note = f"<p>{inline(fact['note'])}</p>" if fact.get("note") else ""
        body.append(f'<section><h2>{t["facts"]}</h2><dl>{cells}</dl>{note}</section>')
    if skills:
        listed = "".join(f"<div><dt><code>{esc(s['name'])}</code></dt><dd>{inline(s['description'])}</dd></div>"
                         for s in (front_matter(p)[0] for p in skills))
        body.append(f'<section class="skills"><h2>{t["skills"]}</h2><dl>{listed}</dl></section>')
    if content:
        chinese = len(re.findall(r"[一-鿿]", content)) > 200
        note = f'<p class="count">{t["guide_note"]}</p>' if chinese and t["guide_note"] else ""
        body.append(f'<article lang="{"zh-CN" if chinese else "en"}">{note}{content}</article>')
    if related:
        body.append(f'<section><h2>{t["related"]}</h2><ul class="grid">'
                    + "".join(venue_item(by_id[v], lang, up) for v in related) + "</ul></section>")
    description = t["desc_depth" if full else "desc_breadth"].format(v=name, n=len(skills))
    title = t["title"]
    if rules and rules.summary(110):
        title = t["title_rules"]
        who = short(row) if lang == "en" or row["name_zh"] else short(row) + " "
        description = t["desc_rules"].format(v=who, d=rules.checked, s=rules.summary(110 if lang == "zh" else 200))
    return page(lang, path, f"{title.format(v=name)} · AJS", description, "\n".join(body),
                crumbs=[(t["home"], ""), (section, f"s/{row['section']}/")])


def search_data(rows: list[dict]) -> list[list]:
    """What the search box needs, one short list per venue; ``static/app.js`` reads it by position."""
    out = []
    for r in sorted(rows, key=order):
        prefix = r["skill"].removesuffix("-workflow") if r["coverage"] == "depth" else ""
        names = [r["display_name"], r["acronym"], r["name_zh"], *r["aliases"].split(";"), prefix, initials(r["display_name"])]
        out.append([r["venue_id"], label(r), sorted({n.lower() for n in names if n}), kind(r),
                    int(r["coverage"] == "depth"), int(r["tier"] != "field"), r["plugin"],
                    r["cover"], mark(r), " ".join(SECTIONS[r["section"]][:2])])
    return out


def neighbours() -> dict[str, list[str]]:
    found: dict[str, list[tuple[int, str]]] = defaultdict(list)
    with (SELECTION / "ladder.tsv").open(encoding="utf-8") as handle:
        for edge in csv.DictReader(handle, delimiter="\t"):
            found[edge["from_venue"]].append((-int(edge["mentions"]), edge["to_venue"]))
    return {venue: [to for _, to in sorted(edges)[:RELATED]] for venue, edges in found.items()}


def build(out: Path) -> int:
    """Write the whole site to ``out``; returns how many pages it holds."""
    if out.exists() and any(out.iterdir()):
        if not (out / MARKER).exists():
            raise SystemExit(f"FAIL: {out} is not empty and was not built by gen_site.py; not touching it")
        shutil.rmtree(out)
    rows, near = load(), neighbours()
    by_id = {r["venue_id"]: r for r in rows}
    pages = {}
    contents = {r["venue_id"]: guide_body(r) for r in rows}
    recorded, chinese = load_rules(), load_chinese()
    for lang, t in TEXT.items():
        rules = {r["venue_id"]: Rules(recorded[Path(r["pack_dir"]).name], lang, chinese)
                 for r in rows if r["coverage"] == "depth" and Path(r["pack_dir"]).name in recorded}
        pages.update({f"{t['root']}rules/{x}/": compare_page(x, rows, lang, rules) for x in COMPARE})
        pages[t["root"]] = home(rows, lang)
        pages.update({f"{t['root']}s/{s}/": section_page(s, rows, lang) for s in SECTIONS})
        pages.update({f"{t['root']}j/{v}/": venue_page(r, lang, by_id, near.get(v, []), contents[v], rules.get(v))
                      for v, r in by_id.items()})
    for path, text in pages.items():
        (out / path).mkdir(parents=True, exist_ok=True)
        (out / path / "index.html").write_text(text, encoding="utf-8")
    # A 404 is served at whatever address was asked for, so its links must be absolute.
    t = TEXT["zh"]
    missing = page("zh", "", t["missing_title"], t["missing"],
                   f'<h1>{t["missing_title"]}</h1><p>{t["missing"]}</p>'
                   f'<p lang="en">{TEXT["en"]["missing_title"]}. {TEXT["en"]["missing"]}</p>', noindex=True)
    missing = re.sub(r'(href|src)="(?!https?:)(?:\./)?', rf'\1="{SITE}', missing)
    (out / "404.html").write_text(missing, encoding="utf-8")
    urls = "".join(f"<url><loc>{SITE}{p}</loc></url>\n" for p in sorted(pages))
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns='
                                     f'"http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding="utf-8")
    shutil.copytree(STATIC, out / "static")
    for lang in TEXT:
        shutil.copy(ROOT / f"assets/banner-{lang}.png", out / "static")
    (out / "static/venues.json").write_text(
        json.dumps(search_data(rows), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (out / "covers").mkdir()
    for name in {r["cover"] for r in rows if r["cover"]} | set(HERO_COVERS):
        shutil.copy(ROOT / "assets/covers" / f"{name}.png", out / "covers")
    (out / ".nojekyll").touch()
    (out / MARKER).touch()
    return len(pages)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "_site")
    args = parser.parse_args(argv)
    print(f"wrote {build(args.out)} pages to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
