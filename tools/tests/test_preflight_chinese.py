"""`preflight` on Chinese manuscripts: one test for each way it misread them.

Each case is a form that journals, Word or pdftotext really produce, next to the
defect that must still be found in the same form. A rule that only silences a
false finding is worth nothing if it silences the true one too.
"""

from __future__ import annotations

import tempfile
import time
import unittest
import unittest.mock
from pathlib import Path

from . import context  # noqa: F401  (import for the sys.path side effect)

import preflight
from preflight import Checker, load

from .test_preflight import R_NS, W_NS, para, zipfile

BLIND = {"review_mode": {"value": "double-blind"}}
REFS = """## 参考文献

江艇，2022：《因果推断经验研究中的中介效应与调节效应》，《中国工业经济》第5期。

黎文靖、郑曼妮，2016：《实质性创新还是策略性创新？》，《经济研究》第4期。
"""
CITED = "已有研究讨论了产业政策（黎文靖和郑曼妮，2016）与机制检验（江艇，2022）。"


class Chinese(unittest.TestCase):
    def setUp(self):
        self._dir = tempfile.TemporaryDirectory()
        self.addCleanup(self._dir.cleanup)
        self.tmp = Path(self._dir.name)

    def check(self, name: str, text: str, rules=None, blind=False) -> Checker:
        path = self.tmp / name
        path.write_text(text, encoding="utf-8")
        ck = Checker(load(path, None), rules or {}, "test", blind, online=False)
        ck.run()
        return ck

    def md(self, intro: str = "", results: str = "", front: str = "", abstract: str = "本文考察数字化转型对企业创新的影响。", refs: str = REFS,
           rules=None, blind=False, keywords: str = "**关键词**：数字化转型；企业创新；融资约束") -> Checker:
        return self.check("p.md", f"# 数字化转型与企业技术创新\n\n{front}\n\n**摘要**：{abstract}\n\n{keywords}\n\n## 一、引言\n\n{CITED}{intro}\n\n"
                          f"## 二、实证结果\n\n{results}\n\n{refs}", rules, blind)

    def tex(self, body: str, rules=None, blind=False) -> Checker:
        return self.check("p.tex", "\\documentclass{ctexart}\n\\title{数字化转型与企业创新}\n\\begin{document}\n\\maketitle\n" + body + "\n\\end{document}\n", rules, blind)

    def pdf(self, text: str, rules=None, blind=False) -> Checker:
        ck = Checker(preflight.load_plain(self.tmp / "p.pdf", text, "pdf"), rules or {}, "test", blind, online=False)
        ck.run()
        return ck

    def docx(self, body: str, rules=None, blind=False, **parts) -> Checker:
        path = self.tmp / "p.docx"
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("word/document.xml", f"<w:document {W_NS} {R_NS}><w:body>{body}</w:body></w:document>")
            for name, data in parts.items():
                z.writestr(name.replace("__", "/") + ".xml", data)
        ck = Checker(load(path, None), rules or {}, "test", blind, online=False)
        ck.run()
        return ck

    def found(self, ck: Checker, check: str, severities=("FAIL", "FLAG")) -> list[str]:
        return [f.message for f in ck.findings if f.check == check and f.severity in severities]

    def assertFinds(self, ck: Checker, check: str, text: str = "", severity: str = "") -> None:
        hits = self.found(ck, check, (severity,) if severity else ("FAIL", "FLAG"))
        self.assertTrue(any(text in h for h in hits), f"no {severity} {check} '{text}' in {[(f.check, f.severity, f.message[:80]) for f in ck.findings]}")

    def assertQuiet(self, ck: Checker, *checks: str) -> None:
        self.assertEqual([(f.check, f.message) for f in ck.findings if f.severity in {"FAIL", "FLAG"} and (not checks or f.check in checks)], [])


