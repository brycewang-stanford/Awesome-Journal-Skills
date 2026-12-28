"""What the website says about a venue's submission rules.

The rules come from ``shared-resources/submission-readiness/venue-rules.json``, which
``venue_rules.py`` compiles from the packs. This module turns one venue's rules into the
rows of a table, in Chinese or in English. Free text in that file is mostly English;
``site_rules.zh.json`` beside this module holds Chinese for it, keyed by the exact original, so a
text that changes falls back to the original until someone translates it again.
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

from venue_lib import ROOT

RULES = ROOT / "shared-resources/submission-readiness/venue-rules.json"
CHINESE = Path(__file__).with_suffix(".zh.json")

# Row name, and the rules it draws on. The order is the order on the page.
ROWS = {
    "fee": ["submission_fee"],
    "apc": ["apc"],
    "length": ["main_text_pages_max", "main_text_words_max", "main_text_chars_max", "total_words_max",
               "page_limit_includes_references", "words_per_exhibit"],
    "abstract": ["abstract_words_max", "abstract_chars_max", "abstract_format"],
    "title": ["title_words_max", "title_chars_max"],
    "keywords": ["keywords_min", "keywords_max", "keywords_required"],
    "jel": ["jel_codes_required"],
    "exhibits": ["exhibits_max"],
    "references": ["references_max"],
    "review": ["review_mode", "blind_acknowledgments"],
    "llm": ["llm_policy"],
    "preprint": ["preprint_policy"],
    "statements": ["required_statements"],
    "uploads": ["separate_upload_statements"],
    "conditional": ["conditional_statements"],
    "cover_letter": ["cover_letter"],
    "data": ["data_code_policy"],
    "supplement": ["supplement_policy", "anonymized_supplement_required"],
    "template": ["template"],
    "file": ["file_format"],
    "citations": ["reference_style"],
    "stars": ["significance_stars"],
    "language": ["language"],
    "portal": ["portal"],
}

TEXT = {
    "zh": {
        "row": {"fee": "投稿费", "apc": "版面费与开放获取费", "length": "篇幅", "abstract": "摘要", "title": "标题",
                "keywords": "关键词", "jel": "JEL 代码", "exhibits": "图表数量", "references": "参考文献数量",
                "review": "审稿方式", "llm": "AI 使用", "preprint": "预印本", "statements": "稿件内的声明",
                "uploads": "单独上传的声明", "conditional": "视情况提供的声明", "cover_letter": "投稿信",
                "data": "数据与代码", "supplement": "附录与补充材料", "template": "模板", "file": "文件格式",
                "citations": "引文格式", "stars": "显著性星号", "language": "语言", "portal": "投稿系统"},
        "max": {"main_text_pages_max": "正文不超过 {n} 页", "main_text_words_max": "正文不超过 {n} 词",
                "main_text_chars_max": "正文不超过 {n} 字", "total_words_max": "全文不超过 {n} 词",
                "abstract_words_max": "不超过 {n} 词", "abstract_chars_max": "不超过 {n} 字",
                "title_words_max": "不超过 {n} 词", "title_chars_max": "不超过 {n} 字",
                "exhibits_max": "不超过 {n} 个", "references_max": "不超过 {n} 条",
                "words_per_exhibit": "每个图表按 {n} 词计"},
        "soft": "{x}（建议值，不是硬性上限）",
        "keywords": ("{a} 个", "{a}–{b} 个", "至少 {a} 个", "最多 {b} 个"),
        "page_limit_includes_references": ("参考文献计入篇幅", "参考文献不计入篇幅"),
        "keywords_required": ("须提供", "不要求"), "jel_codes_required": ("须提供", "不要求"),
        "anonymized_supplement_required": ("补充材料须匿名", "补充材料不要求匿名"),
        "word": {"double-blind": "双盲", "single-blind": "单盲（审稿人知道作者是谁）", "triple-blind": "三盲（编辑也不知道作者是谁）",
                 "open": "公开评审", "required": "必须提供", "optional": "可选", "discouraged": "不建议", "prohibited": "禁止使用",
                 "allowed": "可以使用", "structured": "结构式摘要", "unstructured": "非结构式摘要", "either": "结构式、非结构式均可",
                 "ai-disclosure-only": "匿名稿的致谢里只保留 AI 使用说明", "funding-without-institution": "匿名稿里可写资助信息，但不写单位"},
        "statement": {"data_availability": "数据可得性", "code_availability": "代码可得性", "conflict_of_interest": "利益冲突",
                      "funding": "资助信息", "ethics_approval": "伦理审批", "informed_consent": "知情同意",
                      "ai_use_disclosure": "AI 使用说明", "author_contributions": "作者贡献", "trial_registration": "试验注册",
                      "reporting_guideline": "报告规范清单", "limitations": "局限性", "broader_impact": "更广泛影响",
                      "reproducibility_checklist": "可复现性清单", "significance_statement": "意义陈述", "acknowledgments": "致谢",
                      "disclosure_statement": "披露声明", "jel_codes": "JEL 代码", "keywords": "关键词",
                      "structured_abstract": "结构式摘要", "highlights": "研究亮点", "graphical_abstract": "图形摘要",
                      "key_points": "要点", "lay_summary": "通俗摘要"},
        "none_required": "没有必备声明", "unstated": "官网没有明确规定", "unread": "未能核实", "and": "、", "then": "；", "colon": "：",
        "quote": "“{x}”", "source": "来源：",
    },
    "en": {
        "row": {"fee": "Submission fee", "apc": "Page and open-access charges", "length": "Length", "abstract": "Abstract",
                "title": "Title", "keywords": "Keywords", "jel": "JEL codes", "exhibits": "Tables and figures",
                "references": "Number of references", "review": "Peer review", "llm": "Use of AI", "preprint": "Preprints",
                "statements": "Statements in the manuscript", "uploads": "Statements uploaded separately",
                "conditional": "Statements if they apply", "cover_letter": "Cover letter", "data": "Data and code",
                "supplement": "Supplementary material", "template": "Template", "file": "File format",
                "citations": "Reference style", "stars": "Significance stars", "language": "Language",
                "portal": "Submission system"},
        "max": {"main_text_pages_max": "main text up to {n} pages", "main_text_words_max": "main text up to {n} words",
                "main_text_chars_max": "main text up to {n} characters", "total_words_max": "up to {n} words in all",
                "abstract_words_max": "up to {n} words", "abstract_chars_max": "up to {n} characters",
                "title_words_max": "up to {n} words", "title_chars_max": "up to {n} characters",
                "exhibits_max": "up to {n}", "references_max": "up to {n}",
                "words_per_exhibit": "each table or figure counts as {n} words"},
        "soft": "{x} (guidance, not a hard limit)",
        "keywords": ("{a}", "{a}–{b}", "at least {a}", "up to {b}"),
        "page_limit_includes_references": ("references count toward the limit", "references do not count toward the limit"),
        "keywords_required": ("required", "not required"), "jel_codes_required": ("required", "not required"),
        "anonymized_supplement_required": ("must be anonymized", "need not be anonymized"),
        "word": {"double-blind": "double-blind", "single-blind": "single-blind (reviewers see the authors' names)",
                 "triple-blind": "triple-blind (editors do not see the authors' names either)", "open": "open review",
                 "required": "required", "optional": "optional", "discouraged": "discouraged", "prohibited": "not allowed",
                 "allowed": "allowed", "structured": "structured", "unstructured": "unstructured",
                 "either": "structured or unstructured",
                 "ai-disclosure-only": "acknowledgments in the blinded paper may only disclose AI use",
                 "funding-without-institution": "the blinded paper may name funding but not institutions"},
        "statement": {"data_availability": "data availability", "code_availability": "code availability",
                      "conflict_of_interest": "conflicts of interest", "funding": "funding", "ethics_approval": "ethics approval",
                      "informed_consent": "informed consent", "ai_use_disclosure": "use of AI",
                      "author_contributions": "author contributions", "trial_registration": "trial registration",
                      "reporting_guideline": "reporting-guideline checklist", "limitations": "limitations",
                      "broader_impact": "broader impact", "reproducibility_checklist": "reproducibility checklist",
                      "significance_statement": "significance statement", "acknowledgments": "acknowledgments",
                      "disclosure_statement": "disclosure statement", "jel_codes": "JEL codes", "keywords": "keywords",
                      "structured_abstract": "structured abstract", "highlights": "highlights",
                      "graphical_abstract": "graphical abstract", "key_points": "key points", "lay_summary": "lay summary"},
        "none_required": "none required", "unstated": "No stated rule", "unread": "Not verified", "and": ", ", "then": "; ", "colon": ": ",
        "quote": "“{x}”", "source": "Source: ",
    },
}

ROW_OF = {key: name for name, keys in ROWS.items() for key in keys}
_KEY = re.compile(r"\b(" + "|".join(k for k in [*ROW_OF, *TEXT["en"]["statement"]] if "_" in k) + r")\b")
# A missing value whose note only repeats that it is missing, and one that could not be looked up.
_SILENT = re.compile(r"(looked( for)?( on)?( [\d-]+)?: )?(no [^;:]*(stated|mentioned|specified)|not (stated|mentioned|specified|addressed)|[^;:]* mentions? n(o|one))\b[^;:]*", re.I)
_SAYS_MORE = re.compile(r"\b(but|only|instead|yet|requires?d?|separate(ly)?|though|except|cap|typical|roughly|about|around)\b|[一-鿿]", re.I)
_UNREAD = re.compile(r"could not be|not readable|unreadable|not checkable|not confirmed|unavailable|HTTP 403|could not read", re.I)
_URL = re.compile(r"https?://[^\s<>()，。；、）]+[^\s<>()，。；、）.,;:]")


def load_rules() -> dict[str, dict]:
    return json.loads(RULES.read_text(encoding="utf-8"))["venues"]


def load_chinese() -> dict[str, str]:
    return json.loads(CHINESE.read_text(encoding="utf-8"))


def silent(note: str) -> bool:
    """True for "not stated on the official pages as of ...", which the row says already."""
    return bool(_SILENT.fullmatch(note)) and not _SAYS_MORE.search(note) and not _UNREAD.search(note)


class Rules:
    """One venue's rules, ready to be shown in one language."""

    def __init__(self, entry: dict, lang: str, chinese: dict[str, str]):
        self.lang, self.t = lang, TEXT[lang]
        self.rules, self.checked, self.venue = entry["rules"], entry["verified"], entry["venue"]
        self.chinese = chinese if lang == "zh" else {}

    def free(self, text: str) -> str:
        """Text as written in the pack, with the names of rules replaced by what the page calls them."""
        def name(m: re.Match) -> str:
            return self.t["quote"].format(x=self.t["row"][ROW_OF[m[0]]] if m[0] in ROW_OF else self.t["statement"][m[0]])
        return _KEY.sub(name, self.chinese.get(text, text))

    def value(self, key: str) -> str:
        """The value of one rule in words, '' when the venue states none."""
        rule, t = self.rules.get(key, {}), self.t
        value = rule.get("value")
        if value is None:
            return ""
        if key in t["max"]:
            text = t["max"][key].format(n=f"{value:,}")
        elif isinstance(value, bool):
            text = t[key][not value]
        elif isinstance(value, list):
            text = t["and"].join(t["statement"][v] for v in value) or t["none_required"]
        else:
            text = t["word"].get(value) or self.free(str(value))
        return t["soft"].format(x=text) if rule.get("soft") and key in t["max"] else text

    def keywords(self) -> str:
        low, high = (self.rules.get(k, {}).get("value") for k in ("keywords_min", "keywords_max"))
        exact, span, least, most = self.t["keywords"]
        count = (exact if low == high else span if low and high else least if low else most) if low or high else ""
        required = self.value("keywords_required")
        soft = any(self.rules.get(k, {}).get("soft") for k in ("keywords_min", "keywords_max"))
        count = count.format(a=low, b=high)
        count = self.t["soft"].format(x=count) if count and soft else count
        return self.t["and" if self.lang == "en" else "then"].join(x for x in (count, required) if x)

    def row(self, name: str) -> tuple[str, list[str], list[str]] | None:
        """(what the rule is, notes, sources) of one row; None when the pack does not track it."""
        keys = [k for k in ROWS[name] if k in self.rules]
        if not keys:
            return None
        text = self.keywords() if name == "keywords" else self.t["then"].join(v for v in map(self.value, keys) if v)
        notes, sources = [], []
        for key in keys:
            rule = self.rules[key]
            note = rule.get("note", "")
            if note and not (rule["value"] is None and silent(note)) and self.free(note) not in notes:
                notes.append(self.free(note))
            if rule.get("source") and rule["source"] not in sources:
                sources.append(rule["source"])
        if not text:
            text = self.t["unread" if any(_UNREAD.search(self.rules[k].get("note", "")) for k in keys) else "unstated"]
        # "none" starts a sentence here and gets a capital; "arXiv" keeps its own.
        return re.sub(r"^(?!https?:)[a-z](?=[a-z-]*([\s,;:(]|$))", lambda m: m[0].upper(), text), notes, sources

    def stated(self, name: str) -> bool:
        return any(self.rules.get(k, {}).get("value") is not None for k in ROWS[name])

    def table(self) -> str:
        """Every row as a description list; rows the venue is silent about are named in one line."""
        cells, silent = [], []
        for name in ROWS:
            found = self.row(name)
            if not found:
                continue
            text, notes, sources = found
            if not self.stated(name) and not notes:
                silent.append(self.t["row"][name])
                continue
            cells.append(f"<div><dt>{self.t['row'][name]}</dt><dd>{prose(text)}"
                         + "".join(f"<small>{prose(n)}</small>" for n in notes)
                         + (f'<small class="source">{self.t["source"]}{links(sources)}</small>' if sources else "")
                         + "</dd></div>")
        if silent:
            cells.append(f"<div><dt>{self.t['unstated']}</dt><dd>{self.t['and'].join(silent)}</dd></div>")
        return f"<dl>{''.join(cells)}</dl>"

    def summary(self, limit: int) -> str:
        """The rules people search for, in one plain sentence no longer than ``limit``."""
        out = ""
        for name in ("fee", "length", "abstract", "review", "apc", "template", "citations"):
            if self.stated(name):
                text = f"{self.t['row'][name]}{self.t['colon']}{self.row(name)[0]}"
                if len(out) + len(text) + 2 <= limit:
                    out += (self.t["then"] if out else "") + text
        return out


def prose(text: str) -> str:
    """Escaped text with its web addresses as links."""
    out, last = [], 0
    for m in _URL.finditer(text):
        out += [html.escape(text[last:m.start()], quote=False), links([m[0]])]
        last = m.end()
    return "".join(out) + html.escape(text[last:], quote=False)


def links(urls: list[str]) -> str:
    """Links named by site, numbered where one site appears twice."""
    names = [urlsplit(u).netloc.removeprefix("www.") for u in urls]
    return " ".join(f'<a href="{html.escape(u)}">{n}{f" ({names[:i].count(n) + 1})" if names.count(n) > 1 else ""}</a>'
                    for i, (u, n) in enumerate(zip(urls, names)))
