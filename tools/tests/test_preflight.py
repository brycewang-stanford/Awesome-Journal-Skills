"""Unit tests for `preflight` — the deterministic stage 0 of submission readiness.

Two layers:

* Small inline manuscripts, one per input format, each with a known set of planted
  defects. These pin the parser for every format and every check ID, and they build
  their own fixtures so they cannot pass by agreeing with a wrong committed file.
* The seeded-defect benchmark under ``fixtures/manuscripts/``: realistic synthetic
  manuscripts plus a manifest of find/replace edits. The contract is the one the
  benchmark reports (``showcase/presubmission-benchmark/RESULTS.md``): the clean copy
  raises no FAIL, and every planted *mechanical* defect is caught in the seeded copy
  by a finding that the clean copy did not already have. Substantive defects are for
  the referee panel and are not asserted here.
"""

from __future__ import annotations

import io
import json
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
import zipfile
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from . import context  # noqa: F401  (import for the sys.path side effect)

import preflight
from preflight import Checker, load, resolve_venue, verdict

FIXTURES = Path(__file__).resolve().parent / "fixtures" / "manuscripts"

RULES = {
    "abstract_words_max": {"value": 30},
    "review_mode": {"value": "double-blind"},
    "required_statements": {"value": ["data_availability", "jel_codes", "keywords"]},
    "keywords_max": {"value": 5},
}

CLEAN_MD = """# Credit Shocks and Firm Leverage

Anonymous Authors

## Abstract

We study a staggered regulatory shock and find that leverage falls by 4.2 percentage points, about 12% of the sample mean.

**Keywords:** leverage; regulation; banks

**JEL Codes:** G32, G21

## 1. Introduction

Prior work (Smith and Jones, 2019; Lee et al., 2021) studies credit supply. Rajan (2005) argues otherwise. We find an effect of 4.2 percentage points (Table 1). Figure 1 shows the event study, and Table 2 shows robustness.

## 2. Results

**Table 1: Main results**

| | (1) |
|---|---|
| Treated | -0.042 |
| Observations | 12,000 |

*Notes:* Standard errors clustered by state in parentheses.

**Table 2: Robustness**

| | (1) |
|---|---|
| Treated | -0.040 |

*Notes:* Placebo cohorts only.

Mean leverage is 0.35, so the effect is 12% of the mean. Code is available at https://anonymous.4open.science/r/credit-1234.

**Figure 1: Event study**

## Data Availability Statement

All data come from public filings.

## References

Lee, A., B. Kim, and C. Park (2021). Credit and firms. Journal of Examples 1, 1-20.

Rajan, R. (2005). Has financial development made the world riskier? Example Review 9, 1-2.

Smith, J. and K. Jones (2019). Banks. Example Review 2, 3-4.
"""

SEEDS = [
    ("Anonymous Authors", "Jane Doe, Example University, jane@example.edu", "ANON-AUTHOR"),
    ("about 12% of the sample mean.", "about 12% of the sample mean, a large effect that survives every robustness check we could think of in this setting.", "LEN-ABSTRACT"),
    ("Rajan (2005) argues otherwise.", "Rajan (2005) argues otherwise, and Zingales (2015) disagrees.", "REF-MISSING"),
    ("Smith, J. and K. Jones (2019). Banks. Example Review 2, 3-4.",
     "Smith, J. and K. Jones (2019). Banks. Example Review 2, 3-4.\n\nZed, Q. (2018). Uncited. Journal of Nothing 1, 1.", "REF-UNCITED"),
    ("**Table 2: Robustness**", "**Table 3: Robustness**", "EXH-NUMBERING"),
    ("Figure 1 shows the event study, and", "The event study is informative, and", "EXH-UNREFERENCED"),
    ("*Notes:* Standard errors clustered by state in parentheses.", "*Notes:* Fixed effects included.", "EXH-SE-NOTE"),
    ("We find an effect of 4.2 percentage points", "We find an effect of 5.1 percentage points", "NUM-MISMATCH"),
    ("studies credit supply.", "studies credit supply. TODO: add the 2024 papers.", "LEFTOVER-MARKER"),
    ("## Data Availability Statement\n\nAll data come from public filings.\n\n", "", "STMT-MISSING"),
    ("**JEL Codes:** G32, G21\n\n", "", "STMT-MISSING"),
    ("Code is available at https://anonymous.4open.science/r/credit-1234.",
     "Our code is available at https://github.com/janedoe/credit.", "ANON-URL"),
    ("Rajan (2005) argues otherwise.", "Rajan (2005) argues otherwise. In our previous work (Doe, 2023) we built this panel.",
     "ANON-SELFCITE"),
    ("## References", "## Acknowledgments\n\nWe thank seminar participants. Grant No. NSF-12345.\n\n## References", "ANON-ACK"),
]


def run(path: Path, rules: dict, blind=None) -> Checker:
    doc = load(path, None)
    ck = Checker(doc, rules, "test", blind, online=False)
    ck.run()
    return ck


def checks(ck: Checker, severities=("FAIL", "FLAG")) -> list[str]:
    return [f.check for f in ck.findings if f.severity in severities]


class TestMarkdown(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, text: str, name="paper.md") -> Path:
        p = self.tmp / name
        p.write_text(text, encoding="utf-8")
        return p

    def test_clean_manuscript_is_go(self):
        ck = run(self.write(CLEAN_MD), RULES)
        self.assertEqual(checks(ck), [], [f.message for f in ck.findings])
        self.assertEqual(verdict(ck.findings), "GO")

    def test_each_seed_is_caught_alone(self):
        for find, replace, check in SEEDS:
            with self.subTest(check=check, find=find[:30]):
                self.assertEqual(CLEAN_MD.count(find), 1)
                ck = run(self.write(CLEAN_MD.replace(find, replace)), RULES)
                self.assertIn(check, checks(ck), [f.message for f in ck.findings])

    def test_missing_statement_names_the_statement(self):
        text = CLEAN_MD.replace("**JEL Codes:** G32, G21\n\n", "")
        ck = run(self.write(text), RULES)
        self.assertEqual([f.statement for f in ck.findings if f.check == "STMT-MISSING"], ["jel_codes"])

    def test_single_blind_skips_anonymity(self):
        text = CLEAN_MD.replace("Anonymous Authors", "Jane Doe, Example University")
        rules = dict(RULES, review_mode={"value": "single-blind"})
        self.assertNotIn("ANON-AUTHOR", checks(run(self.write(text), rules)))

    def test_unknown_review_mode_is_reported_not_passed(self):
        rules = {k: v for k, v in RULES.items() if k != "review_mode"}
        ck = run(self.write(CLEAN_MD), rules)
        self.assertTrue(any("anonymization" in n for n in ck.not_checked))

    def test_derived_numbers_are_not_mismatches(self):
        # 3.4 = 71.2 - 67.8, a difference no table prints.
        text = CLEAN_MD.replace("We find an effect of 4.2 percentage points (Table 1).",
                                "We find an effect of 4.2 percentage points (Table 1), 3.4 points above ERM.")
        text = text.replace("| Treated | -0.040 |", "| Ours | 71.2 |\n| ERM | 67.8 |")
        self.assertNotIn("NUM-MISMATCH", checks(run(self.write(text), RULES)))

    def test_numbers_attributed_to_other_papers_are_skipped(self):
        text = CLEAN_MD.replace("Rajan (2005) argues otherwise.", "Rajan (2005) finds 7.7 percent.")
        self.assertNotIn("NUM-MISMATCH", checks(run(self.write(text), RULES)))

    def test_chinese_author_year_citations(self):
        text = """# 数字金融与融资约束

匿名作者

## 摘要

本文发现融资约束下降了3.5个百分点。

**关键词：** 数字金融；融资约束；中小企业

## 一、引言

已有研究（张三和李四，2019；王五等，2021）讨论了这一问题，赵六（2020）持不同观点。

## 参考文献

张三，李四. 2019. 数字金融研究. 经济研究, 1: 1-10.

王五，钱七，孙八. 2021. 融资约束. 管理世界, 2: 3-4.
"""
        ck = run(self.write(text), {"review_mode": {"value": "double-blind"}})
        missing = [f.message for f in ck.findings if f.check == "REF-MISSING"]
        self.assertEqual(len(missing), 1)
        self.assertIn("赵六", missing[0])


class TestVenueSpecificRules(unittest.TestCase):
    """Rules that came out of running the pipeline on a real preprint (arXiv:2611.21070)."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.path = self.tmp / "paper.md"
        self.path.write_text(CLEAN_MD, encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_per_exhibit_word_deduction_and_cap(self):
        # 2 tables + 1 figure = 3 exhibits; cap 60 - 3 x 10 = 30 words, the body is longer.
        ck = run(self.path, {"main_text_words_max": {"value": 60}, "words_per_exhibit": {"value": 10},
                             "exhibits_max": {"value": 2}})
        self.assertEqual(ck.stats["main_exhibits"], 3)
        self.assertEqual(ck.stats["word_cap_after_exhibits"], 30)
        self.assertIn("LEN-EXHIBITS", checks(ck))
        self.assertIn("LEN-WORDS", checks(ck))

    def test_significance_stars(self):
        self.path.write_text(CLEAN_MD.replace("| Treated | -0.042 |", "| Treated | -0.042*** |"), encoding="utf-8")
        self.assertIn("EXH-STARS", checks(run(self.path, {"significance_stars": {"value": "prohibited"}})))
        self.assertNotIn("EXH-STARS", checks(run(self.path, {})))

    def test_separate_upload_is_a_reminder_not_a_fail(self):
        ck = run(self.path, {"required_statements": {"value": []},
                             "separate_upload_statements": {"value": ["disclosure_statement"]}})
        self.assertNotIn("STMT-MISSING", checks(ck))
        self.assertTrue(any("separate upload" in r for r in ck.reminders))

    def test_untested_rule_is_reported_not_passed(self):
        ck = run(self.path, {"exhibits_per_page_max": {"value": 1}})
        self.assertTrue(any("exhibits_per_page_max" in n for n in ck.not_checked))

    def test_reference_cap(self):
        self.assertIn("LEN-REFS", checks(run(self.path, {"references_max": {"value": 2}})))
        self.assertNotIn("LEN-REFS", checks(run(self.path, {"references_max": {"value": 3}})))
        soft = run(self.path, {"references_max": {"value": 2, "soft": True}})
        self.assertEqual([f.severity for f in soft.findings if f.check == "LEN-REFS"], ["FLAG"])

    def test_grey_literature_is_not_a_crossref_miss(self):
        ck = run(self.path, {})
        ck.findings.clear()
        text = CLEAN_MD.replace("Example Review 9, 1-2.", "NBER Working Paper 11728.")
        self.path.write_text(text, encoding="utf-8")
        doc = load(self.path, None)
        grey = [r for r in preflight.reference_entries(doc, preflight.sections(doc)) if "Working Paper" in r.text]
        self.assertEqual(len(grey), 1)


class TestRerunDiff(unittest.TestCase):
    def test_resolved_open_and_new(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            block = tmp / "rules.json"
            block.write_text(json.dumps({"schema": "ajs-preflight-rules/1", "venue": "T", "verified": "2026-01-01",
                                         "rules": RULES}), encoding="utf-8")
            v1 = tmp / "v1.md"
            v1.write_text(CLEAN_MD.replace("studies credit supply.", "studies credit supply. TODO")
                          .replace("Rajan (2005) argues otherwise.", "Rajan (2005) and Zingales (2015) disagree."),
                          encoding="utf-8")
            prev = tmp / "v1.json"
            with redirect_stdout(io.StringIO()) as out:
                preflight.main([str(v1), "--rules-block", str(block), "--json"])
            prev.write_text(out.getvalue(), encoding="utf-8")
            v2 = tmp / "v2.md"   # TODO fixed, Zingales still missing, a new uncited reference
            v2.write_text(CLEAN_MD.replace("Rajan (2005) argues otherwise.", "Rajan (2005) and Zingales (2015) disagree.")
                          .replace("Smith, J. and K. Jones (2019). Banks. Example Review 2, 3-4.",
                                   "Smith, J. and K. Jones (2019). Banks. Example Review 2, 3-4.\n\nZed, Q. (2018). X. Y 1, 1."),
                          encoding="utf-8")
            with redirect_stdout(io.StringIO()) as out:
                preflight.main([str(v2), "--rules-block", str(block), "--json", "--compare", str(prev)])
            d = json.loads(out.getvalue())["diff"]
            self.assertEqual([f["check"] for f in d["resolved"]], ["LEFTOVER-MARKER"])
            self.assertEqual([f["check"] for f in d["still_open"]], ["REF-MISSING"])
            self.assertEqual([f["check"] for f in d["new"]], ["REF-UNCITED"])
        finally:
            shutil.rmtree(tmp)


class TestOtherFormats(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_tex(self):
        tex = r"""\documentclass{article}