class TestNumbers(Chinese):
    def test_a_number_glued_to_chinese_text_is_read(self):
        table = "表1 基准回归\n\n| 变量 | (1) |\n|---|---|\n| 数字化 | 0.047 |\n\n注：括号内为稳健标准误。表1显示效应为12.7%。"
        for wrong in ("使创新提高了14.1%。", "使创新提高了１４．１％。", "使创新提高 14.1 个百分点。", "使创新提高了14．1%。"):
            with self.subTest(wrong):
                self.assertFinds(self.md(abstract="研究发现，数字化转型" + wrong, results=table), "NUM-MISMATCH")
        self.assertQuiet(self.md(abstract="研究发现，数字化转型使创新提高了12.7%。", results=table), "NUM-MISMATCH")

    def test_labels_levels_and_background_are_no_results(self):
        ck = self.md(intro="系数在1%水平上显著。结构见第2.1节。2020年，全国常住人口约为7.4亿人，占比为52.3%。", results="表1 结果")
        self.assertQuiet(ck, "NUM-MISMATCH")
        self.assertIn("background", " ".join(ck.not_checked))
        self.assertFinds(self.md(intro="本文发现，2020年之后效应提高到7.4%。"), "NUM-MISMATCH", "7.4%")

    def test_only_the_compared_number_is_a_difference(self):
        table = "表1 结果\n\n| 方法 | F1 |\n|---|---|\n| 基线 | 86.1 |\n| 本文 | 91.3 |\n| 消融 | 9.9 |\n\n表1给出结果。"
        ck = self.md(abstract="本文方法的F1值达到81.4%，比基线方法提高5.2个百分点。", results=table)
        self.assertFinds(ck, "NUM-MISMATCH", "81.4%")
        self.assertEqual(len(self.found(ck, "NUM-MISMATCH")), 1)

    def test_the_english_abstract_is_checked_too(self):
        text = "\n\n**Abstract**: We find that innovation rises by {} percent.\n\n**Keywords**: digital; innovation"
        for value, bad in (("12.7", False), ("17.2", True)):
            ck = self.md(abstract="创新提高12.7%。", results="估计值为12.7%。", keywords="**关键词**：数字化转型；企业创新；融资约束" + text.format(value))
            self.assertEqual(bool(self.found(ck, "NUM-MISMATCH")), bad, value)


    def test_a_result_that_looks_like_a_label_a_level_or_background(self):
        for text in ("数字化企业代表35.2%的样本。", "新模式35.2%的收益归企业。", "数字化使创新产出提高到35.2%的水平。"):
            with self.subTest(text):
                self.assertFinds(self.md(abstract=text), "NUM-MISMATCH", "35.2%")
        for text in ("系数在1%、5%的水平上显著。", "置信水平为95%。", "95%的置信区间不含零。"):
            with self.subTest(text):
                self.assertQuiet(self.md(abstract=text), "NUM-MISMATCH")
        self.assertFinds(self.md(intro="2016年试点实施后，绿色专利申请量增长了14.3%。"), "NUM-MISMATCH", "14.3%")
        self.assertQuiet(self.md(intro="2022年，全国互联网使用率达到75.6%。"), "NUM-MISMATCH")

    def test_a_note_in_an_english_introduction_is_read(self):
        text = "# Broadband\n\n## Abstract\n\nWe study firms.\n\n## 1 Introduction\n\nNotes: we find 33.3 percent in rural areas.\n\n## 2 Results\n\nThe effect is 12.7 percent.\n"
        self.assertFinds(self.check("p.md", text), "NUM-MISMATCH", "33.3 percent")


