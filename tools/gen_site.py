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
from skill_labels import LABELS
from venue_lib import RECENT_SUBJECTS_RE, ROOT, h1_display_name, name_key

SITE = "https://brycewang-stanford.github.io/Awesome-Journal-Skills/"
# Proves to Google Search Console that the site is ours; public by design. Removing it ends access.
GOOGLE_VERIFICATION = "GO2lNykhbqaGRzkOxENS9Ixwv2vs41HMwSD4Jo9uvS4"
STATIC = Path(__file__).resolve().parent / "site"
STATSPAI = "https://github.com/brycewang-stanford/StatsPAI"
CLAUDE_CODE = "https://github.com/anthropics/claude-code"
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
# The same inside a section: a sentence that says which file to load.
AGENT_SENTENCE = re.compile(r"\.\./\.\./resources/")
# The section of a pack's README that says what sets the venue apart, and the one that says what it is.
APART = re.compile(r"\bWhy\b|What makes|distinct|\bmake \w+ (?:unlike|its own)"
                   r"|特色|为什么|为何|区别|差别|差异|不同|特殊|特点|特征|之所以")
ABOUT = re.compile(r"built around|What this is|[本期]刊定位|是什么|关于本刊|核心事实")
# Such a section closes by comparing the pack with other packs, which says nothing about the venue.
OTHER_PACKS = re.compile(r"(?<![^\s。])(?:Generic [\"“][^.|]*\.|通用的[\"“][^。|]*。)\s*")
# Values of the facts that have one plain translation; the rest is shown as the journal gives it.
FREQUENCY = {"月刊": "Monthly", "双月刊": "Bimonthly", "季刊": "Quarterly", "半月刊": "Semimonthly",
             "半年刊": "Semiannual", "年刊": "Annual"}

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
        "none": "没有找到这本刊或会议。", "none_help": "试试缩写或英文全名。不确定投哪本，可以用跨刊工具包选刊；想要的还没有，请告诉我们。",
        "elsewhere": "在“{k}”里没有找到，全部类型里有 {n} 个。", "show_all": "查看全部",
        "failed": "搜索暂时无法加载，请刷新页面，或查看[完整目录]({c})。",
        "none_match": "选刊工具包", "none_issue": "建议新增期刊", "found": "找到 {n} 个", "more": "再显示一些",
        "depth": "完整流程包", "breadth": "单页指南", "both": "单页指南，另有完整流程包",
        "depth_long": "完整流程包，{n} 个 skill", "breadth_long": "单页指南，1 个 skill",
        "install": "安装", "copy": "复制", "copied": "已复制",
        "add": "第一次用，先添加仓库", "install_note": "在 [Claude Code]({c}) 里依次运行，每次一条。",
        "bundle_note": "这份指南装在合集 {p} 里，同一合集的其他刊/会会一起装上。",
        "ask": "装好后这样问",
        "ask_depth": "用 {s} 看一下 paper.pdf：离 {v} 的发表标准还差什么，下一步该做什么？",
        "ask_breadth": "用 {s} 这个 skill 看一下 paper.pdf：适不适合投 {v}，还要改什么？",
        "ask_note": "把 paper.pdf 换成你的稿件文件名。",
        "external": "{v} 有完整流程包，放在单独的仓库 [{r}]({u}) 里，用这两条命令安装：",
        "skills": "包里有什么", "facts": "期刊资料", "facts_note": "", "apart": "这本刊看重什么", "apart_conference": "这个会议看重什么", "about": "简介",
        "fact": {"publisher": "主办/出版", "founded": "创刊", "issn": "ISSN", "frequency": "周期",
                 "standing": "收录/地位", "official": "官网", "checked": "核验日期"},
        "verify": "费用、篇幅和截止日期会变，投稿前请以官网为准。",
        "sources": "官网来源记录", "github": "在 GitHub 查看", "related": "常一起考虑的刊/会",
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
        "home": "首页", "by": "由 {a} 团队（{b}）维护", "guide_note": "以下内容为英文，与投稿语言一致；你可以用中文向 Claude 提问。",
        "start": "三步上手", "what": "Skill 是一份写给 AI 助手的投稿指南。装进 [Claude Code]({c}) 后，它会按目标期刊的要求帮你看稿、改稿。",
        "steps": ["搜到你的目标期刊", "复制安装命令，在 [Claude Code]({c}) 里运行", "把稿子交给它，问下一步该做什么"],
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
        "none": "No venue by that name.", "none_help": "Try the acronym or the full name. Not sure where to submit? The toolkit ranks venues for you. If yours is missing, tell us.",
        "elsewhere": "Nothing under “{k}”. {n} found in all types.", "show_all": "Show all",
        "failed": "Search could not load. Reload the page or use the [full catalog]({c}).",
        "none_match": "Journal-matching toolkit", "none_issue": "Suggest a venue", "found": "{n} found", "more": "Show more",
        "depth": "Full pack", "breadth": "One-page guide", "both": "One-page guide; full pack available",
        "depth_long": "Full pack, {n} skills", "breadth_long": "One-page guide, 1 skill",
        "install": "Install", "copy": "Copy", "copied": "Copied",
        "add": "First time only: add the repository", "install_note": "Run them in [Claude Code]({c}), one at a time.",
        "bundle_note": "This guide ships in the {p} bundle, so the other venues in that bundle are installed with it.",
        "ask": "Then ask",
        "ask_depth": "Use {s} on paper.pdf: how far is it from what {v} expects, and what should I do next?",
        "ask_breadth": "Use the {s} skill on paper.pdf: does it fit {v}, and what should I change?",
        "ask_note": "Replace paper.pdf with your own file.",
        "external": "{v} has a full pack in its own repository, [{r}]({u}). Install it with these two commands:",
        "skills": "What is in the pack", "facts": "Journal facts",
        "facts_note": "Some of these facts are in Chinese, as the journal publishes them.",
        "apart": "What {v} looks for", "apart_conference": "What {v} looks for", "about": "About",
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
        "what": "A skill is a set of instructions for an AI assistant. Install one in [Claude Code]({c}) and it reviews your draft against that journal's standards.",
        "steps": ["Find your target journal", "Copy the install command and run it in [Claude Code]({c})",
                  "Hand over your draft and ask what to do next"],
        "guide_note": "This guide is written in Chinese, the language the journal publishes in.",
        "missing_title": "Page not found", "missing": "It may have moved. Search for the journal from the home page.",
    },
}