\title{Robust Training}
\author{John Roe \\ \texttt{roe@example.edu}}
\begin{document}
\begin{abstract}
We improve accuracy by 3.4 points.
\end{abstract}
\section{Introduction}
Shift is common \citep{koh2021}. We gain 3.4 points (Table~\ref{tab:main}); see Figure~\ref{fig:none}.
\todo{more}
\begin{table}\caption{Main}\label{tab:main}
\begin{tabular}{lc} Ours & 71.2 \\ ERM & 67.8 \\ \end{tabular}\end{table}
\begin{table}\caption{Ablation}\label{tab:abl}
\begin{tabular}{lc} A & 70.0 \\ \end{tabular}\end{table}
\begin{thebibliography}{9}
\bibitem{koh2021} Koh et al. 2021.
\bibitem{unused} Unused 2020.
\end{thebibliography}
\end{document}
"""
        p = self.tmp / "p.tex"
        p.write_text(tex, encoding="utf-8")
        got = checks(run(p, {}, blind=True))
        for want in ("ANON-AUTHOR", "LEFTOVER-MARKER", "REF-UNCITED", "EXH-UNREFERENCED"):
            self.assertIn(want, got)
        self.assertNotIn("NUM-MISMATCH", got)
        self.assertNotIn("REF-MISSING", got)

    def test_docx_tracked_changes_comments_and_metadata(self):
        W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'

        def para(text, style=""):
            ppr = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ""
            return f"<w:p>{ppr}<w:r><w:t>{text}</w:t></w:r></w:p>"
        body = "".join([
            para("A Paper", "Title"), para("Jane Doe"), para("Abstract", "Heading1"),
            para("We find 2.5 percent."), para("Results", "Heading1"),
            para("The effect is 2.5 percent."),
            '<w:p><w:ins w:id="1" w:author="x"><w:r><w:t>added</w:t></w:r></w:ins></w:p>',
        ])
        p = self.tmp / "p.docx"
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("word/document.xml", f'<w:document {W}><w:body>{body}</w:body></w:document>')
            z.writestr("word/comments.xml", f'<w:comments {W}><w:comment w:id="0"><w:p><w:r><w:t>fix this</w:t>'
                                            '</w:r></w:p></w:comment></w:comments>')
            z.writestr("docProps/core.xml", '<cp:coreProperties xmlns:cp="x" xmlns:dc="y"><dc:creator>Jane Doe'
                                            '</dc:creator></cp:coreProperties>')
        ck = run(p, {}, blind=True)
        got = checks(ck)
        self.assertIn("LEFTOVER-TRACKED", got)
        self.assertIn("ANON-META", got)
        self.assertIn("ANON-AUTHOR", got)
        self.assertNotIn("NUM-MISMATCH", got)

    def test_docx_heading_styles_resolved_through_styles_xml(self):
        W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
        styles = (f'<w:styles {W}><w:style w:styleId="1"><w:name w:val="Normal"/></w:style>'
                  '<w:style w:styleId="2"><w:name w:val="heading 1"/></w:style></w:styles>')

        def para(text, style=""):
            ppr = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ""
            return f"<w:p>{ppr}<w:r><w:t>{text}</w:t></w:r></w:p>"
        body = "".join([para("摘要", "2"), para("本文发现提高了2.5个百分点。", "1"), para("一、引言", "2"),
                        para("正文提高了2.5个百分点。", "1"), para("参考文献", "2"), para("张三，李四. 2019. 研究. 经济研究.", "1")])
        p = self.tmp / "zh.docx"
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("word/document.xml", f'<w:document {W}><w:body>{body}</w:body></w:document>')
            z.writestr("word/styles.xml", styles)
        doc = load(p, None)
        self.assertEqual([ln.text for ln in doc.lines if ln.heading], ["摘要", "一、引言", "参考文献"])

    def test_plain_text_rebuilds_wrapped_paragraphs(self):
        txt = ("A Title\nAnonymous\n\nAbstract\nWe find 1.5 percent.\n\n1 Introduction\n"
               "As argued by Rajan\n(2005), this matters.\n\nReferences\n"
               "Smith, J. (2019). A paper.\n")
        p = self.tmp / "p.txt"
        p.write_text(txt, encoding="utf-8")
        ck = run(p, {})
        msgs = [f.message for f in ck.findings if f.check == "REF-MISSING"]
        self.assertTrue(any("Rajan" in m for m in msgs), msgs)


class TestTexInputs(unittest.TestCase):
    """Multi-file LaTeX: what gets expanded must be what LaTeX would compile."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, name: str, text: str) -> Path:
        p = self.tmp / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p

    def main_tex(self, body: str) -> Path:
        return self.write("main.tex", "\\documentclass{article}\n\\begin{document}\n%s\n\\end{document}\n" % body)

    def test_commented_out_input_is_not_expanded(self):
        self.write("old.tex", "first line\nTODO from a disabled draft\n")
        p = self.main_tex("Text. % \\input{old}\n%\\include{old}")
        self.assertNotIn("LEFTOVER-MARKER", checks(run(p, {}), severities=("FAIL", "FLAG", "INFO")))

    def test_escaped_percent_does_not_disable_input(self):
        self.write("body.tex", "TODO in a live file\n")
        p = self.main_tex("Up 5\\% overall. \\input{body}")
        self.assertIn("LEFTOVER-MARKER", checks(run(p, {})))

    def test_nested_input_resolves_from_the_main_directory(self):
        self.write("sections/a.tex", "\\input{sections/b}\n")
        self.write("sections/b.tex", "TODO deep in the paper\n")
        self.assertIn("LEFTOVER-MARKER", checks(run(self.main_tex("\\input{sections/a}"), {})))

    def test_dotted_file_name(self):
        self.write("results.v2.tex", "TODO\n")
        self.assertIn("LEFTOVER-MARKER", checks(run(self.main_tex("\\input{results.v2}"), {})))

    def test_source_checks_see_included_files(self):
        self.write("front.tex", "\\title{T\\thanks{We thank a colleague.}}\n\\todo{finish}\n")
        got = checks(run(self.main_tex("\\input{front}"), {}, blind=True))
        self.assertIn("ANON-ACK", got)
        self.assertIn("LEFTOVER-MARKER", got)

    def test_commented_out_source_commands_are_ignored(self):
        p = self.main_tex("Text.\n% \\todo{old}\n% \\thanks{old}")
        got = checks(run(p, {}, blind=True))
        self.assertNotIn("ANON-ACK", got)
        self.assertNotIn("LEFTOVER-MARKER", got)

    def test_missing_input_is_reported_as_not_checked(self):
        (self.tmp / "figs").mkdir()  # a directory is not an input file, and must not crash
        ck = run(self.main_tex("\\input{figs}\n\\input{gone}"), {})
        note = " ".join(ck.not_checked)
        self.assertIn("figs", note)
        self.assertIn("gone", note)

    def test_unreadable_word_file_exits_2(self):
        p = self.tmp / "nodoc.docx"
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("x.txt", "not a Word file")
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(preflight.main([str(p)]), 2)