class TestCitations(Chinese):
    def test_the_forms_of_a_citation(self):
        for text in ("李强（2015）", "李强等（2015）", "李强等人（2015）", "（李强 等，2015）", "李强(2015)", "李强（2015，第3页）", "李强的研究（2015）", "（李强，2015）",
                     "（李强,2015）", "（参见李强，2015）", "[李强，2015]", "（江艇，2022；李强，2015）", "与李强（2015）一致"):
            with self.subTest(text):
                self.assertFinds(self.md(intro=text + "。"), "REF-MISSING", "李强 (2015)", "FAIL")

    def test_names_that_end_like_a_country_a_year_or_a_noun(self):
        for name in ("姚先国", "尹开国", "王永年", "李元", "吴卫星", "权小锋", "厉以宁", "季书涵", "逯建"):
            with self.subTest(name):
                self.assertFinds(self.md(intro=name + "（2015）讨论了这一问题。"), "REF-MISSING", name, "FAIL")
                self.assertFinds(self.md(front=name, rules=BLIND, blind=True), "ANON-AUTHOR", name, "FAIL")
        self.assertQuiet(self.md(intro="沿线成员国（2015）、金融业务单元（2016）、第三季度（2017）与人造卫星（2018）的情况不同。"), "REF-MISSING")

    def test_a_known_coauthor_does_not_hide_a_wrong_first_author(self):
        self.assertFinds(self.md(intro="另见(李强, 郑曼妮, 2016)。"), "REF-MISSING", "李强 (2016)", "FAIL")

    def test_a_numbered_list_read_in_part(self):
        rows = [f"[{k}] 张{c}. 企业创新研究[J]. 经济研究, 2021, (1): 1-20." for k, c in enumerate("伟强军勇涛明磊洋艳杰娟超", 1)]
        text = "# 漏洞检测方法研究\n\n**摘要**：本文提出方法。\n\n## 1 引言\n\n已有方法较多[1-12]。\n\n## 参考文献\n\n{}\n"
        ck = self.check("p.md", text.format("\n\n".join(rows[:3] + rows[8:])))
        self.assertEqual(len(self.found(ck, "REF-MISSING", ("FLAG",))), 1)
        self.assertEqual(self.found(ck, "REF-MISSING", ("FAIL",)), [])
        self.assertFinds(self.check("p.md", text.format("\n\n".join(rows[:5] + rows[6:]))), "REF-MISSING", "[6]", "FAIL")

    def test_commas_between_the_authors(self):
        self.assertQuiet(self.md(intro="另见（黎文靖，郑曼妮，2016）与(黎文靖, 郑曼妮, 2016; 江艇, 2022)。"), "REF-MISSING", "REF-UNCITED")
        ck = self.md(intro="另见（江艇，2022，李强，王敏，2015）。")
        self.assertFinds(ck, "REF-MISSING", "李强 (2015)", "FAIL")
        self.assertEqual(len(self.found(ck, "REF-MISSING")), 1)

    def test_words_that_lead_to_a_name(self):
        for text in ("本文结论与江艇（2022）基本一致。", "数据和江艇（2022）相同。", "该做法与黎文靖和郑曼妮（2016）相同。", "参考黎文靖等（2016）的做法。",
                     "学者江艇（2022）指出。", "借鉴江艇（2022，第100页）的思路。"):
            with self.subTest(text):
                self.assertQuiet(self.md(intro=text), "REF-MISSING", "REF-UNCITED")

    def test_events_and_policies_are_no_citations(self):
        ck = self.md(intro="金融危机（2008）与营改增试点（2012）之后，《关于深化改革的意见》（国发〔2015〕5号）发布。首批试点城市（2012年）见附录。样本期（2010—2020年）较长。")
        self.assertQuiet(ck, "REF-MISSING")
        self.assertFinds(self.md(intro="世界银行（2019）公布了数据。"), "REF-MISSING", "世界银行", "FLAG")

    def test_western_authors_in_chinese_text(self):
        refs = REFS + "\nTan, Y., and Z. Zhu, 2022, “The Effect of ESG Rating Events”, Technology in Society, 68, 101906.\n"
        self.assertQuiet(self.md(intro="Tan和Zhu（2022）考察了评级事件（Tan 和 Zhu，2022）。", refs=refs), "REF-MISSING", "REF-UNCITED")
        for text in ("Christensen等（2021）", "Christensen和Serafeim（2021）", "Christensen 等人(2021)", "（Christensen等，2021）", "（Christensen D M和Serafeim G，2021）"):
            with self.subTest(text):
                self.assertFinds(self.md(intro=text + "考察了分歧。"), "REF-MISSING", "Christensen")

    def test_number_ranges(self):
        refs = "## 参考文献\n\n" + "\n\n".join(f"[{k}] 张{c}. 企业创新研究[J]. 经济研究, 2021, (1): 1-20." for k, c in enumerate("伟强军勇涛明", 1))
        for text in ("[3-6]", "[3−6]", "[3~6]", "[3～6]", "[3、4、5、6]", "[3，4，5，6]", "［3－6］", "[3]-[6]", "〔3—6〕"):
            with self.subTest(text):
                body = f"已有方法[1]与综述[2]较多{text}。"
                self.assertQuiet(self.check("p.md", f"# 漏洞检测方法研究\n\n**摘要**：本文提出方法。\n\n## 1 引言\n\n{body}\n\n{refs}\n"), "REF-MISSING", "REF-UNCITED")
        ck = self.check("p.md", f"# 漏洞检测方法研究\n\n**摘要**：本文提出方法。\n\n## 1 引言\n\n方法[1]与综述[2]较多[3～8]。取值区间为[10,20]，维度为[64]。\n\n{refs}\n")
        self.assertEqual(len(self.found(ck, "REF-MISSING")), 2)  # 7 and 8, not 10, 20 or 64

    def test_an_english_entry_with_its_chinese_original(self):
        refs = "## 参考文献\n\nHu, N., & Sang, B. (2020). Interpersonal emotion regulation. Journal of Psychological Science, 43(5), 1227−1234. [胡娜, 桑标. (2020). 人际情绪调节. 心理科学, 43(5), 1227−1234.]\n"
        ck = self.check("p.md", f"# 人际情绪调节研究\n\n**摘要**：本文研究情绪。\n\n## 引言\n\n已有研究(胡娜, 桑标, 2020)和(李强 等, 2015)。\n\n{refs}")
        self.assertFinds(ck, "REF-MISSING", "李强")
        self.assertEqual(len(self.found(ck, "REF-MISSING") + self.found(ck, "REF-UNCITED")), 1)

    def test_bibitem_list_with_typed_citations(self):
        body = "\\section{{引言}}\n张勋（2020）与{}讨论过。\n\\begin{{thebibliography}}{{9}}\n\\bibitem{{z}} 张勋，2020：《金融发展研究》，《经济研究》第3期。\n" \
               "\\bibitem{{l}} 李唐，2019：《数字经济》，《经济研究》第5期。\n\\end{{thebibliography}}"
        for second in ("李唐（2019）", "李唐\\cite{l}"):
            self.assertQuiet(self.tex(body.format(second)), "REF-MISSING", "REF-UNCITED")
            self.assertFinds(self.tex(body.format(second + "、郑强（2015）")), "REF-MISSING", "郑强", "FAIL")