esc = html.escape
HAN = re.compile(r"[一-鿿]")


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
    if href.startswith("venue:"):            # written by link_venues; every venue page is at j/<id>/
        return f"../{href[6:]}/"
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
    return {k: scalar(v.strip()) for k, v in fields.items()}, body


def scalar(value: str) -> str:
    """The text of a one-line YAML value."""
    if len(value) > 1 and value[0] == value[-1] == '"':
        return re.sub(r'\\(["\\])', r"\1", value[1:-1])
    if len(value) > 1 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def parts(body: str) -> list[tuple[str, str]]:
    """(H2 heading, text) for every section."""
    pieces = re.split(r"^## (.+)$", body, flags=re.M)
    return [(h.strip(), t) for h, t in zip(pieces[1::2], pieces[2::2])]


def for_people(text: str) -> str:
    """A section of a guide without the sentences that tell the agent which file to read.

    What a guide says about itself stays, since it often limits a claim ("unless a line cites
    Joule, these are ... not the journal's rules"); on the website it is a guide, not a skill.
    """
    out = []
    for block in re.split(r"\n(?=\s*(?:[-*+]|\d+[.)])\s|\s*\n)", text):
        if AGENT_SENTENCE.search(block) and "```" not in block:
            bullet, words = re.match(r"(\s*(?:(?:[-*+]|\d+[.)])\s+)?)(.*)", block, re.S).groups()
            kept = [s for s in re.split(r"(?<=[.!?])\s+|(?<=[。！？])", words) if not AGENT_SENTENCE.search(s)]
            block = bullet + " ".join(kept) if "".join(kept).strip() else ""
        out.append(block)
    text = re.sub(r"\s+\(no\s+profiles?(?:\s+(?:here|in\s+this\s+bundle))?\)", "", "\n".join(out))
    text = text.replace("Use this profile", "Choose this venue").replace("相近 profile 先比较", "先和相近的刊比较")
    text = re.sub(r"\b([Tt])his\s+skill\b", r"\1his guide", text)
    text = re.sub(r"\b([Tt])his\s+profile\b", r"\1his page", text)
    return re.sub(r"(?:本|这个|此)\s*(?:skill|profile)\s*", "本指南", text)


