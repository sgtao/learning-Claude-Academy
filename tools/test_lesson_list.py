#!/usr/bin/env python3
"""コース表紙（courses/*/*/00_course-overview/README.md）の一覧の見出しと紹介文の検査。"""
import csv
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import common
import page_readme

ROOT = Path(__file__).resolve().parent.parent
HEAD = "## レッスン一覧\nClaude Academy の該当レッスンです。\n\n"
ITEM = "- 1 : [L01 題（slug）](https://academy.claude.com/ja/courses/x)\n"
TAIL = "\n-----\n[toTop](#totoppage)\n## 概要\n入力の見出しによる区切りです。\n"
PAGE = ROOT / "courses" / "c1_x" / "01_x" / "00_course-overview"


class NormalizeTests(unittest.TestCase):
    def check(self, before):
        got = page_readme.normalize_lesson_list(before + ITEM + TAIL, PAGE)
        self.assertEqual(got, HEAD + ITEM + TAIL)          # 項目の行と、ほかの節は変えない
        self.assertEqual(page_readme.normalize_lesson_list(got, PAGE), got)   # 2 回かけても同じ

    def test_old_intro(self):
        self.check("## セクション\n入力の見出しによる区切りです。\n\n")

    def test_old_intro_with_count(self):
        self.check("## セクション\n入力の見出しによる区切りです（原本の `## Lnn` の65レッスン）。\n\n")

    def test_no_intro(self):
        self.check("## セクション\n")

    def test_keeps_unknown_lines(self):
        # 見出しの下で消すのは、道具が書く紹介文と空行だけ（ひな形の印、別の書き方の一覧、小見出しは残す）
        for body in ("{{sections}}\n", "1. L01\n", "  - 1 : L01\n", "### 前半\n本文\n"):
            got = page_readme.normalize_lesson_list("## セクション \n" + body + TAIL, PAGE)
            self.assertEqual(got, HEAD + body + TAIL)

    def test_other_pages_untouched(self):
        t = "## セクション\n分割なし\n"
        for p in (PAGE.parent / "01_lesson", ROOT / "steps" / "s1_x" / "00_course-overview"):
            self.assertEqual(page_readme.normalize_lesson_list(t, p), t)

    def test_checker_view(self):
        self.assertIn("## セクション\n", common.checker_view_text(HEAD + ITEM))
        broken = "## レッスン一覧\n別の文\n"                  # 決めた形でなければ戻さない（検査で落ちる）
        self.assertEqual(common.checker_view_text(broken), broken)


class LessonLinkTests(unittest.TestCase):
    COVER = ROOT / "courses" / "c1_x" / "02_x" / "00_course-overview"     # c1-02
    BASE = "https://academy.claude.com/ja/courses/claude-code-101"
    WANT = "- 1 : [L01 題（括弧）（what-is-claude-code）](" + BASE + "/what-is-claude-code)\n"

    def fix(self, body, page=None):
        return page_readme.normalize_lesson_links(HEAD + body + TAIL, page or self.COVER)

    def test_course_url_and_no_link(self):
        for item in ("- 1 : [L01 題（括弧）（what-is-claude-code）](" + self.BASE + ")\n",
                     "- 1 : L01 題（括弧）（what-is-claude-code）\n", self.WANT):
            self.assertEqual(self.fix(item), HEAD + self.WANT + TAIL)

    def test_untouched(self):
        for body in ("- 1 : L01 題（no-such-slug）\n", "- 1 : 題だけ\n", "{{sections}}\n"):
            self.assertEqual(self.fix(body), HEAD + body + TAIL)
        outside = HEAD + TAIL + "- 1 : L01 題（what-is-claude-code）\n"      # 一覧の外の行は変えない
        self.assertEqual(page_readme.normalize_lesson_links(outside, self.COVER), outside)
        item = "- 1 : L01 題（what-is-claude-code）\n"
        self.assertEqual(self.fix(item, self.COVER.parent / "01_lesson"), HEAD + item + TAIL)


class UpdateCoverTests(unittest.TestCase):
    def test_update_cover_applies(self):
        r = [x for x in common.read_ledger()[1] if x["id"] == "c1-02"][0]
        with tempfile.TemporaryDirectory() as d:
            page = Path(d) / "courses" / "c1_x" / "02_x" / "00_course-overview"
            shutil.copytree(ROOT / r["page_dir"], page)
            f = page / "README.md"
            f.write_text(f.read_text(encoding="utf-8").replace(HEAD, "## セクション\n入力の見出しによる区切りです。\n\n").replace("/what-is-claude-code)", ")"), encoding="utf-8")
            page_readme.update_cover(r, page)
            self.assertIn("/claude-code-101/what-is-claude-code)", f.read_text(encoding="utf-8"))
            self.assertIn("\n" + HEAD + "- 1 : ", f.read_text(encoding="utf-8"))


class RepositoryTests(unittest.TestCase):
    def test_all_course_covers(self):
        files = subprocess.check_output(["git", "ls-files", "courses/*README.md"], cwd=ROOT, text=True).split()
        covers = [f for f in files if f.endswith("/00_course-overview/README.md")]
        self.assertEqual(len(covers), 27)
        for f in covers:
            s = (ROOT / f).read_text(encoding="utf-8")
            self.assertEqual(s.count("\n" + HEAD + "- 1 : "), 1, f)
            self.assertNotIn("\n## セクション\n", s, f)
        with open(ROOT / "courses" / "lessons.csv", encoding="utf-8") as h:
            rows = list(csv.DictReader(h))
        n = 0
        for f in covers:
            p = f.split("/")
            cid = p[1].split("_")[0] + "-" + p[2].split("_")[0]
            sec = (ROOT / f).read_text(encoding="utf-8").split(HEAD, 1)[1].split("\n-----", 1)[0]
            got = re.findall(r"(?m)^- \d+ : \[.*（([a-z0-9-]+)）\]\(([^)]*)\)$", sec)
            want = [(r["slug"], r["url"]) for r in rows if r["course_id"] == cid]
            self.assertEqual(got, want, f)                  # 件数・順・リンク先が lessons.csv と同じ
            n += len(got)
        self.assertEqual(n, len(rows))
        for f in set(files) - set(covers):
            self.assertNotIn("## レッスン一覧", (ROOT / f).read_text(encoding="utf-8"), f)


if __name__ == "__main__":
    unittest.main()