class TestReferenceList(Chinese):
    def entries(self, ck: Checker) -> list:
        return preflight.reference_entries(ck.doc, ck.secs)

    def test_headings_of_the_list(self):
        for heading in ("## 参 考 文 献", "## 主要参考文献", "参考文献", "**参考文献：**", "## 【参考文献】", "## 七、参考文献", "## 参考文献（References）"):
            with self.subTest(heading):
                ck = self.md(intro="另见李强（2015）。", refs=REFS.replace("## 参考文献", heading))
                self.assertFinds(ck, "REF-MISSING", "李强")
                self.assertEqual(len(self.entries(ck)), 2)

    def test_wrapped_entries_in_a_pdf(self):
        text = ("数字金融研究\n\n摘要：本文研究数字金融。\n\n1 引言\n\n张勋等（2019）与王敏（2023）讨论了机制。\n\n参考文献\n\n"
                "［1］张勋，万广华 . 数字经济、普惠金融与包容性增长［J］.\n\n经济研究，2019，\n（8）：71~86.\n［2］王敏，李强 . 数字金融与企业创新的实证检验［J］. 中国工业经济，\n2023，（3）：1~20.\n")
        ck = self.pdf(text)
        self.assertEqual([(r.name, r.year) for r in self.entries(ck)], [("张勋", "2019"), ("王敏", "2023")])
        self.assertQuiet(ck, "REF-MISSING", "REF-UNCITED")

    def test_the_list_ends_at_the_english_abstract(self):
        ck = self.md(refs=REFS + "\n**Digital Transformation**\n\nAbstract: In 2020 this paper studies firms.\n\nKeywords: firms\n")
        self.assertEqual(len(self.entries(ck)), 2)

    def test_line_breaks_inside_one_word_paragraph(self):
        w = "[1] 江艇. 机制检验[J]. 经济研究, 2022, (5): 1-20."
        body = para("数字化转型研究", "Title") + para("摘要", "Heading1") + para("本文研究创新。") + para("一、引言", "Heading1") + para("已有方法[1]与[2]、[2]和[1]。") \
            + para("参考文献", "Heading1") + f"<w:p><w:r><w:t>{w}</w:t><w:br/><w:t>{w.replace('[1]', '[2]').replace('江艇', '张勋')}</w:t></w:r></w:p>"
        self.assertEqual([r.number for r in self.entries(self.docx(body))], [1, 2])