def venue_names(rows: list[dict]) -> dict[str, dict[str, dict]]:
    """Bundle -> skill name -> venue, for every guide, also one that a full pack has replaced.

    Two journals can share a name and a skill name: to the Chinese guides `journal-of-management`
    is 《管理学刊》, to the others Journal of Management. A bundle's own guides come first.
    """
    region = {str(Path(r["profile_path"]).parents[1]): r["region"] for r in rows if r["profile_path"]}
    guides: dict[str, dict[str, dict]] = {bundle: {} for bundle in region}
    for bundle, own in guides.items():
        by_name = {name_key(n): r for r in rows if r["region"] == region[bundle]
                   for n in [*r["aliases"].split(";"), r["display_name"], r["venue_id"]] if n}
        for guide in (ROOT / bundle).glob("*/SKILL.md"):
            name = name_key(h1_display_name(guide.read_text(encoding="utf-8"), ""))
            if name in by_name:
                own[guide.parent.name] = by_name[name]
    everywhere = {skill: r for own in guides.values() for skill, r in own.items()}
    everywhere.update({r["venue_id"]: r for r in rows})
    return {bundle: {**everywhere, **own} for bundle, own in guides.items()}


_SKILL = r"[a-z0-9]+(?:-[a-z0-9]+)*"
_QUOTED_SKILL = re.compile(rf"`({_SKILL})`(?:\s*[(（]([^()（）]{{2,60}})[)）])?")
_BARE_SKILLS = re.compile(r"(?<![\w./:-])[a-z0-9]+-[a-z0-9-]+(?:/[a-z0-9-]+)*(?![\w./-])")
_NAMED_TWICE = re.compile(r"(\[(《[^》]+》)\]\(venue:[^)]+\))\s?[(（](《[^》]+》)[)）]")


def link_venues(text: str, venues: dict[str, dict], here: str) -> str:
    """The guides name other venues by skill, ``the-bmj``: put the name, linked to its page."""
    def link(skill: str, given: str = "") -> str:
        row = venues.get(skill)
        if not row or row["venue_id"] == here:
            return ""
        same = given and name_key(given) in {name_key(n) for n in [row["display_name"], *row["aliases"].split(";")]}
        name = f"《{row['name_zh']}》" if row["name_zh"] else given if same else row["display_name"]
        return f"[{name}](venue:{row['venue_id']})" + (f" ({given})" if given and not same else "")
    text = _QUOTED_SKILL.sub(lambda m: link(m[1], m[2] or "") or m[0], text)
    if HAN.search(text):                 # the Chinese guides also write them bare: 转 a-b/c-d
        text = _BARE_SKILLS.sub(lambda m: "/".join(link(s) or s for s in m[0].split("/")), text)
        text = _NAMED_TWICE.sub(lambda m: m[1] if name_key(m[2]) == name_key(m[3]) else m[0], text)
    return text


def lead(text: str) -> str:
    """The opening paragraphs of a pack's README, without its badges, cover and links to other files."""
    blocks = re.split(r"\n\s*\n", re.split(r"^## ", text, maxsplit=1, flags=re.M)[0])
    said = [b for b in blocks if b.strip() and not re.match(r"\s*(#|<|---|>)", b)
            and re.sub(r"!?\[(?:[^\[\]]|\[[^\]]*\]\([^)]*\))*\]\([^)]*\)|English|简体中文|[\s·|*]", "", b)]
    return "\n\n".join(said[:3 if len(said) > 2 and said[1].rstrip().endswith((":", "：")) else 2])


