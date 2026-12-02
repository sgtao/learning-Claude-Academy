#!/usr/bin/env python3
"""check_overview.py・check_courses_memo.py の検査（v0-0-2 の合格条件 4・5・7。標準ライブラリだけ）。

検査が空振りしないことを、わざと壊した入力で確かめる:
  - 概要ページ：1 コースの行を消す／「既存」の列を空にする／古い文を足す → 不合格
  - モジュール：モジュール名を 1 つ消す → 不合格。仮の名前「レッスン」だけのコースは検査しない
  - 差分の節：節を消す／表を消す → 不合格
  - 実物（courses/README.md と台帳の「完了」のコース）は合格

使い方:  python3 tools/test_checks.py
"""
import json, sys, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_overview as co            # noqa: E402
import check_courses_memo as cm        # noqa: E402

ROOT = HERE.parent
README = ROOT / "courses" / "README.md"


class Overview(unittest.TestCase):
    def setUp(self):
        self.courses = co.catalog_courses(co.CATALOG.read_text(encoding="utf-8"))
        self.text = README.read_text(encoding="utf-8")

    def test_29_courses_in_catalog(self):
        self.assertEqual(len(self.courses), 29)

    def test_real_readme_passes(self):
        self.assertEqual(co.check(self.text, self.courses), [])

    def test_missing_row_fails(self):
        t = "\n".join(l for l in self.text.split("\n") if "c3-14" not in l)
        self.assertTrue(co.check(t, self.courses))

    def test_empty_existing_column_fails(self):
        t = self.text.replace("| step4 の 4-1（トップだけ） |", "|  |")
        self.assertTrue(co.check(t, self.courses))

    def test_stale_sentence_fails(self):
        self.assertTrue(co.check(self.text + "\n今はサブエージェント入門（c2-09）だけがある。\n", self.courses))


class Modules(unittest.TestCase):
    def setUp(self):
        cat = {c["slug"]: c for c in json.load(open(cm.CAT, encoding="utf-8"))["courses"]}
        self.secs = cm.modules(cat["ai-fluency-framework-foundations"])
        self.text = (ROOT / "courses/c3_ai-fluency/13_ai-fluency-framework-foundations/00_course-overview/02_explanation_memo.md").read_text(encoding="utf-8")

    def test_real_memo_passes(self):
        self.assertEqual(cm.check_modules(self.text, self.secs), [])

    def test_dropping_a_module_fails(self):
        t = self.text.replace(self.secs[3], "■")
        self.assertEqual(cm.check_modules(t, self.secs), [self.secs[3]])

    def test_placeholder_only_course_is_skipped(self):
        self.assertEqual(cm.check_modules("", ["レッスン"]), [])


class DiffSection(unittest.TestCase):
    def setUp(self):
        self.readme = (ROOT / "courses/c3_ai-fluency/16_ai-fluency-for-builders/00_course-overview/README.md").read_text(encoding="utf-8")

    def test_real_readme_passes(self):
        self.assertEqual(cm.check_diff(self.readme), [])

    def test_no_section_fails(self):
        self.assertTrue(cm.check_diff(self.readme.replace("## 共通／差分", "## 別の節")))

    def test_no_table_fails(self):
        t = "\n".join(l for l in self.readme.split("\n") if not l.startswith("|"))
        self.assertTrue(cm.check_diff(t))


if __name__ == "__main__":
    unittest.main(verbosity=1)