class TestStructure(Chinese):
    LONG = "本文研究金融发展与经济增长的关系。" * 30

    def test_labels_of_the_abstract(self):
        rules = {"abstract_chars_max": {"value": 300}}
        for label in ("**摘　要**：", "**内容提要**：", "［摘要］", "〔摘要〕", "提要：", "## 中文摘要\n\n", "摘　要　"):
            with self.subTest(label):
                ck = self.check("p.md", f"# 金融发展研究\n\n{label}{self.LONG}\n\n关键词：金融\n\n## 引言\n\n正文。\n", rules)
                self.assertFinds(ck, "LEN-ABSTRACT", "480 字")

    def test_abstracts_of_chinese_latex_classes(self):
        rules = {"abstract_chars_max": {"value": 300}}
        for head in ("{\\heiti 摘\\quad 要：}%s", "\\noindent{\\heiti\\zihao{5}摘要}：%s", "\\textbf{内容提要}\\quad %s", "\\begin{cnabstract}%s\\end{cnabstract}", "\\cnabstract{%s}",
                     "\\begin{table*}\n{\\heiti 摘\\quad 要\\quad} %s\n\\end{table*}"):
            with self.subTest(head):
                self.assertFinds(self.tex(head % self.LONG + "\n\n{\\heiti 关键词：}金融\n\n\\section{引言}\n正文。", rules), "LEN-ABSTRACT", "480 字")

    def test_the_word_limit_is_for_the_english_abstract(self):
        rules = {"abstract_words_max": {"value": 100}}
        self.assertQuiet(self.md(abstract=self.LONG, rules=rules), "LEN-ABSTRACT")
        self.assertIn("English abstract", " ".join(self.md(rules=rules).not_checked))
        ck = self.md(keywords="**关键词**：创新\n\n**Abstract**: " + "We study firms in detail. " * 40 + "\n\n**Keywords**: firms", rules=rules)
        self.assertFinds(ck, "LEN-ABSTRACT", "English abstract is 200 words")

    def test_punctuation_that_word_counts(self):
        ck = self.md(abstract="研究，创新。" * 60, rules={"abstract_chars_max": {"value": 300}})
        self.assertFinds(ck, "LEN-ABSTRACT", "with punctuation", "FLAG")

    def test_numbered_headings_typed_as_plain_lines(self):
        text = "数字金融与企业创新\n\n摘要：本文研究创新。\n\n1 引言\n\n创新是增长的源泉。\n\n2 研究方法\n\n2.1 样本选择\n\n平均年龄为23.45岁。\n\n3 结论\n\n本文发现数字金融促进创新。\n"
        ck = self.check("p.txt", text)
        self.assertEqual([ln.text for ln in ck.doc.lines if ln.heading in {1, 2}], ["Abstract", "1 引言", "2 研究方法", "2.1 样本选择", "3 结论"])
        listed = preflight.numbered_headings(["政策建议如下", "1. 加强监管", "2. 完善制度", "3. 扩大试点"])
        self.assertEqual(listed, {})

    def test_words_spread_over_a_pdf_line(self):
        ck = self.pdf("数字金融研究\n\n摘　要：本文研究数字金融。\n\n一、引言\n\n本 文 研 究 数 字 金 融 对 创 新 的 影 响（王 敏 等 ，2023），并 考 察 其 机 制 。\n\n参\n\n考\n\n文\n\n献\n\n"
                      "王敏，2022：《数字金融》，《经济研究》第1期。\n")
        self.assertFinds(ck, "REF-MISSING", "王敏 (2023)")

    def test_a_row_gap_in_mid_sentence(self):
        ck = self.pdf("数字金融研究\n\n摘要：本文研究数字金融。\n\n一、引言\n\n本文考察数字金融对企业创新的影响并且讨论其中可能存在的作用机制问题（江艇，2022；王敏\n\n"
                      "等，2023），这些文献为本文的研究提供了有益的参考和借鉴。\n\n参考文献\n\n江艇，2022：《机制检验》，《经济研究》第1期。\n王敏，2023：《数字金融》，《经济研究》第2期。\n")
        self.assertQuiet(ck, "REF-MISSING", "REF-UNCITED")

    def test_a_broken_text_layer_is_not_passed(self):
        rows = [c for c in "人工智能利用各种优化技术从海量训练样本中学习" * 12]
        page = mock_run("\n".join(rows) + "\f")
        with unittest.mock.patch.object(preflight, "_run_pdf", page), unittest.mock.patch.object(preflight, "_two_column", lambda p: False), \
                unittest.mock.patch.object(preflight.shutil, "which", lambda name: name), self.assertRaisesRegex(preflight.UnreadableFile, "broken"):
            preflight.load_pdf(self.tmp / "p.pdf")

    def test_title_length_in_characters(self):
        rules = {"title_chars_max": {"value": 12}}
        self.assertQuiet(self.md(rules=rules), "LEN-TITLE")
        rules = {"title_chars_max": {"value": 10}}
        self.assertFinds(self.md(rules=rules), "LEN-TITLE", "12 characters")

    def test_keywords(self):
        rules = {"keywords_min": {"value": 3}, "keywords_max": {"value": 5}, "keywords_required": {"value": True}}
        for line in ("关键词：创新；融资；就业 中图分类号：F832 文献标识码：A", "**关键字**：创新 融资 就业", "## 关键词\n\n创新；融资；就业", "［关键词］创新／融资／就业"):
            with self.subTest(line):
                self.assertQuiet(self.md(keywords=line, rules=rules), "KW-COUNT", "STMT-MISSING")