def introduction(row: dict, lang: str) -> tuple[str, str, str]:
    """(file, heading, text) of what a full pack's README says about the venue."""
    english, own = (f"{row['pack_dir']}/README{suffix}.md" for suffix in ("", ".zh-CN" if lang == "zh" else ""))
    text = (ROOT / own).read_text(encoding="utf-8")
    apart = TEXT[lang]["apart_conference" if row["venue_type"] == "conference" else "apart"].format(v=short(row))
    for source in dict.fromkeys((own, english)):
        for h, x in parts((ROOT / source).read_text(encoding="utf-8")):
            # README.md is no substitute for a Chinese page, unless it is in Chinese as some Chinese journals' are.
            if APART.search(h) and (source == own or chinese(x)):
                return source, apart, OTHER_PACKS.sub("", x)
    return own, TEXT[lang]["about"], next((x for h, x in parts(text) if ABOUT.search(h)), "") or lead(text)


def guide_body(row: dict, lang: str, venues: dict[str, dict[str, dict]]) -> str:
    """What a venue page says about the venue, from the guide or the pack's README."""
    if row["coverage"] == "breadth":
        source = row["profile_path"]
        _, body = front_matter(ROOT / source)
        known = venues[str(Path(source).parents[1])]
        kept = [(h, for_people(link_venues(x, known, row["venue_id"]))) for h, x in parts(body) if h not in AGENT_ONLY]
    else:
        source, heading, text = introduction(row, lang)
        kept = [(heading, text), *recent_subjects(row, lang)]
    if lang == "en":
        kept = [(h, x if chinese(x) else x.replace("待核实", "待核实 (unverified)")) for h, x in kept]
    return "\n".join(f"<h2>{inline(h, source)}</h2>\n{markdown(x, source)}" for h, x in kept if x.strip())


def recent_subjects(row: dict, lang: str) -> list[tuple[str, str]]:
    """What the journal has lately printed, which a pack keeps in the skill that judges the topic."""
    for path in sorted((ROOT / row["pack_dir"] / "skills").glob("*/SKILL.md")):
        found = RECENT_SUBJECTS_RE.search(path.read_text(encoding="utf-8"))
        if found and chinese(found[0]) == (lang == "zh"):
            heading, _, text = found[0].partition("\n")
            return [(heading.removeprefix("## "), text)]
    return []


def chinese(text: str) -> bool:
    """Whether a text is written in Chinese, not only naming Chinese things."""
    return len(HAN.findall(text)) > len(re.findall(r"[A-Za-z]{2,}", text))


# ------------------------------------------------------------------- pages

def png_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()[16:24]
    return int.from_bytes(data[:4], "big"), int.from_bytes(data[4:], "big")


def initials(name: str) -> str:
    words = re.findall(r"[A-Za-z]+", name)
    return "".join(w[0] for w in words if w.lower() not in {"of", "the", "and", "for", "in", "on", "a"}).upper()


def short(row: dict) -> str:
    return f"《{row['name_zh']}》" if row["name_zh"] else row["acronym"] or row["display_name"]


def full_name(row: dict) -> str:
    """The name behind NeurIPS or NEJM, where the index has it; '' for a venue already spelled out."""
    if row["name_zh"] or len(row["display_name"].split()) > 2:
        return ""
    names = [a for a in row["aliases"].split(";") if len(a.split()) > 2 and not HAN.search(a)]
    name = max(names, key=len, default="")
    inside = re.fullmatch(re.escape(row["display_name"]) + r" \((.+)\)", name)      # PMLA (Publications of ...)
    return inside[1] if inside else name


def in_other_language(text: str, lang: str) -> str:
    """The ``lang`` attribute a piece of text needs on a page in ``lang``, or ''."""
    text = re.sub(r"\]\([^)]*\)", "", text)
    if chinese(text):
        return ' lang="zh-CN"' if lang == "en" else ""
    return ' lang="en"' if lang == "zh" and re.search(r"[A-Za-z]{2,} [A-Za-z]{2,}", text) else ""


def fact_text(key: str, value: str, lang: str) -> str:
    if key == "frequency":
        pairs = FREQUENCY.items() if lang == "en" else [(en, zh) for zh, en in FREQUENCY.items()]
        value = dict(pairs).get(value, value)
        issues = re.fullmatch(r"(\d+) issues ?/ ?year", value)
        return f"每年 {issues[1]} 期" if issues and lang == "zh" else value
    return re.sub(r"^(\d{4}) 年$", r"\1", value) if key == "founded" else value