class TestVenueResolution(unittest.TestCase):
    DB = {"Journal-of-Finance-Skills": {"venue": "The Journal of Finance",
                                        "aliases": ["The Journal of Finance", "Journal-of-Finance-Skills", "jf-skills",
                                                    "journal-of-finance"]}}

    def test_aliases(self):
        for name in ("Journal of Finance", "the journal of finance", "jf-skills", "Journal-of-Finance-Skills"):
            with self.subTest(name=name):
                self.assertEqual(resolve_venue(self.DB, name)[0], "Journal-of-Finance-Skills")

    def test_unknown(self):
        self.assertIsNone(resolve_venue(self.DB, "Nonexistent Review"))

    def test_cli_exit_codes(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            p = tmp / "p.md"
            p.write_text(CLEAN_MD.replace("studies credit supply.", "studies credit supply. TODO"), encoding="utf-8")
            block = tmp / "rules.json"
            block.write_text(json.dumps({"schema": "ajs-preflight-rules/1", "venue": "T", "verified": "2026-01-01",
                                         "rules": RULES}), encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                self.assertEqual(preflight.main([str(p), "--rules-block", str(block)]), 1)
                self.assertEqual(preflight.main([str(tmp / "missing.md")]), 2)
        finally:
            shutil.rmtree(tmp)


W_NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
R_NS = 'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
FILL = "Regional exposure varies with the initial share of affected firms and we hold that share fixed throughout. "
REFS_MD = "\n\n## References\n\nLee, K. (2020). Local markets. Example Review 8, 5-40.\n\nSmith, J. (2019). Trade. Example Review 9, 1-30.\n"


def para(text: str, style: str = "", bold: bool = False) -> str:
    ppr = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ""
    return f"<w:p>{ppr}<w:r>{'<w:rPr><w:b/></w:rPr>' if bold else ''}<w:t xml:space=\"preserve\">{text}</w:t></w:r></w:p>"


class Reported(unittest.TestCase):
    """Base for the regression tests of reported false alarms and silent passes."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, name: str, data) -> Path:
        p = self.tmp / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
        return p

    def tex(self, body: str, pre: str = "", rules=None, blind=None, cls: str = "\\documentclass{article}") -> Checker:
        text = f"{cls}\n{pre}\n\\begin{{document}}\n\\begin{{abstract}}\nWe study wages.\n\\end{{abstract}}\n{body}\n\\end{{document}}\n"
        return run(self.write("main.tex", text), rules or {}, blind)

    def md(self, intro: str = "", front: str = "Anonymous Authors", abstract: str = "We study wages.", after: str = REFS_MD,
           rules=None, blind=None) -> Checker:
        text = f"# Trade and Wages\n\n{front}\n\n## Abstract\n\n{abstract}\n\n## Introduction\n\n" \
               f"Prior work (Smith, 2019; Lee, 2020) studies this. {intro}{after}"
        return run(self.write("paper.md", text), rules or {}, blind)

    def docx(self, body: str, rules=None, blind=None, **parts) -> Checker:
        p = self.tmp / "p.docx"
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("word/document.xml", f"<w:document {W_NS} {R_NS}><w:body>{body}</w:body></w:document>")
            for name, data in parts.items():
                z.writestr(name.replace("__", "/") + (".rels" if name.endswith("_rels") else ".xml"), data)
        return run(p, rules or {}, blind)

    DOCX_HEAD = para("Trade and Wages", "Title") + para("Abstract", "Heading1") + para("We study wages.") \
        + para("Introduction", "Heading1") + para("Prior work (Smith, 2019; Lee, 2020) studies this. ")
    DOCX_REFS = para("References", "Heading1") + para("Smith, J. (2019). Trade. Example Review 9, 1-30.") \
        + para("Lee, K. (2020). Local markets. Example Review 8, 5-40.")

    def pdf(self, text: str, rules=None, blind=None, pages: int = 0) -> Checker:
        """The PDF reader after pdftotext, so that these run without poppler."""
        doc = preflight.load_plain(self.tmp / "p.pdf", text, "pdf")
        doc.pages = pages or text.count("\f") + 1
        ck = Checker(doc, rules or {}, "test", blind, online=False)
        ck.run()
        return ck

    def assertFinds(self, ck: Checker, check: str, severity: str = "", text: str = "", count: int = 0):
        hits = [f for f in ck.findings if f.check == check and severity in ("", f.severity) and text in f.message]
        self.assertTrue(hits, f"no {severity} {check} '{text}' in {[(f.check, f.severity, f.message[:90]) for f in ck.findings]}")
        if count:
            self.assertEqual(len(hits), count, [f.message for f in hits])
        return hits

    def assertClean(self, ck: Checker, *names, severities=("FAIL", "FLAG")):
        hits = [f"{f.check} {f.severity}: {f.message}" for f in ck.findings
                if f.severity in severities and (not names or f.check in names)]
        self.assertEqual(hits, [])


class TestTexReader(Reported):
    def test_placeholders_inside_command_arguments(self):
        ck = self.tex("\\section{Introduction}\nWages rise by \\textcolor{red}{XX} percent.\n\n"
                      "\\textcolor{red}{TODO: robustness}\n\nThe sample is large\\footnote{TODO cite}.")
        self.assertFinds(ck, "LEFTOVER-MARKER", "FAIL", count=3)

    def test_multicolumn_cells_are_numbers(self):
        ck = self.tex("\\section{Introduction}\nWages rise by 4.35 percent.\n\\section{Results}\nSee Table~\\ref{t}.\n"
                      "\\begin{table}\\caption{Main}\\label{t}\\begin{tabular}{lc}\nTreated & \\multicolumn{1}{c}{4.35} \\\\\n"
                      "\\end{tabular}\\end{table}")
        self.assertClean(ck, "NUM-MISMATCH")

    def test_reference_wrappers_are_followed(self):
        ck = self.tex("\\section{Introduction}\nSee \\figref{f} and \\mycite{smith}.\n\\begin{figure}\\caption{A}\\label{f}\\end{figure}\n"
                      "\\begin{thebibliography}{9}\\bibitem{smith} Smith. 2019. Trade.\\end{thebibliography}",
                      pre="\\newcommand{\\figref}[1]{Figure~\\ref{#1}}\n\\newcommand{\\mycite}[1]{\\citep{#1}}")
        self.assertClean(ck)

    def test_cite_commands(self):
        bib = "\n\\begin{thebibliography}{9}\\bibitem{a} Smith. 2019. Trade.\\end{thebibliography}"
        ck = self.tex("\\citestyle{acmauthoryear}\n\\section{Introduction}\nAs in \\cite{a}. \\citetext{see also \\citealp{a}}." + bib)
        self.assertClean(ck, "REF-MISSING")
        ck = self.tex("\\section{Introduction}\n\\textcite{gone1} and \\parencite[p.~2]{gone2}, \\autocites{a}{gone3}." + bib)
        self.assertFinds(ck, "REF-MISSING", "FAIL", count=3)

    def test_labels_defined_by_other_means(self):
        ck = self.tex("\\section{Introduction}\nSee \\ref{tab:x}, \\ref{lst:y}, \\ref{eq:z}; page 1 of \\pageref{LastPage}.\n"
                      "\\begin{longtblr}[caption={A}, label={tab:x}]{lc} A & 1 \\\\ \\end{longtblr}\n"
                      "\\begin{lstlisting}[label=lst:y]\ncode\n\\end{lstlisting}\n\\begin{equation}\\label[eq]{eq:z} a=b\\end{equation}",
                      pre="\\usepackage{lastpage}")
        self.assertClean(ck, "LEFTOVER-MARKER")
        ck = self.tex("See \\ref{sup:t1}.", pre="\\usepackage{xr}\\externaldocument{supplement}")
        self.assertClean(ck, "LEFTOVER-MARKER")
        self.assertIn("supplement", " ".join(ck.not_checked))

    def test_label_in_a_macro_without_arguments(self):
        pre = "\\makeatletter\n\\renewcommand{\\@maketitle}{\\begin{center}\\includegraphics{a}\\captionof{figure}{Teaser}\n\\label{fig:teaser}\\end{center}}\n" \
              "\\makeatother\n\\newcommand{\\sizes}{\\label{tab:sizes}}\n\\newcommand{\\unused}{\\label{tab:unused}}\n\\newcommand{\\mk}[1]{\\label{fig:#1}}"
        ck = self.tex("\\maketitle\n\\section{Introduction}\nSee Figure~\\ref{fig:teaser} and Table~\\ref{tab:sizes}. \\sizes", pre=pre)
        self.assertClean(ck, "LEFTOVER-MARKER")
        self.assertFalse([k for k in ck.doc.labels if "#" in k])
        self.assertFinds(self.tex("\\section{Introduction}\nSee \\ref{tab:unused} and \\ref{fig:gone}.", pre=pre), "LEFTOVER-MARKER", "FAIL", "tab:unused")

    def test_label_made_by_an_environment(self):
        pre = "\\newtheorem{inner}{Theorem}\n\\newenvironment{theorem}[2]\n  {\\begin{inner}[#1]\\label{thm:#2}}\n  {\\end{inner}}\n\\newtcbtheorem[number within=section]{lemma}{Lemma}{colback=white}{lem}"
        body = "\\section{Introduction}\nSee \\ref{thm:maa} and \\ref{lem:one}.\n\\begin{theorem}{Maa, cf. \\textit{Theorem 2}}{maa}Text.\\end{theorem}\n\\begin{lemma}{Name}{one}Text.\\end{lemma}"
        self.assertClean(self.tex(body, pre=pre), "LEFTOVER-MARKER")
        self.assertFinds(self.tex(body + " \\ref{thm:gone}", pre=pre), "LEFTOVER-MARKER", "FAIL", "thm:gone", count=1)

    def test_length_assignments_are_not_words(self):
        ck = self.tex("\\section{Introduction}\n\\spaceskip=.30em plus .16em minus .11em\\relax\n\\looseness=-1\\relax\n\\parindent0pt\\parskip = 6pt plus 1pt We pay $\\alpha = 0.05$ now.")
        self.assertEqual(ck.stats["main_text_words"], 4)  # the formula is still there

    def test_untypeset_text_is_ignored(self):
        text = "\\section{Introduction}\nText.\n\\begin{comment}\nTODO see \\ref{old}\n\\end{comment}\n\\iffalse\nTODO \\cite{old}\n\\fi\n" \
               "\\end{document}\nTODO after the end \\ref{gone}"
        self.assertClean(self.tex(text))

    def test_double_backslash_is_one_token(self):
        self.assertClean(self.tex("One line. \\\\% TODO tidy"), "LEFTOVER-MARKER")
        self.assertFinds(self.tex("First point.\\\\TODO second point"), "LEFTOVER-MARKER", "FAIL")

    def test_every_input_command_is_followed(self):
        for cmd in ("\\subfile{sub/a}", "\\import{sub/}{a}", "\\input sub/a", "\\newcommand{\\sec}[1]{\\input{sub/#1}}\n\\sec{a}"):
            with self.subTest(cmd=cmd):
                self.write("sub/a.tex", "TODO in the file\n")
                hit = self.assertFinds(self.tex(cmd), "LEFTOVER-MARKER", "FAIL")[0]
                self.assertEqual(hit.where, "sub/a.tex line 1")

    def test_what_ends_the_main_text(self):
        table = "\\begin{table}\\caption{T}\\label{t%d}\\end{table}\nSee \\ref{t%d}.\n"
        long = FILL * 10
        rules = {"main_text_words_max": {"value": 200}, "exhibits_max": {"value": 2}}
        ck = self.tex("\\section{Introduction}\nText.\n\\begin{appendices}\n\\section{Proofs}\n" + long * 2
                      + "".join(table % (k, k) for k in range(3)) + "\\end{appendices}", rules=rules)
        self.assertClean(ck)
        ck = self.tex("\\section{Introduction}\nText.\n\\section{The Supplemental Nutrition Assistance Program}\n" + long * 2, rules=rules)
        self.assertFinds(ck, "LEN-WORDS", "FAIL")
        ck = self.tex("\\section{Introduction}\nText.\n\\begin{thebibliography}{9}\\end{thebibliography}\n"
                      + "".join(table % (k, k) for k in range(3)), rules=rules)
        self.assertFinds(ck, "LEN-EXHIBITS", "FAIL")

    def test_float_environments(self):
        rules = {"main_text_words_max": {"value": 100}, "exhibits_max": {"value": 2}}
        ck = self.tex("\\section{Introduction}\n\\begin{threeparttable}\\begin{tabular}{l} A \\end{tabular}\\end{threeparttable}\n\n"
                      + FILL * 10, rules=rules)
        self.assertFinds(ck, "LEN-WORDS", "FAIL")
        ck = self.tex("\\section{Introduction}\nSee \\ref{a}, \\ref{b}, \\ref{c}.\n"
                      "\\begin{sidewaystable}\\caption{A}\\label{a} T & 0.77 \\\\ \\end{sidewaystable}\n"
                      "\\begin{longtable}{lc}\\caption{B}\\label{b}\\\\\nT & 0.66 \\\\\n\\end{longtable}\n"
                      "\\begin{wrapfigure}{r}{2cm}\\caption{C}\\label{c}\\end{wrapfigure}", rules=rules)
        self.assertFinds(ck, "LEN-EXHIBITS", "FAIL", "3 tables/figures")
        self.assertClean(ck, "NUM-MISMATCH")

    def test_front_matter_commands(self):
        rules = {"required_statements": {"value": ["keywords", "jel_codes", "highlights"]}, "keywords_max": {"value": 2},
                 "abstract_words_max": {"value": 5}}
        text = "\\documentclass{elsarticle}\n\\begin{document}\n\\begin{frontmatter}\n\\begin{highlights}\n\\item One\n\\end{highlights}\n" \
               "\\begin{abstract}\nShort one.\n\\end{abstract}\n\\begin{keyword}\ntrade \\sep wages \\sep firms\n\\JEL F16 \\sep J31\n" \
               "\\end{keyword}\n\\end{frontmatter}\n\\section{Introduction}\nText.\n\\end{document}\n"
        ck = run(self.write("e.tex", text), rules)
        self.assertClean(ck, "STMT-MISSING", "LEN-ABSTRACT")
        self.assertFinds(ck, "KW-COUNT", "", "3 keywords")
        text = "\\documentclass{informs}\n\\ABSTRACT{One two three four five six seven.}\n\\KEYWORDS{trade; wages}\n" \
               "\\begin{document}\n\\section{Introduction}\nText.\n\\end{document}\n"
        self.assertFinds(run(self.write("i.tex", text), rules), "LEN-ABSTRACT", "FAIL")

    def test_wrapped_lines_are_one_sentence(self):
        ck = self.tex("\\section{Introduction}\nWages fall, and in our previous\nwork we showed the same.\n\nWe\nthank Jane Doe for comments.",
                      blind=True)
        self.assertFinds(ck, "ANON-SELFCITE", "FAIL")
        self.assertEqual(self.assertFinds(ck, "ANON-ACK", "FAIL")[0].where, "line 11")

    def test_anonymizing_styles_and_author_strings(self):
        author = "\\author{Jane Doe \\\\ MIT \\\\ \\texttt{jane@mit.edu}}"
        ack = "\n\\begin{%s}\nSupported by grant ABC-12345.\n\\end{%s}"
        cases = [("\\documentclass[sigconf,review,anonymous]{acmart}", "", ack % ("acks", "acks")),
                 ("\\documentclass{article}", "\\usepackage{neurips_2026}", ack % ("ack", "ack")),
                 ("\\documentclass{article}", "\\usepackage[review]{acl}", "")]
        for cls, pkg, end in cases:
            with self.subTest(cls=cls, pkg=pkg):
                ck = self.tex("\\section{Introduction}\nText." + end, pre=pkg + author, cls=cls, blind=True)
                self.assertClean(ck)
                self.assertFinds(ck, "ANON-AUTHOR", "INFO")
        self.assertFinds(self.tex("Text.", pre="\\usepackage[final]{neurips_2026}" + author, blind=True), "ANON-AUTHOR", "FAIL")
        for who in ("Anonymized for review", "Author names withheld", "Paper \\#1234", "Anonymous Institution"):
            with self.subTest(who=who):
                self.assertClean(self.tex("Text.", pre="\\author{%s}" % who, blind=True), "ANON-AUTHOR")

    def test_a_printed_acknowledgment_is_not_hidden_by_the_style(self):
        # the ICML, ICLR and ACL styles replace the author block and print every section
        for pkg in ("\\usepackage{icml2026}", "\\usepackage{iclr2027_conference}", "\\usepackage[review]{acl}", "\\usepackage{neurips_2026}"):
            with self.subTest(pkg=pkg):
                ck = self.tex("Text.\n\\section*{Acknowledgements}\nWe thank Jane Doe.", pre=pkg + "\\author{Jane Doe}", blind=True)
                self.assertFinds(ck, "ANON-ACK", "FAIL")

    def test_ack_environment(self):
        ck = self.tex("\\section{Introduction}\nText.\n\\begin{acks}\nThis project was supported by the Example Fund.\n\\end{acks}", blind=True)
        self.assertFinds(ck, "ANON-ACK", "FAIL")

    def test_title_footnote_is_not_title(self):
        ck = self.tex("Text.", pre="\\title{Trade and Wages\\thanks{We thank many people at many seminars for comments.}}",
                      rules={"title_words_max": {"value": 5}})
        self.assertClean(ck, "LEN-TITLE")

    def test_any_label_of_a_float_counts(self):
        ck = self.tex("See \\ref{f}, Tables \\ref{t1}--\\ref{t3} and \\hyperref[g]{the map}.\n"
                      "\\begin{figure}\\begin{subfigure}{1cm}\\caption{a}\\label{f:a}\\end{subfigure}\\caption{F}\\label{f}\\end{figure}\n"
                      "\\begin{figure}\\caption{G}\\label{g}\\end{figure}\n"
                      + "".join(f"\\begin{{table}}\\caption{{T}}\\label{{t{k}}}\\end{{table}}\n" for k in (1, 2, 3)))
        self.assertClean(ck, "EXH-UNREFERENCED")

    def test_displayed_equations_are_not_words(self):
        eq = "\\begin{equation}\n y_{it} = \\alpha_i + \\gamma_t + \\beta x_{it} + \\varepsilon_{it}\n\\end{equation}\n"
        ck = self.tex("\\section{Introduction}\nWe estimate this.\n" + eq * 20, rules={"main_text_words_max": {"value": 60}})
        self.assertClean(ck, "LEN-WORDS")

    def test_encodings(self):
        text = "\\documentclass{ctexart}\n\\begin{document}\n\\begin{abstract}\n%s\n\\end{abstract}\n\\section{引言}\n正文。\n\\end{document}\n"
        p = self.write("gbk.tex", (text % ("本文研究工资问题。" * 30)).encode("gb18030"))
        self.assertFinds(run(p, {"abstract_chars_max": {"value": 100}}), "LEN-ABSTRACT", "FAIL")
        p = self.write("bom.md", b"\xef\xbb\xbf" + b"# Trade\n\nJane Doe, MIT\n\n## Abstract\n\nWe study wages.\n")
        self.assertFinds(run(p, {}, True), "ANON-AUTHOR", "FAIL")

    def test_spacing_lengths_are_not_claims(self):
        self.assertClean(self.tex("\\section{Introduction}\n\\vspace{0.3cm}\\setstretch{1.25}\nText.\\\\[0.2cm]\nMore."), "NUM-MISMATCH")

    def test_bibliography_lookup(self):
        self.write("refs.v2.bib", "@article{a, author={Smith, J.}, title={Trade}, year={2019}}\n")
        self.assertClean(self.tex("\\section{Introduction}\nAs in \\cite{a}.\n\\bibliography{refs.v2}"), "REF-MISSING")
        ck = self.tex("\\section{Introduction}\nAs in \\cite{a,b}.\n\\bibliography{refs.v2,shared}")
        self.assertClean(ck, "REF-MISSING")
        self.assertIn("shared.bib", " ".join(ck.not_checked))
        ck = self.tex("\\cite{a}\n\\begin{thebibliography}{9}\n\\bibitem [{Smith(2019)}]{a} Smith. 2019.\n\\end{thebibliography}")
        self.assertClean(ck, "REF-MISSING")

    def test_checklist_macros(self):
        ck = self.tex("\\section{Checklist}\nAnswer: \\answerTODO{}\n\nJustification: \\justificationTODO{}")
        self.assertFinds(ck, "LEFTOVER-MARKER", "FAIL", "2 checklist", count=1)

    def test_total_words_include_the_bibliography(self):
        entry = "@article{k%d, author={Smith, John}, title={" + "A long title about wages " * 4 + "}, journal={Example Review}, year={2019}}\n"
        self.write("refs.bib", "".join(entry % k for k in range(10)))
        body = "\\section{Introduction}\n" + FILL * 5 + "\\cite{" + ",".join(f"k{k}" for k in range(10)) + "}\n\\bibliography{refs}"
        self.assertFinds(self.tex(body, rules={"total_words_max": {"value": 150}}), "LEN-WORDS", "FAIL", "reference list")

    def test_stars_in_every_notation(self):
        for cell in ("0.04\\sym{***}", "0.04\\textsuperscript{***}", "0.04\\tnote{***}", "12$^{**}$"):
            with self.subTest(cell=cell):
                ck = self.tex("\\begin{table}\\caption{A}\\begin{tabular}{lc}\nTreated & %s \\\\\n\\end{tabular}\\end{table}" % cell,
                              rules={"significance_stars": {"value": "prohibited"}})
                self.assertFinds(ck, "EXH-STARS", "FLAG")


class TestPlaceholders(Reported):
    def test_xx_that_is_not_a_placeholder(self):
        for text in ("In the XX century, wages rose.", "Women carry two XX chromosomes; men are XY.", "The XX genotype is common.",
                     "Conditions (xix) and (xx) hold.", "我们用待定系数法求解。"):
            with self.subTest(text=text):
                self.assertClean(self.md(text), "LEFTOVER-MARKER")
        self.assertClean(self.tex("Let $XX^\\top$ be invertible."), "LEFTOVER-MARKER")

    def test_xx_that_is(self):
        for text in ("Wages rise by XX percent.", "See Table XX.", "The estimate is XX.", "数据来源待定。", "We cite XXX here."):
            with self.subTest(text=text):
                self.assertFinds(self.md(text), "LEFTOVER-MARKER", "FAIL")


    def test_stacked_sums_in_pdf_text(self):
        head = "Trade and Wages\n\nAbstract\nWe study wages.\n\n1 Introduction\n"
        for math in ("Count each dollar once for each type allowed to reach it:\nX\nXX\naf df =\nHif af ≤ N K .", "The total is then given by\nXX\nX\naij bjk = 0 for all towns."):
            with self.subTest(math=math):
                self.assertClean(self.pdf(head + math + "\n"), "LEFTOVER-MARKER")
        for text in ("Wages rise by XX percent in all towns.", "The mean is XX and the median is XX in towns.", "See Table XX for the main results.", "The estimate for X is XX percent."):
            with self.subTest(text=text):
                self.assertFinds(self.pdf(head + text + "\n"), "LEFTOVER-MARKER", "FAIL")
        self.assertFinds(self.md("The value for X XX towns."), "LEFTOVER-MARKER")


class TestMarkdownReader(Reported):
    def test_yaml_front_matter(self):
        text = "---\ntitle: Trade and Wages\nauthor: %s\nabstract: |\n  We study wages in many places over time.\n---\n\n# Introduction\n\nText.\n"
        ck = run(self.write("a.md", text % "Anonymous"), {"abstract_words_max": {"value": 5}}, True)
        self.assertClean(ck, "ANON-AUTHOR")
        self.assertFinds(ck, "LEN-ABSTRACT", "FAIL")
        self.assertFinds(run(self.write("b.md", text % "Jane Doe"), {}, True), "ANON-AUTHOR", "FAIL")

    def test_front_lines_that_name_nobody(self):
        for front in ("October 2026", "Word count: 7,500", "Manuscript ID: ABC-2026-0012", "**Keywords:** trade; wages", "**JEL:** F16"):
            with self.subTest(front=front):
                self.assertClean(self.md(front=front, blind=True), "ANON-AUTHOR")
        text = "# Trade and Wages\n\n**Abstract.** We study wages.\n\n## Introduction\n\nText.\n"
        self.assertClean(run(self.write("r.md", text), {"abstract_words_max": {"value": 5}}, True))

    def test_setext_attributes_comments_and_fences(self):
        text = "Trade and Wages\n===============\n\nJane Doe, MIT\n\nAbstract {.unnumbered}\n--------\n\nWe study wages now.\n\n" \
               "<!-- an old\nparagraph with a TODO -->\n\n## Data {-}\n\n~~~\nTODO in code\n~~~\n"
        ck = run(self.write("s.md", text), {"abstract_words_max": {"value": 2}}, True)
        self.assertFinds(ck, "ANON-AUTHOR", "FAIL")
        self.assertFinds(ck, "LEN-ABSTRACT", "FAIL")
        self.assertClean(ck, "LEFTOVER-MARKER")

    def test_image_captions(self):
        ck = self.md("\n\n![Figure 1: A map](a.png)\n\n![Figure 2: A plot](b.png)\n", rules={"exhibits_max": {"value": 1}})
        self.assertFinds(ck, "LEN-EXHIBITS", "FAIL")
        self.assertFinds(ck, "EXH-UNREFERENCED", "FLAG", count=2)

    def test_hard_wrapped_references(self):
        after = "\n\n## References\n\nLee, K. (2020). Local markets.\nExample Review 8, 5-40.\n\nSmith, J.\n(2019). Trade. Example Review 9, 1-30.\n"
        self.assertClean(self.md(after=after), "REF-MISSING", "REF-UNCITED")


class TestBoldAbstract(Reported):
    def test_bold_abstract_label_on_its_own_line(self):
        text = f"# Trade and Wages\n\nAnonymous\n\n**Abstract**\n\n{FILL}\n\n**Keywords:** trade; wages\n\n{FILL * 10}\n"
        ck = run(self.write("b.md", text), {"abstract_words_max": {"value": 5}, "main_text_words_max": {"value": 50}})
        self.assertFinds(ck, "LEN-ABSTRACT", "FAIL")
        self.assertFinds(ck, "LEN-WORDS", "FAIL")


class TestStatements(Reported):
    def req(self, *names, **notes):
        return {"required_statements": dict({"value": list(names)}, **notes)}

    def test_run_in_labels(self):
        for label in ("**Funding.** None.", "**Funding** None.", "Funding: none."):
            with self.subTest(label=label):
                self.assertClean(self.md(after="\n\n" + label + REFS_MD, rules=self.req("funding")), "STMT-MISSING")
        self.assertClean(self.tex("\\textbf{Data availability.} All data are public.", rules=self.req("data_availability")), "STMT-MISSING")

    def test_prescribed_headings(self):
        cases = {"ai_use_disclosure": ("Use of Large Language Models", "Declaration of Generative AI and AI-assisted Technologies in the Writing Process",
                                       "GenAI Usage Disclosure", "Declaration of generative AI in scientific writing"),
                 "conflict_of_interest": ("Declaration of Conflicting Interests", "Declaration of Interests"),
                 "data_availability": ("Transparency and Openness", "Data, Materials, and Software Availability"),
                 "author_contributions": ("Contributors", "CRediT author statement"), "code_availability": ("Replication Package Availability",)}
        for name, heads in cases.items():
            for h in heads:
                with self.subTest(heading=h):
                    self.assertClean(self.md(after=f"\n\n## {h}\n\nText.{REFS_MD}", rules=self.req(name)), "STMT-MISSING")

    def test_common_statement_headings(self):
        cases = {"data_availability": ("Data Availability Statements", "Data and Code Availability and Provenance Statement", "Code and Data"),
                 "funding": ("Research Funding", "Funding Details", "Acknowledgments of Funding", "Appendix B: Funding"),
                 "ethics_approval": ("A.2 Ethics Statement", "Ethics Approval Number", "Compliance with Ethical Standards"),
                 "ai_use_disclosure": ("LLM Usage Considerations",), "broader_impact": ("Potential Broader Impact",)}
        for name, heads in cases.items():
            for h in heads:
                with self.subTest(heading=h):
                    self.assertClean(self.md(after=f"\n\n## {h}\n\nText.{REFS_MD}", rules=self.req(name)), "STMT-MISSING")

    def test_statement_without_a_label(self):
        for text in ("The authors declare that they have no competing interests.", "We have no conflicts of interest to declare."):
            with self.subTest(text=text):
                self.assertClean(self.md(after=f"\n\n## Declarations\n\n{text}{REFS_MD}", rules=self.req("conflict_of_interest")), "STMT-MISSING")
        for name, text in (("ethics_approval", "The study was approved by the Example University IRB (no. 12)."),
                           ("code_availability", "Our anonymized code is available at https://example.org/x."),
                           ("funding", "This work was supported by the Example Fund.")):
            with self.subTest(name=name):  # the content is there: not a FAIL, and not a pass
                self.assertFinds(self.md(text, rules=self.req(name)), "STMT-MISSING", "FLAG")
        self.assertFinds(self.md("Firms have conflicts of interest.", rules=self.req("conflict_of_interest")), "STMT-MISSING", "FAIL")

    def test_a_long_section_is_not_a_statement(self):
        for head in ("Data and Code", "Registration", "Disclosure"):
            with self.subTest(head=head):
                ck = self.md(after=f"\n\n## {head}\n\n{FILL * 30}{REFS_MD}", rules={"main_text_words_max": {"value": 100}})
                self.assertFinds(ck, "LEN-WORDS", "FAIL")

    def test_label_matching_is_not_exponential(self):
        # run in a child process: a regex that backtracks cannot be interrupted from here
        code = ("import sys; sys.path.insert(0, sys.argv[1]); import preflight as p; "
                "p.statement_names('Data access ' + '-' * 70 + ' 12'); p.statement_names('data availability ' + ', - / ' * 15 + 'x'); "
                "p.starts_entry(['Doe, J. (2019). Trade. 1-3.'], 'Roe, A. B., ' * 40, 'Poe, C. D., ' * 40)")
        subprocess.run([sys.executable, "-c", code, str(Path(preflight.__file__).parent)], check=True, timeout=20)

    def test_topical_headings_are_not_statements(self):
        for name, head in (("funding", "Bank Funding Costs"), ("significance_statement", "Statistical Significance"),
                           ("data_availability", "Data Access and Market Power")):
            with self.subTest(head=head):
                ck = self.md(after=f"\n\n## {head}\n\n{FILL * 10}{REFS_MD}", rules=dict(self.req(name), main_text_words_max={"value": 60}))
                self.assertFinds(ck, "STMT-MISSING", "FAIL")
                self.assertFinds(ck, "LEN-WORDS", "FAIL")
        self.assertFinds(self.md("Patients arrive daily.", rules=self.req("reporting_guideline")), "STMT-MISSING", "FAIL")

    def test_statement_the_note_puts_elsewhere(self):
        rules = self.req("highlights", "trial_registration", "funding", note="trial_registration applies to clinical trials; highlights: 3-5 "
                         "bullets in a separate editable file; funding source named in the manuscript")
        ck = self.md(rules=rules)
        self.assertEqual({f.statement: f.severity for f in ck.findings if f.check == "STMT-MISSING"},
                         {"highlights": "INFO", "trial_registration": "INFO", "funding": "FAIL"})
        ck = self.md(abstract="We ran a randomized trial.", rules=rules)
        self.assertEqual({f.severity for f in ck.findings if f.statement == "trial_registration"}, {"FAIL"})

    def test_chinese_front_matter(self):
        text = "# 贸易与工资\n\n匿名\n\n[摘要] 本文研究工资问题。\n\n[关键词] 贸易；工资\n\nJEL分类号：F16\n\n## 一、引言\n\n正文。\n"
        ck = run(self.write("cn.md", text), dict(self.req("keywords", "jel_codes"), abstract_chars_max={"value": 5}), True)
        self.assertClean(ck, "STMT-MISSING", "ANON-AUTHOR")
        self.assertFinds(ck, "LEN-ABSTRACT", "FAIL")

    def test_chinese_keywords_separated_by_spaces(self):
        for words, n in (("数字经济　企业创新　融资约束", 3), ("数字经济   企业创新  融资约束", 3), ("数字经济 企业创新 融资约束", 3),
                         ("数字经济　DID 模型　融资约束", 3), ("数字经济；企业 创新；融资约束", 3), ("数字经济", 1)):
            text = f"# 数字经济与企业创新\n\n匿名\n\n摘要：本文研究创新。\n\n关键词：{words}\n\n## 一、引言\n\n正文。\n"
            with self.subTest(words=words):
                self.assertEqual(run(self.write("k.md", text), {"keywords_min": {"value": 3}}).stats["keywords"], n)
        ck = self.md(abstract="We study wages.\n\nKeywords: local labor markets")
        self.assertEqual(ck.stats["keywords"], 1)

    def test_abstract_whose_end_is_unknown(self):
        rules = {"abstract_words_max": {"value": 20}}
        body = "We ask how trade affects wages. " * 8
        for first in ("We study wages.", "We study wages in many towns. " * 5):
            text = f"\\section*{{Abstract}}\n{first}\n%s\n{body}\n\n{body}\n\\section{{Data}}\nText."
            for gap in ("\n\\vspace{5mm}", ""):
                with self.subTest(first=first[:16], gap=gap):
                    ck = run(self.write("a.tex", "\\documentclass{article}\n\\begin{document}\n" + text % gap + "\n\\end{document}\n"), rules)
                    self.assertFinds(ck, "LEN-ABSTRACT", "FLAG", "Cannot tell where the abstract ends", count=1)
                    self.assertIn("abstract length", " ".join(ck.not_checked))
                    self.assertNotIn("abstract_words", ck.stats)
        for first, bad in (("We study wages.", False), ("We study wages in many towns. " * 5, True)):  # a page break ends it
            text = f"\\section*{{Abstract}}\n{first}\n\n\\newpage\n{body}\n\n{body}\n\\section{{Data}}\nText."
            ck = run(self.write("a.tex", "\\documentclass{article}\n\\begin{document}\n" + text + "\n\\end{document}\n"), rules)
            self.assertEqual([f.severity for f in ck.findings if f.check == "LEN-ABSTRACT"], ["FAIL"] if bad else [])
        ck = self.tex("\\section{Introduction}\nText.", rules=rules, pre="")  # the usual environment is not affected
        self.assertIn("abstract ≤ 20 words", ck.checked)

    def test_identifiers_in_the_abstract_are_not_numbers(self):
        ck = self.md(abstract="We study wages. See doi:10.1016/j.jtrangeo.2026.104841, https://example.org/v2.75/a and arXiv:2005.14165v2. Wages rise by 7.35 percent.")
        self.assertFinds(ck, "NUM-MISMATCH", "FLAG", "7.35", count=1)
        self.assertEqual(sum(f.check == "NUM-MISMATCH" for f in ck.findings), 1)

    def test_keywords_after_the_jel_codes(self):
        rules = dict(self.req("keywords", "jel_codes"), keywords_min={"value": 3})
        for line in ("JEL: C21, J31. Keywords: mover designs, firm effects, event studies", "Keywords: mover designs, firm effects, event studies. JEL: C21, J31"):
            with self.subTest(line=line[:8]):
                ck = self.md(abstract="We study wages.\n\n" + line, rules=rules)
                self.assertClean(ck, "STMT-MISSING", "KW-COUNT")
                self.assertEqual(ck.stats["keywords"], 3)
        ck = self.pdf("Trade and Wages\n\nAbstract\nWe study wages.\n\nJEL: C21, J31. Keywords: mover designs, firm effects,\nevent studies\n\n1 Introduction\nText.\n", rules)
        self.assertEqual(ck.stats["keywords"], 3)
        self.assertFinds(self.md(abstract="We study wages.\n\nJEL: C21, J31.", rules=rules), "STMT-MISSING", "", "Keywords")

    def test_structured_abstract_forms(self):
        rules = {"abstract_format": {"value": "structured"}}
        for a in ("**Objective** To test it.\n\n**Methods** We test.\n\n**Results** It works.",
                  "**Problem definition:** A. **Methodology/results:** B. **Managerial implications:** C.",
                  "### Objective\n\nTo test it.\n\n### Methods\n\nWe test.\n\n### Results\n\nIt works.",
                  "Objective. To test it. Methods. We test. Results. It works."):
            with self.subTest(a=a[:30]):
                self.assertClean(self.md(abstract=a, rules=rules), "ABS-STRUCTURE")
        self.assertFinds(self.md(rules=rules), "ABS-STRUCTURE", "FAIL")
        self.assertFinds(self.md(abstract="Objective: A. Methods: B. Results: C.", rules={"abstract_format": {"value": "unstructured"}}),
                         "ABS-STRUCTURE", "FLAG")


class TestAnonymity(Reported):
    def test_the_word_anonymous_does_not_hide_a_name(self):
        ck = self.md(front="Submitted for double-blind review\n\nJane Doe, Stanford University\n\njdoe@stanford.edu", blind=True)
        self.assertFinds(ck, "ANON-AUTHOR", "FAIL")
        for name in ("Jane Doe", "JANE DOE and John Q. Smith", "by Jane Doe", "Jane Doe, Stanford", "张三、李四", "王小明 张三", "王小明1，张三2", "Authors: Jane Doe, Bob Roe"):
            with self.subTest(name=name):
                self.assertFinds(self.md(front=name, blind=True), "ANON-AUTHOR", "FAIL")

    def test_ordinary_prose_is_not_an_acknowledgment(self):
        for text in ("Thanks to the reform, wages rose for workers.", "We match patents by grant number to firms.",
                     "Borrowers are grateful to lenders.", "样本来自国家自然科学基金委员会公布的项目。"):
            with self.subTest(text=text):
                self.assertClean(self.md(text, blind=True), "ANON-ACK")
        for text in ("We thank Jane Doe for comments.", "The authors thank seminar participants.", "This work was supported by the Example Fund.",
                     "This work was funded in part by NSF grant SES-1234567.",
                     "This material is based upon work supported by the NSF.", "This paper has benefited from comments by Jane Doe.", "作者感谢匿名审稿人的意见。"):
            with self.subTest(text=text):
                self.assertFinds(self.md(text, blind=True), "ANON-ACK", "FAIL")

    FUNDING_STAYS = {"review_mode": {"value": "double-blind"}, "blind_acknowledgments": {"value": "funding-without-institution"}}
    AI_STAYS = {"review_mode": {"value": "double-blind"}, "blind_acknowledgments": {"value": "ai-disclosure-only"}}
    GRANT = "\\* 基金项目：国家社会科学基金重大项目“服务核算方法研究”(17ZDA004)；全国统计科学研究重点项目“核算模式应用研究”(2018LY38)"

    def test_funding_may_stay_where_the_venue_says_so(self):
        for front in (self.GRANT + "。", "匿名作者\n\n" + self.GRANT + "；××大学科研项目；某大学基金；大学生就业项目。",
                      "Anonymous Authors\n\nThis work was supported by the National Institute of Mental Health (Grant No. MH123456)."):
            with self.subTest(front=front):
                ck = self.md(front=front, rules=self.FUNDING_STAYS)
                self.assertClean(ck, "ANON-ACK", "ANON-AUTHOR")
                self.assertFinds(ck, "ANON-ACK", "INFO", count=1)
                # without the field the same line fails, as it always did
                self.assertFinds(self.md(front=front, rules={"review_mode": {"value": "double-blind"}}), "ANON-ACK", "FAIL", "remove them until")
        ck = self.md("**Funding:** This research was supported by grant FT118118. The funders had no role in the study.", rules=self.FUNDING_STAYS)
        self.assertClean(ck, "ANON-ACK")
        self.assertClean(self.tex("Text.", pre="\\title{T\\thanks{Funded by NSF grant SES-1234567.}}", rules=self.FUNDING_STAYS), "ANON-ACK")

    def test_a_visible_school_name_in_the_funding_line_still_fails(self):
        for front in (self.GRANT + "；中央高校基本科研业务费专项资金（中南财经政法大学）。",
                      "This work was supported by the University of Chicago.",
                      "This work was supported by the NSF and Duke University."):
            with self.subTest(front=front):
                self.assertFinds(self.md(front="Anonymous Authors\n\n" + front, rules=self.FUNDING_STAYS), "ANON-ACK", "FAIL", "names an institution")
        self.assertFinds(self.md(after="\n\n## 基金项目\n\n北京大学科研启动经费。\n" + REFS_MD, rules=self.FUNDING_STAYS), "ANON-ACK", "FAIL", "names an institution")
        self.assertFinds(self.tex("Text.", pre="\\title{T\\thanks{Funded by Duke University.}}", rules=self.FUNDING_STAYS), "ANON-ACK", "FAIL", "names an institution")
        # a project title about universities, or a funder that is also an employer, is the author's call
        for front in ("基金项目：国家自然科学基金项目“中国大学科研效率研究”(71873001)。", "基金项目：中国科学院战略性先导科技专项(XDA1)。"):
            with self.subTest(front=front):
                self.assertFinds(self.md(front=front, rules=self.FUNDING_STAYS), "ANON-ACK", "FLAG", "mask it if it is yours")
        ck = self.md(rules=self.FUNDING_STAYS)
        for text, named in (("北京大学某大学", True), ("中国科学院大学", True), ("中国科学院", False), ("全国大学", False), ("高等学院", False),
                            ("××大学", False), ("大学生", False), ("XX University", False), ("the Central Universities", False), ("Texas A&M University", True)):
            with self.subTest(text=text):
                self.assertEqual(bool(ck._school(text)), named)

    def test_thanks_to_people_still_fail_where_funding_may_stay(self):
        for text in ("We thank Jane Foster for comments. Grant No. NSF-12345.", "作者感谢匿名审稿人的意见。", "Jane Foster read a draft.",
                     "We thank Jane Foster for comments and the NSF for funding."):
            with self.subTest(text=text):
                self.assertFinds(self.md(after=f"\n\n## Acknowledgments\n\n{text}\n" + REFS_MD, rules=self.FUNDING_STAYS), "ANON-ACK", "FAIL")

    def test_only_an_ai_disclosure_may_stay(self):
        acks = lambda text: self.md(after=f"\n\n## Acknowledgments\n\n{text}\n" + REFS_MD, rules=self.AI_STAYS)
        ck = acks("We used ChatGPT to polish the text. All content was reviewed by the authors.")
        self.assertClean(ck, "ANON-ACK")
        self.assertFinds(ck, "ANON-ACK", "INFO", "disclosure of AI use")
        for text in ("We used ChatGPT to polish the text. We thank Jane Foster for comments.", "Jane Foster read a draft.",
                     "We used ChatGPT to polish the text. This work was supported by NSF grant SES-1234567."):
            with self.subTest(text=text):
                self.assertFinds(acks(text), "ANON-ACK", "FAIL")
        self.assertFinds(self.md("This work was supported by the Example Fund.", rules=self.AI_STAYS), "ANON-ACK", "FAIL")
        self.assertFinds(self.tex("Text.", pre="\\title{T\\thanks{Jane Doe is at MIT.}}", rules=self.AI_STAYS), "ANON-ACK", "FAIL")
        self.assertEqual([f for f in self.md(rules=self.AI_STAYS).findings if f.check == "ANON-ACK"], [])

    def test_a_class_that_hides_the_acknowledgments_also_hides_the_ai_disclosure(self):
        ck = self.tex("\\begin{acks}\nWe used ChatGPT to write tests.\n\\end{acks}", rules=self.AI_STAYS, cls="\\documentclass[sigplan,anonymous]{acmart}")
        self.assertFinds(ck, "ANON-ACK", "INFO", "out of the compiled PDF")
        self.assertClean(ck, "ANON-ACK")

    def test_a_topical_heading_with_the_word_acknowledgement(self):
        head = "\\section{Design}\nText.\n\\paragraph{Domain, acknowledgement and durability.}\nThe store sends the host no acknowledgement of a row.\n"
        self.assertClean(self.tex(head, blind=True), "ANON-ACK")
        self.assertFinds(self.tex(head + "\\section{Discussion and Acknowledgments}\nJane Foster read a draft.", blind=True), "ANON-ACK", "FAIL")
        self.assertFinds(self.tex(head + "\\section*{Acknowledgments and Disclosure of Funding}\nJane Foster helped.", blind=True), "ANON-ACK", "FAIL")

    def test_self_citation_or_cross_reference(self):
        for text in ("This matches our earlier results in Table 2.", "As we previously showed in Section 3, wages fall."):
            with self.subTest(text=text):
                self.assertClean(self.md(text, blind=True), "ANON-SELFCITE")
        for text in ("In our previous work (Doe, 2018) wages fall.", "We previously showed that wages fall (Doe, 2018)."):
            with self.subTest(text=text):
                self.assertFinds(self.md(text, blind=True), "ANON-SELFCITE", "FAIL")

    def test_whose_repository(self):
        for text in ("Our cases come from https://github.com/nytimes/covid-19-data.",
                     "We use CLIP (Smith, 2019), whose code is available at https://github.com/openai/CLIP."):
            with self.subTest(text=text):
                self.assertFinds(self.md(text, blind=True), "ANON-URL", "FLAG")
        self.assertFinds(self.md("Our code is public. See https://github.com/janedoe/wages.", blind=True), "ANON-URL", "FAIL")
        self.assertFinds(self.md("Code and released artifacts: https://github.com/janedoe/wages", blind=True), "ANON-URL", "FAIL")
        for text in ("Code, configuration files and per-seed results are available at https://github.com/janedoe/wages.",
                     "Code for this paper is available at https://github.com/janedoe/wages.",
                     "Replication files to reproduce every table are available at https://github.com/janedoe/wages."):
            with self.subTest(text=text):
                self.assertFinds(self.md(text, blind=True), "ANON-URL", "FAIL")
        for text in ("Code for BERT is available at https://github.com/google-research/bert.",
                     "The scripts of the LLaMA team are available at https://github.com/meta/llama."):
            with self.subTest(text=text):
                self.assertFinds(self.md(text, blind=True), "ANON-URL", "FLAG")
        # the sentence after the link says nothing about it
        self.assertFinds(self.md("Cases come from https://github.com/nytimes/covid-19-data. We provide details in the appendix.", blind=True),
                         "ANON-URL", "FLAG")

    def test_metadata_names_software_or_a_default_account(self):
        for who in ("微软用户", "Administrator", "User", "python-docx", "lenovo"):
            with self.subTest(who=who):
                core = f'<cp:coreProperties xmlns:cp="x" xmlns:dc="y"><dc:creator>{who}</dc:creator></cp:coreProperties>'
                self.assertClean(self.docx(self.DOCX_HEAD + self.DOCX_REFS, blind=True, docProps__core=core), "ANON-META")
        doc = preflight.load_plain(self.tmp / "p.pdf", "Trade\n\nAbstract\nText.\n", "pdf")
        for key, value, bad in (("creator", "Writer", False), ("creator", "dvips(k) 2024.1", False), ("author", "Jane Doe", True)):
            doc.metadata = {key: value}
            ck = Checker(doc, {}, "t", True, online=False)
            ck.run()
            self.assertEqual("ANON-META" in checks(ck), bad, value)


class TestReferences(Reported):
    def test_words_that_are_not_authors(self):
        ck = self.md("Similarly, Smith and Jones (2019) agree. The panel covers Jan–Mar 2019 (Sept 2019). Data are from the survey (Census 2013).",
                     after=REFS_MD.replace("Smith, J.", "Smith, J. and Jones, K."))
        self.assertClean(ck, "REF-MISSING")

    def test_a_dated_country_or_event_is_not_a_citation(self):
        ck = self.md("The treated countries are China (2015) and Germany (2016), after World War II (1945).", after=REFS_MD)
        self.assertClean(ck, "REF-MISSING")
        self.assertFinds(ck, "REF-MISSING", "INFO", "China")

    def test_intervals_are_not_numbered_citations(self):
        text = "# T\n\nAnonymous\n\n## Introduction\n\nSee [1], [2] and [3]. The scale is [0, 10] (95%% CI [12, 34]).%s\n\n## References\n\n" \
               + "\n\n".join(f"[{k}] A. Lee. Wages. 201{k}." for k in (1, 2, 3))
        self.assertClean(run(self.write("i.md", text % ""), {}), "REF-MISSING", "REF-UNCITED")
        self.assertFinds(run(self.write("i.md", text % " See also [7]."), {}), "REF-MISSING", "FAIL", "[7]", count=1)

    def test_intervals_after_a_signed_estimate(self):
        text = "# T\n\nAnonymous\n\n## Introduction\n\nSee [1], [2] and [3]. Gains are +56 [43, 70], +37.5%% [25, 50] and + 16 [9, 24].%s\n\n## References\n\n" \
               + "\n\n".join(f"[{k}] A. Lee. Wages. 201{k}." for k in (1, 2, 3))
        self.assertClean(run(self.write("i.md", text % ""), {}), "REF-MISSING", "REF-UNCITED")
        for real in (" As shown in 2019 [12, 34].", " We use GPT+4 [12, 34].", " It rose by +5 [12, 34]."):
            with self.subTest(real=real):
                self.assertFinds(run(self.write("i.md", text % real), {}), "REF-MISSING", "FAIL", count=2)

    SQUARE = ("Haavelmo, T. (1944). Probability. Example Review 1, 1-9.", "Pearl, J. (2009). Causality. Example Press.", "Smith, J. and Lee, K. (2019). Trade. Example Review 2, 1-9.",
              "Autor, D., Dorn, D. and Hanson, G. (2013). Import competition. Example Review 3, 1-9.", "Kasy, M. (2016). Control functions. Example Review 4, 1-9.")

    def cited(self, body: str, refs=SQUARE) -> Checker:
        return run(self.write("s.md", "# T\n\nAnonymous\n\n## Introduction\n\n" + body + "\n\n## References\n\n" + "\n\n".join(refs) + "\n"), {})

    def test_square_bracket_author_year_citations(self):
        text = "It is old [Haavelmo, 1944, Pearl, 2009], as [Smith and Lee, 2019; Autor et al., 2013a] show. Kasy [2016] agrees [see Kasy, 2016, p. 4]."
        ck = self.cited(text)
        self.assertClean(ck, "REF-MISSING", "REF-UNCITED")
        self.assertIn("author-year citations ↔ reference list", ck.checked)
        ck = self.cited(text + " See [Moe, 2011], [e.g., Foster and Bell, 2012, Theorem 2] and Doe et al. [2014], but (as in Roe [2015]) not all.")
        for name in ("Moe (2011)", "Foster (2012)", "Doe (2014)", "Roe (2015)"):
            self.assertFinds(ck, "REF-MISSING", "FAIL", name, count=1)
        pdf = self.pdf("T\n\nAbstract\nWe study it.\n\n1 Introduction\n" + text + "\n\nReferences\n" + "\n".join(self.SQUARE) + "\n")
        self.assertClean(pdf, "REF-MISSING", "REF-UNCITED")

    def test_square_brackets_that_are_not_citations(self):
        other = (" Data are at the site [Online; accessed 2024] [Accessed March 2024] [Online, 2023] [Table 3, 2019] [January, 2020] [Figure 2]. In Jones v Bank [2019] EWCA Civ 12 "
                 "and Miller [2017] UKSC 5 the court agreed; so did Donoghue [1932] AC 562. The sample is [1990, 2000], the matrix is [2001, 2002; 2003, 2004] and the period Sample [1990, 2000].")
        square = "It is old [Haavelmo, 1944, Pearl, 2009], as [Smith and Lee, 2019; Autor et al., 2013] show. Kasy [2016] agrees."
        self.assertClean(self.cited(square + other), "REF-MISSING", "REF-UNCITED")
        self.assertClean(self.cited(square.replace("[", "(").replace("]", ")") + other + " A note [Newsroom, 2018] adds more."), "REF-MISSING", "REF-UNCITED")
        numbered = "See [1], [2] and [3], [4, 5]."
        self.assertClean(self.cited(numbered + other, [f"[{k}] {r}" for k, r in enumerate(self.SQUARE, 1)]), "REF-MISSING", "REF-UNCITED")

    def test_labelled_entries(self):
        labels = ("Haavelmo, 1944", "Pearl, 2009", "Smith and Lee, 2019", "Autor et al., 2013", "Kasy, 2016")
        refs = "\n".join(f"[{a}] {r.replace('. Example', '.' + chr(10) + 'Example')}" for a, r in zip(labels, self.SQUARE))
        ck = self.pdf("T\n\nAbstract\nWe study it.\n\n1 Introduction\nSee " + ", ".join(f"[{a}]" for a in labels) + ".\n\nReferences\n" + refs + "\n")
        self.assertEqual(ck.stats["references"], 5)
        self.assertClean(ck, "REF-MISSING", "REF-UNCITED")

    def test_citations_that_are_mostly_unread_are_not_checked(self):
        for body in ("Earlier studies agree1,2 and others do not3–5. Kasy (2016) agrees. The network (AlexNet 2012) is new.", "See [Haa44, Pea09, SL19]. Kasy (2016) agrees."):
            with self.subTest(body=body):
                ck = self.cited(body)
                self.assertClean(ck, "REF-UNCITED")
                self.assertIn("citations", " ".join(ck.not_checked))
                self.assertNotIn("reference list", " ".join(ck.checked))
        numbered = [f"[{k}] {r}" for k, r in enumerate(self.SQUARE + ("Moe, A. (2010). Firms. Example Review 7, 1-9.",) * 4, 1)]
        ck = self.cited("The scales are [1], [2] and [3].", numbered)
        self.assertIn("citations", " ".join(ck.not_checked))
        ck = self.cited("See [Haavelmo, 1944], [Pearl, 2009] and Kasy [2016].")  # two of five uncited is a finding
        self.assertFinds(ck, "REF-UNCITED", "FLAG", count=2)

    def test_second_year_for_the_same_authors(self):
        refs = self.SQUARE + ("Smith, J. and Lee, K. (2023). More trade. Example Review 8, 1-9.",)
        rest = " See Haavelmo (1944), Pearl (2009), Autor et al. (2013) and Kasy (2016)."
        for cite in ("(Smith and Lee, 2019, 2023)", "Smith and Lee (2019, 2023)", "Smith and Lee (2019 and 2023)", "(Pearl, 2009; Smith and Lee, 2019a,b, 2023; Kasy, 2016)",
                     "[Smith and Lee, 2019, 2023]", "Smith and Lee [2019, 2023]", "(Smith and Lee, 2019, 2023, p. 7)"):
            with self.subTest(cite=cite):
                self.assertClean(self.cited(cite + rest, refs), "REF-MISSING", "REF-UNCITED")
                self.assertFinds(self.cited(cite + rest), "REF-MISSING", "FAIL", "Smith (2023)", count=1)
        self.assertClean(self.cited("Smith and Lee (2019, 2000 firms) and (Smith and Lee, 2019, 1990 prices)." + rest), "REF-MISSING")

    def test_numbered_citation_with_a_locator(self):
        refs = [f"[{k}] {r}" for k, r in enumerate(self.SQUARE, 1)]
        self.assertClean(self.cited("See [1], [2, Section 3.2.3.1], [3, Chapter V, Theorem 39], [4, pp. 5, 10–11] and [see 5, §2].", refs), "REF-MISSING", "REF-UNCITED")
        self.assertFinds(self.cited("See [1], [2], [3], [4], [5] and [27, Theorem A.1].", refs), "REF-MISSING", "FAIL", "[27]", count=1)
        self.assertClean(self.cited("See [1], [2], [3], [4], [5]. Time runs over [12, T], [30, p/2] and [40, Total].", refs), "REF-MISSING")

    def test_nested_parentheses_in_a_citation(self):
        rest = " See Haavelmo (1944), Pearl (2009), Smith and Lee (2019) and Autor et al. (2013)."
        self.assertClean(self.cited("It is continuous (Kasy, 2016, Theorem 1.17(c), Example 5)." + rest), "REF-MISSING", "REF-UNCITED")
        self.assertFinds(self.cited("It is continuous (Moe, 2016, Theorem 1.17(c), Example 5) (see Kasy (2016))." + rest), "REF-MISSING", "FAIL", "Moe", count=1)

    def test_short_surnames_are_whole_words(self):
        refs = ("Kasy, M. (2016). Control functions. Example Review 4, 1-9.", "Haavelmo, T. (2016). Probability. Example Review 1, 1-9.", "Van der Ai, Q. and D’Ha, L. (2015). Trade. Example Review 1, 1-9.")
        ck = self.cited("See Kasy (2016), Haavelmo (2016), van der Ai and D’Ha (2015) and D’Ha (2015).", refs)
        self.assertClean(ck, "REF-MISSING", "REF-UNCITED")
        ck = self.cited("See Kasy (2016), Haavelmo (2016), Ai (2015), Ha (2016) and Asy et al. (2016).", refs)  # "ha" is in "haavelmo", "asy" in "kasy"
        self.assertFinds(ck, "REF-MISSING", "FAIL", "Ha (2016)", count=1)
        self.assertFinds(ck, "REF-MISSING", "FAIL", "Asy (2016)", count=1)
        self.assertFinds(ck, "REF-MISSING", "FAIL", count=2)

    def test_work_listed_outside_the_references(self):
        rest = " See Haavelmo (1944), Pearl (2009), Smith and Lee (2019) and Autor et al. (2013), and Kasy (2016)."
        ck = self.cited("Two papers test it: Bassier et al. (2022) and Moe (2011)." + rest + "\n\n## Survey\n\nBassier, I., Dube, A., and Naidu, S. (2022), “Monopsony in Movers”")
        self.assertFinds(ck, "REF-MISSING", "FLAG", "Bassier", count=1)
        self.assertFinds(ck, "REF-MISSING", "FAIL", "Moe", count=1)

    def test_the_year_of_an_entry(self):
        after = "\n\n## References\n\nLee, K. The VOC 2012 challenge. Example Review, 2020.\n\n" \
                "Smith, J. Language models. arXiv:2005.14165, 2019.\n"
        self.assertClean(self.md(after=after), "REF-MISSING", "REF-UNCITED")

    def test_numbered_list_keeps_undated_entries(self):
        text = "# T\n\nAnonymous\n\n## Introduction\n\nSee [1], [2], [3] and [4].\n\n## References\n\n[1] A. Lee. Wages. 2019.\n\n" \
               "[2] World Bank. Open data portal.\n\n[3] B. Kim. Trade. 2020.\n\n[4] C. Park. Firms. 2021.\n"
        self.assertClean(run(self.write("n.md", text), {}), "REF-MISSING", "REF-UNCITED")

    def test_chinese_year_forms(self):
        text = "# 题目\n\n匿名\n\n## 一、引言\n\n已有研究（余淼杰，2018）。\n\n## 参考文献\n\n余淼杰：《贸易自由化》，《经济研究》2018年第2期。\n"
        ck = run(self.write("c.md", text), {})
        self.assertEqual(ck.stats.get("references"), 1)
        self.assertClean(ck, "REF-MISSING", "REF-UNCITED")

    def test_unrecognised_citation_style_is_not_checked(self):
        ck = self.md("", after=REFS_MD)
        self.assertIn("in_text_citations", ck.stats)
        text = "# T\n\nAnonymous\n\n## Introduction\n\nEarlier studies agree.¹ ²\n" + REFS_MD
        ck = run(self.write("u.md", text), {})
        self.assertClean(ck, "REF-UNCITED")
        self.assertIn("citations", " ".join(ck.not_checked))


class TestPdfText(Reported):
    HEAD = "Trade and Wages\n\nAbstract\nWe study wages.\n\n1 Introduction\nPrior work (Smith, 2019; Lee, 2020) studies this. "
    REFS = "References\nLee, K. (2020). Local markets. Example Review, 8, 5–40.\nSmith, J. (2019). Trade. Example Review, 9, 1–30.\n"

    def test_page_the_text_ends_on(self):
        rules = {"main_text_pages_max": {"value": 2, "note": "impact statement does not count"}}
        text = self.HEAD + FILL + "\n\f" + FILL + "\n\f"
        self.assertClean(self.pdf(text + self.REFS, rules), "LEN-PAGES")
        self.assertClean(self.pdf(text + self.REFS.replace("References", "References and Notes"), rules), "LEN-PAGES")
        self.assertClean(self.pdf(text + "Impact Statement\n" + FILL + "\n" + self.REFS, rules), "LEN-PAGES")
        self.assertFinds(self.pdf(text + FILL + FILL + "\n" + self.REFS, rules), "LEN-PAGES", "FAIL", "page 3")

    def test_caption_after_an_open_line(self):
        # a float often interrupts a sentence that stops on "of" or "in"
        head = self.HEAD + "\nSee Table 1, Table 2 and Table 3. " + FILL
        for sep in (":", "."):
            with self.subTest(sep=sep):
                text = head + "".join(f"\nThis is the long run effect on the wages of\nTable {k}{sep} Main results for all towns\n\n0.1 0.2\n\n"
                                      for k in (1, 2, 3)) + self.REFS
                self.assertFinds(self.pdf(text, {"exhibits_max": {"value": 2}}), "LEN-EXHIBITS", "FAIL", "3 tables/figures")

    def test_pages_without_a_reference_heading(self):
        ck = self.pdf(self.HEAD + FILL + "\n\f" + FILL + "\n\f" + FILL, {"main_text_pages_max": {"value": 2}})
        self.assertFinds(ck, "LEN-PAGES", "FLAG")
        self.assertNotIn("main text ≤ 2 pages", ck.checked)

    def test_internet_appendix_pages(self):
        rules = {"main_text_pages_max": {"value": 2, "note": "Internet Appendix not counted"}, "page_limit_includes_references": {"value": True}}
        text = self.HEAD + FILL + "\n\f" + self.REFS + "\n\fInternet Appendix\n" + FILL + "\n\f" + FILL
        self.assertClean(self.pdf(text, rules), "LEN-PAGES")
        self.assertFinds(self.pdf(text.replace("Internet Appendix\n", FILL), rules), "LEN-PAGES", "FAIL")

    def test_small_caps_headings(self):
        text = "Trade and Wages\n\nA BSTRACT\nWe study wages.\n\n1 I NTRODUCTION\nPrior work (Smith, 2019; Lee, 2020; Autor, 2013).\n\nR EFERENCES\n" \
               + self.REFS.split("\n", 1)[1]
        ck = self.pdf(text, {"abstract_words_max": {"value": 2}})
        self.assertFinds(ck, "LEN-ABSTRACT", "FAIL")
        self.assertFinds(ck, "REF-MISSING", "FAIL", "Autor", count=1)

    def test_appendix_in_a_sentence(self):
        text = self.HEAD + "The proofs are long and the details are in the\nAppendix A and the data are described there.\n" + FILL * 10 + "\n" + self.REFS
        self.assertFinds(self.pdf(text, {"main_text_words_max": {"value": 60}}), "LEN-WORDS", "FAIL")
        line = "The proofs are long, as the reader can see in\nAppendix Section B). " + FILL
        self.assertFinds(self.pdf(self.HEAD + line + FILL * 10 + "\n" + self.REFS, {"main_text_words_max": {"value": 60}}), "LEN-WORDS", "FAIL")

    def test_wrapped_reference_entries(self):
        refs = ("References\nKim, B., McNee, S. M., Konstan, J. A., and Lausen,\nG. Improving recommendation lists through topic\ndiversification. "
                "In Example Conference, 2005.\nLee, K. 2020. Trade and labor.\nIn Example Proceedings, pages 1–9. Example Press.\n"
                "Jane Smith and Bob Moe. 2019. Firms.\nExample Review.\n")
        ck = self.pdf(self.HEAD + "See also Kim et al. (2005).\n\n" + refs)
        self.assertEqual(ck.stats["references"], 3)
        self.assertClean(ck, "REF-MISSING", "REF-UNCITED")

    def test_given_name_first_entries(self):
        refs = ("References\nPravesh Kim, Szymon Lee, Emma Bou Hanna, Diego\nLas Casas, and 23 others. 2020.\nPixtral 12b. Technical report, Example AI.\n"
                "Shirong Ma, Yinghui Li, Rongyi Sun, Qingyu\nZhou, Shulin Huang, and Ying Shen. 2019. Linguistic\nrules. In Findings of Example.\n"
                "OpenAI. 2024. Hello. https://example.org/hello/\n")
        ck = self.pdf("T\n\nAbstract\nWe study it.\n\n1 Introduction\nSee (Kim et al., 2020; Ma et al., 2019; OpenAI, 2024).\n\n" + refs)
        self.assertEqual(ck.stats["references"], 3)
        self.assertClean(ck, "REF-MISSING", "REF-UNCITED")

    # Entries that end in a DOI carry no full stop after it
    DOI_REFS = ("References\nAbram, R., & Mill, R. (2012). On line calls. Example Review, 53(3), 939–964. doi:\n10.1111/j.1468-2354.2012.00706.x\n"
                "Banerjee, A. N., Swinnen, J. F. M., & Weersink, A. (2007). Skating on thin ice: Rule changes\nand team strategies. Example Journal, 40(2), 493–514. doi: 10.1093/qje/qjx032\n"
                "Lee, K. (2020). Local markets. Example Review, 8, 5–40. doi: 10.1111/\necin.12396x\n"
                "Smith, J. (2019). Trade. Example Review, 9, 1–30. doi: 10.1111/\nj.1530-9134.2006.00092.x\n")

    def test_entries_that_end_in_a_doi(self):
        ck = self.pdf(self.HEAD + "See Abram and Mill (2012) and Banerjee et al. (2007).\n\n" + self.DOI_REFS)
        self.assertEqual(ck.stats["references"], 4)
        self.assertClean(ck, "REF-MISSING", "REF-UNCITED")

    def test_appendix_heading_after_a_doi(self):
        table = "".join(f"Table A{k}: Stability of the main estimates\n\n2021\n2022\n\nNotes:\nColumns report the coefficients for the year 202{k}.\n\n" for k in (1, 2, 3))
        for sep in ("\n", "\n\n"):
            with self.subTest(sep=sep):
                ck = self.pdf(self.HEAD + "See Abram and Mill (2012) and Banerjee et al. (2007). Tables A1, A2 and A3 show more.\n\n" + self.DOI_REFS.rstrip()
                              + sep + "A Appendix: Measurement and Robustness\n" + table)
                self.assertIn("A Appendix: Measurement and Robustness", [ln.text for ln in ck.doc.lines if ln.heading])
                self.assertEqual(ck.stats["references"], 4)
                self.assertClean(ck, "REF-MISSING", "REF-UNCITED")

    def test_corporate_author_before_a_year_in_parentheses(self):
        refs = ("References\nKorea Baseball Organization. (2026). 2026 KBO league regulations. https://\nwww.example.com/Kbo/Manage2026.aspx. (In Korean. Accessed\n14 October 2026)\n"
                "Naver Sports. (2026). KBO league game schedules, 2021–2026.\nhttps://m.example.com/kbaseball. (In Korean. Accessed October 2026)\n"
                "Bureau of Labor Statistics. (2020). Local markets (Bulletin 8)\nStatistics Korea. (2019). Trade. Example Review, 9, 1–30.\n")
        ck = self.pdf("T\n\nAbstract\nWe study it.\n\n1 Introduction\nSee (Korea Baseball Organization, 2026; Naver Sports, 2026; "
                      "Bureau of Labor Statistics, 2020; Statistics Korea, 2019).\n\n" + refs)
        self.assertEqual(ck.stats["references"], 4)

    def test_surnames_with_particles(self):
        refs = ("References\nTrust for Land (2014). A land report. Example Review, 9, 1–30.\nvan den Bosch, M. A., Mudu, P., and Egorov, A. I. (2016). Urban space.\nExample Journal, 44(2):159–167.\n"
                "Cho, H., and K. Lee (2015): “Computing bounds,” Optimization Letters, 10(8), 1629–1644.\n"
                "d’Aspremont, A., and L. El Ghaoui (2006): “Static bounds,”\nExample Programming, 106(3), 467–489.\n"
                "van der Veen, R.A., Abbasy, A., 2012. Agent-based analysis\nof markets. Example Economics 34, 874–881.\n")
        ck = self.pdf("T\n\nAbstract\nWe study it.\n\n1 Introduction\nSee (Trust for Land, 2014; van den Bosch et al., 2016; van der Veen et al., 2012; Cho and Lee, 2015). "
                      "d’Aspremont and El Ghaoui (2006) agree.\n\n" + refs)
        self.assertEqual(ck.stats["references"], 5)
        self.assertClean(ck, "REF-MISSING", "REF-UNCITED")

    def test_statements_in_consecutive_lines(self):
        rules = {"required_statements": {"value": ["data_availability", "ai_use_disclosure", "funding", "conflict_of_interest"]}}
        text = (self.HEAD + FILL + "\n\nData availability. The data are public and can be downloaded by\nanyone who asks.\n"
                "Generative-AI use. Drafting used a language model; the author\nverified every claim.\nFunding.\nThis work received no external funding.\n"
                "Competing interests. The author declares none.\n\n" + self.REFS)
        self.assertClean(self.pdf(text, rules), "STMT-MISSING")
        text = text.replace("Generative-AI use. ", "").replace("claim.\nFunding.\n", "claim.\n")
        self.assertFinds(self.pdf(text, rules), "STMT-MISSING", "", count=2)

    def test_roman_exhibit_numbers(self):
        text = self.HEAD + "See Table I, Table II, Table III and Table IV.\n\n" + "".join(f"TABLE {n}\nMain results\n1.2\n\n" for n in ("I", "II", "III", "IV"))
        self.assertClean(self.pdf(text + self.REFS), "EXH-NUMBERING", "EXH-UNREFERENCED")
        self.assertFinds(self.pdf(text.replace("TABLE III\n", "TABLE V\n") + self.REFS), "EXH-NUMBERING", "FLAG", "table 3")
        for caption, number in (("Table AI. Means", ("A", "I")), ("Table A1. Means", ("A", "1")), ("Table I1. Means", ("I", "1")), ("Table XI. Means", ("", "XI"))):
            self.assertEqual(preflight.caption_match(caption).groups()[1:], number)

    def test_title_that_opens_with_a_letter_word(self):
        text = "A Theory of Trade and Wages∗\n\nJane Foster†\n\nAbstract\nWe study wages.\n\n∗\n\nAll remaining errors are our own.\n\n\f1\n\nIntroduction\n\nText.\n\nA Theory of Prices\n\nText.\n"
        ck = self.pdf(text, {"abstract_words_max": {"value": 3}}, True)
        self.assertEqual(ck.doc.title, "A Theory of Trade and Wages∗")
        self.assertClean(ck, "LEN-ABSTRACT")
        self.assertFinds(ck, "ANON-AUTHOR", "FAIL", "Jane Foster")
        self.assertIn("A Theory of Prices", [ln.text for ln in ck.doc.lines if ln.heading])

    def test_publisher_line_ends_an_entry(self):
        refs = ("References\nP. Antras and S. Yeaple. Multinational firms. In G. Gopinath,\nE. Helpman, and K. Rogoff, editors, Example Handbook, volume 4, pages 55–130.\nElsevier, Amsterdam, 2014.\n"
                "D. S. Mackey and F. Tisseur. Eigenvalue problems. In P. Benner, editor, Example Algebra, pages 319–348.\nSpringer, Cham, 2015.\nAutor, D. and Dorn, D. Firms. Example Review, 2016.\n")
        ck = self.pdf("T\n\nAbstract\nWe study it.\n\n1 Introduction\nSee (Antras and Yeaple, 2014; Mackey and Tisseur, 2015; Autor and Dorn, 2016).\n\n" + refs)
        self.assertEqual(ck.stats["references"], 3)
        self.assertClean(ck, "REF-MISSING", "REF-UNCITED")

    def test_long_urls_and_corporate_authors(self):
        refs = ("References\nEnvironmental Finance. Investment of the year. Awards, 2021. URL https://www.example.com/content/awards/impa\nct-awards-2021/winners/investment-of-the-year-energy-atyrau-str\n"
                "eet-lighting-by-edb.html.\nEuropean Bank for Reconstruction and Development. EBRD helps a city complete\nstreet lighting upgrade. News release, 2023. URL https://www.example.org/upload\n\n\f/medialibrary/2aa/7eud/2022/a.pdf.\n"
                "Robert Marty. A package. CRAN, 2026. URL https://example.org/package. Version\nused to be recorded at the time.\nNASA Earthdata. A satellite recovers. Data alert, resolved\n20 August 2022, 2022.\n")
        text = ("T\n\nAbstract\nWe study it.\n\n1 Introduction\nSee (Environmental Finance, 2021; European Bank for Reconstruction and Development, 2023; Marty, 2026). "
                "It was safe (NASA Earthdata, 2022).\n\n")
        ck = self.pdf(text + refs)
        self.assertClean(ck, "REF-UNCITED")
        self.assertClean(ck, "REF-MISSING", severities=("FAIL",))
        self.assertFinds(self.pdf(text.replace("NASA Earthdata, 2022", "ESA Copernicus, 2022") + refs), "REF-MISSING", "FAIL", "Copernicus", count=1)

    def test_citation_across_a_page_break(self):
        ck = self.pdf("T\n\nAbstract\nWe study it.\n\n1 Introduction\nSmith (2019) began. Lights are a standard proxy for activity (Smith, 2019; Lee\n\n1\n\n\fand Foster, 2020). More text.\n\n"
                      "References\nLee, K. and Foster, J. (2020). Local markets. Example Review, 8, 5–40.\nSmith, J. (2019). Trade. Example Review, 9, 1–30.\n")
        self.assertClean(ck, "REF-MISSING", "REF-UNCITED")

    def test_intervals_in_table_cells(self):
        refs = "References\n" + "\n".join(f"[{k}] A. Lee. Wages. Example Review, 201{k}." for k in range(1, 5)) + "\n"
        text = "T\n\nAbstract\nWe study it.\n\n1 Introduction\nSee [1], [2] and [3]. Table 1 has more.\n\nTable 1: Ranges\nrotor radius\n[60, 78]\n[72, 90]\n[78, 109]\n\nmethods\n[3, 4]\n\n"
        self.assertClean(self.pdf(text + refs), "REF-MISSING", "REF-UNCITED")
        self.assertFinds(self.pdf(text.replace("and [3].", "and [3, 9].") + refs), "REF-MISSING", "FAIL", "[9]", count=1)

    def test_running_headers(self):
        entries = [f"Author{chr(97 + k)}, J. (20{10 + k}). A paper. Example Review, 9, 1–30." for k in range(9)]
        refs = "\f".join("TRADE AND WAGES\n" + "\n".join(entries[k:k + 3]) + "\n" for k in (0, 3, 6))
        self.assertEqual(self.pdf(self.HEAD + "\n\nReferences\n" + refs).stats["references"], 9)

    def test_unheaded_introduction(self):
        text = "Trade and Wages\n\nAbstract\nWe study wages.\n\nKeywords: trade; wages\n\n" + FILL * 20 + "\n\n2 Data\n" + FILL + "\n" + self.REFS
        self.assertClean(self.pdf(text, {"abstract_words_max": {"value": 50}}), "LEN-ABSTRACT")

    def test_run_in_abstract(self):
        for text in ("Trade and Wages\n\nAbstract. We study wages in many places over a long time.\n\n1 Introduction\nText.\n",
                     "贸易与工资\n\n摘要：本文研究工资问题以及贸易的影响。\n\n关键词：贸易\n\n一、引言\n正文。\n"):
            with self.subTest(text=text[:10]):
                ck = self.pdf(text, {"abstract_words_max": {"value": 5}, "abstract_chars_max": {"value": 5}}, True)
                self.assertFinds(ck, "LEN-ABSTRACT", "FAIL")
                self.assertClean(ck, "ANON-AUTHOR")

    def test_title_footnote_is_not_abstract(self):
        text = "Trade and Wages\n\nAbstract\nWe study wages.\n\n∗\nWe acknowledge many people and institutions for a great deal of help.\n\n1 Introduction\nText.\n"
        self.assertClean(self.pdf(text, {"abstract_words_max": {"value": 5}}), "LEN-ABSTRACT")

    def test_wrapped_keywords(self):
        text = "Trade and Wages\n\nAbstract\nWe study wages.\nKeywords: import competition, wages, local labor markets, firms,\nplants, exports\n\n1 Introduction\nText.\n"
        ck = self.pdf(text, {"abstract_words_max": {"value": 3}, "keywords_max": {"value": 5}})
        self.assertClean(ck, "LEN-ABSTRACT")
        self.assertFinds(ck, "KW-COUNT", "", "6 keywords")

    def test_table_cells(self):
        cells = "Table 1: Main results\nTreated\n0.41\n(0.02)\nObservations\n412\n38\n" + "Control\n0.12\n0.33\n" * 20 + "\n"
        text = self.HEAD + "Wages rise by 38 percent (Table 1).\n\n" + cells + "2 Data\nText.\n\n" + self.REFS
        ck = self.pdf(text, {"main_text_words_max": {"value": 30}})
        self.assertClean(ck, "LEN-WORDS", "NUM-MISMATCH")

    def test_captions(self):
        text = (self.HEAD + "Magnitudes are reported in the final column of\nTable 2. The estimates are stable. See Tables 1 and 2.\n\nTable 1: Means\n1.2\n\n"
                "Table 1: Means (continued)\n1.3\n\nTable 2: Effects\n1.4\n\n" + self.REFS)
        self.assertClean(self.pdf(text), "EXH-NUMBERING", "EXH-UNREFERENCED")

    def test_unrecognised_captions_are_not_a_zero_count(self):
        ck = self.pdf(self.HEAD + "Table 1 shows means.\n\n" + self.REFS, {"exhibits_max": {"value": 1}})
        self.assertNotIn("≤ 1 main-text exhibits", ck.checked)
        self.assertIn("number of exhibits", " ".join(ck.not_checked))

    def test_unreadable_files_exit_2(self):
        p = self.write("bad.pdf", "%PDF-1.4 not really")
        if shutil.which("pdftotext"):
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()) as err:
                self.assertEqual(preflight.main([str(p)]), 2)
            self.assertIn("could not read", err.getvalue())

    def test_links_and_comments(self):
        p = self.write("l.pdf", "%PDF-1.4\n1 0 obj\n<< /Type /Annot /Subtype /Link /Rect [0 0 1 1] /A << /S /URI /URI (https://github.com/janedoe/w) >> >>\nendobj\n"
                                "2 0 obj\n<< /Type /Annot /Subtype /Text /Rect [0 0 1 1] /Contents (rewrite this) >>\nendobj\n")
        doc = preflight.load_plain(p, self.HEAD + "\n" + self.REFS, "pdf")
        preflight._pdf_objects(p, doc)
        ck = Checker(doc, {}, "t", True, online=False)
        ck.run()
        self.assertFinds(ck, "ANON-URL", "FLAG", "janedoe")
        self.assertFinds(ck, "LEFTOVER-TRACKED", "FAIL", "rewrite this")


class TestUnseenPapers(Reported):
    """False FAILs and silent passes found on 14 arXiv papers no earlier round had used."""
    HEAD, REFS = TestPdfText.HEAD, TestPdfText.REFS

    def test_numbered_list_without_a_heading(self):
        # RevTeX prints no "References" heading; the supplement's own list has one
        entries = [f"[{k}] A. Lee and B. Kim, Local markets, Example Review {k}, 43 (20{10 + k}).\n" for k in range(1, 7)]
        text = ("T\n\nAbstract\nWe study it.\n\n1 Introduction\nSee [1], [2], [3], [4], [5] and [6].\n\n" + "".join(entries)
                + "\n\fSupplemental Material\nMore on [1] and [2].\n\nReferences\n" + "".join(entries[:2]))
        ck = self.pdf(text)
        self.assertClean(ck, "REF-MISSING", "REF-UNCITED")
        self.assertFinds(self.pdf(text.replace("and [6]", "and [9]")), "REF-MISSING", "FAIL", "[9]", count=1)
        # a numbered list in the text is not a bibliography
        steps = "T\n\nAbstract\nWe study it.\n\n1 Introduction\nWe do this:\n\n[1] Collect the data.\n[2] Clean the data.\n[3] Fit the model.\n\n" + FILL
        self.assertFalse(any(preflight.is_refs_h(ln.text) for ln in self.pdf(steps).doc.lines if ln.heading))

    def test_some_key_words(self):
        rules = {"keywords_required": {"value": True}}
        self.assertClean(self.pdf("T\n\nAbstract\nWe study it.\n\nSome key words: Trade; Wages.\n\n1 Introduction\nText.\n", rules), "STMT-MISSING")
        self.assertClean(self.tex("\\noindent\\textit{Some key words}: Trade; Wages.\n\\section{Introduction}\nText.", rules=rules), "STMT-MISSING")
        self.assertFinds(self.pdf("T\n\nAbstract\nWe study it.\n\n1 Introduction\nSome key words matter.\n", rules), "STMT-MISSING", "FAIL")

    def test_heading_partly_in_small_caps(self):
        rules = {"required_statements": {"value": ["data_availability"]}}
        ck = self.pdf(self.HEAD + FILL + "\n\nIX. DATA AVAILABILITY S TATEMENT\nThe package holds the scripts.\n\n" + self.REFS, rules)
        self.assertClean(ck, "STMT-MISSING")
        self.assertEqual(preflight._join_small_caps("TYPE A PERSONALITY AND WAGES"), "TYPE A PERSONALITY AND WAGES")

    def test_multibib(self):
        self.write("refs.bib", "@article{a, author={Smith}, title={Trade}, year=2019}")
        self.write("more.bib", "@article{b, author={Lee}, title={Wages}, year=2020}")
        body = "\\section{Introduction}\nSee \\cite{a} and \\citeSM{b}.\n\\bibliography{refs}\n\\bibliographystyleSM{plain}\n\\bibliographySM{more}"
        ck = self.tex(body, pre="\\usepackage{multibib}\n\\newcites{SM}{References}")
        self.assertClean(ck, "REF-MISSING")
        self.assertNotIn("not found", " ".join(ck.not_checked))
        self.assertFinds(self.tex(body.replace("citeSM{b}", "citeSM{gone}"), pre="\\newcites{SM}{References}"), "REF-MISSING", "FAIL", "gone", count=1)

    def test_bibtex_keys_ignore_case(self):
        self.write("refs.bib", "@misc{emef, author={Smith}, title={Trade}, year=2019}")
        self.assertClean(self.tex("\\section{Introduction}\nSee \\cite{EMEF}.\n\\bibliography{refs}"), "REF-MISSING")
        # \\bibitem keys are matched as written
        ck = self.tex("\\section{Introduction}\nSee \\cite{EMEF}.\n\\begin{thebibliography}{9}\\bibitem{emef} Smith. 2019. Trade.\\end{thebibliography}")
        self.assertFinds(ck, "REF-MISSING", "FAIL", "EMEF")

    def test_possessive_citation(self):
        self.assertClean(self.pdf(self.HEAD + "We revisit Smith’s (2019) question and Lee's (2020) answer.\n\n" + self.REFS), "REF-MISSING")
        self.assertFinds(self.pdf(self.HEAD + "We revisit Autor’s (2013) question.\n\n" + self.REFS), "REF-MISSING", "FAIL", "Autor (2013)")

    def test_entry_after_a_bare_url(self):
        refs = ("References\nBonica, Adam. 2024. Database on money in politics. Technical report.\nURL: https://data.example.edu/dime\n"
                "Callaway, Brantly and Pedro Lee. 2021. “Many\ntime periods.” Example Review 225(2):200–230.\n")
        ck = self.pdf("T\n\nAbstract\nWe study it.\n\n1 Introduction\nSee Bonica (2024). We follow Callaway and Lee (2021).\n\n" + refs)
        self.assertEqual(ck.stats["references"], 2)
        self.assertClean(ck, "REF-MISSING", "REF-UNCITED")

    def test_citation_inside_a_quotation(self):
        # works cited only inside quoted text need no entry of their own (APA 8.32)
        ck = self.pdf(self.HEAD + "Lee (2020) says: “the literature that follows Campbell (1991) does not ask.” Then Autor (2013) did.\n\n" + self.REFS)
        self.assertFinds(ck, "REF-MISSING", "FLAG", "Campbell", count=1)
        self.assertFinds(ck, "REF-MISSING", "FAIL", "Autor", count=1)

    def test_word_count_at_the_limit(self):
        # a word processor counts "30–40%" and "Roll's" as one word each
        abstract = "Reasons explain 30–40% of daily returns."
        self.assertClean(self.pdf(f"T\n\nAbstract\n{abstract}\n\n1 Introduction\nText.\n", {"abstract_words_max": {"value": 6}}), "LEN-ABSTRACT", severities=("FAIL",))
        self.assertFinds(self.pdf(f"T\n\nAbstract\n{abstract}\n\n1 Introduction\nText.\n", {"abstract_words_max": {"value": 6}}), "LEN-ABSTRACT", "FLAG")
        self.assertFinds(self.pdf(f"T\n\nAbstract\n{abstract}\n\n1 Introduction\nText.\n", {"abstract_words_max": {"value": 5}}), "LEN-ABSTRACT", "FAIL")

    def test_statement_the_venue_takes_in_its_system(self):
        rules = {"required_statements": {"value": ["conflict_of_interest", "author_contributions"],
                                         "note": "competing interests disclosed at submission in the system; CRediT contributions"}}
        ck = self.pdf(self.HEAD + "\n\n" + self.REFS, rules)
        self.assertFinds(ck, "STMT-MISSING", "INFO", "Conflict-of-interest", count=1)
        self.assertFinds(ck, "STMT-MISSING", "FAIL", "Author-contributions", count=1)

    def test_very_long_lines(self):
        # an embedded image, a data dump or a generated table is one line of 100,000 characters
        rules = {"significance_stars": {"value": "prohibited"}, "review_mode": {"value": "double-blind"}}
        for name, unit, size in (("a.md", "a", 60000), ("b.md", "[1, ", 60000), ("c.txt", "0.12*** ", 60000), ("d.txt", "XX ", 60000),
                                 ("e.txt", "1", 60000), ("f.txt", "https://github.com/a/b ", 60000)):
            with self.subTest(unit=unit):
                line = unit * (size // len(unit))
                p = self.write(name, f"# T\n\n## Abstract\n\nWe study it.\n\n## Introduction\n\n{line}\n" if name.endswith("md")
                               else f"T\n\nAbstract\nWe study it.\n\n1 Introduction\n{line}\n")
                start = time.process_time()
                run(p, rules)
                self.assertLess(time.process_time() - start, 4)

    def test_authors_given_through_a_macro(self):
        ck = self.tex("\\section{Introduction}\nText.", pre="\\newcommand{\\paperauthors}{Jane Foster, Bob Lee}\n\\newcommand{\\sys}{Atlas}\n"
                      "\\title{\\sys: Trade and Wages}\n\\author{\\paperauthors}", blind=True)
        self.assertFinds(ck, "ANON-AUTHOR", "FAIL", "Jane Foster")
        self.assertEqual(ck.doc.title, "Atlas: Trade and Wages")


class TestDocxReader(Reported):
    def test_headings_without_heading_styles(self):
        body = para("Trade and Wages", "Title") + "".join(
            para(h, bold=True) + para(t) for h, t in (("Abstract", "We study wages."), ("1. Introduction", FILL * 10), ("References", "Smith, J. (2019). Trade.")))
        rules = {"abstract_words_max": {"value": 5}, "main_text_words_max": {"value": 60}}
        ck = self.docx(body, rules)
        self.assertClean(ck, "LEN-ABSTRACT")
        self.assertFinds(ck, "LEN-WORDS", "FAIL")
        styles = f'<w:styles {W_NS}><w:style w:styleId="Heading1"><w:name w:val="heading 1"/></w:style>' \
                 '<w:style w:styleId="Sec"><w:name w:val="Journal Section"/><w:basedOn w:val="Heading1"/></w:style></w:styles>'
        ck = self.docx(para("T", "Title") + para("Abstract", "Sec") + para("Short.") + para("Our Setting", "Sec") + para(FILL * 10), rules,
                       word__styles=styles)
        self.assertClean(ck, "LEN-ABSTRACT")
        self.assertFinds(ck, "LEN-WORDS", "FAIL")

    def test_notes_headers_and_content_controls(self):
        note = '<w:footnote w:id="2"><w:p><w:r><w:t>See Krugman (1991). TODO check. We thank Jane Doe.</w:t></w:r></w:p></w:footnote>'
        body = self.DOCX_HEAD + f"<w:sdt><w:sdtContent>{para('TODO in a control.')}</w:sdtContent></w:sdt>" + self.DOCX_REFS
        ck = self.docx(body, blind=True, word__footnotes=f"<w:footnotes {W_NS}>{note}</w:footnotes>",
                       word__header1=f"<w:hdr {W_NS}>{para('Doe jane@mit.edu')}</w:hdr>")
        self.assertFinds(ck, "REF-MISSING", "FAIL", "Krugman")
        self.assertFinds(ck, "ANON-ACK", "FAIL")
        self.assertFinds(ck, "ANON-AUTHOR", "FAIL")
        self.assertFinds(ck, "LEFTOVER-MARKER", "FAIL", count=2)

    def test_moves_and_formatting_changes(self):
        body = self.DOCX_HEAD + '<w:p><w:moveFrom w:id="1"><w:r><w:t>Moved once.</w:t></w:r></w:moveFrom></w:p>' \
            '<w:p><w:moveTo w:id="2"><w:r><w:t>Moved once.</w:t></w:r></w:moveTo></w:p>'
        ck = self.docx(body)
        self.assertFinds(ck, "LEFTOVER-TRACKED", "FAIL")
        self.assertEqual(sum(ln.text == "Moved once." for ln in ck.doc.lines), 1)
        ck = self.docx(self.DOCX_HEAD + "<w:p><w:r><w:rPr><w:rPrChange w:id='1'><w:rPr/></w:rPrChange></w:rPr><w:t>Text</w:t></w:r></w:p>")
        self.assertFinds(ck, "LEFTOVER-TRACKED", "FLAG")

    def test_breaks_and_text_boxes(self):
        body = self.DOCX_HEAD + "<w:p><w:r><w:t>as shown by</w:t><w:br/><w:t>Rajan (2005)</w:t></w:r></w:p>" + self.DOCX_REFS
        self.assertFinds(self.docx(body), "REF-MISSING", "FAIL", "Rajan")
        mc = 'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"'
        box = f"<w:txbxContent>{para('Figure 1: A map')}</w:txbxContent>"
        body = self.DOCX_HEAD + f"<w:p><w:r><w:t>Anchor text.</w:t></w:r><w:r><mc:AlternateContent {mc}><mc:Choice>{box}</mc:Choice>" \
            f"<mc:Fallback>{box}</mc:Fallback></mc:AlternateContent></w:r></w:p>"
        texts = [ln.text for ln in self.docx(body).doc.lines]
        self.assertEqual((texts.count("Figure 1: A map"), texts.count("Anchor text.")), (1, 1))

    def test_link_targets(self):
        body = self.DOCX_HEAD + '<w:p><w:r><w:t xml:space="preserve">Our code is available </w:t></w:r><w:hyperlink r:id="rId9"><w:r><w:t>here</w:t></w:r></w:hyperlink></w:p>'
        rels = '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId9" Type="hyperlink" ' \
               'Target="https://github.com/janedoe/wages" TargetMode="External"/></Relationships>'
        p = self.tmp / "l.docx"
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("word/document.xml", f"<w:document {W_NS} {R_NS}><w:body>{body}</w:body></w:document>")
            z.writestr("word/_rels/document.xml.rels", rels)
        self.assertFinds(run(p, {}, True), "ANON-URL", "FAIL")

    def test_superscript_citations(self):
        sup = lambda n: f'<w:p><w:r><w:t>A claim.</w:t></w:r><w:r><w:rPr><w:vertAlign w:val="superscript"/></w:rPr><w:t>{n}</w:t></w:r></w:p>'
        refs = "".join(para(f"{k}. Author{k} J. Trade. 20{10 + k}.") for k in range(1, 5))
        body = para("T", "Title") + para("Introduction", "Heading1") + sup("1,2") + sup("3") + para("References", "Heading1") + refs
        self.assertFinds(self.docx(body), "REF-UNCITED", "FLAG", "[4]", count=1)

    def test_exhibits_after_the_references(self):
        rules = {"exhibits_max": {"value": 2}}
        caps = "".join(para(f"TABLE {k}", "Caption") for k in range(1, 4))
        ck = self.docx(self.DOCX_HEAD + self.DOCX_REFS + para("Tables", "Heading1") + caps, rules)
        self.assertFinds(ck, "LEN-EXHIBITS", "FAIL")
        ck = self.docx(self.DOCX_HEAD + self.DOCX_REFS + para("Appendix", "Heading1") + caps, rules)
        self.assertClean(ck, "LEN-EXHIBITS")

    def test_table_in_the_introduction_is_evidence(self):
        table = f"<w:tbl><w:tr><w:tc>{para('Treated')}</w:tc><w:tc>{para('4.35')}</w:tc><w:tc>{para('0.77')}</w:tc></w:tr></w:tbl>"
        ck = self.docx(self.DOCX_HEAD + para("Wages rise by 4.35 percent.") + table + self.DOCX_REFS)
        self.assertClean(ck, "NUM-MISMATCH")


class TestRulesAndReport(Reported):
    def test_partial_venue_names_are_refused(self):
        db = {"A": {"venue": "American Economic Review: Insights", "aliases": ["American Economic Review: Insights", "aer-insights"]},
              "B": {"venue": "管理科学学报 (JMSC)", "aliases": ["管理科学学报 (JMSC)"]}}
        for name in ("AER", "American Economic Review", "管理科学"):
            with self.subTest(name=name):
                self.assertIsNone(resolve_venue(db, name))
        self.assertEqual(preflight.similar_venues(db, "American Economic Review"), ["American Economic Review: Insights"])
        self.assertEqual(resolve_venue(db, "管理科学学报")[0], "B")

    def test_soft_and_track_limits_flag(self):
        for extra in ({"soft": True}, {"note": "Short Paper track only"}):
            rules = {"exhibits_max": {"value": 1, **extra}, "total_words_max": {"value": 20, **extra}}
            ck = self.md("\n\n**Table 1: A**\n\n**Table 2: B**\n\nSee Tables 1 and 2." + FILL, rules=rules)
            with self.subTest(extra=extra):
                self.assertFinds(ck, "LEN-EXHIBITS", "FLAG")
                self.assertFinds(ck, "LEN-WORDS", "FLAG")
        ck = self.pdf(TestPdfText.HEAD + FILL + "\n\f" + FILL + "\n\n" + TestPdfText.REFS, {"main_text_pages_max": {"value": 1, "soft": True}})
        self.assertFinds(ck, "LEN-PAGES", "FLAG")

    def test_rules_that_are_not_applied_are_named(self):
        ck = self.md(rules={"abstract_words_max": {"value": None}, "keywords_max": 5, "novel_rule": {"value": 3}})
        note = " ".join(ck.not_checked)
        for key in ("abstract_words_max", "keywords_max", "novel_rule"):
            self.assertIn(key, note)

    def test_tab_abbreviation(self):
        self.assertClean(self.md("See Tab. 1.\n\n**Table 1: A**\n\n| a | 1 |\n|---|---|\n| b | 2 |\n"), "EXH-UNREFERENCED")

    def test_compare_tells_findings_apart(self):
        first = self.md("Tirole (2001) and Shleifer (1997) disagree. TODO one.\n\nTODO two.")
        prev = {"verdict": "NO-GO", "findings": [f.__dict__ for f in first.findings]}
        second = self.md("Zingales (2015) and Shleifer (1997) disagree. TODO two.")
        d = preflight.compare(prev, second.findings)
        got = {k: sorted(f["check"] for f in d[k]) for k in ("resolved", "still_open", "new")}
        self.assertEqual(got, {"resolved": ["LEFTOVER-MARKER", "REF-MISSING"], "still_open": ["LEFTOVER-MARKER", "REF-MISSING"],
                               "new": ["REF-MISSING"]})

    def test_bad_inputs_exit_2(self):
        paper = str(self.write("paper.md", CLEAN_MD))
        bad, lst = str(self.write("bad.json", "{oops")), str(self.write("list.json", "[]"))
        for args in (["--rules-block", bad], ["--rules-block", str(self.tmp / "none.json")], ["--rules-block", lst],
                     ["--rules", str(self.tmp / "none.json")], ["--compare", lst]):
            with self.subTest(args=args[0]), redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()) as err:
                self.assertEqual(preflight.main([paper] + args), 2)
                self.assertEqual(len(err.getvalue().strip().splitlines()), 1)


def apply_manifest(clean: str, manifest: dict) -> str:
    text = clean
    for d in manifest["defects"]:
        if text.count(d["find"]) != 1:
            raise AssertionError(f"{manifest['id']} {d['id']}: find occurs {text.count(d['find'])} times")
        text = text.replace(d["find"], d["replace"])
    return text


class TestBenchmarkFixtures(unittest.TestCase):
    """Clean copy: no FAIL. Seeded copy: every mechanical defect caught."""

    def fixtures(self):
        return sorted(p for p in FIXTURES.iterdir() if (p / "defects.json").exists()) if FIXTURES.exists() else []

    def test_fixtures_present(self):
        self.assertGreaterEqual(len(self.fixtures()), 6)

    def test_clean_and_seeded(self):
        db = preflight.load_rules_db(None)
        for fx in self.fixtures():
            manifest = json.loads((fx / "defects.json").read_text(encoding="utf-8"))
            src = next(p for p in fx.iterdir() if p.name.startswith("manuscript."))
            hit = resolve_venue(db, manifest["pack"]) or resolve_venue(db, manifest["venue"])
            rules = hit[1]["rules"] if hit else {}
            with self.subTest(fixture=fx.name):
                self.assertIsNotNone(hit, f"{fx.name}: no compiled rules for {manifest['pack']}")
                clean = run(src, rules)
                fails = [f"{f.check}: {f.message}" for f in clean.findings if f.severity == "FAIL"]
                self.assertEqual(fails, [], f"{fx.name}: clean copy raises FAIL")
                tmp = Path(tempfile.mkdtemp())
                try:
                    seeded_path = tmp / src.name
                    seeded_path.write_text(apply_manifest(src.read_text(encoding="utf-8"), manifest), encoding="utf-8")
                    seeded = run(seeded_path, rules)
                finally:
                    shutil.rmtree(tmp)
                base = {(f.check, f.statement, f.message) for f in clean.findings}
                new = [f for f in seeded.findings if (f.check, f.statement, f.message) not in base
                       and f.severity in {"FAIL", "FLAG"}]
                for d in manifest["defects"]:
                    if d["kind"] != "mechanical" or d.get("preflight") == "known-miss":
                        continue  # known misses are reported in the benchmark RESULTS, not hidden
                    caught = [f for f in new if f.check == d["check"]
                              and (not d.get("statement") or f.statement == d["statement"])]
                    self.assertTrue(caught, f"{fx.name} {d['id']} {d['check']} not caught: {d['description']}")


if __name__ == "__main__":
    unittest.main()