class TestSpeed(Chinese):
    def test_a_long_file_without_blank_lines(self):
        """200 pages read as one paragraph took over a minute: each citation searched all the text before it."""
        row = "数字金融影响企业创新（江艇，2022；李强，2015），表1显示系数显著[3-6]。"
        start = time.perf_counter()
        self.check("p.txt", "数字金融研究\n\n摘要：本文研究数字金融。\n\n1 引言\n\n" + "\n".join([row] * 4000) + "\n")
        self.assertLess(time.perf_counter() - start, 30)


def mock_run(text: str):
    return lambda *args: type("Result", (), {"stdout": text, "stderr": "", "returncode": 0})()


class TestAnonymity(Chinese):
    def test_notes_on_the_author(self):
        for note in ("作者简介：张敏（1985—），男，经济学博士，北京大学经济学院副教授。", "张敏（1985—），男，经济学博士，副教授。", "通讯作者：李强，南开大学经济学院。",
                     "[作者简介]张敏，北京大学经济学院副教授。", "张敏，北京大学光华管理学院，邮政编码：100871。"):
            with self.subTest(note):
                self.assertFinds(self.md(results=note, rules=BLIND, blind=True), "ANON-AUTHOR", "张敏" if "张敏" in note else "李强", "FAIL")
        quiet = "凯恩斯（1883—1946）提出了该理论。作者简介：（略）。通讯作者：匿名。张敏，某企业总经理，接受了访谈。"
        self.assertQuiet(self.md(results=quiet.replace("。", "。\n\n"), rules=BLIND, blind=True), "ANON-AUTHOR")

    def test_title_page_lines_that_name_nobody(self):
        for line in ("初稿", "讨论稿", "（内部讨论稿）", "——来自上市公司的证据", "作者：（略）", "×××", "中图分类号：F832", "投稿日期：2024年3月", "全文字数：18000字"):
            with self.subTest(line):
                self.assertQuiet(self.md(front=line, rules=BLIND, blind=True), "ANON-AUTHOR")
        for line in ("王建国", "张敏　李强", "□张敏", "（南开大学经济学院，天津 300071）"):
            with self.subTest(line):
                self.assertFinds(self.md(front=line, rules=BLIND, blind=True), "ANON-AUTHOR", severity="FAIL")

    def test_english_author_block(self):
        block = "Digital Transformation and Corporate Innovation\n\n{}**Abstract**: This paper studies firms.\n\n**Keywords**: firms"
        kw = "**关键词**：创新\n\n"
        self.assertQuiet(self.md(keywords=kw + block.format(""), rules=BLIND, blind=True), "ANON-AUTHOR")
        self.assertFinds(self.md(keywords=kw + block.format("ZHANG Min, LI Qiang\n\n"), rules=BLIND, blind=True), "ANON-AUTHOR", "ZHANG Min")

    def test_notes_and_author_lines_in_other_forms(self):
        self.assertFinds(self.md(results="李强，男，1980年生，南京大学商学院副教授。", rules=BLIND, blind=True), "ANON-AUTHOR", "李强", "FAIL")
        self.assertQuiet(self.md(results="李强，男，1980年生，农民，家住村东头。", rules=BLIND, blind=True), "ANON-AUTHOR")
        body = "\\begin{center}陈志国$^{1}$，王敏$^{2}$\\end{center}\n\n{\\heiti 摘要：}本文研究合金。\n\n\\section{引言}\n正文。"
        self.assertFinds(self.tex(body, BLIND, True), "ANON-AUTHOR", "陈志国", "FAIL")

    def test_page_header(self):
        body = para("数字化转型与企业技术创新", "Title") + para("摘要", "Heading1") + para("本文研究创新。") + para("一、引言", "Heading1") + para("正文。")
        header = f"<w:hdr {W_NS}>" + para("张敏等：数字化转型与企业技术创新") + "</w:hdr>"
        self.assertFinds(self.docx(body, BLIND, True, word__header1=header), "ANON-AUTHOR", "page header")

    def test_funding_and_thanks(self):
        for text in ("基金资助：国家社会科学基金重大项目（21ZDA001）。", "本文受国家自然科学基金资助。", "本文是教育部项目的阶段性成果。", "作者感谢审稿专家的意见，文责自负。",
                     "［基金项目］中国博士后科学基金(2020M670001)。", "感谢匿名审稿人的宝贵建议。", "受国家自然科学基金面上项目资助，本文作者开展了调查。", "国家自然科学基金资助项目 72172034",
                     "受中央高校基本科研业务费专项资金资助。"):
            with self.subTest(text):
                self.assertFinds(self.md(results=text, rules=BLIND, blind=True), "ANON-ACK", severity="FAIL")
        for text in ("国家自然科学基金资助了大量基础研究。", "受访者表示：“感谢政府的支持，我们才能渡过难关。”", "本文发现获得政府资助的企业创新更多。", "改革取得阶段性成果。", "受省级专项资金资助，企业扩大了研发投入。",
                     "样本为国家社会科学基金项目（2010—2020年）。"):
            with self.subTest(text):
                self.assertQuiet(self.md(results=text, rules=BLIND, blind=True), "ANON-ACK")

    def test_self_citation(self):
        for text in ("笔者（2020）曾指出这一点。", "笔者的前期研究表明如此。", "本课题组先前的研究发现了这一点。", "笔者曾提出该模型（江艇，2022）。", "拙作《金融发展研究》已有论述。"):
            with self.subTest(text):
                self.assertFinds(self.md(results=text, rules=BLIND, blind=True), "ANON-SELFCITE", severity="FAIL")
        for text in ("笔者认为，该结论稳健。", "该作者早期研究了就业问题。", "其他作者（2020）持不同看法。", "统计局课题组（2015）公布了数据。", "作者在以往研究的基础上展开分析。"):
            with self.subTest(text):
                self.assertQuiet(self.md(results=text, rules=BLIND, blind=True), "ANON-SELFCITE")

    def test_generic_user_names(self):
        for name in ("Windows 用户", "lenovo user", "DELL-PC", "DESKTOP-8A2K", "联想", "雨林木风", "张敏", "zhangmin-PC", "LAPTOP-ZHANGMIN"):
            core = f'<cp:coreProperties xmlns:cp="a" xmlns:dc="b"><dc:creator>{name}</dc:creator></cp:coreProperties>'
            with self.subTest(name):
                ck = self.docx(para("数字化转型研究", "Title") + para("摘要", "Heading1") + para("本文研究创新。"), BLIND, True, docProps__core=core)
                self.assertEqual(bool(self.found(ck, "ANON-META")), name == "张敏" or "zhangmin" in name.lower())