def mark(row: dict) -> str:
    """A few characters that stand for the venue where a cover would be the size of a stamp."""
    return row["name_zh"][:4] or (row["acronym"] or initials(row["display_name"]) or row["display_name"])[:5]


def cover(row: dict, up: str, eager: bool = False, stamp: bool = False) -> str:
    """The cover image, or the short name set as a cover for a venue that has none."""
    if not row["cover"] and stamp:
        return f'<span class="cover blank" aria-hidden="true">{esc(mark(row))}</span>'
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
            f'<button type="button" data-done="{t["copied"]}" aria-label="{t["copy"]} {esc(text)}">{t["copy"]}</button></div>')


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
    chips = "".join(f'<label><input type="radio" name="kind" value="{k}" data-name="{t[k or "all"]}"{" checked" if not k else ""}>'
                    f'<span>{t[k or "all"]}</span></label>' for k in ("", "journal", "china", "conference"))
    topics = "".join(f'<li><a href="{up}{t["root"]}rules/{x}/">{esc(t["compare_short"][x])}</a></li>' for x in COMPARE)
    strings = {k: t[k] for k in ("depth", "breadth", "both", "found", "copy", "copied", "none", "elsewhere")}
    body = f"""<section class="hero">
<h1><b>{len(rows)}</b> <span>{esc(t['h1'])}</span></h1>
<p class="what">{inline(t['what'].format(c=CLAUDE_CODE))}</p>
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
<p id="failed" role="alert" hidden>{inline(t['failed'].format(c=REPO + '/blob/main/CATALOG.md'))}</p>
<div id="elsewhere" hidden><p></p><button type="button">{t['show_all']}</button></div>
<div id="none" hidden><h2>{t['none']}</h2><p>{t['none_help']}</p>
<p><a href="{REPO}/tree/main/Research-Toolkit-Skills">{t['none_match']}</a> · <a href="{REPO}/issues/new/choose">{t['none_issue']}</a></p></div>
</section>
<section id="browse"><h2>{t['browse']}</h2><ul class="sections">{''.join(cards)}</ul>
<h2>{t['compare']}</h2><ul class="compare">{topics}</ul>
<h2>{t['start']}</h2><ol class="steps">{''.join(f'<li>{inline(s.format(c=CLAUDE_CODE))}</li>' for s in t['steps'])}</ol></section>"""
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
    if lang == "zh":
        ask = ask.replace(" 《", "《").replace("》 ", "》")
    spelled = full_name(row)
    section = SECTIONS[row["section"]][lang == "en"]

    form = t["depth_long"].format(n=len(skills)) if full else t["breadth_long"]
    body = [f'<div class="head">{cover(row, up, eager=True)}<div><h1>{esc(name)}</h1><p class="lead">'
            + (f'<span lang="en">{esc(spelled)}</span> · ' if spelled else "") + f"{form}</p>",
            f'<p{in_other_language(fact["summary"], lang)}>{inline(fact["summary"])}</p>' if fact else "",
            f'<p class="links"><a href="{REPO}/tree/main/{where}">{t["github"]}</a>'
            + (f' <a href="{REPO}/blob/main/{row["source_map"]}">{t["sources"]}</a>' if row["source_map"] else "")
            + (f' <a href="#rules">{t["rules"]}</a>' if rules else "") + "</p></div></div>",
            f'<section class="install"><h2>{t["install"]}</h2><p>{t["add"]}</p>{copyable(ADD, t)}',
            f'<p>{inline(t["install_note"].format(c=CLAUDE_CODE))}',
            "" if full else " " + esc(t["bundle_note"]).format(p=f"<code>{row['plugin']}</code>"),
            f'</p>{copyable("/plugin install " + row["plugin"], t)}{copyable("/reload-plugins", t)}'
            f'<h2>{t["ask"]}</h2>{copyable(ask, t)}<p>{t["ask_note"]}</p>']
    if row["venue_id"] in EXTERNAL_PACKS:
        repo, url = EXTERNAL_PACKS[row["venue_id"]]
        body.append(f'<h2>{t["depth"]}</h2><p>{inline(t["external"].format(v=short(row), r=repo, u=url))}</p>'
                    f'{copyable("/plugin marketplace add " + url, t)}{copyable("/plugin install " + repo.lower(), t)}')
    body.append("</section>")
    if rules:
        edition = t["rules_edition"].format(e=rules.venue) if re.search(r"\d", rules.venue) else ""
        body.append(f'<section class="rules" id="rules"><h2>{t["rules"]}</h2>'
                    f'<p class="count">{esc(edition + t["rules_note"].format(d=rules.checked))}</p>{rules.table()}'
                    f'<p class="links">{t["compare_link"]}{RULE_TEXT[lang]["colon"]}'
                    + " ".join(f'<a href="{up}{t["root"]}rules/{x}/">{esc(t["compare_short"][x])}</a>' for x in COMPARE)
                    + "</p></section>")
    if fact:
        given = {k: fact_text(k, fact[k], lang) for k in t["fact"] if fact.get(k)}
        cells = "".join(f"<div><dt>{t['fact'][k]}</dt><dd{in_other_language(v, lang)}>{inline(v)}</dd></div>"
                        for k, v in given.items())
        note = f"<p{in_other_language(fact['note'], lang)}>{inline(fact['note'])}</p>" if fact.get("note") else ""
        foreign = any("zh" in in_other_language(v, lang) for v in given.values())
        said = f'<p class="count">{t["facts_note"]}</p>' if foreign else ""
        body.append(f'<section><h2>{t["facts"]}</h2>{said}<dl>{cells}</dl>{note}</section>')
    if skills:
        prefix = row["skill"].removesuffix("workflow")
        listed = "".join(
            f"<div><dt><code>{esc(s['name'])}</code></dt><dd><details>"
            f"<summary>{esc(LABELS[s['name'].removeprefix(prefix)][lang == 'en'])}</summary>"
            f"<p{in_other_language(s['description'], lang)}>{inline(s['description'])}</p></details></dd></div>"
            for s in (front_matter(p)[0] for p in skills))
        body.append(f'<section class="skills"><h2>{t["skills"]}</h2><dl>{listed}</dl></section>')
    if content:
        written = "zh" if chinese(content) else "en"
        note = f'<p class="count" lang="{t["lang"]}">{t["guide_note"]}</p>' if written != lang else ""
        body.append(f'<article lang="{TEXT[written]["lang"]}">{note}{content}</article>')
    if related:
        body.append(f'<section><h2>{t["related"]}</h2><ul class="grid">'
                    + "".join(venue_item(by_id[v], lang, up) for v in related) + "</ul></section>")
    if spelled:
        name = f"{name} ({spelled})"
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
        names = [r["display_name"], r["acronym"], r["name_zh"], *r["aliases"].split(";"), prefix, label(r)]
        names += [n.replace("Artificial Intelligence", "AI") for n in names]
        if r["name_zh"]:                 # the only English name the index has for most Chinese journals
            names.append(r["venue_id"].removesuffix("-cn").replace("-", " "))
        letters = initials(r["display_name"]).lower()
        full = 1 if r["coverage"] == "depth" else 2 if r["venue_id"] in EXTERNAL_PACKS else 0
        out.append([r["venue_id"], label(r), sorted({n.lower() for n in names if n}), kind(r),
                    full, int(r["tier"] != "field"), r["plugin"],
                    r["cover"], mark(r), " ".join(SECTIONS[r["section"]][:2]),
                    # of three letters or more: "AI" is a field before it is AER Insights
                    letters if len(letters) > 2 else ""])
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
    names = venue_names(rows)
    recorded, statements = load_rules(), load_chinese()
    for lang, t in TEXT.items():
        rules = {r["venue_id"]: Rules(recorded[Path(r["pack_dir"]).name], lang, statements)
                 for r in rows if r["coverage"] == "depth" and Path(r["pack_dir"]).name in recorded}
        pages.update({f"{t['root']}rules/{x}/": compare_page(x, rows, lang, rules) for x in COMPARE})
        pages[t["root"]] = home(rows, lang)
        pages.update({f"{t['root']}s/{s}/": section_page(s, rows, lang) for s in SECTIONS})
        pages.update({f"{t['root']}j/{v}/": venue_page(r, lang, by_id, near.get(v, []), guide_body(r, lang, names), rules.get(v))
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
