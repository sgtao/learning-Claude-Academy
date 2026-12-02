#!/usr/bin/env python3
"""courses/ の木・ID の形・レッスン原本の見出し・課程の取り込みの検査（v0-0-2-M1。標準ライブラリだけ）。

確かめること:
  1. ID の形：c2-09 は通る。1-1・3-01-02・9-add-072（既存）も通る。c2_09 や 2-9 は通らない
  2. レッスンの種類：kind=lesson だけがレッスン。クイズ・バッジ・complete は数えない
  3. 連結原本の見出し：「## Lnn 題名（slug）」。欠けたら不合格（わざと壊した入力で確かめる）
  4. 取り込み（course_intake）の連結：レッスンの順に見出しが並ぶ
  5. courses/ の木（実物）：あるとき、各コースの 00_lessons の件数と連結原本の見出し数が一致する
  6. memo.py の走査が courses/ の下のページを見つける

使い方:  python3 tools/test_courses.py        （unittest。終了コード 0＝合格）
"""
import sys, unittest, tempfile, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import common                                        # noqa: E402
from course_intake import (course_id_for, lesson_heading, is_lesson_kind,      # noqa: E402
                           build_concat, check_original_headings, LESSON_HEADING_RE,
                           check_course_tree, COURSES_DIR)
import memo                                          # noqa: E402

ROOT = common.ROOT


class IdForm(unittest.TestCase):
    def test_course_id(self):
        self.assertEqual(course_id_for("introduction-to-subagents"), "c2-09")

    def test_common_id_regex(self):
        import re
        rx = re.compile(common.ID_RE)
        for ok in ["| c2-09 |", "| c2-09-01 |", "| 1-1 |", "| 3-01-02 |", "| 9-add-072 |"]:
            self.assertIsNotNone(rx.match(ok), ok)
        for bad in ["| c2_09 |", "| c2-9 |", "| c-09 |", "| c2-09-1 |", "| c2-09-001 |"]:
            self.assertIsNone(rx.match(bad), bad)


class LessonKinds(unittest.TestCase):
    def test_lessons_only(self):
        self.assertTrue(is_lesson_kind({"kind": "lesson", "slug": "what-are-subagents"}))
        for k in [{"kind": "quiz", "slug": "course-quiz"}, {"kind": "badge", "slug": "badge"},
                  {"kind": "badge", "slug": "complete"}, {"kind": "lesson", "slug": "complete"},
                  {"kind": "lesson", "slug": "certificate-of-completion"}]:
            self.assertFalse(is_lesson_kind(k), k)


class Headings(unittest.TestCase):
    def test_heading_form(self):
        h = lesson_heading(1, "what-are-subagents", "サブエージェントとは?")
        self.assertEqual(h, "## L01 サブエージェントとは?（what-are-subagents）")
        self.assertIsNotNone(LESSON_HEADING_RE.match(h))

    def test_concat_order_and_count(self):
        lessons = [{"no": 1, "slug": "a-one", "title": "一", "body": "本文 1"},
                   {"no": 2, "slug": "b-two", "title": "二", "body": "本文 2"}]
        text = build_concat("demo-course", lessons)
        heads = [l for l in text.split("\n") if l.startswith("## ")]
        self.assertEqual(heads, ["## L01 一（a-one）", "## L02 二（b-two）"])
        self.assertEqual(check_original_headings(text, 2), [])

    def test_missing_heading_fails(self):
        # わざと壊した入力：2 レッスンのうち 1 つの見出しを消す → 不合格になること
        broken = "## L01 一（a-one）\n\n本文\n\n本文のみで見出しがない\n"
        errors = check_original_headings(broken, 2)
        self.assertTrue(errors, "見出しの欠けが検出されなかった（検査が空振り）")

    def test_wrong_format_fails(self):
        wrong = "## 1. 一\n\n## L02 二（b-two）\n"
        self.assertTrue(check_original_headings(wrong, 2))


class CourseTree(unittest.TestCase):
    def test_real_tree_if_present(self):
        if not COURSES_DIR.exists():
            self.skipTest("courses/ がまだ無い（M1 の前は、これが普通）")
        errors = check_course_tree(ROOT)
        self.assertEqual(errors, [], "\n".join(errors))

    def test_broken_tree_fails(self):
        # 一時フォルダに、レッスン 2 件・連結原本の見出し 1 件のコースを作り、不合格になること
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            page = root / "courses/c2_products/09_demo/00_course-overview"
            (page / "00_lessons").mkdir(parents=True)
            (page / "00_originals").mkdir(parents=True)
            (page / "00_lessons/01_a.md").write_text("x", encoding="utf-8")
            (page / "00_lessons/02_b.md").write_text("y", encoding="utf-8")
            (page / "00_originals/demo.md").write_text("## L01 一（a）\n\n本文\n", encoding="utf-8")
            (root / "courses/lessons.csv").write_text(
                "course_id,no,slug,title,section,url,status,chars,fetched_on\n"
                "c2-09,1,a,一,s,u,取得済,400,2026-12-02\n"
                "c2-09,2,b,二,s,u,取得済,400,2026-12-02\n", encoding="utf-8")
            errors = check_course_tree(root)
            self.assertTrue(errors, "壊した木が不合格にならなかった（検査が空振り）")


class MemoScan(unittest.TestCase):
    def test_scan_sees_course_pages(self):
        if not COURSES_DIR.exists():
            self.skipTest("courses/ がまだ無い")
        rels = [p["rel"] for p in memo.scan(ROOT)]
        self.assertTrue(any(r.startswith("courses/") for r in rels), "courses/ のページが走査されない")


class CatalogDiff(unittest.TestCase):
    """course_catalog.diff の検査（ネットワークを使わない）。わざと変えた一覧で、差分が出ること。"""
    def setUp(self):
        from course_catalog import diff
        self.diff = diff
        self.prev = {"courses": [{"slug": "a", "lessons": [
            {"slug": "x", "kind": "lesson", "section": "s"}, {"slug": "y", "kind": "lesson", "section": "s"}]},
            {"slug": "gone", "lessons": []}]}

    def test_no_change_no_diff(self):
        d = self.diff(self.prev, self.prev)
        self.assertEqual((d["courses_added"], d["courses_removed"], d["changed"]), ([], [], []))

    def test_added_removed_detected(self):
        new = {"courses": [{"slug": "a", "lessons": [
            {"slug": "x", "kind": "lesson", "section": "s"}, {"slug": "z", "kind": "lesson", "section": "s"}]},
            {"slug": "fresh", "lessons": []}]}
        d = self.diff(self.prev, new)
        self.assertEqual(d["courses_added"], ["fresh"])
        self.assertEqual(d["courses_removed"], ["gone"])
        ch = d["changed"][0]
        self.assertEqual((ch["slug"], ch["added"], ch["removed"]), ("a", ["z"], ["y"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