class TestExhibits(Chinese):
    TABLE = "\n\n| 变量 | 均值 |\n|---|---|\n| 创新 | 1.2 |\n\n"

    def test_captions_and_ranges(self):
        tables = "".join(f"{cap}{self.TABLE}" for cap in ("表1 描述性统计", "表2描述性统计", "表3　描述性统计"))
        for text in ("表1至表3列示了结果。", "表1、2、3列示了结果。", "表1～3给出结果。", "表1、表2和表3给出结果。"):
            with self.subTest(text):
                self.assertQuiet(self.md(results=text + "\n\n" + tables), "EXH-NUMBERING", "EXH-UNREFERENCED")
        self.assertFinds(self.md(results="表1至表4列示了结果。\n\n" + tables), "EXH-NUMBERING", "Table 4")

    def test_words_that_only_look_like_exhibits(self):
        ck = self.md(results="表1给出结果。课题组发表12篇论文，选出代表5个。这与江艇（2022）表5、张勋（2020）的表7一致。\n\n表1 描述性统计" + self.TABLE)
        self.assertQuiet(ck, "EXH-NUMBERING", "EXH-UNREFERENCED")

    def test_exhibit_numbers_typed_in_latex(self):
        body = "\\section{结果}\n表%d报告了结果。\n\\begin{table}\\caption{基准回归}\\label{tab:a}\\begin{tabular}{lc}a & 1 \\\\ \\end{tabular}\\end{table}"
        self.assertQuiet(self.tex(body % 1), "EXH-NUMBERING", "EXH-UNREFERENCED")
        self.assertFinds(self.tex(body % 5), "EXH-NUMBERING", "Table 5")

    def test_notes_of_regression_tables(self):
        table = "表{0} 回归结果\n\n| 变量 | (1) | (2) |\n|---|---|---|\n| 数字化 | 0.126*** | 0.108*** |\n| | (3.21) | (2.98) |\n| 控制变量 | 是 | 是 |\n\n{1}\n\n"
        head = "表1和表2给出结果。\n\n"
        self.assertFinds(self.md(results=head + table.format(1, "注：***表示在1%水平上显著。")), "EXH-SE-NOTE")
        ck = self.md(results=head + table.format(1, "注：括号内为t统计量，下同。") + table.format(2, "注：同表1。"))
        self.assertQuiet(ck, "EXH-SE-NOTE")


