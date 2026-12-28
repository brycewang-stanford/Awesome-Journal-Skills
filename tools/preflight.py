#!/usr/bin/env python3
"""Pre-submission preflight: deterministic mechanical checks on a real manuscript.

Stage 0 of the submission-readiness pipeline
(``shared-resources/submission-readiness/README.md``). It reads the *author's* manuscript
— ``.tex``, ``.md``, ``.docx``, ``.pdf`` or ``.txt`` — and checks it against the target
venue's hard rules, compiled from each pack's ``official-source-map.md`` into
``venue-rules.json`` by ``tools/venue_rules.py``. Every finding carries a location and
the pack skill that owns the fix.

What it checks (check IDs are stable; the benchmark and the skills cite them):

    LEN-ABSTRACT  LEN-WORDS  LEN-PAGES  LEN-TITLE  LEN-EXHIBITS  LEN-REFS  LEN-APPENDIX
    KW-COUNT  ABS-STRUCTURE
    ANON-AUTHOR  ANON-SELFCITE  ANON-ACK  ANON-URL  ANON-META      (blind review only)
    STMT-MISSING                                                   (venue-required statements)
    REF-MISSING  REF-UNCITED  REF-UNRESOLVED (--online)
    EXH-UNREFERENCED  EXH-NUMBERING  EXH-SE-NOTE  EXH-STARS
    NUM-MISMATCH  LEFTOVER-MARKER  LEFTOVER-TRACKED

What it does NOT do: judge contribution, identification, or prose. Those are stages 1-3
(the readiness scorecard and the simulated referee panel), which read this report first.
It never reports PASS for a rule it could not test: unknown venue rules, files it could not
find and citation styles it cannot read are listed under "not checked", never silently passed.

A FAIL needs a rule that applies to every paper and clear evidence in the file. A limit the
venue calls a guideline, or that holds for one submission track only, gives a FLAG. A statement
the venue takes on a separate form, or only from some papers, gives an INFO.

``--venue`` takes a full name, acronym or alias. A partial name is refused, with the venues it
might mean, because the wrong journal's limits are worse than none.

    python3 tools/preflight.py paper.tex --venue "Journal of Finance"
    python3 tools/preflight.py paper.pdf --venue icml --json > preflight.json
    python3 tools/preflight.py paper.md --venue jama --online   # + Crossref reference check
    python3 tools/preflight.py --list-venues

Exit status: 0 = GO or CONDITIONAL GO (no FAIL), 1 = NO-GO (at least one FAIL),
2 = usage or input error, including a file with no readable text (a scan). Stdlib
only; ``pdftotext``/``pdfinfo`` (poppler) are used for PDFs when present.
"""
from __future__ import annotations

import argparse
import html
from bisect import bisect_left
from collections import Counter
import json
import re
import shutil
import subprocess
import sys
import unicodedata
import urllib.parse
import urllib.request
import zipfile
import zlib
from dataclasses import asdict, dataclass, field, replace
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
RULES_CANDIDATES = (
    HERE / "venue-rules.json",                                                  # vendored copy
    HERE.parent / "shared-resources" / "submission-readiness" / "venue-rules.json",  # repo
)

# ----------------------------------------------------------------------------- model


@dataclass
class Line:
    no: int            # 1-based line (tex/md/txt), paragraph (docx) or page (pdf)
    text: str          # plain text
    heading: int = 0   # heading level, 0 for body text
    kind: str = "text"  # text | table | caption | ref | front | float | math | note
    lead: str = ""     # bold/italic label that opens the paragraph ("**Funding.** …")
    marks: list[tuple[int, int]] = field(default_factory=list)  # (offset in text, line no) of joined source lines
    prose: str = ""    # text with each formula reduced to one word (tex); see ``words``
    end: int = 0       # page a pdf paragraph ends on, when it differs from ``no``
    where: str = ""    # location that has no line number ("footnote", "page header")
    cells: list[str] = field(default_factory=list)  # a table row, cell by cell (md, docx, tex)

    def at(self, pos: int) -> int:
        """Source line of the character at ``pos``; paragraphs join several source lines."""
        no = self.no
        for off, n in self.marks:
            if off > pos:
                break
            no = n
        return no

    @property
    def words(self) -> str:
        """What a word count and a placeholder scan should see: the text without formulas."""
        return self.prose or self.text


@dataclass
class Doc:
    path: Path
    fmt: str
    title: str = ""
    front: str = ""            # author/affiliation block
    lines: list[Line] = field(default_factory=list)
    cite_keys: list[tuple[str, int]] = field(default_factory=list)   # tex \cite keys
    bib_keys: dict[str, int] = field(default_factory=dict)           # tex \bibitem / .bib
    bib_text: dict[str, str] = field(default_factory=dict)           # tex: key -> entry text of an external bibliography
    labels: dict[str, int] = field(default_factory=dict)             # tex \label
    refs: list[tuple[str, int]] = field(default_factory=list)        # tex \ref targets
    ref_ranges: list[tuple[str, str]] = field(default_factory=list)  # tex \ref{a}--\ref{b}
    tex_tables: list[dict] = field(default_factory=list)             # {label, labels, text, line, kind}
    comments: list[tuple[str, int]] = field(default_factory=list)    # tex comments / docx comments
    tracked: int = 0
    reformatted: int = 0       # docx: tracked formatting changes
    pages: int | None = None
    ref_start_page: int | None = None
    metadata: dict = field(default_factory=dict)
    loc_unit: str = "line"
    nocite_all: bool = False
    source: str = ""           # tex source with \input expanded and comments removed
    missing_inputs: list[str] = field(default_factory=list)          # tex \input not found
    unread_bibs: list[str] = field(default_factory=list)             # tex .bib files not found
    unread_labels: list[str] = field(default_factory=list)           # tex \externaldocument not found
    origins: list[tuple[str, int]] = field(default_factory=list)     # tex: expanded line -> (file, line)
    hides_authors: str = ""    # tex: the class/style option that removes author names from the PDF
    hidden_acks: set[int] = field(default_factory=set)               # tex: lines of an acknowledgment that style leaves out
    unsettled_front: bool = False    # tex: the author block stands in an \\if… branch that could not be settled
    abstract_guessed: bool = False  # pdf: no "Abstract" heading; the text before the introduction was read as the abstract
    appendix_series: int = 0   # tex: line where exhibits start to be numbered A1, B1, …
    images: int = 0            # md images whose caption carries no number
    super_cites: list[tuple[int, int]] = field(default_factory=list)  # docx superscript citation numbers
    links: list[tuple[str, int, str]] = field(default_factory=list)  # link targets: (url, location, context)
    annotations: list[str] = field(default_factory=list)             # pdf comments
    unread: list[str] = field(default_factory=list)                  # anything else the reader could not see


@dataclass
class Finding:
    check: str
    severity: str       # FAIL | FLAG | INFO
    message: str
    where: str = ""
    owner: str = ""
    statement: str = ""


OWNER = {
    "LEN": "*-submission (move material to the appendix/supplement per *-internet-appendix or *-supplementary)",
    "KW": "*-submission",
    "ABS": "*-writing-style + *-submission",
    "ANON": "*-submission (anonymization)",
    "STMT": "*-submission (required statements)",
    "REF": "*-literature-positioning + *-submission",
    "EXH": "*-tables-figures",
    "NUM": "*-writing-style + *-tables-figures",
    "LEFTOVER": "*-submission",
}


def owner_of(check: str) -> str:
    return OWNER.get(check.split("-")[0], "*-submission")


# ----------------------------------------------------------------------------- text utils

CJK = re.compile(r"[\u3400-\u9fff\uf900-\ufaff]")
WORD = re.compile(r"[A-Za-z0-9]+(?:[-'’.][A-Za-z0-9]+)*")
# \w and \b take Chinese characters for letters, but "提高了15.8%" and "此处TODO补充" are typed without
# a space: a word character here is one that is not Chinese.
_W = r"[^\W\u3400-\u9fff\uf900-\ufaff]"
_HAN = r"[\u4e00-\u9fff]"
# What a Chinese input method types for ASCII: "［１４．３％］" is "[14.3%]". One character for one, so offsets hold.
_WIDE = {c: c - 0xFEE0 for c in (*range(0xFF10, 0xFF1A), *range(0xFF21, 0xFF3B), *range(0xFF41, 0xFF5B),
                                 *map(ord, "％［］＠＋＝＜＞－＊"))} | {ord("〔"): "[", ord("〕"): "]"}


def fold_wide(text: str) -> str:
    """Full-width letters, digits, square brackets and signs as ASCII. "，", "：" and "（）" stay: they tell Chinese text."""
    return re.sub(r"(?<=\d)．(?=\d)", ".", text.translate(_WIDE))


def is_cjk(text: str) -> bool:
    cjk = len(CJK.findall(text))
    return cjk > 0.3 * max(1, cjk + len(WORD.findall(text)))


def count_words(text: str) -> int:
    return len(WORD.findall(text))


def count_spaced(text: str) -> int:
    """Words as a word processor counts them: "30–40%" is one, and so is "Roll's" when its name is
    a citation command. A FAIL needs a text that is too long under both counts."""
    return sum(1 for t in text.split() if re.search(r"[^\W_]", t) and not re.fullmatch(r"['’]s\W*", t))


def count_chars(text: str) -> int:
    """Chinese venues state length in 字: count CJK characters plus Latin words."""
    return len(CJK.findall(text)) + len(WORD.findall(text))


def norm_name(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z\u3400-\u9fff]", "", s.lower())


def read_text(path: Path, doc: Doc | None = None) -> str:
    """Decode a text file. UTF-8 (with or without a BOM) first; a file that is not UTF-8 is
    read as GB18030 when its high bytes come in runs, as Chinese text does, and as
    Windows-1252 otherwise. Decoding to replacement characters would make every length and
    content rule pass on an empty paper."""
    raw = path.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", "replace")
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        pass
    high = sum(1 for b in raw if b >= 0x80)
    paired = sum(len(m.group(0)) for m in re.finditer(rb"[\x80-\xff]{2,}", raw))
    enc = "gb18030" if paired > 0.8 * high else "cp1252"
    try:
        text = raw.decode(enc)
    except UnicodeDecodeError:
        text = raw.decode(enc, "replace")
    if doc is not None:
        doc.unread.append(f"{path.name} is not UTF-8; it was read as {enc.upper()} — save it as UTF-8 and rerun if "
                          "the counts look wrong")
    return text


def heading_core(text: str) -> str:
    t = text.strip().strip("*#").strip()
    t = re.sub(rf"(?<={_HAN})\s+(?={_HAN})", "", t)  # "参 考 文 献"
    t = re.sub(r"^(?:\d+(?:\.\d+)*[.)．、]?|[IVXLC]+\.|[A-Z](?:\.\d+)+\.?(?=\s)|[A-Z]\.|[一二三四五六七八九十]+、|（[一二三四五六七八九十]+）)\s*", "", t)
    t = re.sub(r"^[\[【]([^\]】]{1,12})[\]】]$", r"\1", t)  # "[摘要]", "【参考文献】"
    return t.strip().rstrip(".:：。").strip()


_CN_NUM = "一二三四五六七八九十"


def numbered_headings(rows: list[str]) -> dict[int, tuple[int, str, int]]:
    """Section headings a Chinese manuscript types as plain lines: "二、理论分析", "2 研究方法", "2.1 样本选择".
    Returns {row: (level, text, row the title stands on)}; pdftotext may put the number on a row of its own.
    A numbered line alone proves nothing (list item, table row, "16 人因数据…"), so the numbers must run in
    order through the file, and two that follow each other at once are a list. "1. 加强监管" is a list item
    unless the first one is the introduction."""
    text = [r.strip() for r in rows]
    full = [k for k, r in enumerate(text) if r]
    found: list[tuple[int, int, int, tuple[int, ...], str, str]] = []  # place among the full rows, row, title row, number, mark, title
    for p, k in enumerate(full):
        m = re.match(rf"([{_CN_NUM}]{{1,3}})(、)\s*(\S.*)$|(\d{{1,2}}(?:\.\d{{1,2}}){{0,3}})(?:([.．、])\s*|(?=\s|$)\s*)(.*)$", text[k])
        if not m:
            continue
        at, title = k, (m.group(3) or m.group(6) or "").strip()
        if not title and p + 1 < len(full) and full[p + 1] - k <= 3 and "\f" not in rows[full[p + 1]]:
            at, title = full[p + 1], text[full[p + 1]]
        if not re.match(_HAN, title) or len(title) > 40 or re.search(r"[。；;=]|[，,：:、.]$", title):
            continue
        if m.group(4) and (re.match(r"[年月日个种卷期页岁次倍]", title) or re.search(r"[，,]", title) or KW_LINE.match(title)):
            continue
        if m.group(1):
            tens, _, ones = m.group(1).rpartition("十")
            value = lambda s: _CN_NUM.index(s) + 1 if s and s in _CN_NUM else 0
            no: tuple[int, ...] = ((value(tens) or 1) * 10 + value(ones) if "十" in m.group(1) else value(m.group(1)),)
        else:
            no = tuple(int(x) for x in m.group(4).split("."))
        found.append((p, k, at, no, "一" if m.group(1) else m.group(5) or "", title))
    out: dict[int, tuple[int, str, int]] = {}
    for style in ("一", "1"):
        run = [f for f in found if (f[4] == "一") == (style == "一")]
        first = next((f for f in run if f[3] in {(0,), (1,)} and is_intro_h(f[5])), None)
        got: dict[int, tuple[int, str, int]] = {}
        last: tuple[int, ...] = ()
        for n, (p, k, at, no, mark, title) in enumerate(run):
            if style == "1" and mark and not first:
                continue
            # items of a list stand row by row, or one row apart where their text wraps ("引言" and one paragraph are no such item)
            pairs = [(run[j], run[j + 1]) for j in (n - 1, n) if 0 <= j < len(run) - 1]
            near = [1 for a, b in pairs if len(a[3]) == len(b[3]) and a[3][:-1] == b[3][:-1]
                    and b[0] - a[0] - (a[1] != a[2]) <= (2 if len(a[5]) > 20 else 1)]
            if near or len(no) == 1 and (no[0] - last[0] not in {1, 2} if last else no[0] > 2):
                continue
            if len(no) > 1 and (not last or no[0] - last[0] not in {0, 1} or no <= last):
                continue
            last = no
            got[k] = (min(len(no), 3), f"{text[k]} {title}" if at != k else text[k], at)
        if len(got) > 1:
            out.update(got)
    return out


def is_abstract_h(h: str) -> bool:
    return bool(re.fullmatch(r"(abstract|summary|(?:内容|中文|论文)?(?:摘要|提要))", heading_core(h), re.I))


def is_refs_h(h: str) -> bool:
    return bool(re.fullmatch(r"(?:(?:online|internet|web|supplementary|supplemental|additional|appendix)\s+){0,3}(references?(?:\s+(?:and\s+notes|cited|list))?|bibliography|works cited|literature cited|(?:(?:主要|中文|外文|英文)?参考(?:文献|书目|资料)|引用文献)(?:\s*[（(]?\s*references?\s*[)）]?)?)",
                             heading_core(h), re.I))


# "Supplementary Material" ends the main text; "The Supplemental Nutrition Assistance Program" does not.
SUPPLEMENT_H = (r"supplement(?:ary|al)?\s+(?:online\s+)?(?:materials?|information|appendi(?:x|ces)|data|text|results|"
                r"tables?|figures?|methods?|notes?|files?|contents?|analys[ei]s|proofs?)\b|^supplements?$|"
                r"^supplementary$|supporting information|补充材料")


def is_appendix_h(h: str) -> bool:
    return bool(re.search(rf"\bappendix\b|\bappendices\b|附录|{SUPPLEMENT_H}", heading_core(h), re.I))


def is_online_appendix_h(h: str) -> bool:
    """An appendix that is published separately, which page limits often leave out."""
    return bool(re.search(rf"\b(?:online|internet|web|electronic)\s+(?:\w+\s+)?appendi(?:x|ces)\b|网络附录|在线附录|{SUPPLEMENT_H}",
                          heading_core(h), re.I))


def is_intro_h(h: str) -> bool:
    return bool(re.search(r"introduction|引言|导论|问题的?提出|^绪论|^前言$", heading_core(h), re.I))


# "Abstract. We study …", "摘要：本文…", "[摘要] 本文…", "内容摘要：…", "Abstract—We study …"
RUNIN_ABSTRACT = re.compile(
    r"^\s*(?:(abstract|summary)\s*[.:：—–]\s*|[\[【]?\s*((?:内容|中文|论文)?\s*(?:摘\s*要|提\s*要))\s*(?:[\]】]\s*[:：]?|[:：])\s*)(?=\S)", re.I)


def runin_abstract(text: str, lead: str = "") -> str | None:
    """The abstract's text when its label opens the paragraph, else None. ``lead`` is a
    bold label, which needs no punctuation ("**Abstract** We study …")."""
    m = RUNIN_ABSTRACT.match(text)
    if not m and (len(text) > 25 or re.match(r"\s*摘\s+要\s+\S{6}", text)):  # "摘　要　本文…": the label is set apart by its type alone
        m = re.match(rf"\s*摘\s*要\s+(?={_HAN})", text)
    if m:
        return text[m.end():]
    if lead and is_abstract_h(lead) and len(text) > len(lead) + 20:
        return text[len(lead):].lstrip(" .:：—–")
    return None


def close_abstract(doc: Doc, runin: bool = False) -> None:
    """End the abstract where its text ends when no heading follows it: after the
    Keywords/JEL lines, at the first page break (pdf), or after one paragraph when the label
    was run in. Without this an introduction that has no heading is counted as abstract."""
    lines = doc.lines
    a = next((k for k, ln in enumerate(lines) if ln.heading and is_abstract_h(ln.text)), None)
    if a is None:
        return
    stop = next((k for k in range(a + 1, len(lines)) if lines[k].heading), len(lines))
    span = [k for k in range(a + 1, stop) if lines[k].kind in {"text", "math"}]
    cut = None
    seen_text = False
    for k in span:
        ln = lines[k]
        if KW_LINE.match(ln.text) or JEL_LINE.match(ln.text):
            if seen_text:
                cut = k + 1
        elif cut is not None:
            break
        else:
            seen_text = True
    if cut is None:
        intro_next = stop < len(lines) and (is_intro_h(lines[stop].text) or lines[stop].heading > 1
                                            or bool(re.match(r"1\b", lines[stop].text)))
        text = [k for k in span if not FOOTNOTE_LEAD.match(lines[k].text)]
        if runin and not intro_next and len(text) > 1:
            k = 1
            while k < len(text) and ABSTRACT_LABEL.match(lines[text[k]].text):
                k += 1
            cut = text[k - 1] + 1
        elif doc.fmt == "pdf" and not intro_next:
            cut = next((k for k in text if lines[k].no > lines[a].no and k > text[0]
                        and re.search(r"[.!?。]$", lines[k - 1].text)), None)
    if cut is not None and any(lines[k].kind == "text" for k in range(cut, stop)):
        lines.insert(cut, Line(lines[cut].no, "", heading=9))


def _nest_abstract(doc: Doc) -> None:
    """"Abstract", "Background", "Methods" … at one heading level: the parts of a structured
    abstract, not sections of the paper. They run until a heading that is no such label, or a label
    that comes a second time. Left alone when they hold more than an abstract can."""
    lines = doc.lines
    a = next((k for k, ln in enumerate(lines) if ln.heading and is_abstract_h(ln.text)), None)
    if a is None or a + 1 >= len(lines) or not 0 < lines[a + 1].heading <= lines[a].heading:
        return
    seen: list[str] = []
    parts, k = [], a + 1
    while k < len(lines):
        if lines[k].heading:
            core = heading_core(lines[k].text).lower()
            if not ABSTRACT_PART.fullmatch(core) or core in seen:
                break
            seen.append(core)
            parts.append(lines[k])
        k += 1
    if len(parts) > 1 and sum(count_words(ln.text) for ln in lines[a:k]) <= 1000:
        for ln in parts:
            ln.heading = lines[a].heading + 1


# ----------------------------------------------------------------------------- loaders

def load(path: Path, bib: Path | None) -> Doc:
    suffix = path.suffix.lower()
    if suffix == ".tex":
        return load_tex(path, bib)
    if suffix in {".md", ".markdown"}:
        return load_md(path)
    if suffix == ".docx":
        return load_docx(path)
    if suffix == ".pdf":
        return load_pdf(path)
    if suffix in {".txt", ".text"}:
        probe = Doc(path=path, fmt="txt")
        doc = load_plain(path, read_text(path, probe), "txt")
        doc.unread += probe.unread
        return doc
    raise SystemExit(f"preflight: unsupported format {suffix} (use .tex .md .docx .pdf .txt)")


# A paragraph is read from several source lines. Each line gets a private-use character that
# survives the markup stripping, so a finding can still name the line it is on.
_MARK = 0xE000


def _join(rows: list[tuple[int, str]], plain) -> tuple[str, list[tuple[int, int]]]:
    """Join source rows into one paragraph, strip its markup with ``plain``, and return the
    text with (offset, line number) marks."""
    if len(rows) == 1:
        return plain(rows[0][1]), []
    rows = rows[:6000]
    text = plain(" ".join(chr(_MARK + k) + row for k, (_, row) in enumerate(rows)))
    out: list[str] = []
    marks: list[tuple[int, int]] = []
    wrapped = False
    hidden = 0
    for ch in text:
        k = ord(ch) - _MARK
        if 0 <= k < 6400:
            marks.append((len(out) - hidden, rows[k][0]))
            wrapped = True
        elif ch in "\x0e\x0f\x11":  # formula delimiters, removed after this step
            out.append(ch)
            hidden += 1
        elif ch.isspace():
            if out and out[-1] != " ":
                out.append(" ")
                if marks and marks[-1][0] == len(out) - hidden - 1:
                    marks[-1] = (len(out) - hidden, marks[-1][1])
        else:
            if wrapped and len(out) > 1 and out[-1] == " " and CJK.match(out[-2]) and CJK.match(ch):
                out.pop()  # Chinese text wraps without a space
                marks[-1] = (len(out) - hidden, marks[-1][1])
            wrapped = False
            out.append(ch)
    return "".join(out).rstrip(), marks


def _md_inline(text: str) -> str:
    text = re.sub(r"</?(?:figure|figcaption|img|p|div|span|strong|em|br)\b[^<>]{0,500}>", " ", text)
    # pandoc escapes what Markdown might read: "\[3--5\]", "1\. Smith"
    text = re.sub(r"\\\[(\d[\d\s,;–-]{0,80})\\\]", lambda m: f"[{m.group(1).replace('--', '–')}]", text)
    text = re.sub(r"^(\s*\d{1,3})\\\.(?=\s)", r"\1.", re.sub(r"(?<=\d)--(?=\d)", "–", text))
    text = re.sub(r"!\[([^\]]{0,3000})\]\([^)]*\)(?:\{[^{}]*\})?", r" \1 ", text)
    text = re.sub(r"\[([^\]]{1,1000})\]\((https?://[^)]+)\)", r"\1 \2", text)
    text = re.sub(r"<!--.*?-->", " ", text)
    text = re.sub(r"[*_`]{1,3}", "", text)
    return text


def _blank(text: str) -> str:
    """Same number of lines, no content."""
    return "\n" * text.count("\n")


def _yaml_front(raw: str) -> tuple[dict[str, tuple[int, list[str]]], int]:
    """The subset of YAML that pandoc, R Markdown and Quarto headers use: top-level keys with
    scalar, block or list values. Returns {key: (line, value lines)} and the header's length."""
    m = re.match(r"---[ \t]*\n(.*?)\n(?:---|\.\.\.)[ \t]*(?:\n|$)", raw, re.S)
    if not m or not re.search(r"^[A-Za-z][\w-]*\s*:", m.group(1), re.M):
        return {}, 0
    out: dict[str, tuple[int, list[str]]] = {}
    key = ""
    for i, line in enumerate(m.group(1).split("\n"), 2):
        km = re.match(r"([A-Za-z][\w-]*)\s*:(?:\s+(.*)|\s*)$", line)
        if km:
            key = km.group(1).lower()
            val = (km.group(2) or "").strip()
            out[key] = (i, [] if re.fullmatch(r"[|>][+-]?\d?", val) or not val else [val])
        elif key and line.strip():
            out[key][1].append(line.strip())
        elif key and out[key][1]:
            out[key][1].append("")
    return out, m.group(0).count("\n")


def _yaml_values(rows: list[str]) -> list[str]:
    vals = []
    for r in rows:
        r = re.sub(r"^-\s*", "", r)
        r = re.sub(r"^[A-Za-z][\w-]*\s*:\s*", "", r).strip()
        parts = r[1:-1].split(",") if r.startswith("[") and r.endswith("]") else [r]
        vals += [p.strip().strip("\"'").strip() for p in parts]
    return [v for v in vals if v]


LIST_ITEM = re.compile(r"^\s{0,8}(?:[-*+]|\d{1,3}[.)])\s+")
BOLD_LEAD = re.compile(r"^\s*(?:[-*+]\s+)?(\*\*|__|\*|_)(?=[^\s*_])(.+?)(?<=[^\s*_])\1")


def load_md(path: Path) -> Doc:
    doc = Doc(path=path, fmt="md")
    raw = fold_wide(unicodedata.normalize("NFC", read_text(path, doc))).replace("\r\n", "\n").replace("\u00ad", "")
    doc.tracked = len(re.findall(r"\{\+\+.*?\+\+\}|\{--.*?--\}|\{~~.*?~~\}", raw, re.S))
    doc.comments = [(m.group(0)[:80], raw[: m.start()].count("\n") + 1)
                    for m in re.finditer(r"\{>>.*?<<\}", raw, re.S)]
    front: list[str] = []
    seen_title = in_front = runin = False
    meta, skip = _yaml_front(raw)
    raw = re.sub(r"<!--.*?-->", lambda m: _blank(m.group(0)) or " ", raw, flags=re.S)
    if meta:
        def val(key: str) -> str:
            return " ".join(_yaml_values(meta[key][1])) if key in meta else ""
        doc.title = _md_inline(val("title") + (": " + val("subtitle") if val("subtitle") else "")).strip()
        seen_title = bool(doc.title)
        front = [_md_inline(v) for k in ("author", "authors", "institute", "affiliation", "affiliations")
                 if k in meta for v in _yaml_values(meta[k][1])]
        doc.lines += [Line(meta.get("author", (1, []))[0], v, kind="front") for v in front]
        for key, label in (("keywords", "Keywords"), ("jel", "JEL"), ("thanks", "Acknowledgments")):
            if val(key):
                doc.lines.append(Line(meta[key][0], f"{label}: " + "; ".join(_yaml_values(meta[key][1])), kind="front"))
        if "abstract" in meta and meta["abstract"][1]:
            no, rows = meta["abstract"]
            doc.lines.append(Line(no, "Abstract", heading=1))
            # "# Background" inside the block: a heading of the abstract, not of the paper
            text = re.sub(r"^#{1,6}\s+(.*?)(?:\s*\{[^{}]*\})?\s*$", r"\n\n# \1\n\n", "\n".join(r.strip("\"'") for r in rows), flags=re.M)
            for para in re.split(r"\n\s*\n", text.strip()):
                head = para.strip().startswith("# ")
                doc.lines.append(Line(no, _md_inline(" ".join(para.split())).lstrip("# " if head else ""), heading=2 if head else 0))
            doc.lines.append(Line(no, "", heading=9))

    buf: list[tuple[int, str]] = []

    def in_refs() -> bool:
        return is_refs_h_current(doc)

    def flush() -> None:
        nonlocal buf, in_front, runin
        rows, buf = buf, []
        if not rows:
            return
        text, marks = _join(rows, lambda s: _md_inline(s).strip())
        if not text:
            return
        first = rows[0][1]
        lm = BOLD_LEAD.match(first if len(rows) == 1 else " ".join(r for _, r in rows))
        lead = _md_inline(lm.group(2)).strip() if lm else ""
        no = rows[0][0]
        if not any(ln.heading and is_abstract_h(ln.text) for ln in doc.lines) \
                and not any(ln.heading and ln.heading != 9 for ln in doc.lines):
            if (lead or CJK.search(text)) and is_abstract_h(text):  # "**Abstract**" on a line of its own
                doc.lines.append(Line(no, text, heading=1))
                in_front = False
                return
            rest = runin_abstract(text, lead)
            if rest is not None:
                doc.lines += [Line(no, "Abstract", heading=1), Line(no, rest)]
                in_front, runin = False, True
                return
        if len(rows) == 1 and is_refs_h(text) and (lead or CJK.search(text)):  # "**参考文献**", "[参考文献]"
            in_front = False
            doc.lines.append(Line(no, text, heading=1))
            return
        if re.fullmatch(r"\s*!\[[^\]]*\]\([^)]*\)(?:\{[^{}]*\})?\s*", first) and len(rows) == 1:
            if not caption_match(text):
                doc.images += 1
            doc.lines.append(Line(no, text, kind="caption"))
            return
        if in_front:
            if not (KW_LINE.match(text) or JEL_LINE.match(text)):
                front.append(text)
            doc.lines.append(Line(no, text, kind="front", lead=lead))
            return
        doc.lines.append(Line(no, text, kind="caption" if caption_match(text) and not in_refs() else "text", lead=lead, marks=marks))

    fence = ""
    rows = raw.split("\n")
    marked = [re.sub(r"^#+\s*", "", r) for r in rows if re.match(r"#+\s", r)]
    plain_heads = {} if re.search(rf"^(?:[{_CN_NUM}]+、|\d)", "\n".join(marked), re.M) else numbered_headings(rows)
    for i, line in enumerate(rows, 1):
        if i <= skip:
            continue
        fm = re.match(r"\s*(`{3,}|~{3,})", line)
        if fm:
            flush()
            if not fence:
                fence = fm.group(1)[0]
            elif fence == fm.group(1)[0]:
                fence = ""
            continue
        if fence:
            continue
        if not line.strip():
            flush()
            continue
        # Setext heading: a single text line underlined with === or ---
        um = re.fullmatch(r"\s{0,3}(={2,}|-{2,})\s*", line)
        if um and len(buf) == 1 and len(buf[0][1]) < 200 and not LIST_ITEM.match(buf[0][1]):
            no, head = buf[0]
            buf = []
            m = re.match(r"(#+)\s+(.*)$", ("# " if um.group(1)[0] == "=" else "## ") + head.strip())
        else:
            no = i
            m = re.match(r"^(#{1,6})\s+(.*)$", line)
            if i - 1 in plain_heads and plain_heads[i - 1][2] == i - 1 and not in_refs():
                m = re.match(r"(#+)\s+(.*)$", "#" * (plain_heads[i - 1][0] + 1) + " " + line.strip())
        if m:
            flush()
            head = re.sub(r"\s*\{[^{}]*[-#.=][^{}]*\}\s*$|\s*\{-\}\s*$|\s+#+\s*$", "", m.group(2))
            level, text = len(m.group(1)), _md_inline(head).strip()
            if (level == 1 and not seen_title and not is_abstract_h(text) and not is_intro_h(text)
                    and not any(ln.heading for ln in doc.lines)):
                doc.title, seen_title, in_front = text, True, True
                continue
            in_front = False
            doc.lines.append(Line(no, text, heading=level))
            continue
        if line.lstrip().startswith("|"):
            flush()
            if not re.fullmatch(r"[\s|:\-]+", line):
                cells = [c.strip() for c in _md_inline(line).strip().strip("|").split("|")]
                doc.lines.append(Line(i, " ".join(cells), kind="table", cells=cells))
            continue
        plain = _md_inline(line).strip()
        label = re.match(r"\s*(\*\*|__)[^*_]{2,60}?(?:[:.：。]\1|\1\s*[:：])", line)
        hard_break = bool(buf) and bool(re.search(r"(?: {2,}|\\)$", buf[-1][1]))
        if buf and (in_front or hard_break or label or LIST_ITEM.match(line) or KW_LINE.match(plain)
                    or JEL_LINE.match(plain) or NOTE_LINE.match(plain) or caption_match(plain)
                    or (in_refs() and not re.match(r"\s{2,}\S", line)
                        and starts_entry([_md_inline(r) for _, r in buf], plain, _ahead(rows, i, _md_inline)))):
            flush()
        buf.append((i, line))
    flush()
    doc.front = "\n".join(front)
    _captions_by_place(doc)
    _nest_abstract(doc)
    close_abstract(doc, runin)
    k = next((k for k, ln in enumerate(doc.lines) if ln.heading), 0)
    if not doc.title and 0 < k <= 8 and all(len(ln.text) < 200 and ln.kind == "text" for ln in doc.lines[:k]):
        _guess_front(doc)  # title and authors typed as plain lines above the first heading
    return doc


def _ahead(rows: list[str], i: int, plain=lambda s: s, n: int = 4) -> str:
    """The ``n`` source rows after 1-based row ``i``, up to a blank one, as one string."""
    out = []
    for r in rows[i: i + n]:
        if not r.strip():
            break
        out.append(plain(r).strip())
    return " ".join(out)


TEX_KEEP = (r"textbf|textit|textsl|textmd|textup|textnormal|emph|underline|uline|textsc|textrm|textsf|texttt|mbox|text|"
            r"mathrm|mathbf|url|hl")
# Notes set apart from the word they hang on: "large\footnote{TODO}" is two words.
TEX_APART = r"footnote|footnotetext|thanks|titlenote|marginpar|marginnote|endnote|sym"
# Commands whose first argument (or arguments) is a colour, a length, a column spec or a
# file name: it is not typeset, so it is not text and not a number.
TEX_DROP = {
    1: r"vspace|hspace|vskip|hskip|setstretch|color|pagecolor|includegraphics|bibliographystyle|pagestyle|"
       r"thispagestyle|cline|cmidrule|specialrule|raisebox|scalebox|parbox|hypersetup|usepackage|geometry|linespread|"
       r"label|citestyle|captionsetup|arrayrulecolor|rowcolor|columncolor|cellcolor|graphicspath|input|include|"
       r"theoremstyle|pagenumbering|captionof|enlargethispage|addvspace|textcolor|colorbox|"
       r"extracolsep|sisetup|zihao|ziju|CJKfamily|ccsdesc|acmDOI|acmISBN|acmYear|acmConference|vphantom|hphantom|phantom",
    2: r"setlength|addtolength|setcounter|addtocounter|multicolumn|multirow|resizebox|rule|fcolorbox|definecolor|"
       r"fontsize|DeclareSIUnit|newcolumntype|numberwithin",
}
CITE_CMD = (r"\\(?!cite(?:style|text|setup|reset|form|index|num|namefont)|Cite(?:style|text)|newcites(?![a-zA-Z]))"
            r"(?:no|new|short|(?i:full|paren|text|auto|foot|footfull|smart|super|note|pnote|fnote|online|inline|possessive))?"
            r"[Cc]ite(?:s\b|[a-zA-Z]*)")
_OPT = r"(?:\s*(?:\[(?:[^\[\]{}]|\{[^{}]*\})*\]|<[^<>{}]*>))*"
# \citep[..]{a,b}, and the biblatex multicite \parencites[..]{a}[..]{b}
CITE = re.compile(rf"(\\(?i:paren|text|auto|foot|footfull|smart|super|full)?[Cc]ites\b)((?:{_OPT}\s*\{{[^{{}}]*\}})+)"
                  rf"|({CITE_CMD})\*?({_OPT}\s*\{{[^{{}}]*\}})")
REF_CMD = (r"\\(?:[aA]uto|c|C|eq|page|name|v|V|sub|f|F|th|full|Full|labelc|cpage|Cpage|vpage|namec|nameC|lcnamec|title|z)?"
           r"refs?\*?")
REF = re.compile(rf"{REF_CMD}\s*(?:\[[^\]]*\])?\s*\{{([^{{}}]+)\}}")
REF_RANGE = re.compile(r"\\(?:[cC]|v|cpage|Cpage|eq|sub)?refrange\*?\s*\{([^{}]+)\}\s*\{([^{}]+)\}")
HYPERREF = re.compile(r"\\hyperref\s*\[([^\]]+)\]")
DISPLAY_ENV = r"equation|align|alignat|flalign|gather|multline|eqnarray|displaymath|math|IEEEeqnarray|dmath"
FLOAT_ENV = {
    "table": "table", "sidewaystable": "table", "longtable": "table", "wraptable": "table", "threeparttable": "table",
    "talltblr": "table", "longtblr": "table", "supertabular": "table", "xltabular": "table", "margintable": "table",
    "figure": "figure", "sidewaysfigure": "figure", "wrapfigure": "figure", "SCfigure": "figure",
    "marginfigure": "figure",
}
# Front-matter and statement commands/environments of the common classes (acmart, elsarticle,
# IEEEtran, INFORMS, Springer, MDPI, NeurIPS) -> the heading they print.
TEX_STATEMENTS = {
    "ack": "Acknowledgments", "acks": "Acknowledgments", "acknowledgments": "Acknowledgments",
    "acknowledgements": "Acknowledgments", "acknowledgment": "Acknowledgments", "acknowledgement": "Acknowledgments",
    "ACKNOWLEDGMENT": "Acknowledgments", "ACKNOWLEDGEMENT": "Acknowledgments", "funding": "Funding",
    "FUNDING": "Funding", "dataavailability": "Data availability", "authorcontributions": "Author contributions",
    "conflictsofinterest": "Conflicts of interest", "informedconsent": "Informed consent",
    "institutionalreview": "Ethics statement", "highlights": "Highlights",
}
_INLINE, _DISPLAY, _END = "\x0e", "\x11", "\x0f"   # formula delimiters inside the plain text
_STMT, _STMT_END = "\x02", "\x04"                   # a statement command/environment


def _tex_plain(s: str) -> str:
    s = re.sub(r"\\\\\*?(?:\[\s*-?[\d.]*\s*(?:[a-z]{2}|\\[a-zA-Z]+)\s*\])?", " ", s)  # a line break is its own token
    s = CITE.sub(" ⟨cite⟩ ", s)
    s = HYPERREF.sub(" ", s)
    s = REF_RANGE.sub(" 1 ", s)
    s = REF.sub(" 1 ", s)
    s = re.sub(r"\\label\s*(?:\[[^\]]*\])?\s*\{[^}]*\}", " ", s)
    s = re.sub(r"\\href\s*\{([^}]*)\}\s*\{([^}]*)\}", r"\2 \1", s)
    s = re.sub(r"\\(?:%s)(?![a-zA-Z])\*?\s*(?:\([^)]*\))?\s*(?:\[[^\]]*\])*\s*\{[^{}]*\}\s*(?:\[[^\]]*\])*\s*\{(?:[^{}]|\{[^{}]*\})*\}"
               % TEX_DROP[2], " ", s)
    s = re.sub(r"\\(?:%s)(?![a-zA-Z])\*?\s*(?:\([^)]*\))?\s*(?:\[[^\]]*\])*\s*\{(?:[^{}]|\{[^{}]*\})*\}" % TEX_DROP[1],
               " ", s)
    s = re.sub(r"\\(?:x?spaceskip|parskip|parindent|baselineskip|lineskip|leftskip|rightskip|hangindent|hangafter|looseness|tolerance|"
               r"pretolerance|emergencystretch|[hv]badness|[hv]fuzz|\w+penalty|(?:above|below)displayskip)\s*=?\s*-?[\d.]+\s*(?:(?:em|ex|pt|cm|mm|in|pc|bp|sp)\b)?"
               r"(?:\s*(?:plus|minus)\s*-?[\d.]+\s*[a-z]{2,4})*", " ", s)
    s = re.sub(r"\\[vh]skip\s*-?[\d.]+\s*[a-z]{2}(?:\s*(?:plus|minus)\s*-?[\d.]+\s*[a-z]{2,4})*", " ", s)
    s = re.sub(r"\\(?:%s)(?![a-zA-Z])\*?\s*(?:\[[^\]]*\])?\s*(?=\{)" % TEX_APART, " ", s)
    for _ in range(3):
        # \x01 marks the seam so "\noindent\textbf{JEL}" cannot collapse into "\noindentJEL"
        s = re.sub(r"\\(?:%s)\*?\{([^{}]*)\}" % TEX_KEEP, "\x01\\1", s)
    s = re.sub(r"\\begin\s*\{(?:minipage|tabular[xy]?\*?|array|wrap\w+|subfigure|subtable|multicols|adjustbox|"
               r"longtable|threeparttable|list)\*?\}(?:\s*(?:\[[^\]]*\]|\{(?:[^{}]|\{[^{}]*\})*\}))*", " ", s)
    s = re.sub(r"\\(?:begin|end)\{[^}]*\}(?:\{[^}]*\}|\[[^\]]*\])*", " ", s)
    s = re.sub(r"\\([,;:!> /])", lambda m: "" if m.group(1) in "!/" else " ", s)
    s = re.sub(r"\\[a-zA-Z@]+\*?(?:\[[^\]]*\])?", " ", s)
    s = s.replace("\x01", "")
    s = s.replace("\\%", "%").replace("\\&", "\x05").replace("\\$", "\x06").replace("\\_", "_").replace("\\#", "#")
    s = s.replace("~", " ").replace("&", " ")
    s = re.sub(r"(?<=\d)\{,\}(?=\d)", ",", s)
    s = re.sub(r"\}\s*\{", " ", s)  # two arguments are two pieces of text
    s = re.sub(r"[{}$]", "", s).replace("\x05", "&").replace("\x06", "$")
    s = s.replace("``", '"').replace("''", '"')
    return re.sub(r"\s+", " ", fold_wide(s)).strip()


def _split_math(text: str) -> tuple[str, str]:
    """(text, prose) from a plain line whose formulas are delimited: ``prose`` keeps plain
    numbers and "XX percent" slots, and counts any other formula as one word."""
    if _INLINE not in text and _DISPLAY not in text:
        return text, ""

    def one(m: re.Match) -> str:
        body = m.group(2).strip()
        if m.group(1) == _DISPLAY:
            return " "
        if re.fullmatch(r"[-−+±<>=~≈\s]*\d[\d,.]*\s*%?", body):
            return body
        if re.fullmatch(r"[Xx]{2,}(?:\.[Xx]+)?", body) and XX_UNIT.match(m.string, m.end()):
            return body
        return "x"
    prose = re.sub(f"([{_INLINE}{_DISPLAY}])([^{_END}]*){_END}", one, text)
    prose = re.sub(f"[{_INLINE}{_DISPLAY}{_END}]", "", prose)
    plain = re.sub(f"[{_INLINE}{_DISPLAY}{_END}]", "", text)
    return plain, prose or " "


def _group(src: str, i: int) -> tuple[str, int]:
    """The balanced {…} group that opens at ``src[i]``: (content, index after it)."""
    depth, k = 0, i
    while k < len(src):
        c = src[k]
        if c == "\\":
            k += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if not depth:
                return src[i + 1: k], k + 1
        k += 1
    return src[i + 1:], len(src)


TABULAR = re.compile(r"\\begin\s*\{(tabular[xy*]?\*?|tabulary|longtable|longtblr|talltblr|tblr|xltabular|supertabular|array)\}((?:(?!\\begin\s*\{\1\}).)*?)"
                     r"\\end\s*\{\1\}", re.S)


def _tex_grid(body: str) -> list[list[str]]:
    """The rows of the tables in ``body``, cell by cell. A \\multicolumn cell is followed by
    empty ones, so that the columns stay aligned."""
    rows: list[list[str]] = []
    for part in [m.group(2) for m in TABULAR.finditer(body)] or [body]:
        cell, depth, k = 0, 0, 0
        row: list[str] = []

        def close(end: int) -> None:
            text = part[cell:end]
            span = re.search(r"\\multicolumn\s*\{\s*(\d{1,2})\s*\}", text)
            row.extend([_tex_plain(text)] + [""] * (int(span.group(1)) - 1 if span else 0))
        while k < len(part):
            c = part[k]
            if c == "\\":
                if part[k + 1: k + 2] == "\\" and not depth:
                    close(k)
                    rows.append(row)
                    row, cell = [], k + 2
                k += 2
                continue
            depth += {"{": 1, "}": -1}.get(c, 0)
            if c == "&" and depth <= 0:
                close(k)
                cell = k + 1
            k += 1
        close(len(part))
        rows += [row, []]
    return rows


def _tex_arg(src: str, cmd: str) -> tuple[str, int] | None:
    m = re.search(r"\\%s\*?\s*(?:\[[^\]]*\])?\s*\{" % cmd, src)
    if not m:
        return None
    return _group(src, m.end() - 1)[0], src[: m.start()].count("\n") + 1


def _tex_drop_cmd(src: str, names: str) -> str:
    """Remove ``\\name[..]{..}`` with its (nested) argument."""
    pat = re.compile(r"\\(?:%s)(?![a-zA-Z])\s*(?:\[[^\]]*\])?\s*\{" % names)
    while True:
        m = pat.search(src)
        if not m:
            return src
        _, end = _group(src, m.end() - 1)
        src = src[: m.start()] + _blank(src[m.start(): end]) + src[end:]


# "\\%" is a line break followed by a comment; "\%" is a percent sign.
TEX_COMMENT = re.compile(r"(?<!\\)((?:\\\\)*)%")


def _comment_at(line: str) -> int:
    m = TEX_COMMENT.search(line)
    return m.end() - 1 if m else -1


# \\iff is a symbol, \\ifthenelse{..} a command and \\newif\\ifanon a declaration
IF_TOKEN = re.compile(r"(?<!\\newif)(?<!\\newif )\\(?!iff(?![a-zA-Z@]))(if[a-zA-Z@]*(?![a-zA-Z@])(?!\s*\{)|(?:else|fi)(?![a-zA-Z@]))")


def _branches(text: str, pos: int) -> tuple[tuple[int, int] | None, tuple[int, int] | None]:
    """For a conditional whose test ends at ``pos``: the spans of its own \\else and its \\fi."""
    depth, other = 1, None
    for m in IF_TOKEN.finditer(text, pos):
        if m.group(1) == "fi":
            depth -= 1
            if not depth:
                return other, m.span()
        elif m.group(1) != "else":
            depth += 1
        elif depth == 1:
            other = other or m.span()
    return other, None


def _open_ifs(src: str, pos: int) -> int:
    """How many conditionals are open at ``pos``."""
    return sum({"fi": -1, "else": 0}.get(m.group(1), 1) for m in IF_TOKEN.finditer(src, 0, pos))


def _settle_switches(src: str) -> str:
    """Blank the branches a \\newif switch leaves out: "\\anontrue … \\ifanon A \\else B \\fi" prints A.
    Only where the value is plain to see: every \\anontrue and \\anonfalse stands in the preamble,
    outside braces and conditionals, and the last one before the place of use counts."""
    start = src.find("\\begin{document}")
    for name in dict.fromkeys(re.findall(r"\\newif\s*\\if([a-zA-Z@]+)", src)):
        sets = list(re.finditer(rf"\\{name}(true|false)(?![a-zA-Z@])", src))
        before = [re.sub(r"\\[{}]", "", src[: m.start()]) for m in sets]
        if any(m.start() > start or b.count("{") != b.count("}") or _open_ifs(src, m.start()) for m, b in zip(sets, before)):
            continue
        shown = bool(sets) and sets[-1].group(1) == "true"
        use = re.compile(rf"(?<!\\newif)(?<!\\newif )\\if{name}(?![a-zA-Z@])")
        m = use.search(src, sets[-1].end() if sets else 0)
        while m:
            other, fi = _branches(src, m.end())
            if not fi:
                break
            split = other or (fi[0], fi[0])
            kept = (m.end(), split[0]) if shown else (split[1], fi[0])
            src = src[: m.start()] + " " + _blank(src[m.start(): kept[0]]) + src[kept[0]: kept[1]] + _blank(src[kept[1]: fi[1]]) + " " + src[fi[1]:]
            m = use.search(src, m.start())
    return src


def _hide_untypeset(text: str) -> str:
    """Turn text LaTeX never typesets — comment environments, \\iffalse … \\fi, anything after
    \\end{document} or \\endinput — into %-comments, so it stays visible to the "notes shipped
    in the source" scan and to nothing else."""
    masked = "\n".join(ln if (c := _comment_at(ln)) < 0 else ln[:c] + " " * (len(ln) - c) for ln in text.split("\n"))
    spans: list[tuple[int, int]] = []
    m = re.search(r"\\end\s*\{document\}", masked)
    if m:
        spans.append((m.end(), len(text)))
    m = re.search(r"^[^\n\\]*\\endinput\b", masked, re.M)
    if m:
        spans.append((m.end(), len(text)))
    for m in re.finditer(r"\\begin\s*\{comment\}.*?\\end\s*\{comment\}", masked, re.S):
        spans.append(m.span())
    for m in re.finditer(r"\\iffalse\b|\\if0(?!\d)", masked):
        stop = next((x for x in _branches(masked, m.end()) if x), None)
        if stop:
            spans.append((m.start(), stop[1]))
    merged: list[list[int]] = []
    for a, b in sorted(spans):
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    for a, b in reversed(merged):
        body = text[a:b]
        eol = text.find("\n", b)
        tail = text[b: eol if eol >= 0 else len(text)]
        if tail.strip():  # something is typeset after it on the same line: keep that, drop the rest
            text = text[:a] + _blank(body) + text[b:]
        else:
            text = text[:a] + "%" + body.replace("\n", "\n%") + text[b:]
    return text


_MACRO = re.compile(
    r"\\(?:(?:re)?newcommand|providecommand|DeclareRobustCommand|(?:re)?newrobustcmd)\*?\s*(?:\{\s*\\([a-zA-Z@]+)\s*\}|\\([a-zA-Z@]+))"
    r"\s*(?:\[(\d)\])?\s*(?:\[((?:[^\[\]]|\[[^\]]*\])*)\])?\s*(?=\{)"
    r"|\\(?:New|Renew|Provide|Declare)DocumentCommand\s*(?:\{\s*\\([a-zA-Z@]+)\s*\}|\\([a-zA-Z@]+))\s*\{([^{}]*)\}\s*(?=\{)"
    r"|\\[gex]?def\s*\\([a-zA-Z@]+)((?:#\d)*)\s*(?=\{)")


def _macros(src: str) -> tuple[str, dict[str, tuple[int, str | None, str]]]:
    """Blank the macro definitions in ``src`` (their bodies are not manuscript text) and
    return {name: (arguments, default of an optional first argument, body)}."""
    out: list[str] = []
    found: dict[str, tuple[int, str | None, str]] = {}
    pos = 0
    while True:
        m = _MACRO.search(src, pos)
        if not m:
            break
        body, end = _group(src, m.end())
        name = m.group(1) or m.group(2) or m.group(5) or m.group(6) or m.group(8)
        if m.group(7) is not None:
            n, default = m.group(7).count("m"), None
        elif m.group(8):
            n, default = m.group(9).count("#"), None
        else:
            n, default = int(m.group(3) or 0), m.group(4)
        found[name] = (n, default, body)
        out.append(src[pos: m.start()] + " " + _blank(src[m.start(): end]))
        pos = end
    out.append(src[pos:])
    return "".join(out), found


def _use_macro(src: str, name: str, spec: tuple[int, str | None, str], make=None) -> str:
    """Replace every ``\\name{..}`` by the macro's body with its arguments filled in."""
    n, default, body = spec
    pat = re.compile(r"\\%s(?![a-zA-Z@])%s" % (re.escape(name), r"\*?" if n else ""))
    out: list[str] = []
    pos = 0
    for m in pat.finditer(src):
        if m.start() < pos:
            continue
        args: list[str] = []
        k = m.end()
        if default is not None:
            om = re.compile(r"\s*\[([^\]]*)\]").match(src, k)
            args.append(om.group(1) if om else default)
            k = om.end() if om else k
        while len(args) < n:
            sm = re.compile(r"\s*(?=\{)").match(src, k)
            if not sm:
                break
            arg, k = _group(src, sm.end())
            args.append(arg)
        if len(args) < n:
            continue
        text = " ".join(body.split("\n"))
        for i, a in enumerate(args, 1):
            text = text.replace(f"#{i}", a)
        out.append(src[pos: m.start()] + text + _blank(src[m.start(): k]))
        pos = k
    out.append(src[pos:])
    return "".join(out)


# What the body of a text macro may hold besides words: "\\textsc{Toolname}\\xspace", "\\ensuremath{93.4}"
_TEXT_ONLY = set("textbf textit textsl textmd textup textnormal emph underline textsc textrm textsf texttt mbox text url xspace ensuremath num "
                 "textcolor color colorbox fbox bf it sc tt rm sf em bfseries itshape scshape ttfamily sffamily rmfamily normalfont small".split()) | set("%$#_ ,;/-")
# A note to self: "[TODO: #1]". In capitals, because "todo" and "pending" are words.
_NOTE_BODY = re.compile(r"\b(?:TODO|TBD|FIXME|PENDING)\b|\?\?")


def _printing_macros(macros: dict[str, tuple[int, str | None, str]]) -> list[str]:
    """Macros without arguments that stand for words or a number, and note macros with their marker."""
    out: list[str] = []
    for _ in range(3):  # \\newcommand{\\sysplus}{\\sys+}
        for name, (n, default, body) in macros.items():
            if name in out or "@" in name or name in TITLE_CMD + FRONT_CMD or name in TEX_STATEMENTS or "\n\n" in body:
                continue
            if n:
                if _NOTE_BODY.search(body) and _NOTE_BODY.search(_tex_plain(re.sub(r"#\d", " ", body))):
                    out.append(name)
            elif all(c in _TEXT_ONLY or c in out for c in re.findall(r"\\([a-zA-Z@]+|.)", body, re.S)) \
                    and not re.search(r"(?<!\\)&", body) and re.search(r"[^\W_]", _tex_plain(body)):
                out.append(name)
    return out


INPUT_CMD = r"input|include|subfile|subfileinclude|subincludefrom|includefrom|inputfrom|subinputfrom|subimport|import"


def _expand_inputs(path: Path, doc: Doc, root: Path | None = None, depth: int = 0,
                   wrappers: dict | None = None) -> tuple[str, list[tuple[str, int]]]:
    r"""Inline \input/\include/\subfile/\import files as LaTeX would compile them.

    Relative names resolve against the main file's directory (``root``), as LaTeX does,
    then against the including file's. Commented-out commands stay as comments. Names that
    cannot be read are collected in ``doc.missing_inputs`` so the report says they were not
    checked. The second value maps every line of the result to its (file, line).
    """
    root = root or path.parent
    wrappers = {} if wrappers is None else wrappers
    text = read_text(path, doc).replace("\r\n", "\n").replace("\r", "\n")
    text = _hide_untypeset(text)
    try:
        name = path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        name = path.name
    first_line = 1
    if depth:
        m = re.search(r"\\begin\s*\{document\}", text)
        if m:  # a subfile or standalone file: only its body is typeset
            first_line = text[: m.end()].count("\n") + 1
            text = re.sub(r"\\end\s*\{document\}", "", text[m.end():])
    # \newcommand{\tabin}[1]{\input{tables/#1.tex}}
    for mname, (n, default, body) in _macros(text)[1].items():
        bm = re.search(r"\\(?:%s|@@?input)\s*(?:\{([^{}]*#1[^{}]*)\}|(#1))" % INPUT_CMD, body)
        if bm and n == 1 and default is None:
            wrappers[mname] = bm.group(1) or bm.group(2)

    out: list[str] = []
    origins: list[tuple[str, int]] = [(name, first_line)]
    here = first_line
    blank_line = True  # nothing on the current output line yet

    def emit(chunk: str) -> None:
        nonlocal here, blank_line
        for _ in range(chunk.count("\n")):
            here += 1
            origins.append((name, here))
        last = chunk.rsplit("\n", 1)[-1]
        blank_line = not last.strip() if "\n" in chunk else (blank_line and not last.strip())
        out.append(chunk)

    names = "|".join([re.escape(w) for w in wrappers] + [INPUT_CMD])
    pat = re.compile(r"\\(%s)(?![a-zA-Z@])\*?(?:\s*\{([^{}]+)\}(?:\s*\{([^{}]+)\})?|[ \t]+([^\s{}\\%%]+))" % names)
    pos = 0
    for m in pat.finditer(text):
        if m.start() < pos:
            continue
        line_start = text.rfind("\n", 0, m.start()) + 1
        if _comment_at(text[line_start: m.start()]) >= 0:
            continue
        cmd, arg, arg2, bare = m.groups()
        end = m.end()
        bases = [root, path.parent]
        if cmd in wrappers:
            target = wrappers[cmd].replace("#1", arg or bare or "")
        elif re.search(r"import|from", cmd):
            if not arg2:
                continue
            target = arg2
            bases = [b / arg.strip() for b in ([path.parent, root] if cmd.startswith("sub") else [root, path.parent])]
        elif bare and cmd not in {"input", "include"}:
            continue
        else:
            target = arg or bare
        if arg2 and "import" not in cmd and "from" not in cmd:
            end = m.end(2) + 1
        target = target.strip().strip('"')
        if "#" in target:  # a macro parameter, not a file name
            continue
        cands = [target] if target.endswith(".tex") else [target + ".tex", target]
        hit = next((b / c for b in bases for c in cands if (b / c).is_file()), None)
        if hit is None or depth > 8:
            doc.missing_inputs.append(target)
            continue
        emit(text[pos: m.start()])
        child, corig = _expand_inputs(hit, doc, root, depth + 1, wrappers)
        if blank_line:
            origins[-1] = corig[0]
        origins.extend(corig[1:])
        out.append(child)
        last = child.rsplit("\n", 1)[-1]
        blank_line = not last.strip()
        if blank_line and len(corig) > 1:
            origins[-1] = (name, here + text[m.start(): end].count("\n"))
        here += text[m.start(): end].count("\n")
        pos = end
    emit(text[pos:])
    return "".join(out), origins


BIBITEM = re.compile(r"\\bibitem\s*(?:\[((?:[^\[\]{}]|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})*)\])?\s*\{([^}]+)\}")


def _bib_printed(body: str) -> str:
    """The fields of a .bib entry that a reference list prints, as one string."""
    out = []
    pos = 0
    pat = re.compile(r"\b([A-Za-z]\w*)\s*=\s*")
    while True:
        m = pat.search(body, pos)
        if not m:
            return re.sub(r"[{}\\]", "", " ".join(out))
        k = m.end()
        if body[k: k + 1] == "{":
            val, pos = _group(body, k)
        else:
            vm = re.compile(r'"([^"]*)"|([^,\n]*)').match(body, k)
            val, pos = vm.group(1) or vm.group(2) or "", max(vm.end(), k + 1)
        if m.group(1).lower() in {"author", "editor", "title", "journal", "journaltitle", "booktitle", "publisher", "year",
                                  "date", "volume", "number", "pages", "institution", "school", "address", "edition"}:
            out.append(val)


def _read_bibs(doc: Doc, src: str, path: Path, bib: Path | None) -> None:
    for m in BIBITEM.finditer(src):
        doc.bib_keys[m.group(2).strip()] = src[: m.start()].count("\n") + 1
    # arXiv sources usually ship the compiled .bbl instead of the .bib
    bbl = path.with_suffix(".bbl")
    compiled = bbl.exists()
    if compiled:
        btxt = "\n".join(ln if (c := _comment_at(ln)) < 0 else ln[:c] for ln in read_text(bbl).splitlines())
        items = list(BIBITEM.finditer(btxt))
        for m, nxt in zip(items, items[1:] + [None]):
            key = m.group(2).strip()
            doc.bib_keys.setdefault(key, 0)
            doc.bib_text[key] = _tex_plain(btxt[m.end(): nxt.start() if nxt else len(btxt)])
        for m in re.finditer(r"\\entry\{([^{}]+)\}\{", btxt):  # biblatex
            doc.bib_keys.setdefault(m.group(1).strip(), 0)
        doc.metadata["bib_files"] = doc.metadata.get("bib_files", []) + [str(bbl)]
    bibs = [bib] if bib else []
    # multibib: \newcites{SM}{…} makes \citeSM and \bibliographySM
    extra = "|".join(re.escape(x.strip()) for m in re.finditer(r"\\newcites\s*\{([^}]*)\}", src) for x in m.group(1).split(",") if x.strip())
    for m in re.finditer(rf"\\(?:bibliography(?:{extra})?|addbibresource|addglobalbib)\s*(?:\[[^\]]*\])?\s*\{{([^}}]+)\}}", src):
        for name in m.group(1).split(","):
            name = name.strip()
            if name:  # append .bib as BibTeX does: "refs.v2" is refs.v2.bib
                bibs.append(path.parent / (name if name.endswith(".bib") else name + ".bib"))
    for b in bibs:
        if not b.is_file():
            if not compiled:
                doc.unread_bibs.append(str(b.relative_to(path.parent)) if path.parent in b.parents else str(b))
            continue
        btxt = read_text(b)
        entries = [m for m in re.finditer(r"@(\w+)\s*[{(]\s*([^,\s{}]+)\s*,", btxt)
                   if m.group(1).lower() not in {"comment", "string", "preamble"}]
        for m, nxt in zip(entries, entries[1:] + [None]):
            doc.bib_keys.setdefault(m.group(2), 0)
            body = btxt[m.end(): nxt.start() if nxt else len(btxt)]
            doc.bib_text.setdefault(m.group(2), _bib_printed(body))
        doc.metadata["bib_files"] = doc.metadata.get("bib_files", []) + [str(b)]


# Class and style options that take the author names out of the compiled PDF.
def _hides_authors(src: str) -> str:
    cm = re.search(r"\\documentclass\s*(?:\[([^\]]*)\])?\s*\{([^}]*)\}", src)
    if cm:
        opts = {re.sub(r"\s+", "", o) for o in (cm.group(1) or "").split(",")}
        cls = cm.group(2).strip()
        if cls.startswith("acmart") and opts & {"anonymous", "anonymous=true"}:
            return "acmart [anonymous]"
        if cls.startswith("informs") and any("blindrev" in o or "dblanonrev" in o for o in opts):
            return f"{cls} [double-blind]"
    for m in re.finditer(r"\\usepackage\s*(?:\[([^\]]*)\])?\s*\{([^}]*)\}", src):
        opts = {o.strip() for o in (m.group(1) or "").split(",")}
        for pkg in (p.strip() for p in m.group(2).split(",")):
            if re.fullmatch(r"(?:icml|aistats)\d{4}", pkg) and not opts & {"accepted", "preprint"}:
                return f"{pkg} without [accepted]"
            if re.fullmatch(r"(?:neurips|corl)_\d{4}", pkg) and not opts & {"final", "preprint"}:
                return f"{pkg} without [final]"
            if re.fullmatch(r"iclr\d{4}_conference", pkg) and "\\iclrfinalcopy" not in src:
                return f"{pkg} without \\iclrfinalcopy"
            if pkg in {"acl", "cvpr", "iccv", "eccv", "wacv"} and "review" in opts:
                return f"{pkg} [review]"
            if re.fullmatch(r"aaai\d{2,4}", pkg) and "submission" in opts:
                return f"{pkg} [submission]"
    return ""


def _hidden_acks(src: str, hides: str) -> set[int]:
    """Lines of the acknowledgment environments and commands an anonymizing class leaves out of
    the PDF. acmart excludes everything between \\begin and \\end of ``acks`` and
    ``anonsuppress``, sections included (its manual, "Note about anonymous mode"). A plain "\\section*{Acknowledgments}" is printed by every style, and the ICML,
    ICLR and ACL styles have nothing that hides one."""
    if not re.match(r"neurips|corl|acmart|informs", hides):
        return set()
    out: set[int] = set()
    for m in re.finditer(r"\\begin\s*\{(acks?|anonsuppress)\}.*?\\end\s*\{\1\}|\\(?:acknowledge?ments?|ACKNOWLEDGE?MENT)\s*(?=\{)", src, re.S):
        end = m.end() if m.group(1) else _group(src, m.end())[1]
        out.update(range(src.count("\n", 0, m.start()) + 1, src.count("\n", 0, end) + 2))
    return out


TITLE_CMD = ("title", "TITLE", "icmltitle", "Title")
FRONT_CMD = ("author", "AUTHOR", "affiliation", "AFF", "affil", "icmlauthor", "icmlaffiliation",
             "icmlcorrespondingauthor", "address", "email", "EMAIL", "institute")


def _drop_anon(src: str) -> str:
    """acmart's \\anon[substitute]{text} prints the substitute in anonymous mode."""
    for m in list(re.finditer(r"\\anon\s*(?:\[([^\[\]]*)\])?\s*(?=\{)", src))[::-1]:
        end = _group(src, m.end())[1]
        src = src[: m.start()] + (m.group(1) or "ANONYMIZED") + "\n" * src.count("\n", m.start(), end) + src[end:]
    return src


def _tex_title(src: str) -> str:
    for cmd in TITLE_CMD:
        t = _tex_arg(src, cmd)
        if t:
            return _tex_plain(_tex_drop_cmd(t[0], "thanks|footnote|titlenote|footnotemark|tnoteref|thanksref|tnotetext|subtitlenote"))
    return ""


def _tex_fronts(src: str) -> tuple[list[str], str]:
    """The author block, one string per line, and the source with it blanked."""
    fronts: list[str] = []
    rest = list(src)
    for cmd in FRONT_CMD:
        for m in re.finditer(r"\\%s\*?\s*(?:\[[^\]]*\])?\s*\{" % cmd, src):
            body, end = _group(src, m.end() - 1)
            if cmd in {"icmlaffiliation", "icmlcorrespondingauthor"} and src[end: end + 1] == "{":
                second, end = _group(src, end)
                body = ("" if cmd == "icmlaffiliation" else body + "\\\\") + second  # {key}{address}, {name}{email}
            rest[m.start(): end] = ["\n" if c == "\n" else " " for c in src[m.start(): end]]
            body = _tex_drop_cmd(body, "thanks|footnote|titlenote|authornote|thanksref|inst")
            for part in re.split(r"\\\\(?:\[[^\]]*\])?|\\(?:and|And|AND|quad|qquad|newline)(?![a-zA-Z])", body):
                part = _tex_plain(part)
                if part and part not in fronts:
                    fronts.append(part)
    return fronts, "".join(rest)


def _tex_keyword_lines(src: str) -> tuple[str, list[Line]]:
    """Keywords, JEL codes and the abstract given through class commands or environments.
    Returns the source with keyword blocks blanked, and the front-matter lines they print."""
    found: list[Line] = []

    def keywords(body: str, no: int, label: str = "Keywords") -> None:
        parts = re.split(r"\\(JEL|PACS|MSC)(?![a-zA-Z])\s*(?:\[[^\]]*\])?\s*(?:codes?\b|classification\b)?\s*[:：]?", body)
        for lab, text in [(label, parts[0])] + list(zip(parts[1::2], parts[2::2])):
            text = re.sub(r"\\sep(?![a-zA-Z])|\\and(?![a-zA-Z])|\\kwd\s*(?:\[[^\]]*\])?|\\\\", "; ", text)
            text = re.sub(r"(?:;\s*)+", "; ", _tex_plain(text)).strip("; ")
            if text:
                found.append(Line(no, f"{lab}: {text}", kind="front"))

    def lift(pat: str, label: str | None, env: bool) -> None:
        nonlocal src
        pos = 0
        while True:
            m = re.compile(pat, re.S).search(src, pos)
            if not m:
                return
            if env:
                body, end = m.group(1), m.end()
            else:
                body, end = _group(src, m.end() - 1)
            lab = label or ("JEL" if re.search("JEL", m.group(0)) else "PACS")
            keywords(body, src[: m.start()].count("\n") + 1, lab)
            src = src[: m.start()] + _blank(src[m.start(): end]) + src[end:]
            pos = m.start()

    lift(r"\\begin\s*\{(?:keywords?|IEEEkeywords)\}(.*?)\\end\s*\{(?:keywords?|IEEEkeywords)\}", "Keywords", True)
    lift(r"\\(?:keywords|KEYWORDS|keyword|icmlkeywords|Keywords)\s*\{", "Keywords", False)
    lift(r"\\(?:JEL|jel|JELcodes|jelcodes|JELclass|jelclass|jelclassification|JELclassification)\s*\{", "JEL", False)
    lift(r"\\pacs\s*(?:\[[^\]]*\])?\s*\{", None, False)
    return src, found


def _tex_structure(src: str) -> str:
    """Rewrite class-specific abstract and statement markup into forms the line reader knows."""
    for m in list(re.finditer(r"\\(?:abstract|ABSTRACT|Abstract)\s*\{", src))[::-1]:
        body, end = _group(src, m.end() - 1)
        src = src[: m.start()] + "\\begin{abstract}" + body + "\\end{abstract}" + src[end:]
    # the Chinese classes: \cnabstract{…}, \begin{cabstract}, and \begin{enabstract} for the English one
    zh, en = r"(?:cn|zh|c|chinese)[aA]bstract(?:cn|zh)?|abstract(?:cn|zh)|zhaiyao", r"(?:en|e|english)[aA]bstract|abstracten"
    for m in list(re.finditer(rf"\\(?:({zh})|{en})\s*(?=\{{)", src))[::-1]:
        body, end = _group(src, m.end())
        src = src[: m.start()] + ("\\begin{abstract}" + body + "\\end{abstract}" if m.group(1) else f"{_STMT}Abstract (English){_END}{body}{_STMT_END}") + src[end:]
    src = re.sub(rf"\\(begin|end)\s*\{{(?:{zh})\}}", r"\\\1{abstract}", src)
    src = re.sub(rf"\\begin\s*\{{(?:{en})\}}", f"{_STMT}Abstract (English){_END}", re.sub(rf"\\end\s*\{{(?:{en})\}}", _STMT_END, src))
    names = "|".join(TEX_STATEMENTS)
    src = re.sub(r"\\begin\s*\{(%s)\}(?:\[[^\]]*\])?" % names,
                 lambda m: f"{_STMT}{TEX_STATEMENTS[m.group(1)]}{_END}", src)
    src = re.sub(r"\\end\s*\{(?:%s)\}" % names, _STMT_END, src)
    for m in list(re.finditer(r"\\(%s)\s*\{" % names, src))[::-1]:
        body, end = _group(src, m.end() - 1)
        src = src[: m.start()] + f"{_STMT}{TEX_STATEMENTS[m.group(1)]}{_END}{body}{_STMT_END}" + src[end:]
    src = re.sub(r"\\(acknowledge?ments?)(?![a-zA-Z{])(?!\s*\{)",
                 lambda m: f"{_STMT}{TEX_STATEMENTS.get(m.group(1), 'Acknowledgments')}{_END}", src)
    return src


def _mark_math(src: str) -> tuple[str, set[int]]:
    """Delimit formulas. Returns the source with inline formulas (and displays that share a
    line with text) wrapped in control characters, and the 1-based lines that hold only a
    displayed formula."""
    lines: set[int] = set()

    def display(m: re.Match) -> str:
        first = src[: m.start()].count("\n") + 1
        before = src[src.rfind("\n", 0, m.start()) + 1: m.start()]
        eol = src.find("\n", m.end())
        after = src[m.end(): eol if eol >= 0 else len(src)]
        if not before.strip() and not re.sub(r"[.,;]", "", after).strip():
            lines.update(range(first, first + m.group(0).count("\n") + 1))
            return m.group(0)
        return "\n".join(f"{_DISPLAY}{ln}{_END}" for ln in m.group(0).split("\n"))

    pat = re.compile(r"\\begin\{((?:%s)\*?)\}.*?\\end\{\1\}|(?<!\\)\\\[.*?\\\]|(?<!\\)\$\$.+?(?<!\\)\$\$" % DISPLAY_ENV, re.S)
    marked = pat.sub(display, src)
    para = r"(?:[^$\\\n]|\\.|\n(?!\s*\n))"
    marked = re.sub(rf"(?<!\\)\$(?!\$)({para}+?)\$", lambda m: _INLINE + m.group(1) + _END, marked, flags=re.S)
    marked = re.sub(r"(?<!\\)\\\((.+?)\\\)", lambda m: _INLINE + m.group(1) + _END, marked, flags=re.S)
    return marked, lines


def _env_labels(src: str) -> list[tuple[str, int]]:
    """Labels an environment sets from its arguments: \\newenvironment{theorem}[2]{…\\label{thm:#2}}{…}
    and \\newtcbtheorem[..]{theorem}{Theorem}{..}{thm}, both used as \\begin{theorem}{Title}{key}."""
    made: dict[str, tuple[int, str]] = {}  # environment -> (number of arguments, label pattern)
    for m in re.finditer(r"\\(?:re)?newenvironment\*?\s*\{(\w+\*?)\}\s*\[(\d)\]\s*(?=\{)", src):
        lab = re.search(r"\\label\s*\{([^{}]*#\d[^{}]*)\}", _group(src, m.end())[0])
        if lab:
            made[m.group(1)] = (int(m.group(2)), lab.group(1))
    for m in re.finditer(r"\\newtcbtheorem\s*(?:\[[^\]]*\])?\s*\{(\w+)\}\s*\{[^{}]*\}\s*(?=\{)", src):
        end = _group(src, m.end())[1]
        prefix = re.compile(r"\s*\{([^{}]*)\}").match(src, end)
        if prefix:
            made[m.group(1)] = (2, prefix.group(1) + ":#2")
    out = []
    for name, (n, pattern) in made.items():
        for m in re.finditer(r"\\begin\s*\{%s\}\s*(?:\[[^\]]*\])?" % re.escape(name), src):
            args, k = [], m.end()
            while len(args) < n:
                gap = re.compile(r"\s*(?=\{)").match(src, k)
                if not gap:
                    break
                arg, k = _group(src, gap.end())
                args.append(arg)
            if len(args) == n:
                out.append((re.sub(r"#(\d)", lambda d: args[int(d.group(1)) - 1] if 0 < int(d.group(1)) <= n else "", pattern).strip(), m.start()))
    return out


def load_tex(path: Path, bib: Path | None) -> Doc:
    doc = Doc(path=path, fmt="tex")
    raw, doc.origins = _expand_inputs(path, doc)
    # comments: keep them for the leftover scan, drop them from the text
    src_lines = []
    for i, line in enumerate(raw.split("\n"), 1):
        c = _comment_at(line)
        if c >= 0:
            if line[c + 1:].strip():
                doc.comments.append((line[c + 1:].strip(), i))
            line = line[:c]
        src_lines.append(line)
    src = _settle_switches("\n".join(src_lines))
    # \renewcommand{\thetable}{A\arabic{table}} starts an appendix series
    m = re.search(r"\\renewcommand\*?\s*\{?\s*\\the(?:table|figure)\s*\}?\s*\{[^{}]*?(?:[A-Z]|\\Alph)", src[max(src.find("\\begin{document}"), 0):])
    if m:
        doc.appendix_series = src.count("\n", 0, max(src.find("\\begin{document}"), 0) + m.start()) + 1
    src, macros = _macros(src)
    # Wrappers such as \newcommand{\figref}[1]{Figure~\ref{#1}}: fill them in where they are used
    probe = re.compile(rf"{REF_CMD}\s*\{{|{CITE_CMD}|\\hyperref|\\label\s*\{{|\\[cC]refrange")
    for _ in range(3):
        for name, spec in macros.items():
            if spec[0] and "#" in spec[2] and probe.search(spec[2]) and f"\\{name}" in src and name not in {"ref", "cite", "label"}:
                src = _use_macro(src, name, spec)

    used = set(re.findall(r"\\([a-zA-Z]+)", src + " ".join(body for _, _, body in macros.values())))
    printing = [name for name in _printing_macros(macros) if name in used]
    for _ in range(3):
        for name in printing:
            if f"\\{name}" in src:
                src = _use_macro(src, name, macros[name])

    # \author{\paperauthors}, \title{\sys: …}: the names are in the macro, not in the command
    block = " ".join(_group(src, m.end() - 1)[0] for m in re.finditer(r"\\(?:%s)\*?\s*(?:\[[^\]]*\])?\s*\{" % "|".join(TITLE_CMD + FRONT_CMD), src))
    for name in re.findall(r"\\([a-zA-Z]+)", block):
        if name in macros and not macros[name][0] and not re.search(r"\\(?:%s)(?![a-zA-Z])" % re.escape(name), macros[name][2]):
            src = _use_macro(src, name, macros[name])

    doc.hides_authors = _hides_authors(src)
    if doc.hides_authors.startswith("acmart") and "anon" not in macros:
        src = _drop_anon(src)
    newlines = [m.start() for m in re.finditer("\n", src)]

    def lineno(pos: int) -> int:
        return bisect_left(newlines, pos) + 1

    doc.source = src
    doc.tracked = len(re.findall(r"\\DIF(?:add|del)(?:begin|end)?\b", src))
    doc.title = _tex_title(src)
    fronts, no_front = _tex_fronts(src)
    doc.front = "\n".join(fronts)
    doc.hidden_acks = _hidden_acks(src, doc.hides_authors)
    doc.unsettled_front = any(_open_ifs(src, m.start()) > 0 for m in re.finditer(r"\\(?:author|affiliation)\s*[\[{]", src))
    m = re.search(r"(?<![\\\w])pdfauthor\s*=\s*(\{)?|/Author\s*\(([^()]*)\)", src)
    if m:
        val = m.group(2) if m.group(2) is not None else _group(src, m.end() - 1)[0] if m.group(1) else re.split(r"[,}\]\n]", src[m.end():], maxsplit=1)[0]
        doc.metadata["pdfauthor"] = _tex_plain(val)
    doc.nocite_all = bool(re.search(r"\\nocite\{\*\}", src))

    # \bibitem[{\citenamefont{Doe}(2020)}]{key}, \bibitem[\protect\citeauthoryear{Doe}{Doe}{2020}]{key}: names, not keys
    in_option = [m.span(1) for m in BIBITEM.finditer(src) if m.group(1)]
    for m in CITE.finditer(src):
        if (m.group(1) or m.group(3)).startswith("\\nocite") or any(a <= m.start() < b for a, b in in_option):
            continue
        args = re.sub(r"\[(?:[^\[\]{}]|\{[^{}]*\})*\]", "", m.group(2) or m.group(4))
        for group in re.findall(r"\{([^{}]*)\}", args):
            for key in group.split(","):
                key = key.strip()
                if key and not re.search(r"[#\\]", key):
                    doc.cite_keys.append((key, lineno(m.start())))
    _read_bibs(doc, src, path, bib)
    for m in re.finditer(r"\\label\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}", src):
        doc.labels[m.group(1).strip()] = lineno(m.start())
    for m in re.finditer(r"(?<![\\\w])label\s*=\s*\{?\s*([^,{}\[\]\s]+)", src):  # tabularray, listings, beamer options
        doc.labels.setdefault(m.group(1), lineno(m.start()))
    for key, pos in _env_labels(src):
        doc.labels.setdefault(key, lineno(pos))
    # \renewcommand{\@maketitle}{… \label{fig:teaser} …}: typeset wherever the macro is used
    for name, (_, _, body) in macros.items():
        if "@" in name or re.search(r"\\%s(?![a-zA-Z@])" % re.escape(name), src):
            for m in re.finditer(r"\\label\s*(?:\[[^\]]*\])?\s*\{([^}#]+)\}", body):
                doc.labels.setdefault(m.group(1).strip(), 0)
    if re.search(r"\{[^{}]*\blastpage\b[^{}]*\}", src):
        doc.labels.setdefault("LastPage", 0)
    for m in re.finditer(r"\\external(?:cite)?document\s*(?:\[([^\]]*)\])?\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}", src):
        ext = path.parent / m.group(2).strip()
        ext = next((e for e in (ext.with_name(ext.name + ".tex"), ext.with_name(ext.name + ".aux"), ext) if e.is_file()), None)
        if ext is None:
            doc.unread_labels.append(m.group(2).strip())
            continue
        etxt = _expand_inputs(ext, Doc(path=ext, fmt="tex"))[0] if ext.suffix == ".tex" else read_text(ext)
        for lm in re.finditer(r"\\(?:new)?label\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}", etxt):
            doc.labels.setdefault((m.group(1) or "") + lm.group(1), 0)
    refs = [(m.start(), key) for m in REF.finditer(src) for key in m.group(1).split(",")]
    refs += [(m.start(), m.group(1)) for m in HYPERREF.finditer(src)]
    for m in REF_RANGE.finditer(src):
        refs += [(m.start(), m.group(1)), (m.start(), m.group(2))]
        doc.ref_ranges.append((m.group(1).strip(), m.group(2).strip()))
    for m in re.finditer(rf"{REF_CMD}\{{([^{{}},]+)\}}\)?\s*(?:-{{1,3}}|–|—|to|through)\s*(?:\\,|~)?\(?{REF_CMD}\{{([^{{}},]+)\}}", src):
        doc.ref_ranges.append((m.group(1).strip(), m.group(2).strip()))
    # \figref and friends defined in a class or style file that is not read here
    known = {pos for pos, _ in refs}
    refs += [(m.start(), m.group(1)) for m in re.finditer(r"\\[a-zA-Z]*[rR]ef[a-zA-Z]*\s*\{([^{}]+)\}", src)
             if m.start() not in known and m.group(1).strip() in doc.labels]
    doc.refs = [(key.strip(), lineno(pos)) for pos, key in sorted(refs) if key.strip() and "#" not in key]

    floats: list[tuple[int, int]] = []  # line ranges of the outermost floats
    pat = re.compile(r"\\begin\s*\{(%s)(\*?)\}" % "|".join(FLOAT_ENV))
    pos = 0
    while True:
        m = pat.search(src, pos)
        if not m:
            break
        env = m.group(1) + m.group(2)
        em = re.compile(r"\\end\s*\{%s\}" % re.escape(env)).search(src, m.end())
        end = em.end() if em else m.end()
        body = src[m.end(): em.start() if em else m.end()]
        pos = end
        if "\\caption" not in body and re.search(r"摘(?:\\quad|[\s~{}\u3000])*要", body):
            continue  # a class may set its title page in a table* across both columns
        first, last = lineno(m.start()), lineno(end)
        floats.append((first, last))
        # A bare longtable/threeparttable/tblr is an exhibit only when it has a caption.
        if m.group(1) in {"longtable", "threeparttable", "talltblr", "longtblr", "supertabular", "xltabular"} \
                and not re.search(r"\\caption\b|(?<![\w\\])caption\s*=", body):
            continue
        labels = [x.strip() for x in re.findall(r"\\label\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}", body)]
        labels += re.findall(r"(?<![\\\w])label\s*=\s*\{?\s*([^,{}\[\]\s]+)", body)
        doc.tex_tables.append({
            "kind": FLOAT_ENV[m.group(1)],
            "label": labels[-1] if labels and FLOAT_ENV[m.group(1)] == "figure" else (labels[0] if labels else ""),
            "labels": labels,
            "text": _tex_plain(body) + "\n" + "\n".join(_tex_plain(r) for r in re.split(r"\\\\", body)),
            "line": first,
            "rows": _tex_grid(body) if FLOAT_ENV[m.group(1)] == "table" else [],
        })

    runin = _tex_lines(doc, no_front, floats)
    close_abstract(doc, runin)
    lost, read = list(dict.fromkeys(doc.missing_inputs)), len({f for f, _ in doc.origins}) - 1
    n = sum(count_chars(ln.text) for ln in doc.lines)
    if len(lost) > max(2, read) and n < 500:
        raise UnreadableFile(f"only {n} words of text: {len(lost)} of its {len(lost) + read} \\input files were not found ({', '.join(lost[:6])}"
                             f"{', …' if len(lost) > 6 else ''}). LaTeX may find them through TEXINPUTS; put them next to the main file, or pass the compiled PDF")
    return doc


def _tex_lines(doc: Doc, src: str, floats: list[tuple[int, int]]) -> bool:
    """Fill ``doc.lines``: headings, and one line per paragraph, table row or caption. True when
    the abstract's label opened its paragraph ("\\textbf{Abstract.}\\quad We show …")."""
    src, front = _tex_keyword_lines(src)
    src = _tex_structure(src)
    src, math_lines = _mark_math(src)
    doc.lines += front
    body_start = src.find("\\begin{document}")
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", src[:max(body_start, 0)], re.S)
    if m:  # an abstract given in the preamble
        no = src[: m.start()].count("\n") + 1
        text, prose = _split_math(_tex_plain(m.group(1)))
        doc.lines += [Line(no, "Abstract", heading=1), Line(no, text, prose=prose), Line(no, "", heading=9)]
    in_bib = False
    heading_re = re.compile(r"\\(part|chapter|section|subsection|subsubsection|paragraph|subparagraph)\*?\s*(?:\[[^\]]*\])?\s*\{")
    levels = {"part": 1, "chapter": 1, "section": 1, "subsection": 2, "subsubsection": 3, "paragraph": 4, "subparagraph": 5}
    lines = src.split("\n")
    in_float = {k for a, b in floats for k in range(a, b + 1)}
    buf: list[tuple[int, str]] = []
    runin, by_hand = False, "\\begin{abstract}" not in src

    def flush() -> None:
        nonlocal buf, runin
        rows, buf = buf, []
        if not rows:
            return
        text, marks = _join(rows, _tex_plain)
        text, prose = _split_math(text)
        if not text.strip():
            return
        raw = rows[0][1] if len(rows) == 1 else " ".join(r for _, r in rows)
        lm = re.match(r"\s*(?:\\(?:noindent|indent|par|item|medskip|smallskip|bigskip|vspace\*?\{[^}]*\}|zihao\{[^}]*\}))*\s*(?:\[\])?\s*"
                      r"[{\s]*(?:\\zihao\{[^}]*\})?\s*\\(?:textbf|textit|textsc|emph|underline|bfseries|itshape|bf|it|em|heiti|songti|kaishu|fangsong|CJKfamily\{[^}]*\})(?![a-zA-Z])\s*(\{)?", raw)
        lead = ""
        if lm:
            lead = _group(raw, lm.end() - 1)[0] if lm.group(1) else re.split(r"[}.:]", raw[lm.end():])[0]
            lead = _split_math(_tex_plain(lead))[0]
        if by_hand and not any(ln.heading for ln in doc.lines):
            rest = runin_abstract(text, lead)
            if rest is not None or is_abstract_h(text):
                doc.lines.append(Line(rows[0][0], "Abstract", heading=1))
                if rest is None:
                    return
                text, prose, marks, lead, runin = rest, (runin_abstract(prose, lead) or "") if prose else "", [], "", True
        doc.lines.append(Line(rows[0][0], text, lead=lead, marks=marks, prose=prose))

    def heading(no: int, text: str, level: int) -> None:
        flush()
        doc.lines.append(Line(no, text, heading=level))

    item: list[tuple[int, str]] = []  # source lines of the \bibitem being read

    def flush_item() -> None:
        nonlocal item
        rows, item = item, []
        plain = _tex_plain(BIBITEM.sub("", " ".join(r for _, r in rows))) if rows else ""
        if plain:
            doc.lines.append(Line(rows[0][0], plain, kind="ref"))

    first = src[:body_start].count("\n") + 1 if body_start >= 0 else 1
    i = first - 1
    if body_start >= 0:
        lines[i] = lines[i].split("\\begin{document}", 1)[1]
    pending: list[str] = []
    while i < len(lines) or pending:
        if pending:
            line = pending.pop(0)
        else:
            line = lines[i]
            i += 1
        no = i
        if not line.strip():
            flush()
            continue
        sm = re.search(rf"{_STMT}([^{_END}]*){_END}|{_STMT_END}|\\begin\{{abstract\}}|\\end\{{abstract\}}|"
                       r"\\begin\{thebibliography\}(?:\{[^}]*\})?|\\end\{thebibliography\}|"
                       r"\\(?:bibliography|printbibliography)(?![a-zA-Z])\s*(?:\[[^\]]*\])?\s*(?:\{[^}]*\})?|"
                       r"\\appendix(?![a-zA-Z])|\\begin\{appendi(?:x|ces)\}|\\end\{appendi(?:x|ces)\}", line)
        hm = heading_re.search(line)
        if sm and not (hm and hm.start() < sm.start()):
            tok = sm.group(0)
            if item:
                item.append((no, line[: sm.start()]))
                flush_item()
            elif line[: sm.start()].strip():
                buf.append((no, line[: sm.start()]))
            if tok[0] == _STMT:
                heading(no, sm.group(1), 1)
            elif tok[0] == _STMT_END:
                flush()
                if any(x.heading for x in doc.lines) and doc.lines[-1].heading != 9:
                    doc.lines.append(Line(no, "", heading=9))
            elif tok == "\\begin{abstract}":
                heading(no, "Abstract", 1)
            elif tok == "\\end{abstract}":
                heading(no, "", 9)  # sentinel: abstract ended
            elif tok.startswith("\\begin{thebibliography}"):
                in_bib = True
                heading(no, "References", 1)
            elif tok == "\\end{thebibliography}":
                flush()
                in_bib = False
            elif "appendi" in tok:
                if not tok.startswith("\\end"):
                    heading(no, "Appendix", 1)
            elif not in_bib:
                heading(no, "References", 1)
            if line[sm.end():].strip():
                pending.insert(0, line[sm.end():])
            continue
        if hm:
            if line[: hm.start()].strip() and _tex_plain(line[: hm.start()]):
                buf.append((no, line[: hm.start()]))
            tail = line[hm.end() - 1:]
            block = tail + "\n" + "\n".join(lines[i:i + 3])
            arg, end = _group(block, 0)
            extra = block[:end].count("\n")
            i += extra
            htext = _split_math(_tex_plain(_tex_drop_cmd(arg, "footnote|thanks|footnotemark")))[0]
            heading(no, htext, levels[hm.group(1)])
            rest = block[end:].split("\n", 1)[0]
            if rest.strip():
                pending.insert(0, rest)
            continue
        if in_bib:
            # an entry runs to the next \bibitem, over as many source lines as it takes
            before, *entries = re.split(r"(?=\\bibitem(?![a-zA-Z]))", line)
            if item:
                item.append((no, before))
                before = ""
            for entry in entries:
                flush()
                flush_item()
                item = [(no, entry)]
            plain = _tex_plain(before)
            if plain:
                doc.lines.append(Line(no, plain, kind="ref"))
            continue
        cell = "\\\\" in line and re.search(r"(?<!\\)&", line)
        if no in math_lines:
            flush()
            text = _split_math(_tex_plain(line))[0]
            if text:
                doc.lines.append(Line(no, text, kind="math"))
            continue
        if no in in_float or cell:
            flush()
            text, prose = _split_math(_tex_plain(line))
            kind = "caption" if "\\caption" in line else ("table" if cell else "float")
            if text:
                doc.lines.append(Line(no, text, kind=kind, prose=prose, cells=_tex_grid(line)[0] if cell else []))
            continue
        if re.match(r"\s*\\(?:newpage|clearpage|cleardoublepage|pagebreak)(?![a-zA-Z])", line) and doc.lines:
            flush()
            head = next((k for k in range(len(doc.lines) - 1, -1, -1) if doc.lines[k].heading), None)
            if head is not None and is_abstract_h(doc.lines[head].text) and head < len(doc.lines) - 1:
                heading(no, "", 9)  # a page break ends an abstract set as a section
        plain = _split_math(_tex_plain(line))[0]
        # Only a blank line, \par or a forced break ends a paragraph; anything else is a wrapped line.
        starts = re.match(r"\s*(?:\\(?:noindent|par|item|begin|end|medskip|smallskip|bigskip|vspace|newpage|clearpage|"
                          r"maketitle|centering|setstretch)(?![a-zA-Z]))", line)
        if buf and (starts or KW_LINE.match(plain) or JEL_LINE.match(plain) or NOTE_LINE.match(plain)):
            flush()
        if plain:
            buf.append((no, line))
        if re.search(r"\\\\\*?(?:\[[^\]]*\])?\s*$|\\(?:par|newline)\s*$", line):
            flush()
    flush()
    flush_item()
    return runin


W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R_ID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
MC_FALLBACK = "{http://schemas.openxmlformats.org/markup-compatibility/2006}Fallback"
# "Strict Open XML" uses other namespace names for the same elements.
STRICT_NS = ((b"http://purl.oclc.org/ooxml/wordprocessingml/main", b"http://schemas.openxmlformats.org/wordprocessingml/2006/main"),
             (b"http://purl.oclc.org/ooxml/officeDocument/relationships",
              b"http://schemas.openxmlformats.org/officeDocument/2006/relationships"))


def _docx_runs(p, out: list, boxes: list, links: list, sup: bool = False, bold: bool = False) -> None:
    """Collect (text, bold, superscript) pieces of a paragraph in reading order. Line breaks
    and tabs are whitespace; a text box is read once and as its own paragraph; text moved
    away in a tracked move is not read."""
    for el in p:
        tag = el.tag
        if tag in (MC_FALLBACK, W + "moveFrom", W + "del", W + "pPr"):
            continue
        if tag == W + "txbxContent":
            boxes.append(el)
        elif tag == W + "t":
            out.append((fold_wide((el.text or "").replace("\u00ad", "")), bold, sup))
        elif tag in (W + "br", W + "cr"):
            out.append(("\n", bold, sup))
        elif tag in (W + "tab", W + "ptab"):
            out.append((" ", bold, sup))
        elif tag == W + "sym":  # a character of a symbol font: the dash of "[6–10]", "≥"; never nothing, which would join digits
            code = int(el.get(W + "char") or "0", 16)
            low, symbol = code & 0xFF, (el.get(W + "font") or "").lower() == "symbol"
            out.append((chr(max(code, 0x20)) if not 0xF000 <= code < 0xF100 else {0xB3: "≥", 0xA3: "≤", 0xB1: "±", 0xB4: "×"}.get(low)
                        or (chr(low) if 0x20 <= low < 0x40 else "") if symbol else "□", bold, sup))
        elif tag == W + "noBreakHyphen":
            out.append(("-", bold, sup))
        elif tag == W + "r":
            pr = el.find(W + "rPr")
            b = pr.find(W + "b") if pr is not None else None
            v = pr.find(W + "vertAlign") if pr is not None else None
            _docx_runs(el, out, boxes, links, v is not None and v.get(W + "val") == "superscript",
                       b is not None and b.get(W + "val") not in {"0", "false", "off"})
        else:
            if tag == W + "hyperlink" and el.get(R_ID):
                links.append(el.get(R_ID))
            _docx_runs(el, out, boxes, links, sup, bold)


def _docx_text(p) -> str:
    out: list = []
    boxes: list = []
    _docx_runs(p, out, boxes, [])
    text = "".join(t for t, _, _ in out).replace("\n", " ")
    return " ".join([text] + [_docx_text(b) for b in boxes]).strip()


def _docx_blocks(parent):
    """Paragraphs and tables of a story, looking inside content controls."""
    for el in parent:
        if el.tag in (W + "p", W + "tbl"):
            yield el
        elif el.tag not in (W + "sectPr", W + "sdtPr", MC_FALLBACK, W + "moveFrom", W + "del"):
            yield from _docx_blocks(el)


def load_docx(path: Path) -> Doc:
    doc = Doc(path=path, fmt="docx", loc_unit="paragraph")
    levels: dict[str, int] = {}
    style_names: dict[str, str] = {}
    with zipfile.ZipFile(path) as z:
        names = z.namelist()

        def part(name: str):
            raw = z.read(name)
            for a, b in STRICT_NS:
                raw = raw.replace(a, b)
            return ET.fromstring(raw)

        root = part("word/document.xml")
        if "word/styles.xml" in names:
            # styleIds are locale-dependent ("Heading1", or "1"/"2" in Chinese Word); the
            # w:name ("heading 1", "Title") is not. Template styles are based on a heading.
            based: dict[str, str] = {}
            for st in part("word/styles.xml").iter(W + "style"):
                sid = st.get(W + "styleId")
                if not sid:
                    continue
                nm, base = st.find(W + "name"), st.find(W + "basedOn")
                style_names[sid] = ((nm.get(W + "val") if nm is not None else "") or "").lower()
                based[sid] = (base.get(W + "val") if base is not None else "") or ""
                hm = re.match(r"(?:heading|标题)\s*(\d)", style_names[sid])
                ol = st.find(f"{W}pPr/{W}outlineLvl")
                if hm:
                    levels[sid] = int(hm.group(1))
                elif ol is not None and (ol.get(W + "val") or "9").isdigit() and int(ol.get(W + "val")) < 9:
                    levels[sid] = int(ol.get(W + "val")) + 1
            for sid in based:
                cur, hops = sid, 0
                while cur and cur not in levels and hops < 12 and style_names.get(cur) != "title":
                    cur, hops = based.get(cur, ""), hops + 1
                if cur in levels:
                    levels[sid] = levels[cur]
        rels: dict[str, str] = {}
        if "word/_rels/document.xml.rels" in names:
            for r in ET.fromstring(z.read("word/_rels/document.xml.rels")):
                if r.get("TargetMode") == "External":
                    rels[r.get("Id") or ""] = r.get("Target") or ""
        if "word/comments.xml" in names:
            for c in part("word/comments.xml").iter(W + "comment"):
                doc.comments.append((_docx_text(c)[:80], 0))
        if "docProps/core.xml" in names:
            core = z.read("docProps/core.xml").decode("utf-8", "replace")
            for tag in ("creator", "lastModifiedBy"):
                m = re.search(r"<(?:dc|cp):%s>([^<]*)</" % tag, core)
                if m and m.group(1).strip():
                    doc.metadata[tag] = m.group(1).strip()
        stories = []
        for name in sorted(names):
            m = re.fullmatch(r"word/(footnote|endnote|header|footer)s?\d*\.xml", name)
            if m:
                stories.append((m.group(1), part(name)))
    parts = [root] + [s for _, s in stories]
    doc.tracked = sum(1 for s in parts for el in s.iter()
                      if el.tag in {W + "ins", W + "del", W + "moveFrom", W + "moveTo"})
    doc.reformatted = sum(1 for s in parts for el in s.iter() if str(el.tag).endswith("PrChange"))
    body = root.find(W + "body")
    n = 0
    seen_title = in_front = runin = False
    blocks = list(_docx_blocks(body)) if body is not None else []

    def style_of(el) -> str:
        style = el.find(f"{W}pPr/{W}pStyle")
        return (style.get(W + "val") if style is not None else "") or ""
    texts = [_docx_text(el) if el.tag == W + "p" else "" for el in blocks]
    # headings typed as plain paragraphs, in a file that does not number styled ones
    typed = {} if any(levels.get(style_of(el)) and re.match(rf"[{_CN_NUM}]+、|\d", t) for el, t in zip(blocks, texts) if t) else numbered_headings(texts)
    plain_heads = {id(blocks[k]): level for k, (level, _, at) in typed.items() if at == k}
    # a caption stands above its table, or in the middle of the line
    filled = [k for k, el in enumerate(blocks) if el.tag != W + "p" or texts[k]]
    placed = {id(blocks[a]) for a, b in zip(filled, filled[1:]) if blocks[b].tag != W + "p" and texts[a][:1] == "表"}
    placed |= {id(el) for el in blocks if (jc := el.find(f"{W}pPr/{W}jc")) is not None and jc.get(W + "val") == "center"}

    def add(line: Line) -> None:
        doc.lines.append(line)

    def paragraph(el) -> None:
        nonlocal n, seen_title, in_front, runin
        n += 1
        sid = style_of(el)
        sname = style_names.get(sid, sid).lower()
        runs: list = []
        boxes: list = []
        links: list = []
        _docx_runs(el, runs, boxes, links)
        full = "".join(t for t, _, _ in runs)
        txt = re.sub(r"\s+", " ", full).strip()
        here = n
        doc.links += [(rels[x], here, txt) for x in links if rels.get(x)]
        pos = 0
        for t, _, sup in runs:
            # a superscript number after a word or punctuation is a citation; after a digit it is a power
            if sup and re.fullmatch(r"\s*\d{1,3}(?:\s*[-–,−—~～，、]\s*\d{1,3})*\s*", t) and re.search(r"[^\W\d]$|[.,;:)”\"。，；：）》]$", full[:pos]):
                doc.super_cites += [(k, here) for k in _number_list(t)]
            pos += len(t)
        if txt:
            lead = ""
            for t, b, _ in runs:
                if not b and t.strip():
                    break
                lead += t
            lead = lead.strip()
            all_bold = bool(lead) and re.sub(r"\s+", " ", lead) == txt
            level = levels.get(sid, 0)
            if not level and not style_names:
                hm = re.match(r"(?:heading|标题)?\s*(\d)$", sname)
                level = int(hm.group(1)) if hm else 0
            ol = el.find(f"{W}pPr/{W}outlineLvl")
            if not level and ol is not None and (ol.get(W + "val") or "").isdigit() and int(ol.get(W + "val")) < 9:
                level = int(ol.get(W + "val")) + 1
            is_caption = sname == "caption" or bool(caption_match(txt)) or id(el) in placed and len(txt) < 100 and "。" not in txt and bool(CAPTION_CN_LOOSE.match(txt))
            if not level and not is_refs_h_current(doc):
                level = plain_heads.get(id(el), 0)
            if not level and not is_caption and len(txt) < 80:
                if is_abstract_h(txt) or is_refs_h(txt):
                    level = 1
                elif not doc.lines and not seen_title:
                    level = 0  # the first paragraph is the title
                elif KNOWN_HEADINGS.match(heading_core(txt)) or statement_heading(txt):
                    level = 1 if all_bold or not re.search(r"[.,;:]$", txt) else 0
                elif all_bold and any(ln.heading for ln in doc.lines) and not re.search(r"[.,;:。，；：]$", txt) \
                        and len(txt.split()) <= 12:
                    level = 2 if re.match(r"\d+\.\d", txt) else 1
            # pandoc sets "# Title" as a Heading 1
            first = level == 1 and all(MASTHEAD.match(ln.text) for ln in doc.lines) and not re.match(r"\d", txt) and not (is_abstract_h(txt) or is_intro_h(txt) or is_refs_h(txt)
                                                                                       or KNOWN_HEADINGS.match(heading_core(txt)) or statement_heading(txt))
            if (sname == "title" and not MASTHEAD.match(txt) or first) and not seen_title:
                doc.title, seen_title, in_front = txt, True, True
            elif level:
                in_front = False
                add(Line(here, txt, heading=min(level, 6)))
            elif not seen_title and re.match(r"\W*摘", txt) and runin_abstract(txt, lead) is not None and [ln.heading for ln in doc.lines if ln.heading] == [1]:
                # the name of the journal, then the title as Heading 1, then the authors
                k = next(k for k, ln in enumerate(doc.lines) if ln.heading)
                doc.title, seen_title = doc.lines.pop(k).text, True
                for ln in doc.lines[k:]:
                    ln.kind = "front"
                    doc.front += ln.text + "\n"
                add(Line(here, "Abstract", heading=1))
                add(Line(here, runin_abstract(txt, lead) or ""))
                in_front, runin = False, True
            elif not any(ln.heading for ln in doc.lines) and runin_abstract(txt, lead) is not None:
                add(Line(here, "Abstract", heading=1))
                add(Line(here, runin_abstract(txt, lead) or ""))
                in_front, runin = False, True
            elif in_front:
                if not (KW_LINE.match(txt) or JEL_LINE.match(txt)):
                    doc.front += txt + "\n"
                add(Line(here, txt, kind="front", lead=lead))
            elif is_refs_h_current(doc) and re.search(r"\n\s*(?:\[\d|\d{1,3}[.．]\s)", full):
                for part in re.split(r"\n(?=\s*(?:\[\d|\d{1,3}[.．]\s))", full):  # entries parted by Shift+Enter
                    add(Line(here, re.sub(r"\s+", " ", part).strip()))
            else:
                add(Line(here, txt, kind="caption" if is_caption else "text", lead=lead if not all_bold else ""))
        for b in boxes:
            for p in _docx_blocks(b):
                block(p)

    def block(el) -> None:
        nonlocal n
        if el.tag == W + "p":
            paragraph(el)
            return
        for row in el.iter(W + "tr"):
            cells = []
            for c in row.iter(W + "tc"):
                span = c.find(f"{W}tcPr/{W}gridSpan")
                wide = (span.get(W + "val") or "1") if span is not None else "1"
                cells += [" ".join(_docx_text(p) for p in c.iter(W + "p"))] + [""] * (int(wide) - 1 if wide.isdigit() else 0)
            n += 1
            txt = " ".join(c.strip() for c in cells if c.strip())
            if txt:
                add(Line(n, txt, kind="table", cells=cells))

    for el in blocks:
        block(el)
    if not seen_title and doc.lines:
        _guess_front(doc)
    _nest_abstract(doc)
    close_abstract(doc, runin)
    extra: list[Line] = []
    for kind, story in stories:
        if kind in {"footnote", "endnote"}:
            for note in story.iter(W + kind):
                for p in note.iter(W + "p"):
                    txt = _docx_text(p)
                    if txt:
                        extra.append(Line(0, txt, kind="note", where=f"{kind} {note.get(W + 'id') or ''}".strip()))
        else:
            txt = " ".join(filter(None, (_docx_text(p) for p in story.iter(W + "p"))))
            if txt and not re.fullmatch(r"(?:page\s*)?\d*(?:\s*(?:of|/)\s*\d+)?", txt, re.I):
                extra.append(Line(0, txt, kind="note", where=f"page {kind}"))
    if extra:
        doc.lines += [Line(0, "(notes)", heading=9)] + extra
    return doc


# The separators typed between citation numbers: "[6−7]", "[6～7]" are "[6-7]", and "[6，7]", "[6、7]" are "[6,7]"
_SEPARATORS = str.maketrans("−—~～至，、；;", "-----,,,,")


def _number_list(s: str) -> list[int]:
    """'2,4-6' -> [2, 4, 5, 6]"""
    out: list[int] = []
    s = s.translate(_SEPARATORS)
    for part in s.split(","):
        nums = [int(x) for x in re.findall(r"\d+", part)]
        if len(nums) == 2 and 0 <= nums[1] - nums[0] < 50:
            out.extend(range(nums[0], nums[1] + 1))
        else:
            out.extend(nums[:1])
    return out


class UnreadableFile(Exception):
    """The file holds no text this tool can read, so no check ran."""


def _run_pdf(tool: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([tool, *args], capture_output=True, text=True, errors="replace", check=False)


def load_pdf(path: Path) -> Doc:
    if not shutil.which("pdftotext"):
        raise SystemExit("preflight: PDF input needs pdftotext (poppler). Install it, or pass the .tex/.docx source.")
    res = _run_pdf("pdftotext", "-enc", "UTF-8", str(path), "-")
    text = res.stdout
    if res.returncode and not text.strip():
        raise UnreadableFile(f"pdftotext failed ({(res.stderr.strip().splitlines() or ['unknown error'])[-1]})")
    if _two_column(path):
        # pdftotext's reading-order heuristic interleaves the columns of a two-column paper;
        # the content-stream order (-raw) of LaTeX/Word output reads column by column.
        text = _run_pdf("pdftotext", "-raw", "-enc", "UTF-8", str(path), "-").stdout
    n_pages = max(1, text.count("\f"))
    if count_chars(text) < 5 * n_pages:
        raise UnreadableFile(f"only {count_chars(text)} words of text in {n_pages} page(s) — a scanned or image-only PDF? "
                             "Run OCR, or pass the .tex/.docx source")
    rows = [r.strip() for r in text.split("\n") if r.strip()]
    alone = sum(bool(re.fullmatch(r"[\u3000-\u9fff\uff00-\uffef]", r)) for r in rows)
    if len(rows) > 100 and alone > 0.3 * len(rows):  # under a tenth in a sound file, even with upright tables
        raise UnreadableFile(f"its text layer is broken: {alone} of {len(rows)} lines hold a single character, so words cannot be put together. "
                             "Run OCR, or pass the .tex/.docx source")
    doc = load_plain(path, text, "pdf", title_rows(_run_pdf("pdftotext", "-bbox-layout", "-l", "1", str(path), "-").stdout))
    if shutil.which("pdfinfo"):
        info = _run_pdf("pdfinfo", str(path)).stdout
        m = re.search(r"^Pages:\s+(\d+)", info, re.M)
        doc.pages = int(m.group(1)) if m else None
        for key in ("Author", "Creator", "Title"):
            m = re.search(rf"^{key}:[^\S\n]+(\S.*)$", info, re.M)
            if m and m.group(1).strip():
                doc.metadata[key.lower()] = m.group(1).strip()
    else:
        doc.pages = n_pages
    _pdf_objects(path, doc)
    return doc


def _title_key(s: str) -> str:
    """A title line without spaces and footnote marks, which pdftotext sets differently from call to call."""
    return re.sub(r"[\s∗*†‡§¶]", "", fold_wide(unicodedata.normalize("NFC", html.unescape(s))))


def title_rows(page: str) -> list[str]:
    """The lines of the first page that are set in the title's type size, as ``_title_key``s,
    from ``pdftotext -bbox-layout`` output. A title that wraps is followed at once by lines of
    the same height; an author line is smaller. [] = cannot tell."""
    rows: list[tuple[float, float, str]] = []
    for m in re.finditer(r"<line [^>]*>(.*?)</line>", page, re.S):
        words = re.findall(r'<word [^>]*yMin="([\d.]+)"[^>]*yMax="([\d.]+)"[^>]*>(.*?)</word>', m.group(1), re.S)
        if words and not words[0][2].startswith("arXiv:"):  # the stamp in the margin runs up the page
            rows.append((float(words[0][0]), max(float(b) - float(a) for a, b, _ in words), "".join(w for _, _, w in words)))
    if len(rows) < 6:
        return []
    body = sorted(h for _, h, _ in rows)[len(rows) // 2]
    first = next((k for k, (_, h, _) in enumerate(rows) if h > 1.12 * body), None)
    if first is None:
        return []
    size, out = rows[first][1], [_title_key(rows[first][2])]
    for (above, _, _), (top, h, text) in zip(rows[first:], rows[first + 1: first + 6]):
        if abs(h - size) >= 0.04 * size or not 0 < top - above < 2.5 * size:
            break
        out.append(_title_key(text))
    return out


def _pdf_objects(path: Path, doc: Doc) -> None:
    """Link targets and reviewer annotations, from the file's objects (plain and in
    compressed object streams). They are not part of the page text."""
    raw = path.read_bytes()
    if b"/Encrypt" in raw:
        doc.unread.append("PDF link targets and comments (the file is encrypted)")
        return
    chunks = [re.sub(rb"stream\r?\n.*?endstream", b"", raw, flags=re.S)]
    for m in re.finditer(rb"/ObjStm\b.{0,400}?stream\r?\n(.*?)endstream", raw, re.S):
        try:
            chunks.append(zlib.decompressobj().decompress(m.group(1), 20_000_000))
        except zlib.error:
            doc.unread.append("part of the PDF's links and comments (unreadable object stream)")
            break
    data = b"\n".join(chunks)

    def string(b: bytes) -> str:
        b = re.sub(rb"\\([()\\])", rb"\1", b)
        return b[2:].decode("utf-16-be", "replace") if b[:2] == b"\xfe\xff" else b.decode("latin-1")
    for m in re.finditer(rb"/URI\s*\(((?:[^()\\]|\\.)*)\)", data, re.S):
        doc.links.append((string(m.group(1)), 0, ""))
    kinds = rb"Text|FreeText|Highlight|Underline|StrikeOut|Squiggly|Caret|Ink|Stamp"
    for m in re.finditer(rb"/Subtype\s*/(?:%s)\b" % kinds, data):
        lo, hi = data.rfind(b"obj", 0, m.start()), data.find(b"endobj", m.end())
        body = data[max(lo, m.start() - 1500): min(hi if hi > 0 else len(data), m.end() + 1500)]
        if b"/Rect" not in body:
            continue
        cm = re.search(rb"/Contents\s*\(((?:[^()\\]|\\.)*)\)", body, re.S)
        doc.annotations.append(string(cm.group(1)) if cm else "")


def _two_column(path: Path) -> bool:
    """Two-column layout? In pdftotext -layout output the right column of a two-column page
    starts at the same x on line after line, after a gap of 2+ spaces. Single-column pages
    (justified prose) have almost no such gaps. Measured on the benchmark PDFs: two-column
    papers put 44-51% of their full lines in one 9-character band, single-column ones at
    most 7%; the threshold sits between."""
    lay = _run_pdf("pdftotext", "-layout", "-l", "4", "-enc", "UTF-8", str(path), "-").stdout
    lines = [ln.rstrip() for ln in lay.splitlines() if len(ln.strip()) > 50]
    if len(lines) < 30:
        return False
    hits: Counter = Counter()
    for ln in lines:
        hits.update({m.end() // 3 for m in re.finditer(r"(?<=\S) {2,}(?=\S)", ln) if m.end() >= 25})
    if not hits:
        return False
    mode = hits.most_common(1)[0][0]
    band = sum(1 for ln in lines if any(abs(m.end() // 3 - mode) <= 1
                                         for m in re.finditer(r"(?<=\S) {2,}(?=\S)", ln)))
    return band / len(lines) > 0.25


KNOWN_HEADINGS = re.compile(
    r"^(abstract|introduction|related work|background|method(s|ology)?|data|results|discussion|materials? and methods|results and discussions?|"
    r"conclusions?|references(?:\s+(?:and\s+notes|cited))?|reference list|bibliography|acknowledg(e)?ments?|limitations|"
    r"appendi(?:x|ces)(?:\s+[A-Z0-9]{1,3}(?:\.\d+)*)?(?:\s*[.:—–-]\s*\S.*|\s+[A-Z(].*)?|"
    r"(?:supplementary|online|internet|supplemental|web) (?:appendix|appendices|materials?|information)\b.*|"
    r"impact statement|broader impacts?|ethics statement|data availability.*|funding(?: statement| sources?)?|"
    r"conflicts? of interest.*|disclosures?(?: statement)?|(?:内容|中文|论文)?(?:摘要|提要)|引言|前言|绪论|问题的?提出|(?:主要)?参考文献|附录|结论|结语|致谢|英文(?:梗概|摘要).*|"
    r"key points|trial registration|data sharing statement)$", re.I)


# The letter of "Table A1" or "Table AI", but not the first numeral of "Table II"
_SERIES = r"(?:[A-Z](?=\d)|[A-HJKM-UWYZ](?=[IVXL]))"
CAPTION_EN = re.compile(rf"^\s*(Table|TABLE|Figure|FIGURE|Fig\.?|FIG\.?|Exhibit|EXHIBIT|Tab\.)\s*({_SERIES}?)(\d+|[IVXL]+\b)"
                        r"\s*(?:[.:：|—–](?!\s*(?:figure|table) supplement)|-\s|$)")
# Word's caption style without punctuation: "Table 1 Outcome set"
CAPTION_LOOSE = re.compile(rf"^\s*(Table|TABLE|Figure|FIGURE|Fig\.?|FIG\.?|Exhibit|EXHIBIT|Tab\.|表|图)\s*({_SERIES}?)(\d+|[IVXL]+\b)(?=\s|$)")
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50}


def exhibit_number(tok: str) -> int:
    """'4' -> 4, 'IV' -> 4 (journals such as JF number exhibits in Roman numerals)."""
    if tok.isdigit():
        return int(tok)
    total = 0
    for a, b in zip(tok, tok[1:] + " "):
        v = ROMAN.get(a, 0)
        total += -v if ROMAN.get(b, 0) > v else v
    return total


def exhibit_series(word: str) -> str:
    w = word.lower()
    return "Figure" if w.startswith("fig") or w == "图" else ("Exhibit" if w.startswith("exh") else "Table")


# "表1：…" / "表 1 描述性统计" — but not prose that starts with a reference ("表 4 Panel A 显示，…")
# "图 1 给出了 …", "表3为…": a sentence; "表1 描述性统计" and "图2 中国地图" are captions
_CN_PROSE = (r"(?:(?:给出|报告|列示|列出|展示|显示|汇报|呈现)(?!$)|(?:描述|说明|反映|刻画|绘制|总结|汇总|提供|检验|比较|对比)了|"
             r"[为的和与至及]|是(?!否)|中(?![国部小介间央文东西层期位])|第|[（(]?\d+[)）]?\s*列|所示)")
CAPTION_CN = re.compile(rf"^\s*(表|图)\s*([A-Z]?)(\d+)(?![-–.]\d)\s*(?:[.:：]|$|\s+(?!{_CN_PROSE})[^，。,；]{{1,40}}(?<!\.)$)")
# "表1描述性统计", "表1 增长率，2010—2020年": a caption only where its place says so (see ``_captions_by_place``)
CAPTION_CN_LOOSE = re.compile(rf"^\s*(表|图)\s*([A-Z]?)(\d+)(?![-–.]?\d)\s*(?!{_CN_PROSE})(?=\S)")


def caption_match(text: str, loose: bool = False):
    m = CAPTION_EN.match(text)
    if m:
        return m
    m = CAPTION_CN.match(text)
    if m and "。" not in text and len(text) < 60:
        return m
    return CAPTION_LOOSE.match(text) or CAPTION_CN_LOOSE.match(text) if loose else None


def _captions_by_place(doc: Doc) -> None:
    """A short paragraph "表1描述性统计" directly above a table, or "图1平行趋势检验" next to an image, is its caption."""
    lines = doc.lines
    for ln, prev, nxt in zip(lines, [None] + lines, lines[1:] + [None]):
        m = CAPTION_CN_LOOSE.match(ln.text) if ln.kind == "text" and not ln.heading and len(ln.text) < 100 and "。" not in ln.text else None
        if m and (nxt is not None and nxt.kind == "table" if m.group(1) == "表" else
                  any(x is not None and x.kind == "caption" and not caption_match(x.text, loose=True) for x in (prev, nxt))):
            ln.kind = "caption"


_EXH_NO = r"(?:[IVXL]+\b|[A-Z]?\d+[a-z]?)"
EXHIBIT_REF = re.compile(
    rf"\b(Tables?|Tabs?\.|Figures?|Figs?\.?|Exhibits?)\s*({_EXH_NO}(?:\s*(?:,\s*and|,|and|&|–|-|to|through)\s*{_EXH_NO})*)"
    # not in "发表12篇", "代表5个", "地图2", nor "附表2", an exhibit of the appendix
    r"|(?<![发代量报仪填图地试企意力版蓝附插])(表|图)\s*([A-Z]?\d+)(?!\d*\s*[篇个次名家种位项人])"
    r"((?:\s*(?:[-–—~～至到]|[、和与及])\s*(?:表|图)?\s*[A-Z]?\d{1,2}(?![\d年%.]))*)")


# A one-letter word followed by the rest of the word in capitals is how pdftotext renders
# small caps: "R EFERENCES", "A BSTRACT", "1 I NTRODUCTION".
SMALL_CAPS = re.compile(r"\b([A-Z]) ([A-Z]{2,})\b")
SMALL_WORDS = {"OF", "THE", "AND", "FOR", "IN", "ON", "TO", "A", "AN", "WITH", "BY", "AI", "LLM", "FROM", "VS"}


def _join_small_caps(s: str) -> str:
    if not SMALL_CAPS.search(s) or re.search(r"[a-z]", s) or len(s) > 90:
        return s
    rest = [w for w in re.findall(r"[A-Z]{2,}", SMALL_CAPS.sub(" ", s)) if w not in SMALL_WORDS]
    joined = SMALL_CAPS.sub(r"\1\2", s)
    # "TYPE A PERSONALITY" is ordinary capitals; "DATA AVAILABILITY S TATEMENT" is a heading only when joined
    return joined if not rest or statement_heading(joined) and not statement_heading(s) else s


def _strip_running(text: str) -> str:
    """Drop running headers and footers (the same line at the top or bottom of three or more
    pages), page numbers, and review line numbers. A bare number anywhere else stays: it is
    a table cell."""
    pages = [p.split("\n") for p in text.split("\f")]
    for p in pages:  # review line numbers first: in a two-column PDF they come before the running title
        _strip_line_numbers(p)
    edges: list[tuple[list[int], list[int]]] = []
    seen: Counter = Counter()

    def norm(s: str) -> str:
        return re.sub(r"\d+", "#", s.strip())

    def repeats(s: str) -> bool:
        """Can ``s`` be a running header? "37(4), 1569–1614." is the end of a reference."""
        return bool(re.search(r"[^\W\d_]{3}", s) or len(CJK.findall(s)) > 2) and not caption_match(s)  # "2023 年第 7 期"
    for p in pages:
        full = [k for k, ln in enumerate(p) if ln.strip()]
        edges.append((full[:2], full[-3:]))
        for key in {norm(p[k]) for k in full[:2] + full[-3:] if repeats(p[k])}:
            seen[key] += 1
    number = re.compile(r"\s*(?:[-–—•·]\s*)?(?:page\s+)?(\d{1,3})(?:\s*[-–—•·]|\s+of\s+\d+)?\s*$", re.I)
    offsets: Counter = Counter()
    for i, p in enumerate(pages):
        for side, ks in enumerate(edges[i]):
            for k in ks:
                m = number.match(p[k])
                if m:
                    offsets[(side, int(m.group(1)) - i)] += 1
    best = {side: max(((c, off) for (s, off), c in offsets.items() if s == side), default=(0, 0)) for side in (0, 1)}
    n = sum(1 for e in edges if e[0])
    for i, p in enumerate(pages):
        for side, ks in enumerate(edges[i]):
            for k in ks:
                m = number.match(p[k])
                count, off = best[side]
                if (m and int(m.group(1)) - i == off and (count >= 3 or count >= 0.5 * n)
                        and (side or count >= 3)) or (seen[norm(p[k])] >= 3 and repeats(p[k])):
                    p[k] = ""
    return "\f".join("\n".join(p) for p in pages)


def _strip_line_numbers(p: list[str]) -> None:
    """Blank review line numbers: a run of consecutive integers, each alone on its line."""
    nums = [(k, int(ln)) for k, ln in enumerate(p) if re.fullmatch(r"\s*\d{1,4}\s*", ln)]
    run: list[int] = []
    prev = None
    for k, v in nums + [(-1, -10)]:
        if prev is not None and v == prev + 1:
            run.append(k)
        else:
            if len(run) >= 5:
                for r in run:
                    p[r] = ""
            run = [k]
        prev = v


NUM_CELL = re.compile(r"[(（\[]?[-−–+]?\s*[<>]?\$?\d[\d,]*(?:\.\d+)?%?[)）\]]?[*∗†‡]{0,3}|[(（\[]?[-−–+]?\.\d+[)）\]]?[*∗]{0,3}|[-–—✓✗×]")


def _is_cells(s: str) -> bool:
    """A physical line made of table cells: mostly numbers, no sentence."""
    toks = s.split()
    hits = sum(1 for t in toks if NUM_CELL.fullmatch(t))
    if not hits or re.search(r"(?:19|20)\d{2}[a-z]?\)", s):
        return False
    if hits == len(toks):
        return True
    return hits >= 2 and hits >= 0.5 * len(toks) and not re.search(r"[a-z][.,;:]$", s)


def load_plain(path: Path, text: str, fmt: str, title: list[str] | None = None) -> Doc:
    """PDF/plain text: rebuild paragraphs, since pdftotext breaks every visual line."""
    doc = Doc(path=path, fmt=fmt, loc_unit="page" if fmt == "pdf" else "line")
    # pdftotext emits decomposed accents ("Gonza\u0301lez"), which break name matching.
    text = unicodedata.normalize("NFC", re.sub("\u0131(?=[\u0300-\u036f])", "i", text))  # LaTeX puts accents on a dotless i
    text = fold_wide(re.sub("-?\u00ad(?=[ \t]*\n)", "-", text).replace("\u00ad", ""))  # soft hyphens
    if fmt == "pdf":
        text = _strip_running(text)
    text = "\n".join(_join_small_caps(ln) if "\f" not in ln else ln for ln in text.split("\n"))
    text = _join_split_headings(_join_spaced_words(text))
    page = 1
    buf: list[str] = []
    buf_no = buf_end = 0
    mode = "text"        # text | table | note: what the open paragraph holds
    in_note = False      # after a line that holds only a footnote marker
    stamp = 0
    runin = False
    first_block = True

    def flush() -> None:
        nonlocal buf, mode
        if buf:
            joined = ""
            for part in buf:
                tail = joined[-1000:]  # a file without blank lines is one long paragraph
                if re.search(r"(https?:|https?://\S*[/._-])$", tail):
                    joined += part  # a URL broken across lines
                elif joined.endswith("-") and part[:1].islower():
                    joined = joined[:-1] + part
                elif re.search(r"[^\W\d_]-$", tail) and part[:1].isupper():
                    joined += part  # "Tello-|Ramos"
                elif joined and CJK.match(joined[-1:] or " ") and CJK.match(part[:1] or " "):
                    joined += part
                else:
                    joined = (joined + " " + part).strip()
            kind = "caption" if mode == "text" and caption_match(joined) else mode
            doc.lines.append(Line(buf_no, joined, kind=kind, end=buf_end))
        buf = []
        mode = "text"

    def one(s: str, no: int) -> None:
        nonlocal buf_no, buf_end
        flush()
        buf_no = buf_end = no
        buf.append(s)
        flush()

    rows = text.split("\n")  # not splitlines(): it eats the \f page breaks
    plain_heads = numbered_headings(rows)
    titles = {at: k for k, (_, _, at) in plain_heads.items() if at != k}  # "2" and "研究方法" on two rows
    guess = _unlabelled_abstract(rows) if fmt == "pdf" else None
    caption_nos = Counter((m.group(1)[:3].lower(), m.group(2), m.group(3)) for m in map(caption_match, rows) if m)
    for i, line in enumerate(rows, 1):
        if "\f" in line:
            page += line.count("\f")
            line = _join_small_caps(line.replace("\f", ""))
            in_note = False
        s = line.strip()
        no = page if fmt == "pdf" else i
        if fmt == "pdf" and no == 1 and re.match(r"arXiv:\d{4}\.\d{4,5}v\d+\b", s):
            stamp = 4  # the stamp arXiv prints in the margin, sometimes one word per line
        stamp = max(0, stamp - 1)
        if stamp and re.match(rf"arXiv:|\[[a-z-]+(?:\.[A-Za-z-]+)?\]|\d{{1,2}}$|(?:\d{{1,2}}\s+)?{MONTHS}\s+\d{{4}}$", s, re.I):
            continue
        if not s:
            if buf and is_refs_h_current(doc) and not re.search(r"[.)\d]$|https?:\S*$", buf[-1]):
                continue  # an entry that runs over a page break
            if fmt == "pdf" and buf and mode == "text" and not is_refs_h_current(doc) and count_chars(buf[-1]) >= 25 and re.search(rf"[\u4e00-\u9fff，、；（]$", buf[-1]):
                # Chinese journals set a gap between rows, so a blank line in mid-sentence ends no paragraph
                k = next((k for k in range(i, min(i + 3, len(rows))) if rows[k].strip()), None)
                if k is not None and "\f" not in "".join(rows[i: k + 1]) and k not in plain_heads and not caption_match(rows[k].strip()) and not NOTE_LINE.match(rows[k]) \
                        and not KW_LINE.match(rows[k]) and count_chars(rows[k]) >= 8 and not is_refs_h(rows[k]):
                    continue
            if buf and is_refs_h_current(doc) and re.match(r"\[\d+\]", buf[0]) and CJK.search(buf[0]) and not ref_years(" ".join(buf)):
                continue  # "[9] 杜运周，…：…分析[J]." and "管理世界，2020，（9）：141~155." after a gap
            if buf and is_refs_h_current(doc) and re.search(r"https?:\S*[^.\s]$", buf[-1]) and re.match(
                    r"[/a-z%]", next((r.strip() for r in rows[i:] if r.strip()), "")):
                continue  # so does its URL
            flush()
            first_block = first_block and not doc.lines
            continue
        if guess and i - 1 in guess:
            flush()
            doc.lines.append(Line(no, "Abstract", heading=1) if i - 1 == guess[0] else Line(no, "", heading=9))
            doc.abstract_guessed = True
        core = heading_core(s)
        any_heading = any(ln.heading for ln in doc.lines)
        in_refs = is_refs_h_current(doc)
        if i - 1 in plain_heads and not in_refs:
            flush()
            in_note = False
            doc.lines.append(Line(no, plain_heads[i - 1][1], heading=plain_heads[i - 1][0]))
            continue
        if i - 1 in titles and not in_refs:
            continue
        open_par = bool(buf) and mode == "text" and buf_end == no and len(" ".join(buf).split()) >= 6 \
            and not re.search(r"[.!?:。！？：”\"\]）)]$", buf[-1]) and not _title_key(" ".join(buf)).endswith(_title_key(doc.lines[0].text if doc.lines else "") or "\n")
        if not any_heading or fmt == "pdf" and page == 1 and re.match(r"\W*(?:abstract|摘)", s, re.I) and all(
                re.match(r"\d\s", ln.text) and not is_intro_h(ln.text) for ln in doc.lines if ln.heading):  # "1 Harvard University"
            rest = runin_abstract(s)
            if rest is None and doc.lines:
                rest = _spaced_abstract(s)
            if rest is not None:
                flush()
                doc.lines.append(Line(no, "Abstract", heading=1))
                buf, buf_no, buf_end, runin = [rest], no, no, True
                continue
        mine = [k for k, ln in enumerate(doc.lines) if ln.heading and is_abstract_h(ln.text)] if s[:1] == "摘" or ABSTRACT_PART.fullmatch(core) else []
        if mine and s[:1] == "摘" and not _body_started(doc) and not any(CJK.search(ln.text) for ln in doc.lines[mine[0]: mine[0] + 3]):
            rest = runin_abstract(s) or _spaced_abstract(s)
            if rest:  # the English abstract stands first; the paper's own is this one
                flush()
                doc.lines[mine[0]].text = "Abstract (English)"
                doc.lines.append(Line(no, "Abstract", heading=1))
                buf, buf_no, buf_end, runin = [rest], no, no, True
                continue
        if mine and ABSTRACT_PART.fullmatch(core) and not (buf and mode == "text" and open_par):
            after = doc.lines[mine[0] + 1:]
            parts = [heading_core(ln.text).lower() for ln in after if ln.heading]
            # a structured abstract prints its labels on lines of their own
            if core.lower() not in parts and all(ln.heading in {0, 2} for ln in after) and (parts or not after and not buf):
                flush()
                doc.lines.append(Line(no, s, heading=2))
                continue
        if not in_refs and any_heading and re.match(r"\[1\]\s+\S", s) and _numbered_list_ahead(rows, i):
            flush()  # RevTeX and others print the list without a heading
            in_note, in_refs = False, True
            doc.lines.append(Line(no, "References", heading=1))
            if fmt == "pdf" and doc.ref_start_page is None:
                doc.ref_start_page = page
        numbered = (re.match(r"^((?:1?\d)(\.\d+)*\.?|[IVX]+\.|[A-H](\.\d+)*\.?)\s+[A-Z][^.!?,]{2,60}$", s)
                    and not re.match(rf"0|\d{{1,2}}\s+{MONTHS}\s+\d{{4}}$", s, re.I))  # "18 February 2026" is a date
        if numbered and not any_heading and re.match(r"[A-H]\s", s):
            numbered = None  # a title, "A Theory of …": no paper starts with Appendix A
        if numbered and in_refs and not _closes_refs(buf, s, rows, i):
            numbered = None
        fragment = re.search(r"[,;)]\.?$", s) or s[:1].islower()  # "Appendix Section IA.C)." is prose
        known = KNOWN_HEADINGS.match(core) and len(s) < 60
        if known and re.match(r"\w+ (?i:materials?|information|appendix)\s+(?!(?:and|for|to|of|on|in|with)\b)[a-z]", core):
            known = None  # "Supplemental Material gives" a proof
        if known and re.match(r"appendi", core, re.I):
            # "Appendix B.2. We then turn to", "Appendix A and the data …" are wrapped prose
            tail = re.sub(r"^appendi(?:x|ces)(?:\s+[A-Z0-9]{1,3}\b(?:\.\d+)*)?\s*[.:—–-]?\s*", "", core, flags=re.I)
            if open_par or re.match(r"[a-z]", tail) or re.search(r"[.;,]\s+\S|[.□∎]$", tail) or s.endswith(".") \
                    or re.match(r"(?:We|The|This|It|In|As|For|Our|These|To|Table|Figure|Section)\b(?=(?:\s+\S+){3})", tail):
                known = None
        if known and in_refs and _PLAIN_H.fullmatch(core) and not _closes_refs(buf, s, rows, i):
            known = None  # "Data", one word of a stretched line of an entry
        stmt_head = len(s) < 50 and not re.search(r"[.,;:]$", s) and statement_heading(s)
        if stmt_head and open_par:
            stmt_head = False
        cn_head = re.fullmatch(r"(?:[一二三四五六七八九十]+、|（[一二三四五六七八九十]+）)[^。，；]{1,28}", s)
        if cn_head or (not fragment and (known or stmt_head or (numbered and len(s) < 70))):
            flush()
            in_note = False
            level = 2 if re.match(r"^(\d+|[A-H])\.\d+|^（", s) else 1
            doc.lines.append(Line(no, s, heading=level))
            if is_refs_h(s) and fmt == "pdf" and doc.ref_start_page is None:
                doc.ref_start_page = page
            continue
        if not any_heading:
            if (first_block or title) and len(doc.lines) == 1 and _continues_title(doc, s, title or []):
                doc.lines[0].text += ("" if re.search(r"\w-$", doc.lines[0].text) else " ") + s  # a wrapped title
                doc.lines[0].marks.append((0, no))
                continue
            one(s, no)  # front matter lines stay one line each
            continue
        if KW_LINE.match(s) or JEL_LINE.match(s):
            flush()
            buf_no = buf_end = no
            buf.append(s)
            continue
        if buf and (KW_LINE.match(buf[0]) or JEL_THEN_KW.match(buf[0])):
            # a keyword list wraps: the next line belongs to it when it looks like list items
            if not MASTHEAD.match(s) and (re.search(r"[,;，；、]$", buf[-1]) or (re.search(r"[,;，；、]", s) and not re.search(r"[.。]\s|\b(?:we|is|are|the)\b", s, re.I)) \
                    or (len(s.split()) <= 4 and not re.match(r"[A-Z]\w+ [A-Z]", s) and not re.search(r"\d", s))):
                buf.append(s)
                buf_end = no
                continue
            flush()
        elif buf and JEL_LINE.match(buf[0]):
            flush()
        if not in_refs and re.fullmatch(r"[∗*†‡§¶]{1,3}|\d", s) and not _body_started(doc):
            flush()
            if not s.isdigit():
                in_note = True  # pdftotext puts a footnote marker on its own line
                continue
        # "… in the final column of | Table 2. The estimates …" is a wrapped sentence
        led_in = open_par and buf and re.search(r"(?:\b(?:in|see|and|or|of|from|to|by|with|than|that|as|for|on|both|our|the|also|appendix|online|"
                                        r"supplementary)|[,(，、（见如在由从据和与及])$", buf[-1], re.I)
        cm = caption_match(s)
        if led_in and cm and (re.match(r"\s*[:：|]", s[cm.end(3):]) or caption_nos[cm.group(1)[:3].lower(), cm.group(2), cm.group(3)] < 2):
            led_in = None  # "Table 2:" is a caption after any line, and so is the only line that can be Table 2's caption
        if cm and len(s) < 160 and not led_in:
            one(s, no)  # a caption is its own line; the description that follows is not part of it
            continue
        cells = fmt == "pdf" and not in_refs and _is_cells(s)
        if cells and mode == "text" and open_par:  # one line of a paragraph may hold mostly numbers
            cells = _is_cells(next((x.strip() for x in rows[i: i + 3] if x.strip()), ""))
        want = "note" if in_note else ("table" if cells else "text")
        if buf and want != mode:
            flush()
        if in_refs and buf and (starts_entry(buf, s, _ahead(rows, i)) or _BIOGRAPHY.search(s) and not _BIOGRAPHY.search(buf[-1])):
            flush()
        if not in_refs and buf and want == mode == "text" and re.search(r"[.!?)]$", buf[-1]):
            label = re.match(r"([A-Z][^.:]{2,60})[.:](?:\s+[A-Z]|$)", s)
            if label and statement_names(label.group(1)):
                flush()  # "Funding. …" right below "Data availability. …"
        if not buf:
            buf_no, mode = no, want
        buf.append(s)
        buf_end = no
    flush()
    if fmt == "pdf":
        _absorb_table_labels(doc)
    _guess_front(doc)
    close_abstract(doc, runin)
    return doc


_PLAIN_H = re.compile(r"abstract|introduction|background|data|methods?|methodology|results|discussion|limitations|conclusions?", re.I)


def _spaced_abstract(s: str) -> str | None:
    """The text after a label that is set apart by type alone: "摘要 特征生成的目标是…", "Abstract Feature generation aims …"."""
    m = re.match(r"\s*(?:摘\s*要\s+(?=[\u4e00-\u9fff])|(?:Abstract|ABSTRACT)\s+(?=[A-Z][\w-]*(?:\s+\S+){7}))", s)
    return s[m.end():] if m else None


def _body_started(doc: Doc) -> bool:
    return any(ln.heading and not is_abstract_h(ln.text) for ln in doc.lines)


def _unlabelled_abstract(rows: list[str]) -> tuple[int, int] | None:
    """REVTeX and some house styles print the abstract without a heading. It is taken to be the
    prose on the first page between the author block and the introduction (or the keywords), as
    (first row, row after it), when no abstract is labelled and the text ends in a full
    sentence there. Anything less clear is left alone: None."""
    first = "\n".join(rows).split("\f", 1)[0].count("\n") + 1
    if any(is_abstract_h(heading_core(s)) or runin_abstract(s) is not None or _spaced_abstract(s) is not None for s in rows[: 2 * first]):
        return None

    def prose(s: str) -> bool:
        return len(s.split()) >= 8 and len(re.findall(r"\b(?:the|of|and|to|in|we|is|are|that|a|for|with|by|on|as|this)\b", s, re.I)) >= 2 \
            and not front_evidence(s) and not front_noise(s)
    full = [(k, s.strip()) for k, s in enumerate(rows[:first]) if s.strip() and not s.strip().startswith("arXiv:")]
    start = next((n for n in range(len(full) - 2) if re.match(r"[A-Z“\"]", full[n][1]) and all(prose(s) for _, s in full[n: n + 3])), None)
    if not start:  # not found, or no title above it
        return None
    for n in range(start + 3, len(full)):
        s = full[n][1]
        after = full[n + 1][1] if n + 1 < len(full) else ""
        if (is_intro_h(s) and len(s) < 60) or re.match(r"Introduction\s*[.:]?\s*[—–]", s) or KW_LINE.match(s) or JEL_LINE.match(s) \
                or re.fullmatch(r"highlights", s, re.I) or (re.fullmatch(r"(?:I|1)\.?", s) and is_intro_h(after) and len(after) < 60):
            text = " ".join(x for _, x in full[start:n])
            ok = re.search(r"[.!?][”\")]?$", text) and len(text.split()) <= 600 and not Checker.ACK.search(text) and not _EMAIL.search(text)
            return (full[start][0], full[n][0]) if ok else None
        if KNOWN_HEADINGS.match(heading_core(s)) or caption_match(s) or FOOTNOTE_LEAD.match(s):
            return None
    return None


def _continues_title(doc: Doc, s: str, title: list[str]) -> bool:
    """Is ``s`` the next line of a wrapped title? By type size when the PDF gives it (``title``,
    from ``title_rows``); otherwise only when the title so far cannot end where it does."""
    prev = doc.lines[0]
    if title:
        n = len(prev.marks) + 1
        return "".join(title[:n]) == _title_key(prev.text) and title[n: n + 1] == [_title_key(s)]
    if front_evidence(s) or front_noise(s):
        return False
    return bool(re.search(r"(?:\b(?:a|an|the|of|and|in|on|for|to|with|from|by|at|or|between|under|using|its|their)|[-:–—,])$",
                          prev.text, re.I) or s[:1].islower())


def _absorb_table_labels(doc: Doc) -> None:
    """After a table caption, short label lines between rows of numbers are row and column
    headings, not prose."""
    lines = doc.lines
    k = 0
    while k < len(lines):
        ln = lines[k]
        m = caption_match(ln.text) if not ln.heading else None
        k += 1
        if not (m and exhibit_series(m.group(1)) == "Table"):
            continue
        run: list[Line] = []
        while k < len(lines) and not lines[k].heading and not caption_match(lines[k].text) and len(run) < 600:
            t = lines[k].text
            if lines[k].kind == "table" or (len(t.split()) <= 8 and not re.search(r"[.!?。]$", t) and not NOTE_LINE.match(t)):
                run.append(lines[k])
                k += 1
            else:
                break
        while run and run[-1].kind != "table" and not re.search(r"\d", run[-1].text):
            run.pop()
        if any(re.search(r"\d", x.text) for x in run):
            for x in run:
                x.kind = "table"


# Words a Chinese layout spreads over the line, which pdftotext may print one character to a row
_BETWEEN = r"[^\S\n]*(?:\n[^\S\f]*)?"
_SPREAD = [(re.compile(rf"^([^\S\n]*(?:[{_CN_NUM}]+、[^\S\n]*|\d\.?[^\S\n]+)?[\[【]?)({_BETWEEN.join(w)}){end}", re.M), w)
           for w, end in [("摘要", r"(?=\s|[:：\]】])"), ("关键词", r"(?=\s|[:：\]】])")]
           + [(w, r"(?=[^\S\n]*[\]】]?[^\S\n]*[:：]?[^\S\n]*$)") for w in ("主要参考文献", "参考文献", "引言", "结论", "附录", "致谢")]]


def _tighten(row: str) -> str:
    """A justified row, "本 文 研 究 数 字 金 融（Wang 和 Lo，2020）。", without the spaces between its characters.
    A row of names or keywords ("李 明  王 强") has no punctuation and is left alone."""
    han = re.findall(_HAN, row)
    if len(han) < 10 or len(re.findall(rf"{_HAN}(?= {_HAN})", row)) < 0.4 * len(han) or not (re.search(r"[，。、；：（《]", row) or len(han) > 25):
        return row
    mark = r"[\u4e00-\u9fff，。、；：？！（）《》“”‘’—…]"
    return re.sub(rf"(?<={mark}) (?={mark})| (?=[，。、；：）》”])|(?<=[，。、；：（《“]) ", "", row)


def _join_spaced_words(text: str) -> str:
    """"参\n\n考\n\n文\n\n献", "摘　要", "一、引\n言" -> the word on one row, below the rows it took."""
    for pat, word in _SPREAD:
        text = pat.sub(lambda m: "\n" * m.group(2).count("\n") + m.group(1) + word, text)
    return "\n".join(map(_tighten, text.split("\n")))


def _join_split_headings(text: str) -> str:
    """pdftotext often puts a section number on its own line: "1\n\nIntroduction",
    "A\n\nTourism Data". Re-join them, so the heading (and the end of the previous
    section) is not lost. Never across a page break."""
    lines = text.split("\n")
    out: list[str] = []
    i = 0
    entry = 0  # in a reference list whose numbers stand on rows of their own: the last one joined
    listing = False
    while i < len(lines):
        cur = lines[i]
        listing = listing or bool(CJK.search(cur)) and is_refs_h(cur)
        if listing and cur.strip() == str(entry + 1):
            j = next((j for j in range(i + 1, min(i + 4, len(lines))) if lines[j].strip()), None)
            if j and re.match(r"[A-Z\u4e00-\u9fff]", lines[j].strip()):
                out += [""] * (j - i) + [("\f" if "\f" in "".join(lines[i: j + 1]) else "") + f"{cur.strip()} {lines[j].strip()}"]
                i, entry = j + 1, entry + 1
                continue
        if re.fullmatch(r"\f?[^\S\f]*(\d{1,2}(\.\d{1,2})*|[A-H](\.\d{1,2})*)\s*", cur) and (cur[:1] != "\f" or not cur.strip().isdigit()):
            j = i + 1
            while j < len(lines) and not lines[j].strip() and "\f" not in lines[j]:
                j += 1
            nxt = lines[j] if j < len(lines) else ""
            if (nxt and "\f" not in nxt and len(nxt.strip()) < 60 and re.match(r"\s*[A-Z]", nxt)
                    and not re.search(r"[.,;:]\s*$", nxt) and not caption_match(nxt) and not cur.strip().startswith("0")):
                out.append(("\f" if cur[0] == "\f" else "") + f"{cur.strip()} {nxt.strip()}")
                i = j + 1
                continue
        out.append(cur)
        i += 1
    return "\n".join(out)


YEAR = re.compile(r"(?<!\d)((?:19|20)\d{2})(?!\d)")


def ref_years(text: str) -> list[str]:
    """Years an entry carries. arXiv identifiers ("2005.14165") are not years."""
    text = re.sub(r"(?:arxiv\s*[:.]?\s*(?:preprint\s*)?(?:arxiv\s*:?\s*)?|abs/)?(?<!\d)\d{4}\.\d{4,5}(?:v\d+)?", " ", text, flags=re.I)
    text = re.sub(r"\b10\.\d{4,9}/\S+|https?://\S+", " ", text)
    return list(dict.fromkeys(YEAR.findall(text)))


# "Jane M. Foster", given name first, as ACL-style lists print it
GIVEN_FIRST = (r"[A-ZÀ-Þ][a-zà-ÿ'’][\w'’\-]*(?:\s+(?:[A-ZÀ-Þ]\.?|[A-ZÀ-Þ][\w'’\-]+|van|von|de|der|den|da|di|la|le|del|dos))+")


_YEAR_END = re.compile(r"(?:19|20)\d{2}[a-z]?")


def _names_then_year(text: str) -> int:
    """Index after the year when ``text`` is author names closed by a year, else 0. Read token by
    token: one regex over 40 authors with initials has exponentially many ways to fail."""
    token = re.compile(rf"{SURNAME}|[A-ZÀ-Þ]\b|(?:and|et al|\d+ others|eds?|of|for|the|van|von|de|der|den|da|di|la|le|del|dos)\b|[&,.;()\s\-–]")
    k = 0
    while True:
        m = _YEAR_END.match(text, k)
        if m and k:
            return m.end()
        m = token.match(text, k)
        if not m:
            return 0
        k = m.end()


def _ends_in_doi(buf: list[str]) -> bool:
    """Does the entry read so far stop on a complete DOI? No full stop follows one, and it may
    be wrapped: "doi:|10.1111/j.1468-2354.2012.00706.x", "10.1111/|ecin.12396", "10.1287/mnsc.2014|.1967"."""
    return bool(re.search(r"\b10\.\d{4,9}/(?:\S*(?:(?<=[/._-])\n|\n(?=[/._-])))?\S*[\w)]$|\b10\.\d{4,9}/\S*\d\S*[\w)]\.$", "\n".join(buf[-2:]).rstrip()[-600:]))


def starts_entry(buf: list[str], s: str, ahead: str = "") -> bool:
    """In a reference list whose entries wrap, does line ``s`` begin a new entry? ``buf`` is
    the entry read so far and ``ahead`` the lines after ``s``. Entry openings:

    * a number, "Surname, I." / "Surname, Given" / AMA "Surname IK," / a Chinese name, once
      the buffered entry carries a year and does not stop in mid-phrase;
    * author names closed by a year ("Jane Foster and Bob Lee. 2009.", "Autor, D. (2013)"),
      which open an entry even when the one before has no year;
    * a corporate author ("SPRINT Research Group.") after an entry that ended in its page
      numbers. A capital after a period alone is not enough: that is also how a wrapped
      title, journal or "In Proceedings of" line starts.
    """
    if not buf:
        return False
    before, here = (re.match(r"(\d{1,3})\s+[A-Z\u4e00-\u9fff]", x) for x in (buf[0], s))
    if before and here:
        return int(here.group(1)) == int(before.group(1)) + 1  # "1 Zhang S, …", a list numbered without brackets
    if re.match(r"^\[\d+\]\s*\S", s) or re.match(r"\[[A-Z][^\[\]]{1,80}(?:19|20)\d{2}[a-z]?\]\s", f"{s} {ahead}"):
        return True  # "[12] …", "[Haavelmo, 1944] …"
    last = buf[-1].rstrip()
    doi = _ends_in_doi(buf)
    unfinished = not doi and re.search(r"(?:[,;:&(\-–]|\b(?:and|in|of|the|for|by|on|to|with|from|a|an|eds?|vol|pp|no|at)\.?|\b[A-Z]\.,?)$", last) \
        and not re.search(r"\d[a-z]?\)?\.?$", last)
    if unfinished:
        return False
    if not ref_years(" ".join(buf)) and re.fullmatch(r"[^.\d()]+,\s(?:19|20)\d{2}[a-z]?\.(?:\s(?:ISBN|ISSN|doi|URL|MR)\b.*)?", s, re.I):
        return False  # "Springer, Cham, 2015." closes "… In P. Benner, editor, …, pages 319–348."
    if not ref_years(" ".join(buf)) and re.search(r"[\u4e00-\u9fff（，]", ahead + "".join(buf) + s) and re.match(r"[A-Z][^.\d()（）]+,\s?(?:19|20)\d{2},\s?\d+\s*[(（:：]", s):
        return False  # "Academy of Management Journal, 1994, 37（3）: 580-607."
    joined = f"{s} {ahead}"
    if re.match(rf"^{SURNAME}(?:,\s|\s+(?:and|&)\s)(?!\(?\d)", joined) and re.match(r"[).,:]", joined[_names_then_year(joined) or len(joined):]):
        return doi or bool(re.search(r"[.)\d/。]$|[.。]\]$|https?:\S*$", last))
    closed = doi or re.search(r"[.)\]\d/”\"。]$|https?:\S*$", last)
    names = rf"(?:[A-ZÀ-Þ]\.?\s+)?{GIVEN_FIRST}"
    if closed and re.match(rf"^{names}(?:,\s*(?:and\s+)?{names}|\s+(?:and|&)\s+{names}|,?\s+et al)*\.\s+(?:19|20)\d{{2}}[a-z]?\.", joined):
        return True
    if re.match(_HAN, s) and (re.match(r"\[\d+\]|\d{1,3}\s", buf[0]) or "".join(buf).count("《") > "".join(buf).count("》") or re.match(rf"{_HAN}{{2,4}}[，,]\s*(?:19|20)\d{{2}}\s*[，,]\s*[（(\d]", s)):
        return False  # "经济研究，2023，（3）：97-115." closes an entry; in a numbered list only a number opens one
    if not ref_years(" ".join(buf)):
        return False
    if closed and re.match(rf"^{GIVEN_FIRST},\s+{GIVEN_FIRST}(?:,|\s+and\b|$)", s):
        return True  # "Shirong Ma, Yinghui Li, Rongyi Sun, …"
    if closed and re.match(r"^[A-ZÀ-Þ][\w'’-]+(?:\s[A-ZÀ-Þ][\w'’-]+){1,2},\s+(?:[A-ZÀ-Þ]\.-?\s?)+(?:,|\band\b|&|\()", s):
        return True  # "García Serrador, A., …", "De Graeve, F. and …"
    if re.match(rf"^(\d{{1,3}}\.\s|{SURNAME},\s+(?:[A-ZÀ-Þ]\.{'|[A-ZÀ-Þ][a-zà-ÿ]+' if closed else ''})|"
                rf"{SURNAME}\s+[A-Z]{{1,3}}[,.]\s|[一-鿿]{{2,4}}[，,.、（(：])", s):
        return True
    # "Borkan, D., … (2019)." then the title on the next line: the entry is not finished yet
    names_only = re.sub(r"(?<=[a-z])- (?=[a-z])", "", " ".join(buf))
    end = _names_then_year(names_only)
    if end and re.fullmatch(r"\)?\.?", names_only[end:]):
        return False
    if closed and re.match(rf"[A-Z][\w&-]*(?:\s[A-Z][\w&-]*){{0,4}},\s+(?:{SURNAME},\s+[A-ZÀ-Þ]\.|{GIVEN_FIRST},)", s):
        return True  # "NLLB Team, Costa-jussà, M. R., …"
    if closed and not re.match(r"[^.(]*\b(?:Press|University)\b", s) and re.match(r"[A-Z][\w&.-]*(?:\s[A-Z][\w&-]*){0,4}(?:\.\s+(?:19|20)\d{2}[a-z]?\.\s|\s\((?:19|20)\d{2}[a-z]?\)[.:,])", s):
        return True  # "OpenAI. 2024. …", "International Monetary Fund (2026): …"
    if closed and re.match(r"[A-Z][\w&.-]*(?:\s(?:[A-Z][\w&-]*|of|for|and|the)){0,6}\.\s\((?:19|20)\d{2}[a-z]?(?:,[^()]{1,20})?\)\.(?:\s|$)", s):
        return True  # "Korea Baseball Organization. (2026). …"
    if re.match(r"(?:In|Proceedings|Journal|Review|arXiv|URL|Available|Retrieved|Accessed|Advances|Technical|Working|"
                r"PMLR|Association|Springer|Cambridge|Oxford|MIT|University|Press|NBER|Unpublished|Ph\.?D|Mimeo|Preprint|"
                r"International|Transactions|Conference|Volume|Vol|DOI|Originally issued|First (?:issued|published)|OpenReview\.net)\b", s):
        return False
    k = len(buf) - 1
    while k and len(buf[k].split()) == 1:
        k -= 1  # a URL may run over several lines
    url = doi or re.search(r"https?:\S*$", buf[k])
    return bool(re.match(r"[A-Z]", s) and (url or re.search(r"[\d)][a-z]?\.$", last)))


def _closes_refs(buf: list[str], s: str, rows: list[str], i: int) -> bool:
    """Inside a reference list, is a lettered or numbered line a real section heading? Not when
    the entry above it is open, and not when more references follow within a few lines ("A
    Theory of Trade and …" is the wrapped title of an entry)."""
    if buf and not ((_ends_in_doi(buf) or re.search(r"[.\d)/]$", buf[-1])) and (ref_years(" ".join(buf)) or "://" in buf[-1])):
        return False
    after = [r.strip() for r in rows[i: i + 60] if r.strip()][:12]
    entry = re.compile(rf"(?:\[\d+\]|{SURNAME},\s+(?:[A-ZÀ-Þ]\.|[A-ZÀ-Þ][a-zà-ÿ]+)|{SURNAME}\s+[A-Z]{{1,3}}[,.]\s)")
    near = sum(1 for k, r in enumerate(after) if entry.match(r) and ref_years(" ".join(after[k: k + 4])))
    if near:
        return False
    # The last entry of the list: a wrapped title line is followed by its journal, pages or year.
    return not (buf and re.search(r"(?:19|20)\d{2}[a-z]?\)?\.$", buf[-1]) and after
                and re.search(r"\d\s*[–-]\s*\d|\b(?:19|20)\d{2}\b", " ".join(after[:2])) and len(after) <= 3)


def _numbered_list_ahead(rows: list[str], i: int) -> bool:
    """Does the "[1] …" on 1-based row ``i`` open a bibliography? Entries 2 to 5 follow, each on a row of its
    own, and nearly all of them carry a year; the steps of a procedure do not."""
    starts = [i - 1]
    for k in range(i, min(len(rows), i + 60)):
        if rows[k].strip().startswith(f"[{len(starts) + 1}] "):
            starts.append(k)
            if len(starts) == 6:
                break
    texts = [" ".join(rows[a:b]) for a, b in zip(starts, starts[1:])]
    return len(texts) >= 4 and sum(1 for t in texts if ref_years(t)) >= len(texts) - 1


def is_refs_h_current(doc: Doc) -> bool:
    last = next((ln for ln in reversed(doc.lines) if ln.heading), None)
    return bool(last and is_refs_h(last.text))


def _guess_front(doc: Doc) -> None:
    """For formats without explicit structure: title = first line; front = up to Abstract."""
    idx = next((k for k, ln in enumerate(doc.lines) if ln.heading and is_abstract_h(ln.text)), None)
    if idx is None:
        idx = next((k for k, ln in enumerate(doc.lines) if ln.heading or CJK.search(ln.text) and KW_LINE.match(ln.text)), min(len(doc.lines), 8))
    head = doc.lines[:idx]
    if head and not doc.title:
        skip = 0  # "RESEARCH ARTICLE", a masthead with the journal's address
        while skip + 1 < len(head) and re.search(r"^(?:(?:original\s+)?(?:research\s+)?article|original research|open access)$|https?://|\bwww\.", head[skip].text, re.I) \
                or skip + 1 < len(head) and MASTHEAD.match(head[skip].text):
            skip += 1
        doc.lines = doc.lines[skip:]
        doc.title = head[skip].text
        head = head[skip + 1:]
    for ln in head:
        ln.kind = "front"
    doc.front = "\n".join(ln.text for ln in head if not KW_LINE.match(ln.text) and not JEL_LINE.match(ln.text))
    if doc.lines and doc.title and doc.lines[0].text == doc.title:
        doc.lines = doc.lines[1:]  # the title is not body text


# ----------------------------------------------------------------------------- structure

@dataclass
class Section:
    heading: str
    level: int
    lines: list[Line]
    no: int = 0        # line of the heading

    @property
    def text(self) -> str:
        return "\n".join(ln.text for ln in self.lines)

    @property
    def where(self) -> str:
        return self.heading or "(front matter)"


def sections(doc: Doc) -> list[Section]:
    out = [Section("", 0, [])]
    for ln in doc.lines:
        if ln.heading == 9:
            out.append(Section(ln.text or "(after abstract)", 1, [], ln.no))
            continue
        if ln.heading:
            out.append(Section(ln.text, ln.heading, [], ln.no))
        else:
            out[-1].lines.append(ln)
    return out


NOTE_LINE = re.compile(r"^\s*(notes?|sources?|注|说明|资料来源|数据来源)\s*[:：.]", re.I)
# First-page footnotes (thanks, affiliations) that pdftotext places before the Introduction.
FOOTNOTE_LEAD = re.compile(r"^\s*[∗†‡§¶*]")
KW_LINE = re.compile(r"^\s*(?:[\[【]\s*(?:key\s?words?(?: and phrases)?|index terms|关\s*键\s*[词字]|主\s*题\s*词)\s*[\]】]\s*[:：]?|"
                     r"(?:key\s?words(?: and phrases)?|index terms|关\s*键\s*词)\s*[:：.—–]?|(?:some\s+key\s?words|key\s?word|关\s*键\s*字|主\s*题\s*词)\s*[:：.])", re.I)
# What a Chinese title page prints around the title and the keywords: class number, article number, dates
MASTHEAD = re.compile(r"^\W*(?:中图(?:法)?分类号|分\s*类\s*号|文献标[识志]码|文章编号|收稿日期|投稿(?:栏目|编号|日期)|稿件编号|引用格式|DOI\b)", re.I)
JEL_LINE = re.compile(r"^\s*[\[【]?\s*(JEL\b[^:：\]】]{0,25}|JEL\s*分类号)\s*[\]】]?\s*[:：]?", re.I)
# "JEL: C21, J31. Keywords: mover designs, firm effects"
JEL_THEN_KW = re.compile(r"^\s*[\[【]?\s*JEL\b.{0,120}?[\s.;。；](?=(?:key\s?words?|关\s*键\s*[词字])\s*[:：])", re.I)
_ABS_LABEL = (r"importance|objectives?|background|purpose|aims?|context|rationale|question|design|setting|participants|patients|"
              r"interventions?|exposures?|methods?|methodology|main outcomes?(?: and measures)?|measurements?|results|findings|"
              r"conclusions?(?: and relevance)?|interpretation|discussion|trial registration|funding|"
              r"problem definition|managerial implications|academic/practical relevance|methodology/results|"
              r"design/methodology/approach|originality/value|research limitations/implications|practical implications|"
              r"significance|目的|方法|结果|结论|背景|意义")
ABSTRACT_PART = re.compile(rf"(?:{_ABS_LABEL})(?:\s*(?:,|and|&|/|,\s*and)\s*(?:{_ABS_LABEL}))*", re.I)
# "Objective: …", "**Background.** …", "DESIGN, SETTING, AND PARTICIPANTS Cohort …"
ABSTRACT_LABEL = re.compile(rf"\s*(?:{_ABS_LABEL})(?:\s*(?:,|and|&|/|,\s*and)\s*(?:{_ABS_LABEL}))*\s*[:：.]", re.I)


def abstract_lines(secs: list[Section]) -> tuple[list[Line], str]:
    """The abstract's paragraphs. Sub-headings under Abstract ("### Importance") are part of
    it and come back as "Importance: " labels."""
    both = [s for s in secs if is_abstract_h(s.heading)]  # a Chinese paper may print its English abstract first
    own = next((s for s in both if is_cjk(s.text)), None) or next(iter(both), None)
    for i, s in enumerate(secs):
        if s is not own:
            continue
        found = list(s.lines)
        for sub in secs[i + 1:]:
            nested = sub.level > s.level and sub.heading != "(after abstract)"
            label = ABSTRACT_PART.fullmatch(heading_core(sub.heading))
            if not (nested and label):
                break
            first = True
            for ln in sub.lines:
                found.append(replace(ln, text=(f"{heading_core(sub.heading)}: " if first else "") + ln.text, prose="", marks=[]))
                first = False
        return [ln for ln in found if not KW_LINE.match(ln.text) and not JEL_LINE.match(ln.text)
                and ln.kind not in {"front", "note"} and not FOOTNOTE_LEAD.match(ln.text)
                and not (ln.end and ln is not found[0] and CAPTION_LOOSE.match(ln.text))  # pdf: a figure above the introduction
                and not ln.text.strip().isdigit()], s.where
    return [], ""


def abstract_text(doc: Doc, secs: list[Section]) -> tuple[str, str]:
    found, where = abstract_lines(secs)
    return "\n".join(ln.words for ln in found).strip(), where


def main_body(secs: list[Section]) -> list[Section]:
    """Sections that count as main text: after the abstract, before references/appendix."""
    out, started, stopped = [], False, False
    has_abstract = any(is_abstract_h(s.heading) for s in secs)
    nested = 0  # level of the Abstract heading while its sub-headings run
    for s in secs:
        if is_abstract_h(s.heading):
            started, nested = True, s.level
            continue
        if not started and has_abstract:
            continue
        if not s.heading and not s.lines:
            continue
        if nested and s.level > nested and s.heading != "(after abstract)" \
                and re.match(rf"(?:{_ABS_LABEL})\b", heading_core(s.heading), re.I):
            continue
        nested = 0
        if is_refs_h(s.heading) or is_appendix_h(s.heading):
            stopped = True
        if stopped:
            # statements after the references are still not main text
            continue
        if s.heading == "" and has_abstract:
            continue
        out.append(s)
    return out


# ----------------------------------------------------------------------------- statements

# How each statement's label reads, matched against a whole heading or run-in label, so that
# "3. Bank Funding Costs" is not a funding statement and "Statistical significance" is not a
# significance statement. "statement/declaration/disclosure (of)" may be added on either side.
_AI = (r"(?:generative\s+)?(?:gen\s?ai|ai|artificial intelligence|llms?|large language models?|chatgpt)"
       r"(?:[- ](?:assisted|generated|based))?")
_AI_WORDS = (rf"(?:{_AI}|generative|the|of|in|on|and|or|for|to|use|usage|used|using|disclosure|statement|declaration|assistance|"
             r"assisted|considerations?|technolog(?:y|ies)|tools?|writing|editing|preparation|manuscript|research|process|this|paper|work|"
             r"article|content|scientific|academic|policy|transparency|by|authors?|about|regarding)")
_DATA_WORDS = (r"(?:data(?:sets?)?|codes?|software|materials?|scripts?|programs?|replication|package|files?|artifacts?|availability|"
               r"available|accessibility|access|sharing|transparency|openness|open|science|methods|research|"
               r"supporting|resources?|provenance|and|of|the|for|to|plan|policy|statements?|declarations?)")
# "Code and data": the two together are what a replication section is called
_DATA_CODE = (r"(?=.*\bdata\b)(?=.*\bcodes?\b)(?:data|codes?)(?:,\s*(?:data|codes?|software|materials?))?,?\s+(?:and|&)\s+"
              r"(?:data|codes?|software|materials?)")
_WRAP = r"(?:(?:statements?|declarations?|disclosures?|acknowledge?ments?)\s+(?:on|of|about|regarding|for)\s+(?:the\s+|any\s+)?)?(?:%s)" \
        r"(?:\s+(?:statements?|disclosures?|declarations?|acknowledge?ments?|information|details?|numbers?|section|note))*"
_AVAIL = r"(?=.*(?:availab|access|sharing|transparency|openness|replication))"
STATEMENT_PATTERNS = {
    "data_availability": rf"(?!replication$)(?=.*\b(?:data|materials|replication|transparency and openness|open science))"
                         rf"{_AVAIL}{_DATA_WORDS}(?:[\s,/&-]+{_DATA_WORDS})*|{_DATA_CODE}|open practices(?:\s+statement)?|(?:论文|研究|支撑|科学)?(?:数据|资料)(?:来源)?(?:与|和|及)?(?:代码)?(?:可得性|获取|可用性|共享|说明|声明|公开).{{0,6}}|(?:支撑|论文)数据|数据与代码.{{0,6}}",
    "code_availability": rf"(?!replication$)(?=.*\b(?:codes?|software|scripts?|programs?|replication|transparency and openness|open science))"
                         rf"{_AVAIL}{_DATA_WORDS}(?:[\s,/&-]+{_DATA_WORDS})*|{_DATA_CODE}|代码(?:获取|可得|共享|公开).{{0,6}}|数据与代码.{{0,6}}",
    "conflict_of_interest": _WRAP % (r"(?:potential\s+|financial\s+)?(?:conflicts?[\s-]+of[\s-]+interests?|conflicting\s+interests?|"
                                     r"compet(?:ing|ition of)\s+(?:financial\s+)?interests?|interests?)|financial disclosures?")
                            + r"|disclosures?|disclosure statement|.{0,4}利益冲突.{0,6}|竞争性?利益.{0,6}",
    "funding": _WRAP % (r"(?:sources?\s+of\s+)?(?:research\s+)?funding(?:\s+sources?)?(?:\s*/\s*support)?|funding\s+and\s+support|"
                        r"(?:role\s+of\s+)?(?:the\s+)?(?:study\s+)?fund(?:ing\s+sources?|ers?)(?:\s*/\s*sponsors?)?|financial support|grant support|sources?\s+of\s+support|"
                        r"financial disclosure") + r"|基金项目|(?:基金|项目)资助|资助(?:信息|声明|项目)?",
    "ethics_approval": _WRAP % (r"(?:human\s+)?ethic(?:s|al)(?:\s+(?:(?:committee\s+)?approval|review|considerations?|compliance|clearance|oversight|standards))?"
                                r"|(?:institutional review board|irb)(?:\s+(?:approval|review))?|human subjects(?:\s+(?:approval|protection))?|research ethics|compliance with ethical standards"
                                ) + r"|伦理(?:审查|批准|声明).{0,6}",
    "informed_consent": _WRAP % r"(?:informed\s+)?consent(?:\s+to\s+(?:participate|publish|publication))?|consent for publication"
                        + r"|informed consent|知情同意.{0,6}",
    "ai_use_disclosure": rf"(?=.*\b(?:{_AI})\b)(?=.*(?:\b(?:use|usage|used|using|disclosure|statement|declaration|assistance|policy)\b|assisted))"
                         rf"{_AI_WORDS}(?:[\s,/-]+{_AI_WORDS})*|generative ai|人工智能(?:工具)?使用.{{0,6}}",
    "author_contributions": _WRAP % (r"authors?(?:['’]s?)?\s+contributions?|contributors?(?:\s+roles?)?|contributorship|credit(?:\s+author(?:ship)?)?"
                                     r"(?:\s+contributions?)?|contributions?\s+of\s+(?:the\s+)?authors") + r"|作者贡献.{0,4}",
    "trial_registration": r"(?:clinical\s+)?trial\s+registration(?:\s+(?:number|information))?|registration",
    "reporting_guideline": r"reporting (?:guidelines?|standards?|checklist)",
    "limitations": r"(?:study\s+)?limitations?(?:\s+(?:of|to)\s+(?!prior|existing|previous|current|past|the literature).{1,40})?|(?:研究)?局限(?:性)?.{0,8}|研究不足.{0,8}",
    "broader_impact": r"(?:(?:broader|societal|social|potential)\s+)*impacts?(?:\s+statement)|(?:potential\s+)?(?:broader|societal)\s+(?:societal\s+)?impacts?(?:\s+(?:statement|concerns?))?",
    "reproducibility_checklist": r"(?:\w+\s+)?(?:reproducibility|paper|responsible nlp)(?:\s+(?:paper|research))?\s+checklist",
    "significance_statement": r"(?:public\s+)?significance statement|statement of significance|significance",
    "acknowledgments": r"acknowledge?ments?|致\s*谢",
    "disclosure_statement": _WRAP % r"disclosures?|(?:potential\s+|financial\s+)?conflicts?[\s-]+of[\s-]+interests?|competing\s+interests?|interests?"
                            + r"|disclosure statement|.{0,4}利益冲突.{0,6}",
    "jel_codes": r"JEL(?:\s*(?:classification|codes?|numbers?|分类号?|class))*",
    "keywords": r"key\s?words?(?: and phrases)?|index terms|关\s*键\s*[词字]|主\s*题\s*词",
    "highlights": r"(?:research\s+)?highlights",
    "key_points": r"key points.{0,20}",
    "lay_summary": r"(?:lay|plain[- ]language)\s+summary",
    "graphical_abstract": r"graphical abstract|toc graphic",
}
STATEMENT_RE = {k: re.compile(rf"(?:{p})", re.I) for k, p in STATEMENT_PATTERNS.items()}
STATEMENT_LABEL = {
    "data_availability": "Data availability statement",
    "code_availability": "Code availability statement",
    "conflict_of_interest": "Conflict-of-interest / competing-interests statement",
    "funding": "Funding statement",
    "ethics_approval": "Ethics / IRB approval statement",
    "informed_consent": "Informed-consent statement",
    "ai_use_disclosure": "Generative-AI use disclosure",
    "author_contributions": "Author-contributions statement",
    "trial_registration": "Trial registration",
    "reporting_guideline": "Reporting-guideline statement (CONSORT/STROBE/PRISMA…)",
    "limitations": "Limitations section",
    "broader_impact": "Impact / broader-impact statement",
    "reproducibility_checklist": "Reproducibility / paper checklist",
    "significance_statement": "Significance statement",
    "acknowledgments": "Acknowledgments",
    "disclosure_statement": "Disclosure statement",
    "jel_codes": "JEL codes",
    "keywords": "Keywords",
    "highlights": "Highlights",
    "key_points": "Key Points box",
    "lay_summary": "Lay / plain-language summary",
    "graphical_abstract": "Graphical abstract",
}
# Statements whose presence is judged anywhere in the text, not only in a heading or lead.
# Guideline names are matched in capitals: "patients arrive" does not name ARRIVE.
ANYWHERE = {
    "trial_registration": re.compile(r"trial registration|clinicaltrials\.gov|\bNCT\d{8}\b|ISRCTN|ChiCTR", re.I),
    "reporting_guideline": re.compile(r"\b(?:CONSORT|STROBE|PRISMA|STARD|TRIPOD|ARRIVE|SPIRIT|CHEERS|SQUIRE|COREQ|MOOSE|JARS|MARS)\b"),
    "jel_codes": re.compile(r"(?<![A-Za-z])JEL(?![A-Za-z])"),
    # "The authors declare no competing interests." is the statement, with or without a label
    "conflict_of_interest": re.compile(
        r"\b(?:we|I|authors?)\s+(?:\w+\s+){0,3}(?:declares?|reports?|ha(?:ve|s)|disclose[sd]?|states?)\b[^.]{0,60}"
        r"\b(?:no|any|not have|the following)\b[^.]{0,40}\b(?:competing|conflicting|conflicts?\s+of)\b[^.]{0,25}\binterests?\b|"
        r"\bno\s+(?:competing|conflicting|conflicts?\s+of)\b[^.]{0,25}\binterests?\s+(?:to\s+(?:declare|report|disclose)|(?:is|are|were)\s+declared)\b|"
        r"(?:作者|本文|本研究|本论文)[^。]{0,16}(?:不存在|无|没有)[^。]{0,16}利益(?:冲突|关系)", re.I),
}
ANYWHERE["disclosure_statement"] = ANYWHERE["conflict_of_interest"]


# The statement's content in a sentence with no label: too much for a FAIL, too little to pass.
_WHERE = r"(?:https?://|\bdoi\b|\bupon (?:\w+ )?request|\bon request|repositor|zenodo|dataverse|\bosf\b|github|icpsr|figshare|dryad)"
IN_PROSE = {
    "data_availability": re.compile(rf"\bdata(?:sets?)?\b[^.]{{0,80}}\b(?:available|accessible|deposited|archived|obtained)\b[^.]{{0,60}}{_WHERE}", re.I),
    "code_availability": re.compile(rf"\b(?:code|scripts?|programs?|software)\b[^.]{{0,80}}\b(?:available|accessible|deposited|archived)\b[^.]{{0,60}}{_WHERE}", re.I),
    "ethics_approval": re.compile(r"\bapprov\w+\b[^.]{0,100}(?:\bIRB\b|\b(?:review|ethics) (?:board|committee))|"
                                  r"(?:\bIRB\b|\b(?:review|ethics) (?:board|committee))[^.]{0,100}\b(?:approv|exempt)", re.I),
    "informed_consent": re.compile(r"\b(?:gave|provided|obtained|signed)\b[^.]{0,30}\bconsent\b|\bconsent\b[^.]{0,40}\b(?:obtained|given|waived|provided)\b", re.I),
    "funding": re.compile(r"\b(?:work|research|study|paper|project|authors?|we)\b[^.]{0,40}\b(?:supported|funded|funding|financial support)\b[^.]{0,20}\b(?:by|from)\b", re.I),
    "ai_use_disclosure": re.compile(r"\b(?:we|authors?)\s+(?:\w+\s+){0,2}used\b[^.]{0,40}(?:ChatGPT|Claude|Gemini|Copilot|generative AI|large language model|\bLLMs?)\b[^.]{0,60}"
                                    r"\b(?:edit|writ|polish|grammar|proofread|draft|language)", re.I),
}


# "Data Statement", "Release and Data Statement", "Artifact Availability": near a data availability statement, not surely one
_NEAR_DATA = re.compile(r"(?:(?:data(?:sets?)?|codes?|materials?|artifacts?|release|and|&)[\s,]+)*(?:data|materials?|artifacts?)\s+(?:statements?|release|availability)", re.I)


def _statement_core(label: str) -> str:
    """A heading without its number, "A.2" or "Appendix B:" prefix and closing parenthesis."""
    core = re.sub(r"\s*\([^()]*\)$", "", heading_core(label))
    return re.sub(r"^(?:(?i:appendix)\s+)?[A-Z]?(?:\.?\d+)*\s*[.:)—–-]?\s+(?=[A-Z])", "", core)


def _label_pieces(label: str) -> list[str]:
    """'Conflicts of Interest and Funding' -> the parts joined by and, &, comma or slash."""
    return [p for p in re.split(r"\s*(?:,|/|&|;|\band\b|与|和|及)\s*", label) if p]


def statement_names(label: str) -> set[str]:
    """The statements a heading or run-in label announces (empty for an ordinary heading)."""
    core = _statement_core(label)
    if not core or len(core) > 120:
        return set()
    hit = {k for k, p in STATEMENT_RE.items() if p.fullmatch(core)}
    if hit:
        return hit
    pieces = _label_pieces(core)
    if len(pieces) < 2:
        return set()
    got = [{k for k, p in STATEMENT_RE.items() if p.fullmatch(x)} for x in pieces]
    if all(got):
        return set().union(*got)
    # "Discussion and Limitations", "Acknowledgments and Disclosure of Funding", but not "Interests and
    # Politics" or "Data Access and Market Power"
    plain = {"limitations", "acknowledgments", "broader_impact", "ethics_approval"}
    return {k for g, x in zip(got, pieces) for k in g if k in plain or (
        k in {"conflict_of_interest", "data_availability"} and re.search(r"conflict|compet|declar|disclos|statement|availab|shar", x, re.I))}


def statement_heading(label: str) -> bool:
    """Is the whole heading a statement (so its section is not main text)?"""
    core = _statement_core(label)
    if not core or len(core) >= 90:
        return False
    skip = {"keywords", "jel_codes", "reporting_guideline"}

    def one(x: str) -> bool:
        return any(p.fullmatch(x) for k, p in STATEMENT_RE.items() if k not in skip)
    return one(core) or all(one(x) for x in _label_pieces(core) or [""])


# Headings that are a statement when short and an ordinary section when long.
_EITHER = re.compile(rf"interests?|registration|significance|disclosures?|{_DATA_CODE}", re.I)


def statement_section(heading: str, secs: list[Section]) -> bool:
    """Is this section a statement, which word and page limits leave out? 2,000 words under
    "Data and Code" or "Disclosure" are main text."""
    if not statement_heading(heading):
        return False
    return not _EITHER.fullmatch(heading_core(heading)) \
        or sum(count_words(s.text) for s in secs if s.heading == heading) <= 150


def has_statement(doc: Doc, name: str) -> bool:
    if name == "structured_abstract":
        return True  # tested by ABS-STRUCTURE
    pat = STATEMENT_RE.get(name) or re.compile(re.escape(name), re.I)
    anywhere = ANYWHERE.get(name)

    def names_it(label: str) -> bool:
        return name in statement_names(label) or bool(pat.fullmatch(heading_core(label)))
    for ln in doc.lines:
        if ln.heading and names_it(ln.text):
            return True
        if not ln.text:
            continue
        # A run-in label: bold or italic, or a short phrase closed by a colon or a period
        if ln.lead and len(ln.lead) <= 120 and names_it(ln.lead):
            return True
        m = re.match(r"\s*[\[【]?([^:：.。\]】]{2,90})[\]】:：.。]", ln.text)
        if m and names_it(m.group(1)):
            return True
        if name == "keywords" and JEL_THEN_KW.match(ln.text):
            return True
        if name in {"keywords", "jel_codes"} and (KW_LINE if name == "keywords" else JEL_LINE).match(ln.text):
            return True
        # a structured abstract carries "Funding: …" inside its paragraph
        if name in {"funding", "trial_registration"} and re.search(
                r"[.。]\s+%s\s*[:：.]" % ("Funding" if name == "funding" else "Trial registration"), ln.text, re.I):
            return True
        if anywhere and anywhere.search(ln.text):
            return True
    return bool(anywhere and anywhere.search(doc.front))


# ----------------------------------------------------------------------------- citations

_L = r"[^\W\d_\u3400-\u9fff\uf900-\ufaff]"  # any non-CJK letter, so D'Haultfœuille and Pérez are surnames
# "van den Bosch", "de la Cruz", "d’Aspremont" open an entry and close a citation like "Bosch" does
SURNAME = rf"(?:\b(?:van|von|de)\s(?:den|der|de|la|las|los)\s|\b(?:van|von|de|der|den|da|di|du|le|la|del|Mc|O')\s?|\bd['’])?[A-ZÀ-ÖØ-Þ](?:{_L}|['’\-])+"
NARRATIVE = re.compile(
    rf"({SURNAME})(?:\s+et\s+al\.?|\s+(?:and|&)\s+{SURNAME}|,\s+{SURNAME},?\s+(?:and|&)\s+{SURNAME})?"
    r"(?:’s|'s)?\s+\(((?:19|20)\d{2}[a-z]?)(?:(?:[,;]|\s+(?:and|&)\s+(?:19|20)\d{2})[^)]*)?\)")
PAREN_ITEM = re.compile(
    rf"({SURNAME})(?:\s+et\s+al\.?|\s+(?:and|&)\s+{SURNAME}|,\s+{SURNAME},?\s+(?:and|&)\s+{SURNAME})?,?\s+((?:19|20)\d{{2}}[a-z]?)")
# "Jha and Wolak, 2019a,b, 2023": the further years of the same authors
MORE_YEARS = re.compile(r"(?:\s*,\s*[a-z]\b)*(?:\s*,\s*(?:and\s+)?|\s+and\s+|\s*&\s*)((?:19|20)\d{2}[a-z]?)(?=\s*(?:[,;)\]]|and\b|&|$))")
# natbib's square option: "[Haavelmo, 1944, Pearl, 2009]", "Kasy [2016]"; not the law report "Jones v Bank [2019] EWCA Civ 12"
SQUARE = re.compile(r"\[([^\[\]]*?(?:19|20)\d{2}[a-z]?[^\[\]]*)\](?!\s+(?:\d+\s+)?(?:[A-Z]{2,}|Ch|All ER)\b[A-Za-z\s]{0,8}\d)")
# Chinese has no spaces, so what stands before "（2022）" is read as a run of characters ("这一结论与江艇") and
# matched against the reference list; only without a match does it matter whether it ends in a person's name.
_CN_YEAR = r"(?:19|20)\d{2}[a-z]?(?!\d)"
_CN_YEARS = rf"(?P<y>{_CN_YEAR})(?P<more>(?:\s*[，、；/和与及]\s*{_CN_YEAR}(?!\s*[-–—~～至年]))*)"
# "（2022）", "（2020年）", "（2015，2017）", "（1998：25）", "（2022，第105页）"; not "（2010—2014）" or "（2018年修正）"
CN_BRACKET = re.compile(rf"\s*{_CN_YEARS}(?P<nian>年?)(?:\s*[，：:]\s*(?:第|[Pp]{{1,2}}\.?)?\s*\d[^（）]*|\s*等)?\s*")
CN_PAREN_ITEM = re.compile(rf"([\u4e00-\u9fff·、\s]{{2,40}}?)(\s*，\s*|\s*){_CN_YEARS}(?!\s*[-–—~～至]\s*\d)(?P<nian>年?)")
_CN_LEAD = re.compile(r"^(?:[、\s]|以?及(?!其)|和|与|或|另?可?参[见阅考]|详见|转?引自|借鉴|[例比]?如|见|包括|根据|按照|依据|学者)+")
_CN_ETAL = re.compile(r"\s*(?:等(?:人|学者)?)?\s*(?:教授|学者|研究员|博士)?\s*$")
_CN_SURNAMES = set("王李张刘陈杨黄赵吴周徐孙马朱胡郭何林高罗郑梁谢宋唐许韩邓冯曹彭曾肖萧田董潘袁蔡蒋余于杜叶程魏苏吕丁任卢姚沈钟姜崔谭陆范汪廖石金韦贾夏付傅方邹熊白孟秦邱侯江尹薛闫阎段雷龙黎史陶贺毛郝顾龚邵万覃武钱戴严莫孔向常汤康易乔赖文樊兰殷施洪翟安颜倪牛温芦俞章鲁葛伍申尤毕聂柴焦柳邢岳齐梅庄辛管祝左涂谷祁舒耿牟卜路詹关苗凌费纪靳盛童欧甄项曲成游阳裴席卫查屈鲍霍翁隋甘景单包司柏宁柯阮桂闵解丛华车冉房边辜吉饶刁瞿戚丘古米池滕晋苑邬臧宫苟褚廉简娄盖符奚穆党燕郎冀谈姬屠连晏栾郁商蒙计喻窦迟敖鄢慕冷卓仇艾蓝巩井仲乐虞卞封竺冼衣楚佟栗匡宗巫鞠桑荆谌沙岑习胥蔺昌皮庞缪干骆尚初寇荣幸岩晁步耶浦支闻莘芮储靖"
                   "季权厉闵楼湛麦粟逯鹿琚仝亓笪邝佘荀阚蔚亢宓裘訾谯綦郗郜逄钮昝扈檀仉蒯邰")
_CN_DOUBLE = ("欧阳", "司马", "上官", "诸葛", "夏侯", "皇甫", "尉迟", "公孙", "慕容", "令狐", "宇文", "长孙", "司徒", "端木", "东方", "独孤")
# Ordinary words and places that start like a name of two or three characters
_CN_WORDS = re.compile(
    r".?(?:高校|高考|高新区|高铁|高管|高峰|方案|方法|方式|方向|方面|文件|文章|文献|文化|万元|万人|万家|万亿|亿元|单元|公元|金额|金融|金砖|项目|程序|程度|安排|安全|"
    r"计划|计量|计算|周期|成立|成果|成本|成员|施行|施工|管理|管制|常态|常规|单位|单独|任务|任期|严重|路径|路线|连续|符合|解决|简称|简报|关税|关系|关键|季度|季节|季报|权力|权利|权重|权益|权限|权威|"
    r"白皮书|华为|华润|石油|石化|农村|封面|于此|康养|司法|司局|卫星|卫生|席位|向量|支出|支持|商业|商品|商务|宗教|武器|应用|边际|边界|边境|池|"
    r"江苏|江西|江南|江北|安徽|宁夏|宁波|唐山|黄山|黄石|黄河|金华|安阳|石家庄|连云港|马来西亚|蒙古|古巴|乐山|温哥华|"
    r"关键词|计局|\S(?:稿|州|国|省|市|县|区|镇|版|期|年|后|前|时|法|类|组|度|率|量|额|化|性|型|级)|\S*(?:改革|危机|政策|城市|报告|办法|通知|时期|阶段|疫情|事件|会议|"
    r"工程|模型|标准|数据|样本|公司|企业|试点|战略|目标|协议|条例|规定|规划|指南|指数))")
_CN_ORG = re.compile(r"(?:局|委员会|银行|组织|基金会|研究[院所]|中心|课题组|[协学]会|国务院|办公[厅室]|政府|央行|大学|出版社|联合国|证监会|监会|"
                     r"(?:财政|教育|商务|外交|公安|科技|工信|信息化|农业农村|建设|保障|资源|环境)部|国家发展?改委|统计司)$")


def cn_person(name: str) -> bool:
    """Does it look like a person: a common surname with one or two characters after it, and no ordinary word?"""
    if name[:2] in _CN_DOUBLE:
        return 3 <= len(name) <= 4
    given = re.fullmatch(r".(?:[^员砖联盟约际]国|[建卫爱保治振兴定富为延鹤永松柏祥寿昌嘉瑞]年|(?:卫星|高峰))", name)  # "姚先国" is not a country, "李延年" not a year
    return 2 <= len(name) <= 3 and name[0] in _CN_SURNAMES and bool(given or not _CN_WORDS.fullmatch(name))


def _cn_name_at_end(text: str) -> str:
    """The person whose name closes ``text`` ("随后郑九" -> "郑九"), else ''."""
    text = re.sub(r"[基由对关鉴至属]于(?=..)", "", text)
    return next((text[-n:] for n in (4, 3, 2) if len(text) >= n and cn_person(text[-n:])), "")


def _cn_cite(run: str, year: str, line: int, bounded: bool, inside: bool = False) -> Cite | None:
    """The citation a run of Chinese characters before a year makes. ``bounded``: nothing but the names can
    stand at its start, as in "（许伟、郑曼妮，2016）". ``inside``: the names stand in the brackets with the year."""
    run = re.sub(rf"(?<=[\u4e00-\u9fff、])\s+(?=[\u4e00-\u9fff、])", "", _CN_ETAL.sub("", run)).strip()
    run = re.sub(r"的(?:相关)?(?:研究|论文|文章|著作|观点|一文)$", "", run)  # "郑九的研究（2015）"
    run = _CN_LEAD.sub("", run) if bounded else run
    parts = [p for p in re.split(r"、|以及|和|与|及(?!其)", run) if p]
    if not parts or re.search(r"(?:笔者|作者|课题组|拙[作文著稿])$", run) and not re.search(r"[院部委]", run):
        return None  # "笔者（2020）" is ANON-SELFCITE's
    names = [p if re.fullmatch(rf"{_HAN}+(?:·{_HAN}+)+", p) else _cn_name_at_end(p) for p in parts]  # 阿玛蒂亚·森
    k = len(parts) - 1  # the first of the people named together at the end of the run
    while k and names[k] and (names[k - 1] or k == 1 and inside and len(parts[0]) in {2, 3}) and (names[k] == parts[k] or len(parts[k]) <= 3):
        k -= 1
    name = names[k] or (parts[0] if k < len(parts) - 1 else "")  # "斯丽娟和曹昊煜": a rare surname before a known one
    exact = bool(name) and name == parts[k] and (k > 0 or bounded or k < len(parts) - 1)  # not the "文结论" of "本文结论与江艇（2022）"
    kind = "" if name else "org" if _CN_ORG.search(parts[-1]) else "noun"
    return Cite(name or parts[-1][-8:], year, line, run=run, first=parts[k] if exact else "", kind=kind)
NOT_NAMES = {
    "jan", "feb", "mar", "apr", "jun", "jul", "aug", "sep", "sept", "oct", "nov", "dec",
    "january", "february", "march", "april", "may", "june", "july", "august", "september",
    "october", "november", "december", "table", "figure", "section", "appendix", "in", "since",
    "during", "by", "from", "until", "after", "before", "as", "of", "the", "and", "see", "eg", "ie",
    "e.g", "i.e", "cf", "fall", "spring", "summer", "winter", "fy", "q", "wave", "cohort",
    "year", "years", "through", "to", "between", "census", "survey", "act", "law", "panel",
    "online", "accessed", "retrieved", "updated", "revised", "version", "available",
}
# "Similarly, Neumark and Simpson (2015)": the word before the first comma opens the sentence.
OPENERS = {
    "however", "similarly", "moreover", "furthermore", "additionally", "recently", "also", "finally", "first", "second",
    "third", "lastly", "thus", "hence", "therefore", "consequently", "likewise", "conversely", "nevertheless",
    "nonetheless", "instead", "meanwhile", "still", "indeed", "specifically", "notably", "importantly", "interestingly",
    "relatedly", "accordingly", "alternatively", "historically", "theoretically", "empirically", "methodologically",
    "subsequently", "next", "then", "later", "earlier", "previously", "here", "overall", "today", "again", "besides",
    "elsewhere", "following", "yet", "so", "but", "and", "for", "to", "while", "although", "whereas", "with", "like",
}
MONTHS = r"\b(?:jan|feb|mar|apr|may|june?|july?|aug|sept?|oct|nov|dec)[a-z]*"
# Followed by a year these date an event or an observation; a FAIL needs more than "China (2015)".
NOT_AUTHORS = re.compile(
    r"[IVX]{2,}|Medicare|Medicaid|Brexit|Olympics|Africa|Asia|Europe|America|Argentina|Australia|Austria|Bangladesh|Belgium|Brazil|"
    r"Britain|Canada|Chile|China|Colombia|Denmark|Egypt|Ethiopia|Finland|France|Germany|Ghana|Greece|Hungary|India|Indonesia|Iran|Iraq|"
    r"Ireland|Italy|Japan|Kenya|Korea|Malaysia|Mexico|Nepal|Netherlands|Nigeria|Norway|Pakistan|Peru|Philippines|Poland|Portugal|"
    r"Romania|Russia|Rwanda|Singapore|Spain|Sweden|Switzerland|Taiwan|Tanzania|Thailand|Turkey|Uganda|UK|Ukraine|US|USA|Vietnam|"
    r"Zambia|Zealand|Zimbabwe")


@dataclass
class Cite:
    name: str
    year: str
    line: int
    second: str = ""     # the next author, when the first "author" may be a sentence opener
    where: str = ""      # "footnote 2"
    weak: bool = False   # a bare "(Word 2013)": a citation only in papers that cite this way
    square: bool = False  # in square brackets: likewise
    quoted: bool = False  # inside “…”: a work cited only there needs no entry of its own
    run: str = ""        # Chinese: the characters before the year, names and what leads to them
    first: str = ""      # Chinese: the piece of ``run`` that holds the first author, when it is sure which one
    kind: str = ""       # Chinese: "org" or "noun" when the run does not end in a person's name
    found: bool = False  # Chinese: matched with an entry
    sure: bool = True    # Chinese: the form is that of a citation; "（北京，2012年）" is not


def _cite(m: re.Match, line: int, paren: bool = False) -> Cite | None:
    """A Cite from a NARRATIVE or PAREN_ITEM match, or None when it names no author."""
    first = m.group(1)
    second = re.match(rf"{re.escape(first)},\s+({SURNAME})", m.group(0))
    first = re.sub(r"['’]s$", "", first)  # "Roll’s (1988)"
    low = first.lower().strip(".")
    if second and (low in OPENERS or low in NOT_NAMES or low.endswith("ly")):
        first, second = second.group(1), None
        low = first.lower().strip(".")
    if low in NOT_NAMES or low in OPENERS:
        return None
    if re.search(rf"(?:{MONTHS})\.?\s*[-–/]\s*$", m.string[max(0, m.start() - 40): m.start()], re.I):
        return None  # "Jan–Mar 2019"
    weak = paren and bool(re.fullmatch(rf"{SURNAME}\s+\d{{4}}[a-z]?", m.group(0)))
    return Cite(first, m.group(2), line, second=second.group(1) if second else "", weak=weak)


# "Xiao Meng, born in 1995. Ph.D. candidate.", printed after the list by some journals
_BIOGRAPHY = re.compile(r"\bborn in (?:19|20)\d{2}\b|\breceived (?:his|her|the|a) (?:B\.?|M\.?|Ph\.?|bachelor|master|doctor)|[，,]\s*(?:19|20)\d{2}\s*年(?:\s*\d+\s*月)?生")


def _stray_prose(text: str) -> bool:
    """A footnote printed on the page where the reference list starts lands inside the list;
    unlike an entry it cites several works."""
    return len(re.findall(rf"[(\[][^()\[\]]*{SURNAME}[^()\[\]]*,?\s(?:19|20)\d{{2}}[a-z]?[)\]]", text)) >= 2


def _chinese_citations(t: str, ln: Line) -> list[Cite]:
    """The author-year citations with Chinese names in one paragraph, whatever the width of the punctuation."""
    out: list[Cite] = []
    t = re.sub(r"\[([^\[\]]*(?:19|20)\d{2}[^\[\]]*)\]", r"（\1）", t).translate(str.maketrans("(),;", "（），；"))

    def add(run: str, m: re.Match, at: int, bounded: bool, sure: bool, inside: bool = False) -> None:
        """``sure``: nothing but a citation is written like this; otherwise ("北京2012年") only a person counts."""
        for year in re.findall(_CN_YEAR, m.group("y") + " " + m.group("more")):
            c = _cn_cite(run, year, ln.at(at), bounded, inside)
            if c:
                c.where, c.sure = ln.where, sure
                out.append(c)
    for m in re.finditer(r"（([^（）]*?(?:19|20)\d{2}[^（）]*)）", t):
        before = t[: m.start()]
        if before.count("《") > before.count("》") or re.match(r"\s*(?:第\s*)?\d+\s*号", t[m.end():]):
            continue  # "《…报告（2022）》", "国发（2015）5号"
        ym = CN_BRACKET.fullmatch(m.group(1))
        if ym:
            before = before[-31:]  # one more than a run can be, to see what stands before it
            run = re.search(r"[\u4e00-\u9fff·、\s]{2,30}$", before)
            if run and CJK.search(run.group(0)):
                add(run.group(0), ym, m.start(), run.start() == 0 or before[run.start() - 1] in "。；，：！？）", not ym.group("nian"))
            continue
        for part in re.finditer(r"[^；]+", m.group(1)):
            for im in CN_PAREN_ITEM.finditer(part.group(0)):
                rest = part.group(0)[im.end():]
                if im.group("nian") and re.match(r"\s*[^\s，：]", rest) or part.group(0)[: im.start(1)].count("《") > part.group(0)[: im.start(1)].count("》"):
                    continue  # "2015年不变价", "2015年12月"
                lead, names = part.group(0)[: im.start(1)].strip(), ""
                while lead.endswith("，") and cn_person(_CN_LEAD.sub("", re.sub(r"\s", "", before := re.split("，", lead)[-2]))):
                    lead, names = lead[: -len(before) - 1].rstrip(), f"{before}、{names}"  # "（胡娜，桑标，2020）": commas between the authors
                add(names + im.group(1), im, m.start(1) + part.start() + im.start(1), not lead or lead[-1] in "，、）", bool(im.group(2).strip()) and not im.group("nian"), inside=not lead)
    return out


def text_citations(doc: Doc, secs: list[Section]) -> list[Cite]:
    out: list[Cite] = []
    for s in secs:
        for n, ln in enumerate(s.lines):
            if ln.kind in {"front", "ref"} or (is_refs_h(s.heading) and not _stray_prose(ln.text)):
                continue
            t, first = ln.text, len(out)
            if doc.fmt == "pdf" and n + 1 < len(s.lines) and CJK.search(t):  # "（夏杰长和刘诚，2017；毕青苗 | 等，2018）", "借鉴 Edmonds 等 | （2010）"
                rest = re.match(r"[^（）]{0,200}）" if re.search(r"（[^（）]{0,200}$", t) else r"\s*（(?:19|20)\d{2}[^（）]{0,20}）", s.lines[n + 1].text)
                t += rest.group(0) if rest else ""
            if doc.fmt == "pdf" and n + 1 < len(s.lines) and re.search(r"\([^()]{0,300}$", t):
                rest = re.match(r"[^()]{0,300}\)", s.lines[n + 1].text)
                t += " " + rest.group(0) if rest else ""  # "(Smith, 2019; Lee | and Foster, 2020)" over a page break

            def add(m: re.Match | None, base: int = 0, paren: bool = False, square: bool = False) -> bool:
                c = _cite(m, ln.at(base + m.start()), paren) if m else None
                if c:
                    c.where, c.square = ln.where, square
                    before = m.string[: m.start()] if not base else t[:base]
                    c.quoted = "“" in re.split("”", before[-400:])[-1]
                    out.append(c)
                    ym = MORE_YEARS.match(m.string, m.end(2))
                    if ym and square and not paren and re.fullmatch(SURNAME, m.string[m.start(): m.start(2) - 1].strip()):
                        c.weak = True  # "Sample [1990, 2000]" may be an interval
                    while ym:
                        out.append(replace(c, year=ym.group(1)))
                        ym = MORE_YEARS.match(m.string, ym.end())
                return bool(c)
            # English citations inside Chinese text use full-width punctuation: "（Beck et al.，2018）"
            t_latin = (t.replace("（", " (").replace("）", ")").replace("，", ", ").replace("；", "; "))
            if CJK.search(t):  # and Chinese words between the names: "Tan和Zhu（2022）", "Christensen等人(2021)"
                t_latin = re.sub(r"(?<=[a-zà-ÿ])(?:\s[A-Z]\.?){1,3}(?=\s*(?:和|与|及|、|等|,\s*(?:19|20)\d{2}|\((?:19|20)\d{2}))", "", t_latin)  # "Kim Y J和Kim J，2020"
                t_latin = re.sub(r"(?<=[A-Za-zÀ-ÿ.])\s*等(?:人|学者)?(?=\s*[(\[,\d])", " et al.", t_latin)
                t_latin = re.sub(r"(?<=[A-Za-zÀ-ÿ])\s*(?:以及|和|与|及)\s*(?=[A-ZÀ-Þ])", " and ", t_latin)
                t_latin = re.sub(r"(?<=[A-Za-zÀ-ÿ])\s*、\s*(?=[A-ZÀ-Þ])", ", ", t_latin)
                t_latin = re.sub(r"(?<=[A-Za-zÀ-ÿ.])(?=\((?:19|20)\d{2})|(?<=[A-Za-zÀ-ÿ.],)(?=(?:19|20)\d{2})", " ", t_latin)
            for m in NARRATIVE.finditer(SQUARE.sub(r"(\1)", t_latin)):
                add(m, square=t_latin[m.start(2) - 1] == "[")
            for m in re.finditer(rf"({SURNAME})\s+et\s+al\.?,\s+((?:19|20)\d{{2}}[a-z]?)\b", t_latin):
                add(m)  # "from Thrasher et al., 2018, to obtain"
            for pm in SQUARE.finditer(t_latin):
                for part in pm.group(1).split(";"):
                    for im in PAREN_ITEM.finditer(part):
                        add(im, pm.start(), paren=True, square=True)
            for pm in re.finditer(r"\(((?:[^()]|\([^()]{0,40}\)){1,1500})\)", t_latin):
                if not YEAR.search(pm.group(1)):
                    continue
                for part in re.split(r";", pm.group(1)):
                    for im in PAREN_ITEM.finditer(part):
                        add(im, pm.start(), paren=True)
            if CJK.search(t):
                for c in out[first:]:
                    c.kind = "org" if re.fullmatch(r"[A-Z]{3,}", c.name) and not c.second else ""  # "CFPS（2018）" is a survey, "OECD（2019）" a source
                out += _chinese_citations(t, ln)
    # dedupe identical (name, year, line)
    seen, uniq = set(), []
    for c in out:
        k = (norm_name(c.run or c.name), c.year, c.line)
        if k not in seen:
            seen.add(k)
            uniq.append(c)
    return uniq


@dataclass
class Ref:
    text: str
    line: int
    name: str
    year: str
    years: list[str] = field(default_factory=list)  # every year in the entry; ``year`` is the likeliest
    number: int = 0                                 # printed entry number, 0 when there is none


def reference_entries(doc: Doc, secs: list[Section], undated: bool = False) -> list[Ref]:
    """One entry per reference line. Markdown/LaTeX/Word already give one paragraph per
    entry, and the PDF/text loader splits the wrapped list into entries itself
    (``starts_entry``), so no second, cruder split happens here. Entries without a year are
    left out unless ``undated`` or the list is numbered: a website or dataset is an entry too."""
    entries: list[Ref] = []
    for s in secs:
        if is_refs_h(s.heading):
            rows = [ln for ln in s.lines if ln.kind not in {"table", "caption", "note"}
                    and not caption_match(ln.text) and not NOTE_LINE.match(ln.text) and not _stray_prose(ln.text)
                    and (re.match(r"\s*\[\d", ln.text) or not _BIOGRAPHY.search(ln.text))]
            # many Chinese journals print the English title, abstract and keywords after the list
            end = next((k for k, ln in enumerate(rows) if k and CJK.match(re.sub(r"^\W*\d*\W*", "", rows[0].text)) and re.search(r"(?<=[)）.])\s*(?:abstract|summary)\s*[:：]", ln.text[:600], re.I)
                        or k and re.match(r"\W*(?:abstract|summary|key\s?words)\s*[\]】]?\s*[:：]|\W*(?:abstract|summary)\W*$", ln.text, re.I)), len(rows))
            bare = [re.match(r"\s*(\d{1,3})\s+(?=[A-Z\u4e00-\u9fff])", ln.text) for ln in rows[:end]]
            run = [int(m.group(1)) for m in bare if m]
            if len(run) < 2 or run != list(range(1, len(run) + 1)) or len(run) < 0.6 * end:
                bare = []  # else "1 Zhang S, …", numbered without brackets or a period
            for k, ln in enumerate(rows[:end]):
                e = _mk_ref([ln])
                if bare and bare[k]:
                    e = _mk_ref([replace(ln, text=f"[{bare[k].group(1)}] {ln.text[bare[k].end():]}")])
                if entries and not e.number and entries[-1].number > 1 and CJK.match(entries[-1].text) and not CJK.search(e.text):
                    continue  # the English version some journals want below each Chinese entry
                if len(entries) == 1 and not e.number and entries[0].number == 1 and CJK.match(entries[0].text) and not CJK.search(e.text):
                    continue
                entries.append(e)
    numbered = sum(1 for e in entries if e.number) >= max(2, 0.6 * len(entries))
    if numbered:
        return [e for e in entries if e.number or e.year]
    return [e for e in entries if e.year or (undated and len(e.text.split()) >= 4)]


def _mk_ref(buf: list[Line]) -> Ref:
    text = " ".join(b.text for b in buf).strip()
    nm = re.match(r"^\s*(?:\[(\d{1,3})\]|(\d{1,3})[.．](?!\d))\s*", text)
    number = int(nm.group(1) or nm.group(2)) if nm else 0
    text = text[nm.end():] if nm else text
    text = re.sub(r"^\s*[-*]\s+|^\s*\[[A-Z][^\[\]]{1,80}(?:19|20)\d{2}[a-z]?\]\s+|^\s*[（(]\d{1,3}[)）]\s*(?=[\u4e00-\u9fff])", "", text)
    years = ref_years(text)
    # "(2015)" or "2015." right after the authors is the year; otherwise the last one is
    ym = re.search(r"\(((?:19|20)\d{2})[a-z]?(?:,[^()]*)?\)", text) or re.match(r"[^\d]{1,200}?[.,，]\s*((?:19|20)\d{2})[a-z]?[.,:：，。]", text)
    year = ym.group(1) if ym and ym.group(1) in years else (years[-1] if years else "")
    if CJK.match(text):
        # justified print sets "刘 和 旺 ，王 新 晨"
        spaced = re.match(rf"{_HAN}(?:\s{_HAN})+(?!{_HAN})", text)
        nm = re.match(r"([\u4e00-\u9fff·]{2,30})", re.sub(r"\s", "", spaced.group(0)) if spaced else text)
        name = re.sub(r"(?<=..)(?:等人?|主?编|著)$", "", nm.group(1)) if nm else ""
    else:
        nm = re.match(rf"({SURNAME})", text)
        name = nm.group(1) if nm else ""
    return Ref(text, buf[0].no, name, year, years, number)


# "[12]", "[3, 5–7]", "[see 26, Section 3.2]", "[11, pp. 5, 10–11]", but not the interval "[12, T]"
NUMERIC = re.compile(
    r"\[(?:(?i:see(?:\s+also)?|cf\.?|e\.g\.),?\s+)*(\d+(?:\s*[-–,]\s*\d+)*)"
    r"(?:,\s*(?:(?i:Sections?|Secs?|Subsections?|Chapters?|Chaps?|Ch|Theorems?|Thms?|Lemmas?|Lem|Propositions?|Props?|Corollar(?:y|ies)|Cor|"
    r"Definitions?|Defs?|Assumptions?|Remarks?|Examples?|Equations?|Eqs?|Tables?|Tab|Figures?|Figs?|Algorithms?|Alg|Appendix|App|"
    r"Parts?|Pages?|pp?|Volume|Vol)\b\.?\s*[\dA-Z(]|§+\s*\d)[^\[\]]*)?\]")


def _plain_brackets(text: str) -> str:
    """"[6−7]", "[6～7]", "[6、7]" with the separators NUMERIC knows; same length."""
    return re.sub(r"\[\s*\d+(?:\s*[-–−—~～至,，、；;]\s*\d+)+\s*\]", lambda m: m.group(0).translate(_SEPARATORS), text)


# "取值区间为[10,20]", "从集合[16,32,64]中", "年龄在[18,65]之间"
_CN_INTERVAL = re.compile(r"(?:区间|归一化[到至]|缩放[到至])(?:[是为在]|[:：=])?\s*$")
_CN_SET = re.compile(r"(?:范围|集合|尺寸|大小|维度|取值|属于|年龄|长度|分辨率|[从在])(?:[是为在从]|[:：=])*\s*$")


def numeric_citations(doc: Doc, secs: list[Section]) -> list[tuple[int, int]]:
    out = []
    listed = max((r.number for r in reference_entries(doc, secs)), default=0)
    for s in secs:
        if is_refs_h(s.heading):
            continue
        for ln in s.lines:
            # table cells such as "[60, 78] [72, 90]" are ranges when the list is shorter than that
            cells = ln.kind == "table" and re.fullmatch(r"(?:\[\s*\d+\s*[,–-]\s*\d+\s*\][∗*†‡]*\s*)+", ln.text)
            if cells and listed and any(int(x) > listed for x in re.findall(r"\d+", ln.text)):
                continue
            text = _plain_brackets(ln.text)
            for m in re.finditer(r"\[(\d+)\]\s*[-–−—~～至]\s*\[(\d+)\]", text):  # "[3]-[6]"
                if int(m.group(2)) - int(m.group(1)) < 50:
                    out += [(k, ln.at(m.start())) for k in range(int(m.group(1)) + 1, int(m.group(2)))]
            for m in NUMERIC.finditer(text):
                before = text[max(0, m.start() - 200): m.start()]
                many = [int(x) for x in re.findall(r"\d+", m.group(1))]
                if len(many) == 1 and listed and many[0] > listed and re.search(r"(?:维度|尺寸|大小|长度|分辨率|形状)(?:设置?|固定|统一)?[是为]\s*$", before):
                    continue  # "输入维度为[64]"
                if len(many) > 1 and (_CN_INTERVAL.search(before) or listed and max(many) > listed and (
                        _CN_SET.search(before) or re.match(r"\s*(?:之间|区间|范围|以?内)", text[m.end():]))):
                    continue
                pair = re.fullmatch(r"(\d+)\s*[-–,]\s*(\d+)", m.group(1))
                beyond = pair and (not listed or int(pair.group(2)) > listed)
                # "[0, 10]" and "95% CI [12, 34]" are intervals; "the pulsar bounds [7,8]" cites two entries
                if re.match(r"0\s*[-–,]", m.group(1)) or pair and re.search(r"(?:∈|\b(?:CIs?|intervals?|IQR))(?:\s*(?:of|:|=|,))?\s*$", before, re.I) \
                        or beyond and re.search(r"\b(?:ranges?|bounds?)(?:\s*(?:of|:|=|,))?\s*$", before, re.I):
                    continue
                # "+56 [43, 70]", or "51 [30, 65]" in a table: an estimate inside its own interval
                est = re.search(r"(?<!\S)[(（]?(\+)?\s?(\d+(?:\.\d+)?)\s?%?\s*$", before)
                if est and pair and int(pair.group(1)) <= float(est.group(2)) <= int(pair.group(2)) and (est.group(1) or beyond or ln.kind == "table"):
                    continue
                if pair and ln.kind == "table" and (re.search(r"\b(?:CI|IQR|interval|range)\b", ln.text, re.I)
                                                    or beyond and not re.search(r"[A-Za-z]{2}", ln.text)):  # a row of numbers only
                    continue
                # no list has 1,900 entries: "[2019] EWCA" and "[1990, 2000]" are years
                out += [(k, ln.at(m.start())) for k in _number_list(m.group(1)) if k < 1900]
    return out or list(doc.super_cites)


# ----------------------------------------------------------------------------- front matter

_STOP_NAME = re.compile(
    r"\b(?:paper|draft|article|manuscript|version|evidence|panel|data|report|title|page|submission|preliminary|working|"
    r"research|review|full|regular|original|study|analysis|effects?|impact|theory|model|learning|policy|markets?|"
    r"anonymous|anonymized|blinded?|abstract|supplementary|appendix|online|preprint|confidential|new|the|for|from|of|in|on|"
    r"with|using|under|affiliation|address|email|authors?|names?|january|february|march|april|may|june|july|august|"
    r"september|october|november|december|spring|summer|fall|winter|economics|econometrics|evidence)\b", re.I)
_PERSON = re.compile(r"(?:[A-ZÀ-Þ]\.\s?-?)*(?:[A-ZÀ-Þ][\w'’\-]+|[A-ZÀ-Þ]\.)(?:\s+(?:[A-ZÀ-Þ]\.?|[A-ZÀ-Þ][\w'’\-]+|van|von|de|der|den|da|di|"
                     r"la|le|del|dos|bin|al)){1,5}")
_AFFIL = re.compile(r"universit|institut|college|\bschool\b|department|\bdept\b|laborator|\bacademy\b|\bhospital\b|"
                    r"federal reserve|\bbank of\b|大学|研究院|研究所|学院|\bMIT\b|\bNBER\b|\bCEPR\b|\bIZA\b", re.I)
# (the lookbehind keeps one 100,000-character word from being tried from every one of its letters)
_EMAIL = re.compile(r"(?<![\w.+-])[\w.+-]+@[\w-]+(?:\.[\w-]+)+|\{[^{}@]+\}@[\w.-]+")
_ANON = re.compile(r"anonym|匿名|(?:names?|details?|authors?|affiliations?|information)\b[^.]{0,30}\b(?:withheld|omitted|removed|"
                   r"suppressed|hidden|redacted|blinded)|\bblind(?:ed)?\b|under review|(?:paper|submission|manuscript)\s*"
                   r"(?:id|#|no\.?|number|\d)|\bpaper\s*#?\s*\d+|^\W*(?:redacted|withheld|removed|omitted)\W*$"
                   r"|隐去|略去|佚名|某某|盲审|[×✕]{2,}|(?:^|[:：（(]|信息|姓名|单位|简介)\s*略\s*(?:$|[）)])", re.I)


def _name_parts(line: str) -> tuple[str, list[str]]:
    """An author line without its markers, and the pieces between its commas and "and"s."""
    bare = re.sub(r"^\s*(?:by\s+|(?i:authors?)\s*[:：]\s*|作者\s*[:：]\s*)|[∗*†‡§¶#⋆□■◇◆○●]|\b\d(?:,\d)*\b|(?<=[a-z\u4e00-\u9fff])\d(?:,\s?\d)*|\([^)]*\)|\b(?:Ph\.?D|M\.?D|MPH|MSc|MS|Jr|Sr)\b\.?", "", line).strip(" ,;")
    return bare, [p.strip(" .,") if len(p) > 3 else p for p in re.split(r"\s*(?:,|;|&|\band\b|、|，)\s*", bare) if p.strip()]


# "Helen Pitchik analysed …", "Jane Q. Doe: Conceptualization" under Author contributions, "肖濛提出了…"
_FULL_NAME = re.compile(r"(?<![\w.-])[A-ZÀ-Þ][a-zà-ÿ'’][\w'’-]*(?:\s+(?:[A-ZÀ-Þ]\.?|van|von|de|der|den|da|di|la|le|del|dos|bin|al))*\s+[A-ZÀ-Þ][a-zà-ÿ'’][\w'’-]*(?![\w-])")
_CN_CREDIT = re.compile(r"(?:^|[；;。，,、：:]\s*)((?!作者|本文|我们|全体|所有|共同|通[信讯]|论文|数据|实验|研究|第)[\u4e00-\u9fff]{2,3}?)(?=(?:负责|提出|完成|设计|撰写|参与|进行|指导|实施|收集|分析|修改|审阅|审核|提供|构思|主持|承担))")
_NOT_PERSON = re.compile(r"\b(?:conceptuali[sz]ation|methodology|software|validation|formal|investigation|resources|curation|writing|original|draft|"
                         r"visuali[sz]ation|supervision|project|administration|funding|acquisition|editing|contribut\w+|leads?|core|team|lab|labs|group|"
                         r"research|principal|corresponding|senior|first|equal|author\w*|all|both|each|competing|interests?|credit|taxonomy)\b", re.I)


def front_evidence(line: str) -> str:
    """What a front-matter line reveals: 'email', 'affiliation', 'name' or ''."""
    m = _EMAIL.search(line)
    if m and not re.search(r"anonym|\banon\b|example\.(?:com|org)$|@domain\.|@email\.", m.group(0), re.I):
        return "email"
    if _ANON.search(line):
        return ""
    if _AFFIL.search(line) and len(line) < 200:
        return "affiliation"
    bare, parts = _name_parts(line)
    if parts and _PERSON.fullmatch(parts[0]) and not any(_STOP_NAME.search(p) for p in parts) \
            and all(_PERSON.fullmatch(p) or re.fullmatch(r"[A-ZÀ-Þ][\w.'’-]+", p) for p in parts):
        return "name"
    if re.fullmatch(r"[\u4e00-\u9fff]{2,3}(?:\s+[\u4e00-\u9fff]{2,3})+", bare) and any(map(cn_person, bare.split())):
        return "name"  # "王小明 张三"
    if parts and len(line) <= 30 and all(re.fullmatch(r"[\u4e00-\u9fff]{2,4}|[\u4e00-\u9fff]\s+[\u4e00-\u9fff]{1,2}", p.strip()) for p in parts) \
            and any(cn_person(re.sub(r"\s", "", p)) for p in parts):  # not "讨论稿", "绿色金融"
        return "name"
    return ""


def front_noise(line: str) -> bool:
    """Title-page lines that identify nobody: dates, counts, keywords, manuscript numbers."""
    return bool(
        _ANON.search(line) or KW_LINE.match(line) or JEL_LINE.match(line) or MASTHEAD.match(line)
        or re.match(r"\s*(?:——|──|--|—)", line)  # a subtitle
        or re.fullmatch(r"\W*(?:工作论文|(?:内部)?(?:征求意见|讨论|修改|修订|送审|投稿|第?[一二三四五\d]+)稿|初\s*稿|定\s*稿|(?:论文)?正文|(?:原创|研究|学术|专题|实证|理论|案例)(?:论文|研究|综述|探讨))\W*", line)
        or re.fullmatch(r"(?:(?:first|this|current)\s+(?:draft|version)\s*:?\s*|date[d:]*\s*|draft\s*(?:of)?\s*:?\s*|last (?:updated|revised)\s*:?\s*)?"
                        rf"(?:{MONTHS}\.?\s*\d{{0,2}},?\s*\d{{4}}|\d{{1,2}}\s+{MONTHS}\.?,?\s*\d{{4}}|\d{{4}}[-/年.]\d{{1,2}}(?:[-/月.]\d{{0,2}}日?)?|\d{{4}}年?)\.?",
                        line.strip(), re.I)
        or re.match(r"\s*(?:word count|total words?|words?\s*:|number of (?:words|tables|figures|pages)|manuscript\b|tables?\s*:|figures?\s*:|"
                    r"running (?:head|title)|short title|article type|corresponding author:?\s*$|affiliations?\s*$|address(?:es)?\s*$|"
                    r"e-?mails?\s*$|preliminary|draft|working paper|do not (?:cite|circulate)|published as|proceedings of|(?:本文|全文|正文|总)?字数|投稿)", line, re.I)
        or not re.search(r"[^\W\d_]{2,}", line))


# ----------------------------------------------------------------------------- placeholders

# "（此处待补充稳健性检验）", "（参考文献待查）", "【待确认】"; not "等待确认", "有待完善", "（待确认订单）"
_TODO_CN = r"(?<![有等对期看接招])待\s*(?:(?:补充?|完善|添加|插入|核实)[^（()）\[\]【】]{0,16}|更新|核对|确认|查|定)\s*"
PLACEHOLDER = re.compile(rf"\[(?-i:PENDING)\b|(?<!{_W})(?:TODO|FIXME|TBD)(?!{_W})|\?\?|\[citation needed\]|\[(?:CITATION|REF|CITE)\]|"
                         r"\\todo\b|Error! Reference source not found|\[\?\]|lorem ipsum|\bINSERT (?:HERE|CITATION|REF)|"
                         # the messages Word prints for a broken cross-reference
                         r"错误\s*[!！]\s*(?:未找到引用源|未定义书签|书签未定义|书签自引用|文档中没有指定样式的文字|超链接引用无效)|"
                         rf"[（(\[【][^（()）\[\]【】]{{0,12}}{_TODO_CN}[）)\]】]|"
                         r"(?<![有尚仍亟还])待补充|(?<![有尚仍亟还])待补(?=[，。；、）)]|\s*$)|待定(?=[。；]|\s*$)|此处(?:有?待|需要?)?补充|[（(\[【]\s*有待(?:补充|完善)\s*[）)\]】]|"
                         r"(?:出处|来源|文献|引用|页码|数据)待(?:查|核实|确认)(?=\W|$)|[（(\[【][^（()）\[\]【】]{0,10}(?:请补充|需要?引用|此处加引用|未完待续)[^（()）\[\]【】]{0,16}[）)\]】]|"
                         r"[（(\[【][^（()）\[\]【】]{0,6}批注\s*[:：]|[【\[]\s*(?:引用|引文|出处|插图|数据|数字)\s*[】\]]|(?<![\d.])0\.[Xx]{2,}(?![A-Za-z])|(?<!\d)20[Xx]{2}\s*年|"
                         rf"(?<={_HAN})[×✕]{{2,}}(?=\s*(?:%|个百分点|万|亿|元|家|倍))|(?<=[为约达高降加少升])[×✕]{{2,}}", re.I)
# These may be meant: a rhetorical "？？", "（此处插入表1）" where tables follow the text, "方案待定"
PLACEHOLDER_CN = re.compile(rf"(?P<sure>(?<=[为约达见图表式])|(?<=[图表式约为见]\s))？{{2,}}|？{{2,}}|[（(\[【]\s*(?:此处\s*插入|插入\s*[图表])[^）)\]】]{{0,20}}[）)\]】]|(?:尚|仍|还)待补充|待定(?!系数|参数|函数|常数|乘子)")
XX = re.compile(r"(?<![A-Za-z0-9])([Xx]{2,})(?:\.([Xx]+))?(?![A-Za-z0-9])")
XX_UNIT = re.compile(r"\s*(?:\\?%|percent|per cent|percentage|pp\b|points?\b|basis points|million|billion|thousand|years?\b|months?\b|"
                     r"observations|firms|countries|participants|respondents|times\b|个百分点|[万亿元家个人年倍名项])", re.I)


def placeholder_xx(text: str, m: re.Match) -> str:
    """Severity of an "XX" in the prose: FAIL where a number or word is plainly missing, FLAG
    where it may be something else, '' for a Roman numeral, a karyotype or a matrix product."""
    before, after = text[max(0, m.start() - 80): m.start()], text[m.end(): m.end() + 80]
    tok = m.group(1)
    if XX_UNIT.match(after) or re.search(r"\b(?:tables?|figures?|sections?|equations?|pages?|p\.|appendix)\s*$|[表图式]\s*$", before, re.I):
        return "FAIL"
    if tok.islower() or tok != tok.upper():
        return ""  # "(xx)" numbers a step
    if re.match(r"\s*(?:-?\s*(?:st|nd|rd|th)?\s*centur|chromosom|genotyp|karyotyp|females?\b|males?\b|individuals|embryos?|"
                r"women|cells|mice|sex|olympi|siècle|secolo|siglo|worlds?\b)|\s*(?:/|and|or|vs\.?|versus|–|-)\s*(?:XY|XO|XXY)\b|\s*[⊤′'’ᵀ^]|\s*T\b",
                after, re.I):
        return ""
    if re.search(r"(?:\b(?:chapter|part|volume|vol\.|title|book|annex|article|louis|pope\s+\w+|no\.|XY|XO)(?:\s+(?:and|or|vs\.?))?|/)\s*$",
                 before, re.I):
        return ""
    if len(tok) >= 3 or re.search(r"(?:\b(?:by|of|about|around|approximately|roughly|nearly|with|is|are|was|at|to|from|than|"
                                  r"only|over|cite|see|in|using)|[=~≈<>(\[$])\s*$", before, re.I):
        return "FAIL"
    return "FLAG"


# ----------------------------------------------------------------------------- checks

# A rule whose own note limits it to a track, a stage or another document.
SCOPED_LIMIT = re.compile(r"\btrack only\b|\bapplies only to\b|\bonly for\b|encouraged but not required|not required at submission", re.I)
ELSEWHERE = re.compile(r"separate (?:editable )?(?:file|title page)|cover letter|when (?:generative )?AI was used|if AI was used|"
                       r"in a portal field|entered during submission|(?:confirmed|disclosed|entered|declared)\b[^.;]{0,30}\bin the (?:submission )?system", re.I)


IDENTIFIER = re.compile(r"https?://\S+|\bwww\.\S+|\b10\.\d{4,9}/\S+|\barXiv[:\s]\s*\S+", re.I)


class Checker:
    def __init__(self, doc: Doc, rules: dict, venue: str, blind: bool | None, online: bool):
        self.doc, self.rules, self.venue, self.online = doc, rules, venue, online
        mode = self.rule("review_mode")
        self.blind = blind if blind is not None else (mode in {"double-blind", "triple-blind"})
        self.blind_known = blind is not None or mode is not None
        self.secs = sections(doc)
        # What reviewers can read. INFORMS versions differ in what they hide, so nothing is left out there.
        hidden = set() if doc.hides_authors.startswith("informs") else doc.hidden_acks
        self.printed = [ln for ln in doc.lines if ln.no not in hidden] if hidden else doc.lines
        self.findings: list[Finding] = []
        self.reminders: list[str] = []
        self.checked: list[str] = []
        self.not_checked: list[str] = []
        self.stats: dict = {}
        self._lane_cache: list | None = None
        self._se_said = ""  # the table notes so far that say what the parentheses hold
        self._second: list[Line] | None = None  # see ``_second_abstract``

    # helpers
    def add(self, check: str, severity: str, message: str, where: str = "", statement: str = "") -> None:
        self.findings.append(Finding(check, severity, message, where, owner_of(check), statement))

    def loc(self, no: int) -> str:
        if not no:
            return ""
        origins = self.doc.origins
        if len({f for f, _ in origins}) > 1 and no <= len(origins):
            return "{} line {}".format(*origins[no - 1])  # a multi-file LaTeX project
        return f"{self.doc.loc_unit} {no}"

    def at(self, ln: Line, pos: int = 0) -> str:
        return ln.where or self.loc(ln.at(pos))

    def rule(self, key: str):
        r = self.rules.get(key)
        return r.get("value") if isinstance(r, dict) else None

    def note(self, key: str) -> str:
        r = self.rules.get(key)
        return (r.get("note") or "") if isinstance(r, dict) else ""

    def sev(self, key: str) -> str:
        """FAIL for a hard limit; FLAG when the venue words it as a guideline ("about",
        "preferably no more than") and the rules block marks it ``"soft": true``, or when the
        rule's note limits it to one track or stage."""
        r = self.rules.get(key)
        return "FLAG" if isinstance(r, dict) and (r.get("soft") or SCOPED_LIMIT.search(self.note(key))) else "FAIL"

    def soft_note(self, key: str) -> str:
        if self.sev(key) != "FLAG":
            return ""
        if (self.rules.get(key) or {}).get("soft"):
            return " (a guideline, not a hard cap)"
        return f" (it may not apply to this paper — the venue rule says: {self.note(key)[:220]})"

    def run(self) -> None:
        for fn in (self.lengths, self.abstract_structure, self.keywords, self.anonymity,
                   self.statements, self.references, self.exhibits, self.numbers, self.leftovers):
            fn()
        if self.online:
            self.online_refs()
        self.reference_count()
        self.stars()
        self.venue_reminders()
        self.unimplemented()
        if self.doc.missing_inputs:
            names = ", ".join(dict.fromkeys(self.doc.missing_inputs))
            self.not_checked.append(f"content of \\input/\\include files not found: {names}")
        self.not_checked += self.doc.unread

    # Rules preflight tests. Anything else with a value is either a portal reminder or is
    # listed as not checked — a rule in the block must never pass silently.
    TESTED = {
        "main_text_pages_max", "main_text_words_max", "total_words_max", "abstract_words_max",
        "abstract_chars_max", "main_text_chars_max", "keywords_min", "keywords_max", "title_words_max",
        "title_chars_max", "words_per_exhibit", "exhibits_max", "review_mode", "blind_acknowledgments", "abstract_format",
        "jel_codes_required", "keywords_required", "page_limit_includes_references", "required_statements",
        "separate_upload_statements", "conditional_statements", "significance_stars", "references_max",
    }
    REMINDER = {
        "cover_letter": "Cover letter", "llm_policy": "AI/LLM policy", "data_code_policy": "Data & code policy",
        "file_format": "File format", "supplement_policy": "Supplement", "anonymized_supplement_required":
        "Anonymized supplement required", "preprint_policy": "Preprints", "submission_fee": "Submission fee",
        "apc": "APC", "portal": "Portal", "template": "Template", "reference_style": "Reference style",
        "language": "Language",
    }

    appendix_note = "It was excluded from the word and exhibit counts above."

    def venue_reminders(self) -> None:
        for key, label in self.REMINDER.items():
            val = self.rule(key)
            if val is None or val is False:
                continue
            note = self.note(key)
            self.reminders.append(f"{label}: {'yes' if val is True else val}" + (f" ({note})" if note else ""))
        has_refs = any(ln.heading and is_refs_h(ln.text) for ln in self.doc.lines)
        app = next((ln for ln in self.doc.lines if ln.heading and is_appendix_h(ln.text)), None)
        if app and has_refs and any(self.rule(k) for k in ("main_text_words_max", "main_text_pages_max", "total_words_max")):
            self.add("LEN-APPENDIX", "INFO", f"An appendix ('{app.text[:40]}') is bound into this file. {self.appendix_note} "
                     "Check whether the venue counts in-file appendices or wants them uploaded separately.", self.loc(app.no))

    def unimplemented(self) -> None:
        unknown = []
        for key, rule in self.rules.items():
            if not isinstance(rule, dict):
                self.not_checked.append(f"venue rule {key} (malformed: expected {{\"value\": …}}, got {str(rule)[:40]})")
            elif rule.get("value") is None:
                unknown.append(key)
            elif key not in self.TESTED and key not in self.REMINDER:
                self.not_checked.append(f"venue rule {key} = {rule['value']} (preflight does not test it yet)")
        if unknown:
            self.not_checked.append("unknown in the venue rules, so not tested (confirm on the venue's site): "
                                    + ", ".join(sorted(unknown)))

    def reference_count(self) -> None:
        cap = self.rule("references_max")
        if not cap:
            return
        if self.doc.fmt == "tex" and self.doc.bib_keys:
            # a .bib may hold more entries than the paper uses; count what is cited then
            n = (len(self.doc.bib_keys) if not self.doc.metadata.get("bib_files")
                 else len({k for k, _ in self.doc.cite_keys if k in self.doc.bib_keys}))
        else:
            n = len(reference_entries(self.doc, self.secs, undated=True))
        if not n:
            self.not_checked.append(f"reference count ≤ {cap} (no reference list found)")
            return
        self.stats["references_counted"] = n
        self.checked.append(f"≤ {cap} references")
        if n > cap:
            dated = n if self.doc.fmt == "tex" else len(reference_entries(self.doc, self.secs))
            mixed = n > 2 * dated and dated <= cap  # other text, such as review reports, follows the heading
            self.add("LEN-REFS", "FLAG" if mixed else self.sev("references_max"), f"{n} references; the venue allows {cap}"
                     f"{self.soft_note('references_max')}." + (f" Only {dated} of them look like dated references; the rest may be other text." if mixed else ""))

    def stars(self) -> None:
        policy = self.rule("significance_stars")
        if policy not in {"prohibited", "discouraged"}:
            return
        self.checked.append("no significance asterisks")
        if self.doc.fmt in {"md", "tex", "txt"}:
            raw = (self.doc.source if self.doc.fmt == "tex"
                   else read_text(self.doc.path)).replace("\\*", "*")
            rows = [(i, l) for i, l in enumerate(raw.splitlines(), 1)
                    if l.lstrip().startswith("|") or "&" in l or self.doc.fmt == "txt"]
        else:
            rows = [(ln.no, ln.text) for ln in self.doc.lines]
        # 0.042***, 0.042$^{***}$, 12$^{**}$, 0.042\sym{***} (esttab), \textsuperscript{***}, \tnote{***}
        pat = re.compile(r"(?:(?<!\d)\d*\.\d+|(?<![\w.])\d+)\)?\s*\}?\s*(?:\$?\s*\^\s*\{?\s*|\\(?:sym|textsuperscript|tnote|tss?|star)\s*\{\s*\$?\^?\{?)?"
                         r"(?:[*∗⋆]{1,3}|\\ast|\\star)(?![*\w])")
        hits = [(i, l) for i, l in rows if pat.search(l)]
        if hits:
            self.add("EXH-STARS", "FLAG" if policy == "prohibited" else "INFO",
                     f"Significance asterisks in {len(hits)} table row(s) (first: '{hits[0][1].strip()[:70]}'); the venue "
                     f"{'does not allow' if policy == 'prohibited' else 'discourages'} them — report standard errors or "
                     "confidence intervals instead.",
                     self.loc(hits[0][0]))

    # ---- lengths
    def lengths(self) -> None:
        abstract, where = abstract_text(self.doc, self.secs)
        cjk = is_cjk(abstract or self.doc.title)
        self.stats["abstract_words"] = count_words(abstract)
        self.stats["abstract_chars"] = count_chars(abstract)
        lim_w, lim_c = self.rule("abstract_words_max"), self.rule("abstract_chars_max")
        if lim_w and cjk and abstract:
            self._english_limit(lim_w)
            lim_w = None  # it says nothing about the 字 of the Chinese one
        guess = " This PDF has no 'Abstract' heading; the text before the introduction was read as the abstract." if self.doc.abstract_guessed else ""
        parts = abstract_lines(self.secs)[0]
        if self.doc.fmt == "pdf" and not guess and parts and max(ln.end for ln in parts) > parts[0].no and any(
                s.level == 2 and ABSTRACT_PART.fullmatch(heading_core(s.heading)) for s in self.secs):
            guess = " It runs over a page break, and text printed between the two pages may be counted with it."
        if not abstract:
            lost = ", ".join(dict.fromkeys(self.doc.missing_inputs))
            self.add("LEN-ABSTRACT", "FLAG", "No abstract found (looked for an 'Abstract' / '摘要' heading or environment)."
                     + (f" It may be in a file that was not found: {lost}." if lost else ""))
        elif (lim_c and cjk or lim_w) and self._abstract_open(lim_c if lim_c and cjk else lim_w, bool(lim_c and cjk)):
            self.add("LEN-ABSTRACT", "FLAG", "Cannot tell where the abstract ends: several unlabelled paragraphs follow its "
                     f"heading with no Keywords line or section heading after them (the first paragraph alone is {count_words(abstract_lines(self.secs)[0][0].words)} "
                     f"words; the limit is {lim_c if lim_c and cjk else lim_w}). Add a heading to the introduction and rerun.", where)
            del self.stats["abstract_words"], self.stats["abstract_chars"]
            self.not_checked.append("abstract length (its end could not be determined)")
        elif lim_c and cjk:
            n = count_chars(abstract)
            self.checked.append(f"abstract ≤ {lim_c} 字")
            marks = len(re.findall(r"[，。；：、？！“”‘’（）《》—…【】]", abstract))
            if n > lim_c:
                self.add("LEN-ABSTRACT", "FLAG" if guess else self.sev("abstract_chars_max"), f"Abstract is {n} 字; the venue limit is {lim_c}{self.soft_note('abstract_chars_max')}.{guess}", where)
            elif n + marks > lim_c:
                self.add("LEN-ABSTRACT", "FLAG", f"Abstract is {n} 字, or {n + marks} as Word counts them (with punctuation); the venue limit is {lim_c}.", where)
        elif lim_w:
            n = count_words(abstract)
            self.checked.append(f"abstract ≤ {lim_w} words")
            if n > lim_w and count_spaced(abstract) <= lim_w:
                self.add("LEN-ABSTRACT", "FLAG", f"Abstract is {n} words, or {count_spaced(abstract)} as a word processor counts them; "
                         f"the venue limit is {lim_w}.", where)
            elif n > lim_w:
                self.add("LEN-ABSTRACT", "FLAG" if guess else self.sev("abstract_words_max"), f"Abstract is {n} words; the venue limit is {lim_w}{self.soft_note('abstract_words_max')}.{guess}", where)
        else:
            self.not_checked.append("abstract length (no limit in the venue rules)" if lim_w is None and lim_c is None else
                                    f"abstract length (the venue states it in {'字' if lim_c else 'words'}; this abstract is in another script)")
        if self.doc.abstract_guessed and abstract and not self.findings:
            self.add("LEN-ABSTRACT", "INFO", f"{guess.strip()} It has {count_words(abstract)} words and starts '{abstract[:60]}…'. Check that this is right.", where)

        body = main_body(self.secs)
        second = {id(ln) for ln in self._second_abstract()}
        body_text = "\n".join(ln.words for s in body for ln in s.lines if ln.kind in {"text"} and id(ln) not in second
                              and not NOTE_LINE.match(ln.text) and not KW_LINE.match(ln.text) and not JEL_LINE.match(ln.text)
                              and not statement_section(s.heading, body))
        words = count_words(body_text)
        chars = count_chars(body_text)
        self.stats.update(main_text_words=words, main_text_chars=chars)
        lim = self.rule("main_text_words_max")
        n_ex = self._main_exhibits()
        self.stats["main_exhibits"] = n_ex
        wpe = self.rule("words_per_exhibit")
        if lim and wpe:
            # e.g. AER: Insights — 7,000 words with no exhibits, 200 fewer for each one.
            lim = lim - wpe * n_ex
            self.stats["word_cap_after_exhibits"] = lim
        exmax = self.rule("exhibits_max")
        # The text cites tables or figures but no caption was recognised: 0 is not a count.
        blind_count = not n_ex and self.doc.fmt != "tex" and any(
            EXHIBIT_REF.search(ln.text) for sec in body for ln in sec.lines if ln.kind == "text")
        if blind_count and (exmax or wpe):
            self.not_checked.append("number of exhibits (the text cites tables or figures but no caption was recognised)")
        elif exmax:
            self.checked.append(f"≤ {exmax} main-text exhibits")
            if n_ex > exmax:
                self.add("LEN-EXHIBITS", self.sev("exhibits_max"), f"{n_ex} tables/figures in the main text; the venue allows at "
                         f"most {exmax}{self.soft_note('exhibits_max')}. Move the rest to the appendix or supplement.")
        if lim and not words and self.doc.lines:
            self.not_checked.append(f"main text ≤ {lim} words (no main-text section was recognised)")
        elif lim:
            self.checked.append(f"main text ≤ {lim} words" + (f" ({self.rule('main_text_words_max')} − {wpe} × {n_ex} exhibits)"
                                                             if wpe else ""))
            if words > lim:
                # without headings to go by, the PDF's formulas and captions are partly counted as text
                twice = self._printed_twice(body_text) if self.doc.fmt == "pdf" else 0
                self.add("LEN-WORDS", "FLAG" if self.doc.abstract_guessed or twice > 0.05 else self.sev("main_text_words_max"), f"Main text is ~{words} words (abstract, tables, captions, "
                         f"references, appendix and statements excluded); the venue limit is {lim}{self.soft_note('main_text_words_max')}."
                         + (f" About {twice:.0%} of the text comes twice, as from a hidden text layer in the PDF, so the true count is lower." if twice > 0.05 else ""))
            elif words > 0.95 * lim:
                self.add("LEN-WORDS", "FLAG", f"Main text is ~{words} words, within 5% of the {lim}-word limit; "
                         "the venue's own counting rule may differ.")
        limc = self.rule("main_text_chars_max")
        if limc and not chars and self.doc.lines:
            self.not_checked.append(f"main text ≤ {limc} 字 (no main-text section was recognised)")
        elif limc:
            self.checked.append(f"main text ≤ {limc} 字")
            if chars > limc:
                self.add("LEN-WORDS", self.sev("main_text_chars_max"), f"Main text is ~{chars} 字; the venue limit is {limc}{self.soft_note('main_text_chars_max')}.")
        total = self.rule("total_words_max")
        if total:
            all_words = count_words("\n".join(ln.words for ln in self.doc.lines))
            cited = {k for k, _ in self.doc.cite_keys}
            printed = [t for k, t in self.doc.bib_text.items() if k in cited or self.doc.nocite_all]
            bib_words = count_words("\n".join(printed))
            unread = self.doc.fmt == "tex" and cited and not self.doc.bib_keys
            if unread:
                self.not_checked.append(f"total ≤ {total} words (the reference list could not be read; the rest is ~{all_words} words)")
            else:
                self.checked.append(f"total ≤ {total} words")
            if all_words + bib_words > total:
                # the reference list is estimated from the .bib fields, so a narrow excess is not certain
                sure = all_words > total or all_words + bib_words > 1.05 * total
                self.add("LEN-WORDS", self.sev("total_words_max") if sure else "FLAG",
                         f"Manuscript is ~{all_words + bib_words} words in total"
                         + (f" (including ~{bib_words} in the reference list, estimated from the bibliography file)" if bib_words else "")
                         + f"; the venue limit is {total}{self.soft_note('total_words_max')}.")

        pages = self.rule("main_text_pages_max")
        if pages:
            if self.doc.pages:
                self._page_limit(pages)
            else:
                wpp = 850 if self._two_column() else 400
                est = round(words / wpp, 1)
                self.stats["estimated_pages"] = est
                self.not_checked.append(f"exact page count (source format; estimated ~{est} pages at ~{wpp} words/page — "
                                        "compile to PDF and rerun on the PDF)")
                if est > 1.25 * pages:
                    self.add("LEN-PAGES", "FLAG", f"Estimated ~{est} pages of main text against a {pages}-page limit. "
                             "Compile to PDF and rerun for an exact count.")
        if not self.doc.title and (self.rule("title_words_max") or self.rule("title_chars_max")):
            self.not_checked.append("title length (no title found)")
        tw = self.rule("title_words_max")
        if tw and count_words(self.doc.title) > tw:
            self.add("LEN-TITLE", self.sev("title_words_max"), f"Title is {count_words(self.doc.title)} words; the limit is {tw}{self.soft_note('title_words_max')}.")
        tc, title = self.rule("title_chars_max"), re.sub(r"[\s∗*†‡§¶]+$", "", self.doc.title)
        size = len(title)
        if is_cjk(title):  # 字: a Latin word is one, and punctuation none unless the rule says so
            note = self.note("title_chars_max")
            if re.search(r"subtitle|副标题|副题|正标题", note, re.I) and not re.search(r"\bincl", note, re.I):
                title = re.split(r"—|──|--|：", title)[0]
            size = len(re.sub(r"\s", "", title)) if re.search(r"punctuation|标点", note, re.I) else count_chars(title)
        if tc and size > tc:
            self.add("LEN-TITLE", self.sev("title_chars_max"), f"Title is {size} characters; the limit is {tc}{self.soft_note('title_chars_max')}.")

    def _second_abstract(self) -> list[Line]:
        """The English abstract of a Chinese paper: from its label to the keywords, a heading or Chinese text."""
        if self._second is None:
            self._second = []
            own = {id(ln) for ln in abstract_lines(self.secs)[0]}
            lines = self.doc.lines if is_cjk(abstract_text(self.doc, self.secs)[0] or self.doc.title) else []
            for k, ln in enumerate(lines):
                headed = ln.heading and re.fullmatch(r"abstract(?: \(English\))?|summary|英文(?:摘要|提要|梗概)", heading_core(ln.text), re.I)
                if not headed and (ln.heading or ln.kind not in {"text", "front"} or CJK.search(ln.text[:60]) or runin_abstract(ln.text, ln.lead) is None):
                    continue
                for x in lines[k + 1 if headed else k:]:
                    if x.heading or KW_LINE.match(x.text) or is_cjk(x.text) or id(x) in own:
                        break
                    self._second.append(x)
                if self._second:
                    break
        return self._second

    def _english_limit(self, limit: int) -> None:
        found = self._second_abstract()
        if not found:
            self.not_checked.append(f"English abstract ≤ {limit} words (no English abstract found)")
            return
        text = "\n".join([runin_abstract(found[0].words, found[0].lead) or found[0].words] + [ln.words for ln in found[1:]])
        n = min(count_words(text), count_spaced(text))
        self.stats["english_abstract_words"] = n
        self.checked.append(f"English abstract ≤ {limit} words")
        if n > limit:
            self.add("LEN-ABSTRACT", self.sev("abstract_words_max"), f"English abstract is {n} words; the venue limit is {limit}{self.soft_note('abstract_words_max')}.", self.at(found[0]))

    @staticmethod
    def _printed_twice(text: str) -> float:
        """The share of ten-word sequences that occur more than once; a hidden layer may spell "ﬁ" as "fi"."""
        w = unicodedata.normalize("NFKC", text).split()
        if len(w) < 1000:
            return 0
        seen = Counter(tuple(w[k: k + 10]) for k in range(len(w) - 9))
        return sum(c for c in seen.values() if c > 1) / max(1, len(w) - 9)

    def _abstract_open(self, limit: int, chars: bool) -> bool:
        """Several unlabelled paragraphs under "Abstract", all of them together over the limit,
        and no introduction heading: the later ones are probably body text."""
        found, _ = abstract_lines(self.secs)
        count = count_chars if chars else count_words
        if len(found) < 2 or count("\n".join(ln.words for ln in found)) <= limit:
            return False
        if any(ABSTRACT_LABEL.match(ln.text) for ln in found) or any(is_intro_h(s.heading) for s in self.secs):
            return False
        k = next(i for i, s in enumerate(self.secs) if is_abstract_h(s.heading))
        return not (k + 1 < len(self.secs) and self.secs[k + 1].heading == "(after abstract)")

    def _page_limit(self, pages: int) -> None:
        """Compare the page the counted text ends on with the limit. The References heading at
        the top of page N+1 does not make an N-page paper N+1 pages long."""
        doc, total = self.doc, self.doc.pages
        incl_refs = bool(self.rule("page_limit_includes_references"))
        self.stats["pages"] = total
        over, note = self.sev("main_text_pages_max"), self.soft_note("main_text_pages_max")
        page_note = self.note("main_text_pages_max") + " " + self.note("supplement_policy")
        if incl_refs:
            last = total
            app = next((ln for ln in doc.lines if ln.heading and is_online_appendix_h(ln.text)), None)
            if app:
                shared = any(ln.no == app.no or ln.end == app.no for ln in doc.lines[: next(
                    k for k, x in enumerate(doc.lines) if x is app)] if not ln.heading)
                last = max(1, app.no if shared else app.no - 1)
                self.appendix_note = "It was excluded from the counts above."
            else:
                self.appendix_note = "It is excluded from the word and exhibit counts, but its pages are counted."
            self.stats["main_text_pages"] = last
            self.checked.append(f"main text ≤ {pages} pages")
            if last > pages:
                self.add("LEN-PAGES", over, f"Main text runs to page {last} (including references); the venue limit is {pages} pages{note}.")
            elif total > pages and app and not re.search(
                    r"(?:internet|online|web|supplement\w*|appendi\w+)[^.;]{0,80}(?:not count|exclu|separate|does not|outside|uncounted|no limit)|"
                    r"(?:exclu\w+|not count\w*|outside)[^.;]{0,60}(?:internet|online|web|supplement|appendi)", page_note, re.I):
                self.add("LEN-PAGES", "FLAG", f"The paper is {last} pages without the '{app.text[:40]}' and {total} with it; the venue limit "
                         f"is {pages} pages. Check whether the venue counts a bundled online appendix.", self.loc(app.no))
            return
        refs = next((k for k, ln in enumerate(doc.lines) if ln.heading and is_refs_h(ln.text)), None)
        stop = refs if refs is not None else next((k for k, ln in enumerate(doc.lines) if ln.heading and is_appendix_h(ln.text)), None)
        if stop is None:
            self.not_checked.append(f"main text ≤ {pages} pages (no References heading found, so the end of the main text is unknown; "
                                    f"the file has {total} pages)")
            if total > pages:
                self.add("LEN-PAGES", "FLAG", f"The file has {total} pages against a {pages}-page limit, but no References heading was "
                         "found, so preflight cannot tell where the main text ends. Check by hand.")
            return
        counted = exempt = 0
        names: list[str] = []
        cut = min([stop] + [k for k, ln in enumerate(doc.lines) if ln.heading and is_appendix_h(ln.text)])
        section = ""
        for ln in doc.lines[:cut]:
            if ln.heading:
                section = ln.text
                continue
            if len(re.findall(r"[^\W\d_]{2,}|[\u4e00-\u9fff]", ln.text)) < 3 and ln.kind == "text":
                continue  # a stray symbol or number, not text
            page = max(ln.no, ln.end)
            if statement_section(section, self.secs):
                exempt = max(exempt, page)
                if page > pages and section not in names:
                    names.append(section)
            else:
                counted = max(counted, page)
        counted = counted or doc.lines[stop].no
        self.stats["main_text_pages"] = counted
        self.checked.append(f"main text ≤ {pages} pages")
        if counted > pages:
            self.add("LEN-PAGES", over, f"Main text runs to page {counted} (before references); the venue limit is {pages} pages{note}.")
        elif exempt > pages:
            notes = page_note + " " + self.note("required_statements")
            clear = all(self._uncounted(n, notes) for n in names)
            self.add("LEN-PAGES", "INFO" if clear else "FLAG", f"The main text ends on page {counted}, within the {pages}-page limit; "
                     f"{', '.join(repr(heading_core(n)) for n in names)} run(s) to page {exempt}. "
                     + ("The venue rules leave such sections out of the count." if clear else
                        "Check that the venue does not count such sections."))

    @staticmethod
    def _uncounted(section: str, notes: str) -> bool:
        """Do the rule notes say this statement section is outside the page count?"""
        core = heading_core(section).lower()
        words = {"limitation": "limitation", "acknowledg": "acknowledg", "impact": "impact", "ethic": "ethic", "ai": "ai ",
                 "llm": "ai ", "data": "data availability", "reproducib": "reproducib"}
        key = next((v for k, v in words.items() if k in core), core)
        if key == "acknowledg":
            return True  # never main text; at blind venues ANON-ACK reports it
        out = r"(?:not count|uncounted|outside|exclud|exempt|do(?:es)? not count|unlimited|not toward)"
        return any(key.strip() in c.lower() and re.search(out, c, re.I) and not re.search(r"counted toward|count inside", c, re.I)
                   for c in re.split(r"[;.]\s", notes))

    def _main_exhibits(self) -> int:
        """Distinct tables + figures that are not in an appendix. Exhibits placed after the
        reference list, as manuscripts often do, count until an appendix or another section."""
        doc = self.doc
        end = len(doc.lines)
        refs = False
        for k, ln in enumerate(doc.lines):
            if not ln.heading or ln.heading == 9:
                continue
            if is_appendix_h(ln.text):
                end = k
                break
            if is_refs_h(ln.text):
                refs = True
            elif refs and not (statement_heading(ln.text) or caption_match(ln.text) or re.fullmatch(
                    r"(?:(?:main|list of)\s+)?(?:tables?|figures?|exhibits?|illustrations?)(?:\s*(?:and|&)\s*(?:tables?|figures?))?"
                    r"(?:\s+(?:legends?|captions?|titles?))?|(?:figure|table)\s+(?:legends?|captions?)|图表?|表格?|附表|附图|图表.{0,4}",
                    heading_core(ln.text), re.I)):
                end = k
                break
        if doc.fmt == "tex":
            stop = doc.lines[end].no if end < len(doc.lines) else 10 ** 9
            if doc.appendix_series:
                stop = min(stop, doc.appendix_series)
            return sum(1 for t in doc.tex_tables if t["line"] < stop)
        seen = set()
        for ln in doc.lines[:end]:
            m = caption_match(ln.text, loose=ln.kind == "caption")
            # in a pdf a long "Figure 2. The …" may be the end of a wrapped sentence; elsewhere paragraphs are real
            if m and not m.group(2) and (len(ln.text) < 400 or doc.fmt in {"md", "docx"}):
                seen.add((exhibit_series(m.group(1)), exhibit_number(m.group(3))))
        figures = any(s == "Figure" for s, _ in seen)
        return len(seen) + (0 if figures else doc.images)

    def _two_column(self) -> bool:
        if self.doc.fmt != "tex":
            return False
        head = read_text(self.doc.path)[:4000]
        return bool(re.search(r"twocolumn|\{icml|\{acl|\{neurips|\{iclr|cvpr|aaai|ieeeconf|IEEEtran|sigconf|acmart", head))

    # ---- abstract structure
    def abstract_structure(self) -> None:
        fmt = self.rule("abstract_format")
        required = "structured_abstract" in (self.rule("required_statements") or [])
        found, where = abstract_lines(self.secs)
        labels = set()
        for ln in found:
            if ln.lead and re.match(rf"(?:{_ABS_LABEL})\b", ln.lead, re.I):
                labels.add(ln.lead.lower().strip(" .:"))
            # labels inside a paragraph: "… word. Methods: …", and capitals without punctuation
            for m in re.finditer(rf"(?:^|(?<=[.。;；])\s*|\n)\s*((?:{_ABS_LABEL})(?:\s*(?:,\s*and|,|and|&|/)\s*(?:{_ABS_LABEL}))*)\s*[:：.]", ln.text, re.I):
                labels.add(m.group(1).lower())
            for m in re.finditer(rf"(?:^|(?<=[.。])\s+)((?:{_ABS_LABEL.upper()})(?:,?\s+(?:AND\s+)?(?:{_ABS_LABEL.upper()}))*)\s+(?=[A-Z][a-z])", ln.text):
                labels.add(m.group(1).lower())
        if fmt == "unstructured" and found:
            self.checked.append("unstructured abstract")
            if len(labels) >= 3:
                self.add("ABS-STRUCTURE", "FLAG", f"The venue wants an unstructured abstract, but this one has labelled parts "
                         f"({', '.join(sorted(labels)[:4])}).", where)
        if fmt != "structured" and not required:
            return
        if not found:
            self.not_checked.append("structured abstract (no abstract found)")
            return
        first = found[0].text.strip()
        self.checked.append("structured abstract")
        opens = ABSTRACT_LABEL.match(first) or (found[0].lead and re.match(rf"(?:{_ABS_LABEL})\b", found[0].lead, re.I)) \
            or re.match(rf"(?:{_ABS_LABEL.upper()})\b", first)
        if len(labels) >= 3 and not opens:
            self.add("ABS-STRUCTURE", "FLAG", "The structured abstract opens with unlabelled text "
                     f"('{first[:50]}…'); the venue's headings (e.g. Importance/Objective/Design…) should start it.", where)
        if len(labels) < 3:
            # (margin text of a printed page can cut a PDF abstract in two)
            cut = self.doc.fmt == "pdf" and labels and max(ln.end for ln in found) > found[0].no
            self.add("ABS-STRUCTURE", "FLAG" if self.doc.abstract_guessed or cut else "FAIL", "The venue requires a structured abstract, but fewer than three "
                     "labelled parts (e.g. Objective: / Methods: / Results: / Conclusions:) were found.", where)

    # ---- keywords
    def keywords(self) -> None:
        kmin, kmax = self.rule("keywords_min"), self.rule("keywords_max")
        line = next((ln for ln in self.doc.lines if KW_LINE.match(ln.text)), None)
        if line is None and self.doc.front:
            m = next((x for x in self.doc.front.splitlines() if KW_LINE.match(x)), None)
            line = Line(0, m) if m else None
        if line is None:
            line = next((replace(ln, text=JEL_THEN_KW.sub("", ln.text)) for ln in self.doc.lines if JEL_THEN_KW.match(ln.text)), None)
        if line is None:
            # absence is STMT-MISSING's job when the venue requires keywords
            if kmin or kmax:
                self.not_checked.append("keyword count (no Keywords line found)")
            return
        kw_text = re.split(r"(?<![A-Za-z])JEL(?![A-Za-z])|中图(?:法)?分类号|文献标[识志]码|文章编号", KW_LINE.sub("", line.text))[0]
        if not kw_text.strip(" :：.。"):  # "## 关键词" with the list below it
            k = next((k for k, ln in enumerate(self.doc.lines) if ln is line), len(self.doc.lines))
            kw_text = next((ln.text for ln in self.doc.lines[k + 1: k + 2] if not ln.heading), "")
        items = [x for x in re.split(r"[;,，；、]", kw_text) if x.strip(" .。")]
        if len(items) == 1:
            items = [x for x in re.split(r"\s*[／/|·•]\s*", kw_text) if x.strip(" .。")]
        if len(items) == 1 and is_cjk(kw_text):  # "数字经济　企业创新　融资约束"
            wide = r"\u3000|\s{2,}"
            items = re.split(wide if re.search(wide, kw_text.strip()) else r"\s+", kw_text.strip())
            items = [x for x in items if x.strip(" .。")]
        self.stats["keywords"] = len(items)
        if kmin and len(items) < kmin:
            self.add("KW-COUNT", "FLAG", f"{len(items)} keywords; the venue asks for at least {kmin}.", self.loc(line.no))
        if kmax and len(items) > kmax:
            self.add("KW-COUNT", "FLAG", f"{len(items)} keywords; the venue allows at most {kmax}.", self.loc(line.no))
        if kmin or kmax:
            self.checked.append("keyword count")

    # ---- anonymity
    ACK = re.compile(
        r"\b(?:we|I|the (?:co-?)?authors?) (?:(?:also|sincerely|gratefully|especially|deeply|warmly|are|am|would like to|wish to|very|most|particularly)\s+)*"
        r"(?:thank(?!\s+you)|(?:grateful|indebted|thankful) to|acknowledge\s+(?:the\s+)?(?:\w+\s+){0,3}(?:support|funding|comments|assistance|help))\b"
        r"|\b(?:grateful|indebted) to\b.{0,150}\bfor\b.{0,60}\b(?:comments|suggestions|discussions?|feedback|advice|support|help|assistance)\b"
        r"|\b[Tt]hanks (?:are due )?to\b.{0,150}\bfor\b.{0,40}\b(?:comments|suggestions|discussions?|feedback|advice)\b"
        r"|\b(?:grants?|awards?)\s+(?:nos?\.?|numbers?|#)\s*:?\s*(?=[A-Z0-9/-]*\d)[A-Z0-9/-]{3,}"
        r"|\b(?:work|research|study|paper|project|authors?|results)\s+(?:was|were|is|are|has been|have been|has received|have received|received)\s+"
        r"(?:\w+\s+){0,3}(?:supported|funded|financed|funding|support)\s+(?:in part\s+)?(?:by|from|through)\s+(?:an?\s+|the\s+)?"
        r"(?!(?:Tables?|Figures?|Sections?|Appendix)\b)(?-i:[A-Z])"
        r"|\b(?:support|funding|assistance)\b.{0,120}\b(?:is|are)\s+(?:\w+\s+)?(?:gratefully\s+)?acknowledged\b"
        r"|\bsupported (?:in part )?by\b.{0,80}\bgrants?\s+(?=[A-Z-]*\d)[A-Z0-9-]{3,}"
        r"|\bbased (?:up)?on work (?:partially )?supported by\b|^(?:funded|supported) by (?-i:the |an? )?(?-i:[A-Z])[^.,]{0,120}\.?$"
        r"|\b(?:work|research|study|paper|project|we|I)\s+(?:has\s+|have\s+)?(?:\w+ly\s+)?benefit(?:t?ed)\s+from\b[^.]{0,80}\b(?:comments|suggestions|discussions?|feedback)\b"
        # Chinese: the authors thank, or a sentence opens with thanks; not "“感谢您的支持”" quoted from an interview
        r"|(?:(?:作者|本文|我们|笔者|谨|特此|衷心)[^。；]{0,8}感谢|(?:^|[。；！？\s])感谢[^。；]{0,60}(?:审稿|评审|意见|建议|资助|支持|帮助|评论|指导)|感谢[^。；]{0,12}(?:审稿|评审))(?![^“”]*”)"
        r"|^\W*致\s*谢\s*[:：]|文责自负"
        # a grant: a funder or project with its number, a label, or "本文受…资助". A paper about science funding names funders too.
        r"|(?:基金|项目|课题|计划|专项)[^。；，,()（）]{0,20}[(（]\s*(?:[^\d()（）]{0,8}[:：]?\s*)?(?=[A-Z\d&-]*\d{5})[A-Z\d&-]{6,}\s*[)）、，,;；]"
        r"|(?:批准号|(?:项目|课题|基金)编号)\s*[:：]?\s*(?=[A-Z\d-]*\d{5})[A-Z\d-]{6,}"
        r"|^\W*(?:基金项目|项目基金|基金资助|资助项目|项目资助)\s*[\]】]?\s*[:：]|基金项目\s*[:：]|[\[【]\s*(?:基金项目|基金资助|资助项目)\s*[\]】]"
        r"|(?:本文|本研究|本论文|本项研究|本成果|本课题|作者|笔者)(?:的)?(?:研究|写作|工作)?(?:同时|还|也|特别)?(?:受到?|得到|获得?|承蒙|由)了?(?!的)[^。；]{0,80}资助(?=\W|$)"
        r"|^\W*受[^。；]{4,80}(?:基金|专项|项目|计划|课题)[^。；]{0,40}资助\W*$"
        r"|^\W*受[^。；，]{0,10}(?:自然科学|社会科学|社科|自科|人文|博士后|基本科研)[^。；]{0,60}资助(?=[，。；])"
        r"|(?:自然科学|社会科学|社科|自科|人文)[^。；，,\d]{0,20}项目\s*[:：]?\s*(?:No\.?\s*)?(?:\d{8}|\d{2}[A-Z]{1,4}\d{3,})(?!\d)"
        r"|(?:本文|本研究|基金|课题|项目|[)）])[^。；取得]{0,60}阶段性(?:研究)?成果", re.I)
    SELFCITE = re.compile(
        r"\bour\s+(?:own\s+)?(?:previous|prior|earlier|recent|past|companion)\s+"
        r"(?P<noun>work|papers?|study|studies|results?|analysis|findings)\b"
        r"|\bwe\s+(?:previously|earlier)\s+(?:showed|proposed|introduced|developed|found|reported)\b"
        r"|本文作者(?:此前|先前)"
        # "笔者前期研究", "作者前期的研究", "本课题组先前的工作"; not "该作者早期研究", "其他作者", "前期研究设计"
        r"|(?:笔者|本文作者|(?<![原该位他一其些文名等])作者|本?课题组|(?:我们|本)的?(?:研究)?团队|我们)(?:在|的)?(?:此前|先前|之前|前期|以往|早期|过去)(?:发表|完成|进行|开展)?过?(?:的)?(?:一项|相关|系列)?"
        r"(?:研究|工作|论文|成果|文章)(?!假设|设计|问题|结果|对象|基础|者|的基础)"
        r"|(?:笔者|本文作者)曾[^。；]{0,40}[（(\[][^）)\]]{0,20}\d"
        r"|(?:笔者|本文作者|(?<![\u4e00-\u9fff])作者|(?<![\u4e00-\u9fff])课题组|(?<!\S)本课题组|(?<=[。；，])本课题组)\s*[（(]\s*(?:19|20)\d{2}"
        r"|拙[作文著稿](?=中|里|《|[（(，,。\[]|曾|已|对|的|认为|指出|发现)", re.I)
    # Notes on the author: "作者简介：张三，…教授", "张三（1985—），男，…", "张三，男，1985年生，…", "张三，北京大学…教授，邮政编码：…"
    AUTHOR_LABEL = re.compile(r"^\W*\d*\W*(?:作者(?:简介|单位|信息|介绍)|第[一二三]作者|(?:联系|通[信讯])作者|联系人|联系方式|工作单位|通[信讯]地址)(?:简介|信息)?\s*(?:[\]】]\s*[:：]?|[:：])\s*(\S.*)")
    _CN_JOB = r"(?:教授|讲师|博士|硕士|研究员|研究生|助理|经济师|工程师|院长|主任)"
    AUTHOR_BORN = re.compile(rf"^\W*\d*\W*([\u4e00-\u9fff·]{{2,4}})\s*[（(]\s*(?:19|20)\d{{2}}[^）)]{{0,6}}[）)]\s*[，,、]?\s*(?:[男女](?=\W)|[^。]{{0,60}}{_CN_JOB})")
    AUTHOR_SEX = re.compile(r"^\W*\d*\W*([\u4e00-\u9fff·]{2,4})[，,]\s*[男女][，,]\s*(?:19|20)\d{2}\s*年[^。]{0,8}生[^。]{0,60}(?:教授|讲师|博士|研究员)")
    AUTHOR_POST = re.compile(r"^\W*\d*\W*([\u4e00-\u9fff·]{2,4})(?:[、，,]\s*[\u4e00-\u9fff·]{2,4})*?\s*[，,（(:：]\s*[^。，,；;]{0,20}(?:大学|学院|研究[院所]|中心|银行|党校)(.*)")
    LINK = re.compile(r"https?://(?:www\.)?(?:github\.com|gitlab\.com|bitbucket\.org|huggingface\.co|osf\.io|[\w-]+\.github\.io|"
                      r"sites\.google\.com|[\w.-]+\.(?:edu|ac\.[a-z]{2})/~?[\w.-]+)[^\s)>\]，。；]*", re.I)
    OURS = re.compile(r"\bour\s+(?:\w+\s+){0,3}(?:code|implementation|repositor\w+|repo|models?|package|library|benchmark|website|project page|"
                      r"software|scripts|weights|checkpoints|framework|toolkit|appendix|materials)\b|"
                      r"\bour\s+(?:data|dataset|data set|corpus)\w*\s+(?:is|are|will be|and code)\b[^.]{0,30}\b(?:available|released|hosted|shared)\b|"
                      r"\bwe\s+(?:\w+\s+)?(?:release|provide|make|share|publish|open-source|host|post|deposit)\b|"
                      r"\b(?:code|implementation|scripts?|materials|package|data)\s+(?:is|are|will be|can be)\s+(?:\w+\s+){0,3}"
                      r"(?:available|released|found|hosted|provided)\b|"
                      # "Code, configuration files and results are available", "Code for this paper is available", not "Code for BERT is"
                      r"(?:^|[.:]\s)\s*(?:(?:all|the|full|complete)\s+)?(?:(?:source|analysis|replication|simulation)\s+)?(?:code|scripts|replication (?:files|materials|package))\b"
                      r"(?:,?\s(?!(?:for|of|from|by|in|on)\s(?!\s*(?:this|these|all|every|each|the (?:paper|analys[ei]s|experiments|simulations|results))\b)|"
                      r"(?:is|are|will|can)\b)[\w-]+){1,12},?\s(?:is|are|will be|can be)\s+(?:\w+\s+){0,3}"
                      r"(?:available|released|found|hosted|provided)\b|\bcode(?: and (?:\w+ ){0,2}\w+)?\s*:\s*$|implementation is|本文代码|本文的?数据", re.I)
    THEIRS = re.compile(r"\b(?:their|whose)\b|\bauthors?['’]|\w['’]s?\s+(?:\w+\s+){0,2}(?:code|data|implementation|package|website|repository)|et al\.|"
                        r"⟨cite⟩|\((?:19|20)\d{2}[a-z]?\)|\b(?:developed|provided|maintained|released|published) by\b", re.I)

    def anonymity(self) -> None:
        if not self.blind:
            mode = self.rule("review_mode")
            if mode in {"single-blind", "open"} and re.search(r"anonym|匿名", self.doc.front or "", re.I):
                self.add("ANON-AUTHOR", "INFO", f"The venue reviews {mode}; an anonymized author block is allowed by "
                         "some single-blind journals but others require names, affiliations and contact details on "
                         "the title page — check the pack's *-submission skill.", "front matter")
            if not self.blind_known:
                self.not_checked.append("anonymization (review mode unknown — pass --blind if the venue is double-blind)")
            return
        self.checked.append("anonymization (double-blind)")
        self._author_block()
        self._author_names()
        self._self_citation()
        self._acknowledgments()
        self._own_links()
        self._file_metadata()

    def _author_block(self) -> None:
        doc = self.doc
        front = [x.strip() for x in doc.front.splitlines() if x.strip() and not self.ACK.search(x)]
        declared = any(_ANON.search(x) for x in front)  # the block says it is anonymous
        found = {}
        for x in front:
            found.setdefault(front_evidence(x), x)
        who = found.get("email") or found.get("affiliation") or found.get("name")
        if doc.hides_authors:
            if who:
                self.add("ANON-AUTHOR", "INFO", f"The source names an author ('{who[:60]}'), but {doc.hides_authors} removes the author "
                         "block from the compiled PDF. Upload the PDF, or anonymize the source too if you must upload it.", "front matter")
        elif who:
            certain = (not declared or found.get("email") or found.get("affiliation")) and not doc.unsettled_front
            self.add("ANON-AUTHOR", "FAIL" if certain else "FLAG", f"Author block is not anonymized: '{who[:90]}'. Double-blind "
                     "review requires removing names, affiliations and emails."
                     + (" It stands in an \\if… branch that preflight cannot settle; check the compiled PDF." if doc.unsettled_front else ""), "front matter")
        else:
            other = [x for x in front if not front_noise(x)]
            if other and not declared:
                self.add("ANON-AUTHOR", "FAIL" if doc.fmt == "tex" else "FLAG",
                         f"Author block is not anonymized: '{other[0][:90]}'. Double-blind review requires removing names, "
                         "affiliations and emails." if doc.fmt == "tex" else
                         f"Check the title page: '{other[0][:90]}' sits between the title and the abstract and is not marked anonymous.",
                         "front matter")
        if who and not doc.hides_authors:
            return
        if CJK.search(doc.title + doc.front) or is_cjk(abstract_text(doc, self.secs)[0]):
            ln, said = self._author_note()
            if ln:
                self.add("ANON-AUTHOR", "FAIL", f"{said}: '{ln.text[:90]}'. Double-blind review requires removing names, affiliations and emails.", self.at(ln))
                return
        for ln in self.printed:
            m = _EMAIL.search(ln.text) if ln.kind != "front" else None
            if m and front_evidence(m.group(0)) == "email":
                self.add("ANON-AUTHOR", "FAIL", f"Email address '{m.group(0)}' identifies an author.", self.at(ln, m.start()))
                return

    def _author_note(self) -> tuple[Line | None, str]:
        """A note on the author in a Chinese paper, a page header that names one ("张三等：题目"), or the
        author block above the English abstract."""
        title = _title_key(self.doc.title)
        if not self.doc.front:  # a LaTeX title page set by hand, "{\\zihao{4} 王建国\\quad 李晓梅}", has no \\author
            for ln in self.printed:
                if ln.heading:
                    break
                if ln.text and _title_key(ln.text) != title and front_evidence(re.sub(r"\^[\d,∗*†]+", "", ln.text)):  # "张三$^{1}$，李四$^{2}$"
                    return ln, "Author block is not anonymized"
        for ln in self.printed:
            if ln.kind == "ref" or not CJK.search(ln.text):
                continue
            text = ln.text.strip()
            m = self.AUTHOR_LABEL.match(text)
            if m and not _ANON.search(text) and (len(re.findall(_HAN, m.group(1))) > 1 or _EMAIL.search(text)):
                return ln, "A note names the author"
            m = self.AUTHOR_BORN.match(text) or self.AUTHOR_SEX.match(text)
            if m and cn_person(m.group(1)):
                return ln, "A note names the author"
            m = self.AUTHOR_POST.match(text)
            if m and cn_person(m.group(1)) and re.search((self._CN_JOB + "|" if ln.kind == "note" else "") + r"邮政编码|邮编|电子邮[箱件]|电子信箱|E-?mail", m.group(2), re.I):
                return ln, "A note names the author"
            m = re.match(rf"\W*(?:\d+\W+)?({_HAN}{{2,4}})(?:[、，,\s]\s*{_HAN}{{2,4}})*\s*等?\s*[:：]\s*(.{{6,}})", text)
            if m and len(title) >= 8 and cn_person(re.sub(r"等$", "", m.group(1))) and _title_key(m.group(2)).startswith(title[:12]):
                return ln, "The page header names the author"
        second = self._second_abstract()
        if second:
            lines = self.doc.lines
            k = next(k for k, ln in enumerate(lines) if ln is second[0])
            k -= k > 0 and bool(lines[k - 1].heading) and is_abstract_h(lines[k - 1].text)
            block: list[Line] = []
            while k and len(block) < 5 and lines[k - 1].text and not CJK.search(lines[k - 1].text) and lines[k - 1].kind in {"text", "front"}:
                k -= 1
                block.insert(0, lines[k])
            for ln in block[1:]:  # the first is the English title
                if front_evidence(ln.text):
                    return ln, "The author block above the English abstract is not anonymized"
        return None, ""

    def _author_names(self) -> None:
        """Names outside the title page: an author the hidden block (or the PDF metadata) names, and
        the people listed under author contributions."""
        doc = self.doc
        hidden = {id(ln) for ln in doc.lines} - {id(ln) for ln in self.printed}
        body = [(s, ln) for s in self.secs if not is_refs_h(s.heading) for ln in s.lines if ln.kind not in {"front", "ref"} and id(ln) not in hidden]
        known = [p for x in (doc.front if doc.hides_authors else "").splitlines() + [doc.metadata.get("pdfauthor", "")]
                 if front_evidence(x) == "name" for p in _name_parts(x)[1]]
        for name in dict.fromkeys(known):
            words = name.split()
            if len(words) < 2 and not CJK.match(name):
                continue
            pat = re.compile(re.escape(name) if CJK.match(name) else rf"(?<!\w){re.escape(words[0])}\s+(?:[A-ZÀ-Þ][\w.'’-]*\s+){{0,2}}{re.escape(words[-1])}(?!\w)")
            for _, ln in body:
                m = pat.search(ln.text)
                if m and not re.match(r"[^.;]{0,25}(?:⟨cite⟩|\(?(?:19|20)\d{2}\b|\[\d)|\s*et al", ln.text[m.end():]):
                    self.add("ANON-AUTHOR", "FAIL", f"The text names an author, '{m.group(0)}': '…{ln.text[max(0, m.start() - 40): m.end() + 40]}…'. "
                             "Double-blind review requires removing it.", self.at(ln, m.start()))
                    return
        for s, ln in body:
            text = ln.text
            if not ("author_contributions" in statement_names(s.heading) or re.fullmatch(r"authors|contributors|(?:list of )?(?:authors and )?contributors|作者简介", _statement_core(s.heading), re.I)):
                label = re.match(r"\s*([^:：.。]{2,60})[:：.。]\s*", text)
                if not label or "author_contributions" not in statement_names(label.group(1)):
                    continue
                text = text[label.end():]
            people = [m.group(0) for m in _FULL_NAME.finditer(text) if not _NOT_PERSON.search(m.group(0)) and not _STOP_NAME.search(m.group(0)) and not _AFFIL.search(m.group(0))] \
                + [m.group(1) for m in _CN_CREDIT.finditer(text)]
            if people:
                self.add("ANON-AUTHOR", "FLAG", f"'{(s.heading or text)[:40]}' names people ({', '.join(dict.fromkeys(people[:4]))}). In a double-blind submission remove "
                         "the section, or the names in it.", self.at(ln))
                return

    def _self_citation(self) -> None:
        maybe = None
        for ln in self.printed:
            if ln.kind in {"front", "ref"}:
                continue
            for m in self.SELFCITE.finditer(ln.text):
                after = ln.text[m.end(): m.end() + 80]
                if re.match(r"\s*(?:\(|in |from |of |on )?\s*(?:the\s+)?(?:Tables?|Figures?|Figs?\.|Sections?|Appendix|Panel|Columns?|Equations?|"
                            r"Theorems?|Propositions?|Lemmas?|Corollary|Listings?|Algorithms?|Definitions?|Examples?|Remarks?|§|subsection|previous)\b", after, re.I):
                    continue  # "our earlier results in Table 2" are this paper's
                msg = f"'…{ln.text[max(0, m.start() - 20): m.end() + 40]}…'. Cite your own work in the third person."
                # "our earlier results" may mean an earlier section of this paper
                unclear = (m.group("noun") or "").lower() in {"result", "results", "analysis", "findings"} or m.group(0).lower().startswith("we ")
                if unclear and not re.search(r"⟨cite⟩|\b(?:19|20)\d{2}[a-z]?\b|\[\d+", re.split(r"(?<=[.!?])\s", after)[0]):
                    if re.search(r"\bin (?:Section|Table|Figure|Appendix|Listing|Algorithm)\b", after):
                        continue
                    maybe = maybe or (msg, self.at(ln, m.start()))
                    continue
                self.add("ANON-SELFCITE", "FAIL", f"Self-revealing citation: {msg}", self.at(ln, m.start()))
                return
        if maybe:
            self.add("ANON-SELFCITE", "FLAG", f"If this refers to another paper, it reveals the authors: {maybe[0]}", maybe[1])

    # ---- venues whose own rules let part of the acknowledgments stay (``blind_acknowledgments``)
    FUNDING = re.compile(r"\bfund(?:s|ed|ing|ers?)?\b|\bgrants?\b|\bawards?\b|\bfinanc(?:ed|ial(?:ly)?)\b|\bsponsor|\bscholarships?\b|\bfellowships?\b|"
                         r"\bsupport(?:ed)?\s+(?:in part\s+)?(?:by|from)\b|基金|资助|项目|课题|批准号", re.I)
    FUNDING_LABEL = re.compile(r"^\W*(?:funding(?:\s+(?:statement|sources?|information))?|基金项目|资助项目|基金资助)\s*[:：.]", re.I)
    PERSONAL = re.compile(r"\b(?:comments?|suggestions?|discussions?|feedback|advice|seminar|referees?|helped)\b|\b(?:help|assistance) of\b|"
                          r"\bread (?:\w+ ){1,3}(?:drafts?|versions?)\b|意见|建议|帮助|审稿|评审|研讨会", re.I)
    AI_TOOL = re.compile(r"\bAI\b|\bartificial intelligence\b|\bLLMs?\b|\blanguage models?\b|\bgenerative\b|GPT|"
                         r"\b(?:Claude|Gemini|Copilot|DeepSeek|Grammarly)\b|人工智能|大模型", re.I)
    SCHOOL = re.compile(r"(?P<zh>[\u4e00-\u9fff]*?)(?:大学(?!生|教育|教师)|(?<!科)学院|党校)|"
                        r"\b(?P<en>[A-Z][\w.'’&-]*)\s+(?:University|College|Polytechnic)\b|"
                        r"\b(?:University|College|School) of (?!X)[A-Z]|\bUniversi\w+ (?:de|di|du|des|degli|zu|van) [A-Z]")
    # a funder or an employer: only the author can tell
    INSTITUTE = re.compile(r"[\u4e00-\u9fff]{2}(?:科学院|研究院|研究所|研究中心)|"
                           r"\b(?!National\b)[A-Z][\w.'’&-]*\s+(?:Institute|Academy|Laboratory|Laboratories)\b|(?<!National )\b(?:Institute|Academy) of [A-Z]")

    def _school(self, text: str) -> re.Match | None:
        """The first school named in ``text``; "某大学", "XX University" and "高等学院" name none."""
        for m in self.SCHOOL.finditer(text):
            zh, en = m.group("zh"), m.group("en")
            if zh is not None and re.search(r"(?:^|某|所在|高等|重点|全国|各|本|我|该)$", zh):
                continue
            if en and re.fullmatch(r"X+|Y+|The|This|Our|An?|Each|Anonymous|Anonymi[sz]ed|State|Central|National", en):
                continue
            return m
        return None

    @staticmethod
    def _ack_sentences(text: str) -> list[str]:
        text = re.sub(r"\b(Nos?|Dr|Prof|St|U\.S)\.\s+", lambda m: m.group(1) + ".\u00a0", text)  # not the end of a sentence
        return [s.strip() for s in re.split(r"(?<=[.!?]) +(?=[A-Z])|(?<=[。！？])|\n+", text) if re.search(r"\w", s)]

    def _ack_problem(self, text: str, whole: bool, block: bool) -> tuple[str, str] | None:
        """What a venue that lets part of the acknowledgments stay still objects to in ``text``:
        (severity, message), or None when all of it may stay. ``whole``: all of the text is an
        acknowledgment, not just the sentence that reads like one. ``block``: an acknowledgments
        section or \\thanks{}, which may stay only for the sake of what the venue allows."""
        funding_ok = self.rule("blind_acknowledgments") == "funding-without-institution"
        allowed = "funding information" if funding_ok else "a disclosure of AI use"
        if block and not (self.FUNDING if funding_ok else self.AI_TOOL).search(text):
            return "FAIL", (f"Acknowledgments / funding / thanks present in a double-blind submission; this venue lets only {allowed} stay, and "
                            "there is none here. Remove the block until the camera-ready version.")
        only = f"This venue lets only {allowed} stay in the blind manuscript; remove the rest until the camera-ready version."
        doubt, hit = None, whole
        for s in self._ack_sentences(text):
            unquoted = re.sub(r"[“\"「《][^”\"」》]*[”\"」》]", " ", s)  # a project title may be about "comments" or universities
            thanks, funding, ai = self.ACK.search(s), self.FUNDING.search(s), self.AI_TOOL.search(s)
            hit = whole or thanks or (hit and funding)
            if not hit:
                continue
            personal = self.PERSONAL.search(unquoted)
            if funding_ok:
                bad = personal or (thanks and not funding)
            else:
                bad = funding or (re.search(r"\b(?:comments|feedback|seminar|referees?)\b|意见", unquoted, re.I) if ai else thanks or personal)
            if bad:
                return "FAIL", f"Acknowledgments / funding / thanks present in a double-blind submission: '{s[:90]}'. {only}"
            if not funding_ok:
                continue
            m = self._school(unquoted)
            if m:
                return "FAIL", (f"The funding information names an institution: '…{unquoted[max(0, m.start() - 20): m.end() + 20].strip()}…'. This venue "
                                "lets funding stay in the blind manuscript only with the authors' institution hidden.")
            m = self._school(s) or self.INSTITUTE.search(s)
            if m and not doubt:
                doubt = ("FLAG", f"The funding information mentions '…{s[max(0, m.start() - 20): m.end() + 20].strip()}…'. This venue lets funding "
                                 "stay in the blind manuscript only with the authors' institution hidden; mask it if it is yours.")
        return doubt

    def _left_out(self) -> str:
        return (f"Acknowledgments / funding / thanks stand in the source; {self.doc.hides_authors} leaves them out of the compiled PDF, so they may stay "
                "there. Upload the PDF, not the source.")

    def _allowed_acknowledgments(self) -> None:
        """ANON-ACK where the venue's rules let funding information or an AI-use disclosure stay."""
        doc = self.doc
        funding_ok = self.rule("blind_acknowledgments") == "funding-without-institution"
        spots: list[tuple[str, bool, bool, str, bool]] = []  # text, whole, block, where, left out of the PDF by the class
        for s in self.secs:
            names = statement_names(s.heading) if s.heading else set()
            acks, body = "acknowledgments" in names, s.text.strip()
            if not body or not (acks or (funding_ok and "funding" in names)):
                continue
            if acks and not statement_heading(s.heading) and not re.search(r"acknowledge?ments\b|致\s*谢", s.heading, re.I) and not self.ACK.search(body):
                continue  # "Domain, acknowledgement and durability"
            if len(body) < 300 and re.search(r"withheld|omitted|removed|redacted|anonym|blind(?:ed)? (?:for|review)|suppressed|匿名", body, re.I) \
                    and not self.ACK.search(body):
                continue  # "[Omitted for review]"
            spots.append((body, True, acks, self.loc(s.no) or "acknowledgments", s.no in doc.hidden_acks))
        for ln in doc.lines:
            m = self.ACK.search(ln.text) or (self.FUNDING_LABEL.search(ln.text) if funding_ok else None)
            if m and ln.kind != "ref" and not ln.heading:
                spots.append((ln.text, ln.kind == "front" or bool(self.FUNDING_LABEL.search(ln.text)), False, self.at(ln, m.start()),
                              ln.at(m.start()) in doc.hidden_acks))
        spots += [(x, True, False, "front matter", bool(doc.hides_authors)) for x in doc.front.splitlines() if self.ACK.search(x)]
        if doc.fmt == "tex":
            spots += [(_group(doc.source, m.end())[0].replace("~", " "), True, True, "\\thanks{}", bool(doc.hides_authors))
                      for m in re.finditer(r"\\(?:thanks|titlenote|authornote)\s*(?=\{\s*[^\s}])", doc.source)]
        seen, kept = set(), False
        for text, whole, block, where, hidden in spots:
            problem = self._ack_problem(text, whole, block)
            if problem and hidden:
                problem = "INFO", f"{problem[1]} {doc.hides_authors} should drop it from the compiled PDF — check it." if self.printed is doc.lines else self._left_out()
            if problem and problem not in seen:
                seen.add(problem)
                self.add("ANON-ACK", *problem, where)
            elif not problem and not kept:
                kept = True
                self.add("ANON-ACK", "INFO", ("Funding information may stay in this venue's blind manuscript with the authors' institution hidden. No "
                                              "institution was recognised; check for abbreviations and project titles that give it away." if funding_ok else
                                              "This venue takes a disclosure of AI use in the acknowledgments of the blind manuscript. Check that "
                                              "nothing else stands there: no people, funders or grant numbers.")
                         + (f" {doc.hides_authors} leaves this block out of the compiled PDF; use a plain section if reviewers must see it."
                            if hidden else ""), where)

    def _acknowledgments(self) -> None:
        if self.rule("blind_acknowledgments"):
            return self._allowed_acknowledgments()
        doc = self.doc
        where = dropped = ""  # dropped: the class leaves this acknowledgment out of the PDF
        for s in self.secs:
            if s.heading and "acknowledgments" in statement_names(s.heading):
                body = s.text.strip()
                if not statement_heading(s.heading) and not re.search(r"acknowledge?ments\b|致\s*谢", s.heading, re.I) and not self.ACK.search(body):
                    continue  # "Domain, acknowledgement and durability"
                if len(body) < 300 and re.search(r"withheld|omitted|removed|redacted|anonym|blind(?:ed)? (?:for|review)|suppressed|匿名", body, re.I):
                    continue  # "[Omitted for review]"
                if s.no in doc.hidden_acks:
                    dropped = dropped or self.loc(s.no)
                    continue
                if self._ai_disclosure(body) and not any(p.search(body) for p in (self.ACK, self.FUNDING, self.PERSONAL)):
                    self.add("ANON-ACK", "FLAG", "The acknowledgments hold only a disclosure of AI use. Check that the venue wants it there, and "
                             "that no person, funder or grant is named.", self.loc(s.no) or "acknowledgments")
                    continue
                where = self.loc(s.no) or "acknowledgments"
                break
        if not where:
            for ln in doc.lines:
                m = self.ACK.search(ln.text) if ln.kind != "ref" else None
                if m and ln.at(m.start()) in doc.hidden_acks:
                    dropped = dropped or self.at(ln, m.start())
                elif m:
                    where = self.at(ln, m.start())
                    break
        if not where:
            note = "front matter" if self.ACK.search(doc.front) else ""
            if not note and doc.fmt == "tex" and re.search(r"\\(?:thanks|titlenote|authornote)\s*\{\s*[^\s}]", doc.source):
                note = "\\thanks{}"
            if doc.hides_authors:
                dropped = dropped or note
            else:
                where = note
        if where and any(CJK.search(ln.text) and self.ACK.search(ln.text) for ln in doc.lines):  # a Chinese paper has a 基金项目 note and a 致谢
            spots = [self.at(ln, m.start()) for ln in doc.lines if ln.kind != "ref" and not ln.heading for m in [self.ACK.search(ln.text)] if m]
            where = "; ".join(list(dict.fromkeys([where] + spots))[:4])
        if where or dropped:
            sure = not doc.hides_authors.startswith("informs")  # its handling of \\ACKNOWLEDGMENT differs between versions
            self.add("ANON-ACK", "FAIL" if where else "INFO" if sure else "FLAG",
                     "Acknowledgments / funding / thanks present in a double-blind submission; remove them until the camera-ready version." if where else
                     self._left_out() if sure else
                     f"Acknowledgments / funding / thanks present in a double-blind submission; {doc.hides_authors} should drop them from the compiled PDF — check it.",
                     where or dropped)

    def _own_links(self) -> None:
        doc = self.doc
        seen = set()

        def report(url: str, where: str, sentence: str, ref: bool) -> None:
            url = url.rstrip(".,;:'\"")
            key = re.sub(r"^https?://(?:www\.)?|/$", "", url.lower())
            if key in seen or re.search(r"anonym", url, re.I):
                return
            seen.add(key)
            ours = not ref and self.OURS.search(sentence) and not self.THEIRS.search(sentence)
            self.add("ANON-URL", "FAIL" if ours else "FLAG",
                     f"Non-anonymous link {url}" + (" presented as the authors' own code/data; use an anonymized "
                     "mirror (e.g. anonymous.4open.science)." if ours else " — confirm it is not your own repository."), where)
        for ln in self.printed:
            for m in self.LINK.finditer(ln.text):
                before = ln.text[max(0, m.start() - 2000): m.start()]
                parts = re.split(r"(?<=[.!?])\s+|(?<=[。；！？])", before)
                sentence = parts[-1]
                if len(re.findall(r"[A-Za-z]{2,}", sentence)) < 4 and len(parts) > 1:
                    sentence = parts[-2] + " " + sentence  # "Our code is public. See https://…"
                if not re.search(r"[.!?]$", m.group(0)):  # the link may close its sentence
                    sentence += " " + re.split(r"(?<=[.!?])\s|[。；]", ln.text[m.end(): m.end() + 2000])[0]
                report(m.group(0), self.at(ln, m.start()), sentence, ln.kind == "ref")
        for url, no, context in doc.links:  # link targets that are not printed in the text
            if self.LINK.fullmatch(url):
                report(url, self.loc(no), context, False)

    def _file_metadata(self) -> None:
        # a PDF "creator" is the program that made the file, not a person
        for key in ("author",) if self.doc.fmt == "pdf" else ("author", "creator", "lastModifiedBy", "pdfauthor"):
            val = (self.doc.metadata.get(key) or "").strip()
            if not val or re.search(r"anonym|匿名|https?://|\b(?:la|xe|lua|pdf)?tex\b|\b(?:latex|word|pdf|acrobat|microsoft|quartz|skia|cairo|"
                                    r"chrome|overleaf|pandoc|libreoffice|writer|wps|google docs|python-docx|un-named|unknown|reviewer|author)\b|"
                                    r"微软用户|(?:windows|个人|普通)\s*用户|作者|编辑部|雨林木风|番茄花园|深度技术|系统(?:天地|之家)|SoWise", val, re.I) \
                    or re.fullmatch(r"(?:administrators?|admin|(?:windows|ms|lenovo|dell|hp|asus|pc)?\s*users?|guest|owner|lenovo|thinkpad|huawei|xiaomi|dell|hp|asus|acer|apple|联想|华为|"
                                    r"pc|windows|sa|mc system|office|home|china|(?:admin|user|pc)\d+|(?:desktop|laptop|wps|pc)[-_](?=\w*\d)[\w-]+|(?:dell|lenovo|hp|asus|acer|thinkpad|huawei|xiaomi|admin|user|my|win\d*)-pc|用户|管理员|\W*)", val, re.I):
                continue
            self.add("ANON-META", "FAIL", f"File metadata field '{key}' = '{val}' identifies an author; "
                     + ("the compiled PDF will carry it. Leave it empty." if key == "pdfauthor" else "clear document properties before upload."), "file metadata")
            break

    # ---- required statements
    STATEMENT_WORD = {"ai_use_disclosure": r"\bAI\b", "conflict_of_interest": r"interest|COI|conflict", "funding": r"fund",
                      "ethics_approval": r"ethic|IRB", "informed_consent": r"consent", "trial_registration": r"trial_registration|registration",
                      "data_availability": r"data"}

    def _rule_clause(self, name: str) -> str:
        """The part of the venue's note that speaks about this statement."""
        note = self.note("required_statements")
        word = self.STATEMENT_WORD.get(name) or re.escape(name.split("_")[0])
        clauses = re.split(r"[;.]\s+", note)
        if re.match(r"on the separate title page", clauses[0]) and name not in {"keywords", "jel_codes", "highlights"}:
            return clauses[0]  # JM, JMR: covers every statement
        return next((c for c in clauses if re.search(word, c, re.I)), "")

    def _ai_disclosure(self, text: str) -> bool:
        """Does a sentence of an acknowledgment say that an AI tool was used? "Supported by the
        Example AI Institute" does not."""
        return any(self.AI_TOOL.search(x) and re.search(r"\bus(?:e|ed|es|ing|age)\b|\bgenerated\b|\bdisclos|使用|借助", x, re.I)
                   and not self.ACK.search(x) and not self.FUNDING.search(x) for x in self._ack_sentences(text))

    def _hidden_statements(self) -> set[str]:
        """Statements that stand only where the class drops them, so that reviewers never see them."""
        doc = self.doc
        if self.printed is doc.lines:
            return set()
        shown = replace(doc, lines=self.printed)
        wanted = set(self.rule("required_statements") or []) - {"structured_abstract", "acknowledgments"}
        out = {name for name in wanted if has_statement(doc, name) and not has_statement(shown, name)}
        ai = next((ln for ln in doc.lines if ln.no in doc.hidden_acks and self._ai_disclosure(ln.text)), None)
        visible = has_statement(shown, "ai_use_disclosure") or any(IN_PROSE["ai_use_disclosure"].search(ln.text) for ln in shown.lines) \
            or any("acknowledgments" in statement_names(s.heading) and s.no not in doc.hidden_acks and self._ai_disclosure(s.text) for s in self.secs)
        if ai and not visible:
            out.add("ai_use_disclosure")
        for name in sorted(out):
            asked = name in wanted and not ELSEWHERE.search(self._rule_clause(name)) or self.rule("blind_acknowledgments") == "ai-disclosure-only"
            self.add("STMT-MISSING", "FLAG" if asked else "INFO",
                     f"{STATEMENT_LABEL.get(name, name)}: it stands only in a block that {doc.hides_authors} leaves out of the compiled PDF, so "
                     + ("reviewers will not see it, and the venue asks for it in the paper. Put it in a plain section (\\section*{…})." if asked else
                        "reviewers will not see it. If the venue wants it at submission, put it in a plain section (\\section*{…})."),
                     self.at(ai) if ai and name == "ai_use_disclosure" else "", statement=name)
        return out

    def statements(self) -> None:
        hidden = self._hidden_statements()
        for name in self.rule("separate_upload_statements") or []:
            self.reminders.append(f"{STATEMENT_LABEL.get(name, name)}: required as a separate upload or form field, "
                                  "not inside the manuscript" + (" (keep it out of the anonymized file)" if self.blind else ""))
        for name in self.rule("conditional_statements") or []:
            if not has_statement(self.doc, name):
                self.reminders.append(f"{STATEMENT_LABEL.get(name, name)}: required only in some cases — {self.note('conditional_statements')[:160]}")
        req = list(self.rule("required_statements") or [])
        if self.rule("jel_codes_required") and "jel_codes" not in req:
            req.append("jel_codes")
        if self.rule("keywords_required") and "keywords" not in req:
            req.append("keywords")
        if not req:
            if self.rule("separate_upload_statements") or self.rule("conditional_statements"):
                self.checked.append("in-manuscript statements (the venue requires none; uploads listed in the portal checklist)")
            else:
                self.not_checked.append("required statements (none listed in the venue rules)")
            return
        trial = re.search(r"\btrials?\b|randomi[sz]ed|随机", self.doc.title + " " + abstract_text(self.doc, self.secs)[0], re.I)
        for name in req:
            if name == "structured_abstract":
                continue
            if name in {"acknowledgments"} and self.blind:
                continue  # never demand acknowledgments in a blind submission
            if name in hidden or has_statement(self.doc, name):
                continue
            label, clause = STATEMENT_LABEL.get(name, name), self._rule_clause(name)
            if name == "reproducibility_checklist":
                # Usually filed on the submission form (ARR, NeurIPS-style OpenReview forms),
                # so its absence from the PDF is not evidence it is missing.
                self.add("STMT-MISSING", "INFO", "No reproducibility/paper checklist in this file — confirm it is "
                         "completed on the submission form or appended after the references.", statement=name)
            elif not trial and (name == "trial_registration" or re.search(r"appl(?:y|ies) to clinical trials", clause)):
                self.add("STMT-MISSING", "INFO", f"{label}: not found. The venue asks for it when the study is a clinical trial"
                         + (f" ({clause[:160]})." if clause else "."), statement=name)
            elif ELSEWHERE.search(clause):
                self.add("STMT-MISSING", "INFO", f"{label}: not in this file. The venue takes it elsewhere or only in some cases: "
                         f"{clause[:200]}. Confirm it is ready.", statement=name)
            elif name == "data_availability" and (near := next((ln for ln in self.doc.lines if ln.heading and _NEAR_DATA.fullmatch(_statement_core(ln.text))), None)) \
                    and not re.search(r"(?:named|titled)\s+['\"]?Data[- ]Availability", clause, re.I):
                self.add("STMT-MISSING", "FLAG", f"{label} is required by the venue; the section '{near.text[:60]}' may be meant as one. Check that it says "
                         "where the data are and how to get them, and name it as the venue does.", self.loc(near.no), statement=name)
            elif said := next((m for ln in self.doc.lines if ln.kind != "ref" and name in IN_PROSE
                               for m in [IN_PROSE[name].search(ln.text)] if m), None):
                self.add("STMT-MISSING", "FLAG", f"{label} is required by the venue; no heading or labelled paragraph was found, but the "
                         f"text says '…{said.group(0)[:120]}…'. Check whether the venue wants it as a labelled statement.", statement=name)
            else:
                self.add("STMT-MISSING", "FAIL", f"{label} is required by the venue but was not "
                         "found (looked for a heading or a labelled paragraph).", statement=name)
        self.checked.append(f"required statements: {', '.join(req)}")

    # ---- references
    def references(self) -> None:
        doc = self.doc
        if doc.fmt in {"pdf", "txt"}:
            # LaTeX renders an undefined \cite as "(?)" or "[?]"
            for ln in doc.lines:
                if ln.kind != "front" and re.search(r"\((?:\?\s*[,;]?\s*)+\)|\[\?\]", ln.text):
                    m = re.search(r".{0,40}(?:\((?:\?\s*[,;]?\s*)+\)|\[\?\]).{0,20}", ln.text)
                    self.add("REF-MISSING", "FAIL", f"Unresolved citation rendered as '?': '…{m.group(0)}…' — a cited "
                             "key has no bibliography entry.", self.loc(ln.no))
        refs, keyed = reference_entries(doc, self.secs), None
        if doc.fmt == "tex" and (doc.cite_keys or doc.bib_keys):
            # a Chinese paper may type "张三（2020）" beside its \bibitem list, with few \cite or none
            cites = text_citations(doc, self.secs) if refs and not doc.metadata.get("bib_files") and any(CJK.match(r.text) for r in refs) else []
            self._match_chinese(refs, cites)
            typed = any(c.found for c in cites)
            if doc.cite_keys or not typed:
                self._cite_keys(uncited=not typed)
            if not typed:
                return
            keyed = {doc.bib_keys.get(k) for k, _ in doc.cite_keys}
        if not refs:
            self.not_checked.append("citations ↔ reference list (no reference list found)")
            return
        self.stats["references"] = len(refs)
        nums = [(k, no) for k, no in numeric_citations(doc, self.secs) if k]
        cites = text_citations(doc, self.secs)
        self._match_chinese(refs, cites)
        # "金融危机（2008）", "（北京，2012年）" have the shape of a citation and are none
        cites = [c for c in cites if c.found or not c.run or c.sure or not c.kind]
        nouns = [c for c in cites if c.kind == "noun" and not c.found]
        cites = [c for c in cites if c not in nouns]
        numbered = sum(1 for r in refs if r.number) >= 0.6 * len(refs)
        surnames = {norm_name(r.name) for r in refs}
        if numbered and is_cjk(abstract_text(doc, self.secs)[0] or doc.title) and not any(c.found or norm_name(c.name) in surnames for c in cites):
            cites, nouns = [], []  # a table of methods, "TurbNet (2022)", in a paper that cites by number
        # "(Study 2020)" next to "[1] … [2,3]": a word and a year that match no entry are not this paper's way to cite
        stray = len({k for k, _ in nums}) > len(cites) and not any(norm_name(c.name) in surnames for c in cites)
        stray = stray or is_cjk(doc.title) and len({k for k, _ in nums}) > 2 * len(cites)  # beside a table of methods, "TurbNet (2022)"
        if len(nums) >= 3 and (not cites or stray or numbered and len({k for k, _ in nums}) > len(cites)):
            printed = {r.number or i: r for i, r in enumerate(refs, 1)}
            used = {k for k, _ in nums}
            lost = used - set(printed)
            holes = len([k for k in lost if k < max(printed)]) if is_cjk(doc.title) else 0  # nobody leaves out five numbers of a list: its two columns were read as one
            if len(lost) >= 5 and len(lost) > len(used) / 2 or holes >= 5:
                self.add("REF-MISSING", "FLAG", f"{len(lost)} of the {len(used)} cited numbers have no entry in the reference list, of which "
                         f"{len(refs)} entries were read. Either the list is cut off or preflight could not read it.")
                self.not_checked.append(f"citations ↔ reference list (only {len(refs)} entries were read)")
                return
            for k, ln in dict(reversed(nums)).items():
                if k not in printed:
                    unsure = not numbered and doc.fmt == "pdf" and is_cjk(doc.title)  # two rows of an unnumbered list may have been read as one entry
                    self.add("REF-MISSING", "FLAG" if unsure else "FAIL", f"Citation [{k}] but the reference list has {len(refs)} entries"
                             + ("." if k > max(printed) else f" and none is numbered {k}."), self.loc(ln))
            self.stats["in_text_citations"] = len(nums)
            uncited = [(i, r) for i, r in printed.items() if i not in used]
            if self._mostly_unread(len(uncited), len(refs)):
                return
            for i, r in uncited:
                self.add("REF-UNCITED", "FLAG", f"Reference [{i}] is never cited: {r.text[:80]}", self.loc(r.line))
            self.checked.append("numbered citations ↔ reference list")
            return
        if not cites:
            # Every entry looking uncited means the citations were not recognised
            self.not_checked.append(f"citations ↔ reference list ({len(refs)} references, but no citations in a form preflight reads)")
            return
        self._author_years([r for r in refs if not (keyed and r.line in keyed)], cites + nouns)

    @staticmethod
    def _match_chinese(refs: list[Ref], cites: list[Cite]) -> None:
        """Match each Chinese citation with an entry of its year: by first author, whatever words lead to the
        name ("这一结论与江艇（2022）"), or by a co-author where the first one may be in the part not understood."""
        for c in cites:
            if not c.run:
                continue
            same = [r for r in refs if c.year[:4] in r.years]
            run = (c.first or c.run).replace("·", "")
            hit = next((r for r in same if r.name and r.name.replace("·", "") in run), None) or next(
                # 心理学报: "Hu, N., Sang, B., … (2020). … [胡娜, 桑标, …. (2020). …]"
                (r for r in same for m in [re.search(rf"\[({_HAN}{{2,4}})(?:[,，、]|\s*[.(（])", r.text)] if m and m.group(1) in run), None)
            if hit:
                c.found, c.name = True, hit.name
            else:
                c.found = any("·" in r.name and r.name.endswith("·" + c.name) or not (c.first and cn_person(r.name)) and c.kind != "noun"
                              and c.name in norm_name(r.text[:150]) for r in same)

    def _cite_keys(self, uncited: bool = True) -> None:
        doc = self.doc
        lost = ", ".join(dict.fromkeys(doc.unread_bibs))
        if not doc.bib_keys:
            self.not_checked.append("citation ↔ bibliography (no \\bibitem and no readable .bib"
                                    + (f": {lost} not found" if lost else "") + " — pass --bib refs.bib)")
            return
        cited = {k for k, _ in doc.cite_keys}
        # BibTeX finds an entry whatever the case of its key; \bibitem and biblatex keys are matched as written
        folded = {k.lower() for k in doc.bib_text} if doc.metadata.get("bib_files") else set()
        missing = {k: ln for k, ln in reversed(doc.cite_keys) if k not in doc.bib_keys and k.lower() not in folded}
        if missing and lost:
            names = sorted(missing)
            self.not_checked.append(f"{len(names)} cited key(s) not in the bibliography files that were read, e.g. {', '.join(names[:4])} "
                                    f"(not found: {lost})")
        else:
            for k, ln in sorted(missing.items(), key=lambda kv: kv[1]):
                self.add("REF-MISSING", "FAIL", f"\\cite{{{k}}} has no bibliography entry (renders as [?]).", self.loc(ln))
        if uncited and not doc.nocite_all and not doc.metadata.get("bib_files"):
            for k, ln in doc.bib_keys.items():
                if k not in cited:
                    self.add("REF-UNCITED", "FLAG", f"Bibliography entry '{k}' is never cited.", self.loc(ln))
        self.checked.append("citations ↔ bibliography")

    def _mostly_unread(self, uncited: int, refs: int) -> bool:
        """Most entries looking uncited means that most citations are in a form this tool does
        not read (superscripts in a PDF, "[Haa44]"), not that the list is padded."""
        if refs < 5 or uncited <= refs / 2:
            return False
        self.not_checked.append(f"citations ↔ reference list (only {refs - uncited} of {refs} references are matched by a citation in a form preflight reads)")
        return True

    def _author_years(self, refs: list[Ref], cites: list[Cite]) -> None:
        index = {(norm_name(r.name), y) for r in refs for y in r.years}
        heads = [(norm_name(r.text[:150]), r) for r in refs]

        words = {}
        for head, r in heads:
            w = [norm_name(x) for x in re.split(r"[\s，、；：（）]+", r.text[:150])]
            words[id(r)] = {"".join(w[k: k + n]) for n in (1, 2, 3) for k in range(len(w))}

        def named(n: str, head: str, r: Ref) -> bool:
            """A short surname must be a whole word of the entry: "Hu" is in "Huang", "Ai" in "Aiyagari"."""
            return bool(n) and (n in head if len(n) > 5 or CJK.search(n) else n in words[id(r)])

        def listed(name: str, year: str) -> bool:
            """By first author and year, or a surname anywhere in the entry's author list."""
            n = norm_name(name)
            return bool(n) and ((n, year) in index or any(year in r.years and named(n, head, r) for head, r in heads))
        for c in cites:
            y = c.year[:4]
            if c.second and not listed(c.name, y) and listed(c.second, y):
                c.name = c.second
        unlisted = [c for c in cites if not (c.found if c.run else listed(c.name, c.year[:4]))]
        # "(Census 2013)" has the shape of a citation; it is one only where the paper cites that way
        bare = any(c.weak and listed(c.name, c.year[:4]) for c in cites)
        square = any(c.square and listed(c.name, c.year[:4]) for c in cites)
        cited = [(norm_name(c.name), c.year[:4]) for c in cites if c.kind != "noun" or c.found]
        uncited = []
        for head, r in heads:
            names = [(n, y) for n, y in cited if named(n, head, r)]
            if r.years and not any(y in r.years for _, y in names):
                uncited.append((r, bool(names)))
        unread = self._mostly_unread(len(uncited), len(refs))
        loose = "\n".join(ln.text for ln in self.doc.lines if ln.kind == "text")

        def elsewhere(c: Cite) -> bool:
            """Does an entry for it exist where the reader did not expect one: in a list outside the
            references ("Bassier, I., … (2022), “…”"), or run together with the entry above it
            ("… at the time. NASA Earthdata. Suomi NPP recovers …, 2022")?"""
            name = re.escape(c.name)
            return bool(re.search(rf"\b{name},\s+[A-ZÀ-Þ]\.[^\n“”\"]{{0,200}}?\({c.year[:4]}[a-z]?\)[.,:]", loose) or any(
                re.search(rf"[.)]\s(?:(?:[A-Z][\w&-]*|of|for|and|the)\s){{0,6}}{name}\.\s.{{0,300}}?\b{c.year[:4]}\b", r.text) for r in refs))
        seen = set()
        for c in unlisted:
            key = (norm_name(c.name), c.year[:4])
            if key in seen:
                continue
            seen.add(key)
            if c.weak and not bare or c.square and not square or NOT_AUTHORS.fullmatch(c.name) or c.kind == "noun":
                self.add("REF-MISSING", "INFO", f"'({c.name} {c.year})' is not in the reference list; add it if it is a citation.",
                         c.where or self.loc(c.line))
            else:
                self.add("REF-MISSING", "FLAG" if unread or c.quoted or c.kind or elsewhere(c) else "FAIL",
                         f"'{c.name} ({c.year})' is cited but has no reference-list entry"
                         + (" of its own." if elsewhere(c) else " (inside a quotation)." if c.quoted else "."), c.where or self.loc(c.line))
        self.stats["in_text_citations"] = len(cites)
        if unread:
            return
        for r, named in uncited:
            self.add("REF-UNCITED", "FLAG", f"Reference never cited {'with this year' if named else 'in the text'}: {r.text[:90]}", self.loc(r.line))
        self.checked.append("author-year citations ↔ reference list")

    @staticmethod
    def _registered(doi: str, ua: dict) -> bool | None:
        """Whether any registration agency holds the DOI. Crossref knows only its own; arXiv,
        Zenodo and ICPSR register with DataCite. None when doi.org gives no clear answer."""
        req = urllib.request.Request("https://doi.org/ra/" + urllib.parse.quote(doi), headers=ua)
        with urllib.request.urlopen(req, timeout=10) as resp:
            row = json.load(resp)[0]
        if row.get("RA"):
            return True
        return False if "not exist" in row.get("status", "").lower() else None

    def online_refs(self) -> None:
        refs = reference_entries(self.doc, self.secs)
        if self.doc.fmt == "tex" and not refs:
            self.not_checked.append("online reference check (tex .bib entries are not parsed into text; run on the PDF)")
            return
        ua = {"User-Agent": "AJS-preflight/1.0 (+https://github.com/brycewang-stanford/Awesome-Journal-Skills)"}
        checked = declined = 0
        grey = re.compile(r"working paper|discussion paper|arxiv|ssrn|nber|mimeo|preprint|unpublished|"
                          r"dissertation|thesis|工作论文|讨论稿", re.I)
        for r in refs[:80]:
            if grey.search(r.text) and not re.search(r"\b10\.\d{4,9}/", r.text):
                self.add("REF-UNRESOLVED", "INFO", f"Grey literature, not Crossref-indexed — check by hand: {r.text[:90]}",
                         self.loc(r.line))
                continue
            found = re.search(r"\b10\.\d{4,9}/[^\s\"<>]+", r.text)
            doi = found.group(0).rstrip(".,;") if found else ""
            while doi.endswith(")") and doi.count(")") > doi.count("("):
                doi = doi[:-1].rstrip(".,;")
            try:
                if doi:
                    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
                    req = urllib.request.Request(url, headers=ua)
                    with urllib.request.urlopen(req, timeout=10) as resp:
                        ok = resp.status == 200
                else:
                    q = urllib.parse.urlencode({"query.bibliographic": r.text[:300], "rows": 1})
                    req = urllib.request.Request("https://api.crossref.org/works?" + q, headers=ua)
                    with urllib.request.urlopen(req, timeout=10) as resp:
                        items = json.load(resp)["message"]["items"]
                    title = (items[0].get("title") or [""])[0] if items else ""
                    a = set(WORD.findall(title.lower()))
                    b = set(WORD.findall(r.text.lower()))
                    ok = bool(a) and len(a & b) / len(a) >= 0.6
                checked += 1
                if not ok:
                    self.add("REF-UNRESOLVED", "FLAG", f"Could not match this reference on Crossref — confirm it exists "
                             f"and the details are right: {r.text[:100]}", self.loc(r.line))
            except urllib.error.HTTPError as e:
                known = None
                if e.code == 404 and doi:
                    try:
                        known = self._registered(doi, ua)
                    except Exception:
                        pass
                if known is not None:
                    checked += 1
                    if not known:
                        self.add("REF-UNRESOLVED", "FAIL", f"DOI {doi} does not exist (asked Crossref and doi.org).", self.loc(r.line))
                else:
                    declined += 1  # 401/403/429/5xx say nothing about the reference
            except Exception:
                declined += 1
        self.checked.append(f"online reference existence (Crossref, doi.org; {checked} checked, {declined} not answered)")

    # ---- exhibits
    def exhibits(self) -> None:
        doc = self.doc
        if doc.fmt == "tex":
            self._tex_exhibits()
            return
        defs: dict[tuple[str, str], list[tuple[int, int]]] = {}
        texts: dict[tuple[str, str, int], list[str]] = {}
        cap_lines = set()
        for idx, ln in enumerate(doc.lines):
            m = caption_match(ln.text, loose=ln.kind == "caption")
            if m and (ln.kind == "caption" or len(ln.text) < 220 or doc.fmt == "docx"):
                key = (exhibit_series(m.group(1)), m.group(2), exhibit_number(m.group(3)))
                cap_lines.add(idx)
                text = re.sub(r"\W+", "", ln.text).lower()
                # a table continued on the next page, or a caption repeated in the list of figures
                if re.search(r"\bcont(?:inued|['’]?d|\.)|续表|（续）", ln.text, re.I) and key in texts \
                        or any(text.startswith(t) or t.startswith(text) for t in texts.get(key, [])):
                    continue
                if any(CJK.search(t) and not CJK.search(text) for t in texts.get(key, [])[:1]):
                    continue  # "图1 训练过程" and "Fig. 1 Training" below it
                texts.setdefault(key, []).append(text)
                defs.setdefault(key[:2], []).append((key[2], ln.no))
        if not defs:
            self.not_checked.append("table/figure numbering (no captions found)")
            return
        used: set[tuple[str, str, int]] = set()
        mentions: dict[tuple[str, int], str] = {}  # exhibits of this paper the text names -> where first
        in_refs, chinese = False, is_cjk(abstract_text(doc, self.secs)[0] or doc.title)
        for idx, ln in enumerate(doc.lines):
            in_refs = is_refs_h(ln.text) if ln.heading else in_refs
            if idx in cap_lines:
                continue
            for m in EXHIBIT_REF.finditer(ln.text):
                # the English half of a bilingual caption, "Figure 3—figure supplement 1"
                if chinese and m.group(1) and not m.start() and re.match(r"[.:]?\s+[A-Z]", ln.text[m.end():]) or re.match(r"\s?[—–-]\s?figure supplement", ln.text[m.end():]):
                    continue
                if m.group(1):
                    series = exhibit_series(m.group(1).rstrip("s").capitalize()) if m.group(1)[0].lower() != "f" else "Figure"
                    nums = re.findall(r"([A-Z]?)(\d+)", m.group(2))
                    nums += [("", str(exhibit_number(r))) for r in re.findall(r"\b(?!L\b)([IVXL]+)\b", m.group(2))]
                    for a in re.finditer(r"([A-Z]?)(\d+)\s*(?:–|-|to|through)\s*[A-Z]?(\d+)", m.group(2)):
                        if int(a.group(3)) - int(a.group(2)) < 30:
                            nums += [(a.group(1), str(k)) for k in range(int(a.group(2)), int(a.group(3)) + 1)]
                else:
                    series = "Table" if m.group(3) == "表" else "Figure"
                    nums = [re.match(r"([A-Z]?)(\d+)", m.group(4), re.I).groups()]
                    # "表1至表3" is a range, "表1、2、4" a list
                    for sep, prefix, k in re.findall(r"([-–—~～至到、和与及])\s*[表图]?\s*([A-Z]?)(\d+)", m.group(5)):
                        a = int(nums[-1][1])
                        if sep not in "、和与及" and int(k) - a < 30:
                            nums += [(nums[0][0], str(x)) for x in range(a + 1, int(k))]
                        nums.append((prefix or nums[0][0], k))
                counts = set(re.findall(r",\s*(\d+)", m.group(2) or ""))  # "As shown in Fig 1, 1589 participants"
                for prefix, n in nums:
                    used.add((series, prefix.upper(), int(n)))
                    if not prefix and n not in counts and not in_refs and ln.kind in {"text", "caption"} and not self._foreign_exhibit(ln.text, m):
                        mentions.setdefault((series, int(n)), self.at(ln, m.start()))
        for series in ("Table", "Figure"):
            have = {n for n, _ in defs.get((series, ""), [])}
            # (a number missing between two captions is a gap in the numbering, reported below)
            lost = {n: where for (s, n), where in mentions.items() if s == series and n > max(have, default=0)}
            if lost and (not have or doc.fmt in {"pdf", "txt"} or series == "Figure" and doc.images):
                self.not_checked.append(f"whether {series.lower()}s {', '.join(map(str, sorted(lost)[:8]))} exist (cited, but no such caption was recognised)")
                continue
            for n, where in sorted(lost.items()):
                self.add("EXH-NUMBERING", "FLAG", f"The text cites {series} {n}, but no {series.lower()} with that number was found "
                         f"(found: {', '.join(map(str, sorted(have)[:12]))}).", where)
        for (series, prefix), items in sorted(defs.items()):
            nums = [n for n, _ in items]
            expected = list(range(1, len(nums) + 1))
            if sorted(set(nums)) != expected:
                gap = sorted(set(expected) - set(nums)) or sorted(set(nums) - set(expected))
                self.add("EXH-NUMBERING", "FLAG", f"{series}s {prefix}{', '.join(str(n) for n in nums)} are not numbered "
                         f"consecutively (check {series.lower()} {prefix}{gap[0]}).", self.loc(items[0][1]))
            elif nums != sorted(nums):
                self.add("EXH-NUMBERING", "FLAG", f"{series}s {prefix}* appear out of order: {nums}.", self.loc(items[0][1]))
            for n, line in items:
                if (series, prefix, n) not in used:
                    self.add("EXH-UNREFERENCED", "FLAG", f"{series} {prefix}{n} is never referenced in the text.", self.loc(line))
        # table notes (md/docx/pdf): the block from a Table caption to the next caption/heading
        lines = doc.lines
        for idx in sorted(cap_lines):
            m = caption_match(lines[idx].text, loose=lines[idx].kind == "caption")
            if not m or exhibit_series(m.group(1)) == "Figure":
                continue
            block = []
            k = idx
            for k in range(idx, min(len(lines), idx + 400)):  # PDF tables come out one cell per line
                ln = lines[k]
                if k != idx and (ln.heading or k in cap_lines):
                    break
                block.append(ln.text)
                if ln.kind == "text" and k != idx and re.match(r"^\s*(notes?|注|说明)\s*[:：.]", ln.text, re.I):
                    # a note broken by a PDF page break continues in lowercase
                    for j in range(k + 1, min(len(lines), k + 3)):
                        nxt = lines[j]
                        if nxt.heading or j in cap_lines or not nxt.text[:1].islower():
                            break
                        block.append(nxt.text)
                    break
            self._se_note("\n".join(block), self.loc(lines[idx].no), f"Table {m.group(2)}{m.group(3)}")
        self.checked.append("exhibit numbering and cross-references; table notes")

    @staticmethod
    def _foreign_exhibit(text: str, m: re.Match) -> bool:
        """Is "Table 3" an exhibit of another paper or of a supplement?"""
        before = text[max(0, m.start() - 200): m.start()]
        return bool(re.search(r"(?:\b(?:supplement\w*|supporting|online|internet|web|appendix|extended data|their|see)|et al\.?|['’]s?|"
                              r"(?:19|20)\d{2}[a-z]?[,;:]|\]|\)|⟨cite⟩|附录|网络附录|"
                              r"(?:19|20)\d{2}[a-z]?\s*[)）]\s*(?:一?文)?(?:中?的|中)?|(?:该|原|其|此)文(?:中?的|中)),?\s*$", before, re.I)
                    and not re.search(r"(?<![;,)\]]\s)\b[Ss]ee\s*$", before)
                    or re.match(r"[^.;]{0,30}?\b(?:of|in|from|by)\s+(?:(?:the|our)\s+)?(?:(?:online|internet|web|supplement\w*|supporting|appendix|SI)\b|"
                                r"their|refs?\b|\[\d|⟨cite⟩|[A-ZÀ-Þ][\w'’-]+\s+(?:et al|and\b|&|\(|\[))", text[m.end():]))

    def _tex_exhibits(self) -> None:
        doc = self.doc
        refd = {k for k, _ in doc.refs}
        for a, b in doc.ref_ranges:  # "Tables \ref{a}--\ref{b}" covers the floats between them
            span = [n for n, t in enumerate(doc.tex_tables) if a in t["labels"] or b in t["labels"]]
            if len(span) == 2:
                refd |= {k for t in doc.tex_tables[span[0]: span[1]] if t["kind"] == doc.tex_tables[span[0]]["kind"] for k in t["labels"]}
        typed: set[tuple[str, int]] = set()  # "表2" typed by hand
        # a number typed by hand: "The estimates are in Table 19."
        if not doc.missing_inputs:
            for kind in ("table", "figure"):
                n_all, first = sum(1 for t in doc.tex_tables if t["kind"] == kind), {}
                for s in self.secs:
                    for ln in s.lines if not is_refs_h(s.heading) else []:
                        for m in EXHIBIT_REF.finditer(ln.text) if ln.kind == "text" else []:
                            if m.group(3) and (m.group(3) == "表") == (kind == "table") and re.fullmatch(r"\d+", m.group(4)) and not self._foreign_exhibit(ln.text, m):
                                typed.add((kind, int(m.group(4))))
                                if int(m.group(4)) > n_all:
                                    first.setdefault(int(m.group(4)), self.at(ln, m.start()))
                            if m.group(1) and exhibit_series(m.group(1)).lower() == kind and re.fullmatch(r"\d+|[IVX]+", m.group(2)) and exhibit_number(m.group(2)) > n_all \
                                    and not self._foreign_exhibit(ln.text, m):
                                first.setdefault(exhibit_number(m.group(2)), self.at(ln, m.start()))
                for n, where in sorted(first.items()) if n_all else []:
                    self.add("EXH-NUMBERING", "FLAG", f"The text cites {kind.title()} {n}, but the source holds only {n_all} {kind}(s).", where)
        order = {kind: [id(t) for t in doc.tex_tables if t["kind"] == kind] for kind in ("table", "figure")}
        for t in doc.tex_tables:
            if t["label"] and not refd & set(t["labels"]) and (t["kind"], order[t["kind"]].index(id(t)) + 1) not in typed:
                self.add("EXH-UNREFERENCED", "FLAG", f"{t['kind'].title()} '{t['label']}' is never referenced in the text.",
                         self.loc(t["line"]))
            if t["kind"] == "table":
                self._se_note(t["text"], self.loc(t["line"]), t["label"] or "table")
        src = doc.source
        # \setcounter{table}{0} restarts numbering for an appendix series (A1, A2, …) —
        # standard practice. Only a manual offset breaks consecutive numbering.
        for m in re.finditer(r"\\(?:addtocounter\{(table|figure)\}\{[^}]*\}|setcounter\{(table|figure)\}\{\s*[1-9][^}]*\})", src):
            kind = m.group(1) or m.group(2)
            self.add("EXH-NUMBERING", "FLAG", f"\\{m.group(0)[1:]} changes the {kind} counter by hand, so "
                     f"{kind}s will not be numbered consecutively.", self.loc(src[: m.start()].count("\n") + 1))
        undefined = [(k, ln) for k, ln in doc.refs if k not in doc.labels]
        if undefined and doc.unread_labels:
            self.not_checked.append(f"{len(undefined)} \\ref target(s) that may be defined in {', '.join(dict.fromkeys(doc.unread_labels))} "
                                    "(\\externaldocument not found)")
            undefined = []
        for k, ln in undefined:
            if doc.missing_inputs:
                self.add("LEFTOVER-MARKER", "FLAG", f"\\ref{{{k}}} has no label in the files that were read; {doc.missing_inputs[0]} "
                         "was not found and may define it.", self.loc(ln))
            else:
                self.add("LEFTOVER-MARKER", "FAIL", f"\\ref{{{k}}} points to an undefined label (renders as ??).", self.loc(ln))
        self.checked.append("exhibits referenced; table notes")

    @staticmethod
    def _se_row(row: str) -> bool:
        """A row of only parenthesized numbers — the (SE) line under a row of estimates.
        'Mean (SD)' rows in descriptive tables mix bare and parenthesized numbers."""
        paren = re.findall(r"[(（\[]\s*[-−–]?\d*\.\d+\s*[)）\]]", row)
        bare = re.findall(r"(?<![(（\[\d.,])[-−–]?\d[\d,]*(?:\.\d+)?(?![\d.,]*[)）\]])", row)
        return len(paren) >= 2 and not bare

    def _se_note(self, text: str, where: str, name: str) -> None:
        # A row count alone does not make a regression table (descriptive tables have N too):
        # require estimation vocabulary, or the standard layout of estimates over (SEs).
        # "Per-density regression", "R^2" or "controls" also name a row of an error table: they count
        # only where a number stands in parentheses or carries a star.
        regression = (re.search(r"\b(adj(?:usted)?\.? R|fixed effects|denote (?:statistical )?significance|significant at the|2SLS|OLS)\b|"
                                r"\bp\s*<\s*0?\.\d|"
                                r"固定效应|控制变量|显著性水平|水平上显著", text, re.I)
                      or re.search(r"\b(?:R-?squared|R\s?\^?2|controls|regressions?)\b", text, re.I)
                      and re.search(r"[(（\[]\s*[-−–]?\d*\.\d+\s*[)）\]]|\d\s*\^?\s*[*∗⋆]", text)
                      or any(self._se_row(row) for row in re.split(r"\n|\\\\", text)))
        if re.search(r"标准误|聚类|自助法|[tzp]\s*(?:统计)?[值量]", text):
            self._se_said += text
        if not regression:
            return
        # "robust"/"稳健" alone is not enough: "doubly robust estimator" / "双重稳健估计量" names
        # an estimator, not the standard errors.
        if not re.search(r"standard errors?|std\.? err|\bs\.e\.|robust (?:standard|s\.?e)|cluster|t-stat|z-stat|"
                         r"bootstrap|heteroskedastic|Newey|confidence intervals?|标准误|聚类|自助法|[tzp]\s*(?:统计)?[值量]|"
                         r"standard deviations?|\bstd\b|±\s*(?:std|sd|s\.d\.)|over \d+ (?:random )?seeds|标准差",
                         text, re.I):
            # "注：同表1", or "下同" in the note of an earlier table that says it
            if self._se_said and (re.search(r"注\s*[:：].{0,30}?同[上表]", text) or "下同" in self._se_said):
                return
            self.add("EXH-SE-NOTE", "FLAG", f"{name} looks like a regression table but its note does not say what the "
                     "standard errors are (type, clustering level) or what the parentheses contain.", where)

    # ---- numbers
    def numbers(self) -> None:
        claim_lines = [("abstract", ln) for ln in abstract_lines(self.secs)[0]]
        claim_lines += [("English abstract", ln) for ln in self._second_abstract()]
        # The introduction includes its own sub-headings (\paragraph{Related literature.},
        # "1.1 Contribution") up to the next heading at the same or a higher level.
        start = next((k for k, s in enumerate(self.secs) if is_intro_h(s.heading)), None)
        if start is not None:
            level = self.secs[start].level
            for s in self.secs[start:]:
                if s is not self.secs[start] and s.level <= level:
                    break
                claim_lines += [("introduction", ln) for ln in s.lines if ln.kind == "text" and not (CJK.search(ln.text) and NOTE_LINE.match(ln.text))]
        if not claim_lines:
            return
        claim_ids = {id(ln) for _, ln in claim_lines}
        claim_ids |= {id(ln) for ln in self._second_abstract()}
        rest = " ".join(ln.text for ln in self.doc.lines if id(ln) not in claim_ids)
        rest += " " + " ".join(t["text"] for t in self.doc.tex_tables)
        pool = set(self._nums(rest)) | {float(re.sub(r"\s", "", x)) for x in re.findall(rf"(?<!{_W})(?<!\.)\d{{1,3}}(?:\s\d{{3}})+(?!{_W}|\.)", rest)}  # "3 240"
        # Headline claims are often a difference between two cells ("+3.4 points over
        # ERM") or a relative change, which no table prints. Both are computed per table,
        # but only consulted when the sentence makes a comparison (and relative changes only
        # for percentages), and only between cells of one row or one column: a pool of every
        # pairwise difference covers so many one-decimal values that a wrong headline number
        # almost always "matches". Even so a match may be chance, so it is reported with the
        # two cells unless the sentence names them itself. Operands must share the claim's
        # precision, which keeps "3.4 = 71.2 − 67.8" while refusing "6.4 = 312.9 − 306.5".
        # Only an explicit comparison with another number licenses a difference. Effect-size
        # verbs ("increases by", "提高") describe a coefficient that should be in a table as is.
        comparative = re.compile(r"\b(over|above|below|than|versus|vs\.?|gains?|improv\w*|outperform\w*|"
                                 r"relative to|compared (?:with|to))\b|高于|低于|相比|相较|比[^，。；]{1,30}(?:[提更]?高|提升|增加|[降更]?低|下降|减少|[更加]?快)", re.I)
        num_re = re.compile(rf"(?<!{_W})(?<![.\-/])(\d{{1,3}}(?:,\d{{3}})+|\d+)?(\.\d+)?\s*(%|percentage points?|percent|pp\b|个百分点)?")
        numbered = bool(numeric_citations(self.doc, self.secs))
        # Glued to Chinese text a number may be a label ("表3.1", "第2.1节") or a level of significance ("在1%水平上")
        label, level = re.compile(r"[表图式第章节录]\s*[A-Z]?[(（]?$"), re.compile(r"[、和或与及%\d\s]*(?:的|统计|显著性|置信)*(?:水平|区间)")
        levels = {0.1, 0.5, 1, 5, 10, 90, 95, 99}  # "提高到37.5%的水平" is a result
        bp = bool(re.search(r"\bbasis[- ]points?\b|\bbps?\b", rest))  # 125 basis points are 1.25 percent
        # "2020年，全国县域常住人口约为7.4亿人": the background a Chinese introduction opens with, not a result of this paper
        ours, background = re.compile(r"本文|我们|笔者|作者|研究|结果|估计|回归|样本|系数|实验|检验|发现|表明|效应|试点|实施后|使(?![用命])"), False
        flagged = 0
        for zone, ln in claim_lines:
            # the digits of a DOI, URL or arXiv number are not results
            claim = IDENTIFIER.sub(lambda m: re.sub(r"\d", "x", m.group(0)), ln.text)
            sentences = re.split(r"(?<=[。；！？])|(?<=[.!?;])\s+", claim)
            offset = 0
            for si, sent in enumerate(sentences):
                offset = max(offset, claim.find(sent, offset))
                if re.search(r"⟨cite⟩|\b(?:19|20)\d{2}[a-z]?[)\]]|（(?:19|20)\d{2}）|et al\.", sent) or numbered and any(
                        not re.search(r"\b(?:CIs?|intervals?|IQR)\W*$", sent[: m.start()], re.I) for m in NUMERIC.finditer(_plain_brackets(sent))):
                    continue  # numbers attributed to other papers
                if zone == "introduction" and re.search(r"(?:19|20)\d{2}\s*年", sent) and not ours.search(sent):
                    background = True
                    continue
                compares = bool(comparative.search(sent))
                # "Figure 1 plots monthly visitors. Visits fell by 51.7 percent" — the number is
                # likely printed in the figure. Only when the figure is cited in this or the
                # previous sentence and no table is.
                window = " ".join(sentences[max(0, si - 1): si + 1])
                in_fig = (re.search(r"\b(Figure|Fig\.)\s*[A-Z]?\d|图\s*\d", window)
                          and not re.search(r"\bTables?\s*[A-Z]?\d|表\s*\d", window))
                for m in num_re.finditer(sent):
                    whole, frac, unit = m.group(1), m.group(2), m.group(3)
                    count = not frac and not unit
                    if count and not (zone == "abstract" and self._sample_size(sent, m)):
                        continue
                    lead, tail = sent[max(0, m.start() - 20): m.start()], sent[m.end():]
                    if re.search(r"[<>≤≥=]\s*$", lead) and not (CJK.search(sent) and re.search(r"[βγb]\s*=\s*$", lead)):
                        continue  # thresholds such as "P < .001" or "n = 1,240" are not results; "（β=0.37）" is one
                    if label.search(lead) and not unit or (level.match(tail) or re.search(r"(?:置信|显著)性?(?:水平|度)[为是]?\s*$", lead)) and float((whole or "0").replace(",", "") + (frac or "")) in levels:  # not "代表35.2%的样本"
                        continue
                    if zone == "English abstract" and re.match(r"\s*(?:million|billion|trillion|thousand)", tail):
                        continue  # the body counts in 万 and 亿
                    if not whole and not frac:
                        continue
                    s = (whole or "0").replace(",", "") + (frac or "")
                    try:
                        v = float(s)
                    except ValueError:
                        continue
                    if v == 0 or (not frac and v.is_integer() and v >= 1900 and v <= 2100):
                        continue
                    d = len(frac) - 1 if frac else 0
                    if self._in_pool(v, d, pool, not count, bp):
                        continue
                    big = {"万": 1e4, "亿": 1e8}.get(tail.strip()[:1])  # "1.2万家" for 12,034 firms
                    if big and self._in_pool(v, d, {x / big for x in pool}, False):
                        continue
                    if compares and (not CJK.search(sent) or comparative.search(self._clause(sent, m.start()))):
                        percent = unit and unit.strip() in {"%", "percent"}
                        difference = self._cell_difference(v, d)
                        pair = difference or percent and self._cell_change(v, d)
                        if pair:
                            own = self._nums_d(sent)
                            if not any(a != b and da == db and (round(abs(a - b), da) == v and da == d
                                                                or percent and b and self._in_pool(v, d, {abs(a - b) / abs(b) * 100}, scale=False))
                                       for a, da in own for b, db in own):
                                self.add("NUM-MISMATCH", "INFO", f"'{m.group(0).strip()}' in the {zone} is not printed anywhere else. It matches the "
                                         f"{'difference' if difference else 'relative change'} between {pair[0]} and {pair[1]} in a table; "
                                         f"check that these are the two values meant. Sentence: '{ln.text[offset: offset + min(len(sent), 120)]}'",
                                         self.at(ln, offset + m.start()))
                            continue
                    flagged += 1
                    self.add("NUM-MISMATCH", "INFO" if in_fig else "FLAG", f"'{m.group(0).strip()}' in the {zone} does not appear in any table "
                             f"or in the body text (also tried ×100, ÷100, rounding, and — for comparisons — differences within a row or column of a table)"
                             + (" — the paragraph cites a figure, so it may be printed in the image" if in_fig else "")
                             + f". Sentence: '{ln.text[offset: offset + min(len(sent), 120)]}'",
                             self.at(ln, offset + m.start()))
        self.checked.append("abstract/introduction numbers (with a decimal point or %, and exact counts of 100 or more in the abstract) "
                            "traceable to the body or tables")
        self.not_checked.append("other whole numbers in the abstract and introduction (small or round counts)")
        if background:
            self.not_checked.append("background figures that the introduction gives with a year (“2020年……”); compare them with their source")

    @staticmethod
    def _clause(sent: str, pos: int) -> str:
        """The clause of a Chinese sentence that holds ``pos``, with the "与基线相比，" before it: in "F1值达到86.4%，
        比基线高5.2个百分点" only the second number is a difference."""
        cuts = [0] + [m.end() for m in re.finditer(r"[，,；：:](?!\d)", sent)] + [len(sent)]
        k = max(i for i, c in enumerate(cuts[:-1]) if c <= pos)
        if k and re.search(r"(?:相比|相较|比较|对比|比)[^，]{0,20}$", sent[cuts[k - 1]: cuts[k] - 1]) and re.search(r"相|较|对比", sent[cuts[k - 1]: cuts[k]]):
            return sent[cuts[k - 1]: cuts[k + 1]]
        return sent[cuts[k]: cuts[k + 1]]

    @staticmethod
    def _sample_size(sent: str, m: re.Match) -> bool:
        """Is a whole number an exact count that the body should repeat ("3,383 children")? Not a
        round figure, a year, a model name, a part of "3 240" or a number the sentence calls approximate."""
        if not m.group(1):
            return False
        n, before, after = int(m.group(1).replace(",", "")), sent[: m.start(1)], sent[m.end(1):]
        return n >= 100 and n % 100 != 0 and not 1900 <= n <= 2100 and not re.match(
            rf"[-–−/×^:]?{_W}|[-–−/×^:]\S|\s\d{{3}}\b|\s*(?:million|billion|trillion|thousand|[×x]\s?\d|亿|万|[号页条期卷]|余)", after, re.I) and not re.search(
            r"(?:\d[\s,]|[$€£¥#/×^_:]|(?<![\w-])(?!(?:Of|Among|From|In|With|The|These|All|Our|We)\s)[A-Z][\w-]*\s|\b(?:about|around|approximately|roughly|nearly|almost|over|than|some|up to|least|most|"
            r"no\.|nos\.|numbers?|grants?|section|page)\s*|[~≈]\s*|约|近|超过|逾|第|[—~～至到])$", before)

    @staticmethod
    def _nums(text: str) -> list[float]:
        out = []
        for m in re.finditer(rf"(?<!{_W})(?<!\.)[-−–]?(?:\d[\d,]*\.?\d*|\.\d+)", text):
            tok = m.group(0).replace(",", "").replace("−", "-").replace("–", "-").lstrip("-").rstrip(".")
            try:
                out.append(float(tok))
            except ValueError:
                pass
        return out

    @staticmethod
    def _nums_d(text: str) -> list[tuple[float, int]]:
        out = []
        for m in re.finditer(rf"(?<!{_W})(?<!\.)[-−–]?(\d[\d,]*)(?:\.(\d+))?", text):
            try:
                out.append((float(m.group(1).replace(",", "") + ("." + m.group(2) if m.group(2) else "")),
                            len(m.group(2) or "")))
            except ValueError:
                pass
        return out

    def _table_vectors(self) -> list[list[tuple[float, int]]]:
        """The numbers of each table row and column, as (value, decimals). A cell such as
        "71.2 (0.3)" holds two; the first ones are compared with each other, and so are the
        second ones. A PDF gives no cells, so all numbers of a table come as one row."""
        grids = [t["rows"] for t in self.doc.tex_tables if t["kind"] == "table"]
        flat: list[list[tuple[float, int]]] = []
        rows: list[Line] = []
        for ln in self.doc.lines + [Line(0, "")]:
            if ln.kind == "table":
                rows.append(ln)
            elif rows:
                if any(r.cells for r in rows):
                    grids.append([r.cells for r in rows])
                else:
                    flat.append(self._nums_d(" ".join(r.text for r in rows))[:150])
                rows = []
        out = flat
        for grid in grids:
            nums = [[self._nums_d(c)[:3] for c in row] for row in grid]
            for lane in nums + [[row[k] for row in nums if k < len(row)] for k in range(max(map(len, nums), default=0))]:
                out += [[c[n] for c in lane if n < len(c)][:150] for n in range(3)]
        return [v for v in out if len(v) > 1]

    def _lanes(self) -> list[tuple[list[tuple[float, int]], dict, dict[int, list[float]]]]:
        """``_table_vectors`` with what a look-up needs: the position of each (value, decimals), and
        the values of each precision in order. A dictionary of all pairs took 45 seconds on 40 long tables."""
        if self._lane_cache is None:
            self._lane_cache = []
            for vals in dict.fromkeys(map(tuple, self._table_vectors())):
                place: dict[tuple[float, int], int] = {}
                for k, x in enumerate(vals):
                    place.setdefault(x, k)
                by_dec: dict[int, list[float]] = {}
                for a, da in sorted(place):
                    by_dec.setdefault(da, []).append(a)
                self._lane_cache.append((list(place), place, by_dec))
        return self._lane_cache

    def _cell_difference(self, v: float, d: int) -> tuple[str, str] | None:
        """Two numbers of one table row or column that differ by ``v``."""
        for vals, place, by_dec in self._lanes():
            if d not in by_dec or by_dec[d][-1] - by_dec[d][0] < v - 10 ** -d / 2:
                continue
            for a, da in vals:
                near = [(round(b, d), d) for b in (a - v, a + v)] if da == d else []
                hits = [x for x in near if x in place]
                if hits:
                    return f"{a:.{d}f}", f"{min(hits, key=place.get)[0]:.{d}f}"
        return None

    def _cell_change(self, v: float, d: int) -> tuple[str, str] | None:
        """Two numbers of one table row or column, the second ``v`` percent above or below the first."""
        half = 10 ** -d / 2 + 1e-9
        lo, hi = max(v - half, 0) / 100, (v + half) / 100
        for vals, _, by_dec in self._lanes():
            for da, ordered in by_dec.items():
                for b in ordered:
                    if not b:
                        continue
                    for low, high in ((b * (1 + lo), b * (1 + hi)), (b * (1 - hi), b * (1 - lo))):
                        k = bisect_left(ordered, low - 1e-9 * b)
                        while k < len(ordered) and ordered[k] <= high + 1e-9 * b:
                            if ordered[k] != b and self._in_pool(v, d, {abs(ordered[k] - b) / b * 100}, scale=False):
                                return f"{b:.{da}f}", f"{ordered[k]:.{da}f}"
                            k += 1
        return None

    @staticmethod
    def _in_pool(v: float, d: int, pool: set[float], scale: bool = True, bp: bool = False) -> bool:
        """Is ``v`` printed, or the same number as a share and as a percentage (0.743, 74.3%)? A share
        is at most 1 and a growth factor may exceed it (1.53, 153%); 286.13 milliseconds are not 2.9%."""
        for t in pool:
            for c in ((t,) + ((t * 100,) if t <= 1 or v >= 100 else ()) + ((t / 100,) if v <= 1 or bp else ()) if scale else (t,)):
                if abs(round(c, d) - v) < 10 ** (-d) / 2 + 1e-9:
                    return True
        return False

    # ---- leftovers
    def leftovers(self) -> None:
        doc = self.doc
        # "tuberculosis disease (TBD)": an abbreviation the paper defines, unlike "to be determined (TBD)"
        tbd = any(re.search(r"b", m.group(1), re.I) and not re.match(r"to be\b", m.group(1), re.I)
                  for ln in doc.lines for m in re.finditer(r"\b([Tt]\w*(?:[\s-]+\w+){0,3}[\s-]+[Dd]\w*)\s*\(TBD\)", ln.text))
        for ln in doc.lines:
            hits: dict[str, list[tuple[str, str, re.Match]]] = {}  # one finding per source line

            def leftover(text: str, m: re.Match, sev: str) -> None:
                hits.setdefault(self.at(ln, m.start()), []).append((sev, text, m))
            for m in PLACEHOLDER_CN.finditer(ln.text):
                leftover(ln.text, m, "FAIL" if m.group("sure") is not None else "FLAG")
            for m in PLACEHOLDER.finditer(ln.text):
                if not (tbd and m.group(0) == "TBD"):
                    leftover(ln.text, m, "FAIL")
            for m in XX.finditer(ln.words) if ln.kind not in {"math", "ref"} else ():
                before, after = ln.words[max(0, m.start() - 20): m.start()], ln.words[m.end(): m.end() + 80]
                if doc.fmt == "pdf" and not XX_UNIT.match(after) and (
                        re.search(r"(?:^|\s)X\s*$", before) or re.match(r"\s*X(?:\s|$)", after)):
                    continue  # pdftotext prints a summation sign as X and two of them as XX
                sev = placeholder_xx(ln.words, m)
                if sev and (ln.prose or ln.kind == "table") and len(ln.words) < 200 and ln.words.strip(" |&") == m.group(0):
                    sev = "FAIL"
                if sev:
                    leftover(ln.words, m, sev)
            for where, found in hits.items():
                sev, text, m = next((h for h in found if h[0] == "FAIL"), found[0])
                shown = text[max(0, m.start() - 30): m.end() + 30]
                more = [t[max(0, x.start() - 12): x.end() + 12] for _, t, x in found if t[max(0, x.start() - 2): x.end() + 2] not in shown]
                self.add("LEFTOVER-MARKER", sev, ("Placeholder left in the text" if sev == "FAIL" else "Possible placeholder") + f": '…{shown}…'"
                         + (f" ({len(more)} more on this line: " + ", ".join(f"'…{x}…'" for x in more[:4]) + ")" if more else ""), where)
        if doc.fmt == "tex":
            src = doc.source
            for m in re.finditer(r"\\todo(?:\[[^\]]*\])?\{", src):
                self.add("LEFTOVER-MARKER", "FAIL", "\\todo{} command left in the source.", self.loc(src[: m.start()].count("\n") + 1))
            unanswered = [m.start() for m in re.finditer(r"\\(?:answer|justification)TODO(?![a-zA-Z])(?!\s*\}\s*(?:\[\d\]\s*)?\{)", src)]
            if unanswered:
                self.add("LEFTOVER-MARKER", "FAIL", f"{len(unanswered)} checklist answer(s) or justification(s) still say \\answerTODO / "
                         "\\justificationTODO.", self.loc(src[: unanswered[0]].count("\n") + 1))
            stmt = [(c, ln) for c, ln in doc.comments if re.search(
                r"\\section\*?\{[^}]*(declaration|competing|interest|disclosure|\bAI\b|funding|acknowledg|data avail|ethic)",
                c, re.I)]
            if stmt:
                self.add("STMT-MISSING", "INFO", f"Commented-out statement section(s) in the source, e.g. '{stmt[0][0][:60]}' — "
                         "if the venue needs it, restore it; if not, delete it before uploading source.", self.loc(stmt[0][1]))
            bad = [(c, ln) for c, ln in doc.comments if re.search(r"TODO|FIXME|XXX|reviewer|referee|hack", c, re.I)]
            if bad:
                self.add("LEFTOVER-MARKER", "INFO", f"{len(bad)} LaTeX comment(s) contain notes such as '{bad[0][0][:50]}'. "
                         "They do not render, but they ship in an arXiv/source upload.", self.loc(bad[0][1]))
        if doc.tracked:
            self.add("LEFTOVER-TRACKED", "FAIL", f"{doc.tracked} tracked change(s) remain — accept or reject all changes.")
        if doc.reformatted:
            self.add("LEFTOVER-TRACKED", "FLAG", f"{doc.reformatted} tracked formatting change(s) remain — accept or reject all changes.")
        if doc.fmt in {"docx", "md"} and doc.comments:
            self.add("LEFTOVER-TRACKED", "FAIL", f"{len(doc.comments)} reviewer comment(s) remain in the file "
                     f"(first: '{doc.comments[0][0][:60]}').")
        if doc.annotations:
            self.add("LEFTOVER-TRACKED", "FAIL", f"{len(doc.annotations)} PDF comment(s) remain in the file "
                     f"(first: '{doc.annotations[0][:60]}').")
        self.checked.append("placeholders, tracked changes, comments")


# ----------------------------------------------------------------------------- venue rules

def load_rules_db(path: Path | None) -> dict:
    for cand in [path] if path else RULES_CANDIDATES:
        if cand and cand.exists():
            db = _read_json(cand).get("venues", {})
            if not isinstance(db, dict):
                raise ValueError(f"{cand}: 'venues' is not an object")
            return db
    if path:
        raise ValueError(f"{path} not found")
    return {}


def _read_json(path: Path) -> dict:
    """A JSON object from ``path``; ValueError with a one-line reason otherwise."""
    try:
        data = json.loads(read_text(path))
    except OSError as exc:
        raise ValueError(f"cannot read {path}: {exc.strerror or exc}") from None
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path} is not valid JSON: {exc}") from None
    if not isinstance(data, dict):
        raise ValueError(f"{path} must hold a JSON object, not a {type(data).__name__}")
    return data


def _key(s: str) -> str:
    s = re.sub(r"^the\s+", "", s.lower().strip())
    return re.sub(r"[^a-z0-9\u3400-\u9fff]", "", s.replace("&", "and").replace("-skills", ""))


def resolve_venue(db: dict, name: str) -> tuple[str, dict] | None:
    """The venue with exactly this name or alias; "经济研究 (Economic Research Journal)" answers
    to either name. A partial match is never used: "管理科学" is inside another journal's
    name, and rules of the wrong venue are worse than none."""
    want = _key(name)
    if not want:
        return None
    named = lambda form: [(pack, e) for pack, e in db.items() if any(_key(form(a)) == want for a in e.get("aliases", []))]
    exact = named(lambda a: a)
    if exact:
        return exact[0]

    def chinese_name(a: str) -> str:
        m = re.search(r"\(([\u4e00-\u9fff][^()A-Za-z]*)\)\s*$", a)  # "Journal of Software (软件学报)"
        return m.group(1) if m else re.sub(r"\s*\([A-Z][^()]*\)$", "", a) if CJK.search(a) else ""

    chinese = named(chinese_name)
    return chinese[0] if len(chinese) == 1 else None


def similar_venues(db: dict, name: str) -> list[str]:
    want = _key(name)
    return [e.get("venue", p) for p, e in db.items() if want and any(want in _key(a) for a in e.get("aliases", []))]


# ----------------------------------------------------------------------------- report

# Findings that name one citation, exhibit, number or link: two of them are different problems.
_ONE_ITEM = {"REF-MISSING", "REF-UNCITED", "REF-UNRESOLVED", "EXH-UNREFERENCED", "EXH-SE-NOTE", "NUM-MISMATCH", "ANON-URL"}


def _finding_key(f: dict) -> tuple:
    """Identity of a finding across two runs. A revision moves line numbers and changes counts
    and excerpts, so those are blanked; the item a finding names is kept."""
    msg = f.get("message", "")
    if f.get("check") in _ONE_ITEM:
        msg = re.sub(r"Sentence: .*|^Reference \[\d+\]|the reference list has \d+ entries", "", msg, flags=re.S)
    else:
        named = " ".join(re.findall(r"\\ref\{[^}]*\}", msg))
        msg = re.sub(r"'[^']*'|\[[^\]]*\]|\d[\d,.]*", "#", msg) + named
    return (f.get("check"), f.get("statement", ""), msg)


def compare(prev: dict, findings: list[Finding]) -> dict:
    """Stage 5 of the pipeline: what the revision resolved, left open, or introduced."""
    old = [f for f in prev.get("findings", []) if isinstance(f, dict) and f.get("severity") in {"FAIL", "FLAG"}]
    new = [asdict(f) for f in findings if f.severity in {"FAIL", "FLAG"}]
    pairs: list[tuple[int, int]] = []
    # an unchanged message first, so that of two placeholders the right one is called resolved
    for key in (lambda f: (f.get("check"), f.get("statement", ""), f.get("message")), _finding_key):
        left = [i for i in range(len(old)) if i not in {a for a, _ in pairs}]
        for j, f in enumerate(new):
            if j in {b for _, b in pairs}:
                continue
            i = next((i for i in left if key(old[i]) == key(f)), None)
            if i is not None:
                left.remove(i)
                pairs.append((i, j))
    was, now = {a for a, _ in pairs}, {b for _, b in pairs}
    return {
        "previous_verdict": prev.get("verdict"),
        "resolved": [f for i, f in enumerate(old) if i not in was],
        "still_open": [f for j, f in enumerate(new) if j in now],
        "new": [f for j, f in enumerate(new) if j not in now],
    }


def render_diff(d: dict, now: str) -> str:
    out = [f"\n【Re-run diff】{d['previous_verdict']} → {now}: {len(d['resolved'])} resolved · "
           f"{len(d['still_open'])} still open · {len(d['new'])} new"]
    if d.get("warning"):
        out.append(f"  Warning: {d['warning']}")
    for label, key in (("Resolved", "resolved"), ("Still open", "still_open"), ("New since last run", "new")):
        for f in d[key]:
            out.append(f"  {label:<18} {f['check']:<16} {f['message'][:110]}")
    return "\n".join(out)


def verdict(findings: list[Finding]) -> str:
    if any(f.severity == "FAIL" for f in findings):
        return "NO-GO"
    if any(f.severity == "FLAG" for f in findings):
        return "CONDITIONAL GO"
    return "GO"


def render(doc: Doc, venue: str, entry: dict | None, ck: Checker) -> str:
    out = []
    v = verdict(ck.findings)
    out.append(f"【Preflight】{doc.path.name} ({doc.fmt}) → {venue or 'no venue given'}")
    if entry:
        out.append(f"【Venue rules】{entry['venue']} — verified {entry['verified']} ({entry['source_map']})")
    else:
        out.append("【Venue rules】none loaded — only universal checks ran; venue limits, review mode and required "
                   "statements were NOT checked")
    out.append(f"【Mechanical verdict】{v}  ({sum(f.severity == 'FAIL' for f in ck.findings)} FAIL · "
               f"{sum(f.severity == 'FLAG' for f in ck.findings)} FLAG · {sum(f.severity == 'INFO' for f in ck.findings)} INFO)")
    stats = ", ".join(f"{k}={v}" for k, v in ck.stats.items())
    if stats:
        out.append(f"【Counts】{stats}")
    for sev in ("FAIL", "FLAG", "INFO"):
        items = [f for f in ck.findings if f.severity == sev]
        if not items:
            continue
        out.append(f"\n{sev}")
        for f in items:
            where = f" [{f.where}]" if f.where else ""
            out.append(f"  {f.check:<17}{where} {f.message}")
            if sev != "INFO":
                out.append(f"  {'':<17} → owner: {f.owner}")
    if ck.reminders:
        out.append("\n【Portal checklist — from the venue rules, not testable in the file】")
        out.extend(f"  · {r}" for r in ck.reminders)
    out.append("\n【Checked】" + ("; ".join(ck.checked) if ck.checked else "—"))
    if ck.not_checked:
        out.append("【NOT checked — do not read as PASS】" + "; ".join(ck.not_checked))
    out.append("【Next】This is stage 0 (mechanics). Fix every FAIL, then run the readiness scorecard and the "
               "simulated referee panel (rt-submission-readiness → rt-simulated-referee).")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("manuscript", nargs="?", help=".tex .md .docx .pdf or .txt")
    ap.add_argument("--venue", help="venue name, acronym, pack dir or plugin name (e.g. 'JF', 'icml', 'JAMA-Skills')")
    ap.add_argument("--rules", help="path to a venue-rules.json (default: the repo/vendored copy)")
    ap.add_argument("--rules-block", help="path to a JSON file holding one ajs-preflight-rules/1 block, for a venue "
                                          "without a pack")
    ap.add_argument("--bib", help=".bib file for a .tex manuscript, if not found via \\bibliography")
    blind = ap.add_mutually_exclusive_group()
    blind.add_argument("--blind", dest="blind", action="store_true", default=None, help="force double-blind checks")
    blind.add_argument("--no-blind", dest="blind", action="store_false", help="skip anonymization checks")
    ap.add_argument("--online", action="store_true", help="also check references exist on Crossref and doi.org (network)")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--compare", metavar="PREVIOUS.json",
                    help="a previous --json report for this manuscript: show what was resolved, is still "
                         "open, or is new (stage 5 of the pipeline)")
    ap.add_argument("--list-venues", action="store_true", help="list venues with machine-readable rules")
    args = ap.parse_args(argv)

    try:
        db = load_rules_db(Path(args.rules) if args.rules else None)
    except ValueError as exc:
        print(f"preflight: --rules: {exc}", file=sys.stderr)
        return 2
    if args.list_venues:
        for pack, e in sorted(db.items(), key=lambda kv: kv[1]["venue"].lower()):
            print(f"{e['venue']:<55} {pack:<50} verified {e['verified']}  ({len(e['rules'])} rules)")
        print(f"\n{len(db)} venues. Others: pass --rules-block, or --blind for anonymization-only checks.")
        return 0
    if not args.manuscript:
        ap.error("a manuscript path is required")
    path = Path(args.manuscript)
    if not path.exists():
        print(f"preflight: {path} not found", file=sys.stderr)
        return 2
    prev = None
    if args.compare:
        try:
            prev = _read_json(Path(args.compare))
        except ValueError as exc:
            print(f"preflight: --compare: {exc}", file=sys.stderr)
            return 2
        if not args.venue and not args.rules_block and prev.get("pack"):
            args.venue = prev["pack"]
            print(f"preflight: --compare without --venue: using the previous run's venue, {prev.get('venue')}", file=sys.stderr)
    entry, pack = None, ""
    if args.rules_block:
        try:
            block = _read_json(Path(args.rules_block))
            if not isinstance(block.get("rules"), dict):
                raise ValueError(f"{args.rules_block} has no \"rules\" object")
        except ValueError as exc:
            print(f"preflight: --rules-block: {exc}", file=sys.stderr)
            return 2
        entry = {"venue": block.get("venue", "custom"), "verified": block.get("verified", "?"),
                 "source_map": args.rules_block, "rules": block.get("rules", {})}
    elif args.venue:
        hit = resolve_venue(db, args.venue)
        if hit:
            pack, entry = hit
        else:
            near = similar_venues(db, args.venue)
            print(f"preflight: no machine-readable rules for '{args.venue}' — universal checks only "
                  + (f"(did you mean: {'; '.join(near[:5])}?)" if near else "(see --list-venues)"), file=sys.stderr)
    try:
        doc = load(path, Path(args.bib) if args.bib else None)
    except (UnreadableFile, zipfile.BadZipFile, ET.ParseError, KeyError, OSError) as exc:
        print(f"preflight: could not read {path}: {exc}", file=sys.stderr)
        return 2
    ck = Checker(doc, (entry or {}).get("rules", {}), args.venue or "", args.blind, args.online)
    ck.run()
    diff = None
    if prev is not None:
        diff = compare(prev, ck.findings)
        venue = entry["venue"] if entry else args.venue
        if (prev.get("venue") or None) != (venue or None):
            diff["warning"] = (f"the previous run used the rules of {prev.get('venue') or 'no venue'}, this one of {venue or 'no venue'}: "
                               "a finding listed as resolved may only be a check that no longer runs")
    if args.json:
        print(json.dumps({
            "manuscript": str(path), "format": doc.fmt, "venue": entry["venue"] if entry else args.venue,
            "pack": pack, "rules_verified": entry["verified"] if entry else None,
            "verdict": verdict(ck.findings), "stats": ck.stats,
            "findings": [asdict(f) for f in ck.findings],
            "checked": ck.checked, "not_checked": ck.not_checked, "portal_checklist": ck.reminders,
            **({"diff": diff} if diff else {}),
        }, ensure_ascii=False, indent=2))
    else:
        print(render(doc, args.venue or "", entry, ck))
        if diff:
            print(render_diff(diff, verdict(ck.findings)))
    return 1 if verdict(ck.findings) == "NO-GO" else 0


if __name__ == "__main__":
    sys.exit(main())