class TestPlaceholders(Chinese):
    def test_true_placeholders(self):
        for text in ("假设得到支持。TODO补充检验", "结果见错误!未找到引用源。", "见错误！书签未定义。", "规模约为XX亿元。", "提高了××%。", "p值为0.xx。", "样本为20xx年。", "见图？？。",
                     "（此处待补充检验）", "（参考文献待查）", "【待确认】", "如此【引用】。", "样本区间：待定", "引用待补。", "（有待补充）", "此处有待补充。", "（请补充数据）", "【导师批注：这里需要改】", "结果见表XX。"):
            with self.subTest(text):
                self.assertFinds(self.md(results=text), "LEFTOVER-MARKER", severity="FAIL")

    def test_words_that_are_no_placeholders(self):
        for text in ("现有研究有待补充和完善。", "采用待定系数法求解。", "来自××大学的访谈。", "订单处于等待确认状态（等待确认）。", "农户待业在家。", "未来研究有待完善。"):
            with self.subTest(text):
                self.assertQuiet(self.md(results=text), "LEFTOVER-MARKER")
        for text in ("（此处插入表1）", "这难道不是问题吗？？", "取值待定，由模型内生决定。"):
            with self.subTest(text):
                self.assertFinds(self.md(results=text), "LEFTOVER-MARKER", severity="FLAG")

    def test_all_placeholders_of_a_paragraph_are_named(self):
        hits = self.found(self.md(results="规模约为XX亿元。" + "本文进一步讨论机制问题。" * 6 + "（检验待补充）"), "LEFTOVER-MARKER")
        self.assertEqual(len(hits), 1)
        self.assertIn("XX亿元", hits[0])
        self.assertIn("待补充", hits[0])


class TestStatements(Chinese):
    def test_wordings(self):
        for name, text in (("data_availability", "## 数据来源与可得性\n\n数据来自公开网站。"), ("data_availability", "**支撑数据**：见期刊网站。"),
                           ("conflict_of_interest", "本文不存在任何利益冲突。"), ("conflict_of_interest", "## 竞争性利益\n\n无。")):
            with self.subTest(text):
                self.assertQuiet(self.md(results=text, rules={"required_statements": {"value": [name]}}), "STMT-MISSING")


if __name__ == "__main__":
    unittest.main()
