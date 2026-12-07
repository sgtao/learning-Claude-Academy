#!/usr/bin/env python3
"""解説メモを作り直した（assemble.py）あとの、後始末の検査（標準ライブラリのみ）。

assemble.py（ced-craft-explanation-docs）は、表紙の「## 本文」の行を
    - [01_source.md](./01_source.md)：入力 Markdown の複製（本文は変更していません）
の形で作り、01_source.md には toTop の区切りを置かない。このリポジトリでは、
    - 「## 本文」の行は、原本へのリンクだけ（- [原本（Claude Academy）](URL)。URL は台帳の url）
    - 01_source.md の本文には、toTop の区切りを置く（tools/source_nav.py）
と決めている。page_readme.py <ID>（--all）が、作り直したあとにこの 2 つを元の形に戻す。

使い方:  python3 tools/test_regen.py
"""
import csv, shutil, sys, tempfile, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import page_readme as pr
import source_nav as sn
from common import read_ledger, ROOT

ASSEMBLE_LINE = "- [01_source.md](./01_source.md)：入力 Markdown の複製（本文は変更していません）"


class SourceLinkTests(unittest.TestCase):
    def test_label_follows_the_host(self):
        self.assertEqual(pr.source_link({"url": "https://academy.claude.com/ja/courses/x"}),
                         "[原本（Claude Academy）](https://academy.claude.com/ja/courses/x)")
        self.assertEqual(pr.source_link({"url": "https://claude.ai/learning/roles/sales"}),
                         "[原本（claude.ai）](https://claude.ai/learning/roles/sales)")

    def test_assemble_line_becomes_the_link_only(self):
        r = {"url": "https://academy.claude.com/ja/courses/x"}
        t = f"# 題\n\n## 本文\n{ASSEMBLE_LINE}\n\n-----\n[toTop](#totoppage)\n## 解説メモ\n- [02](./02.md)\n"
        new = pr.normalize_source_link(t, r)
        self.assertIn("## 本文\n- [原本（Claude Academy）](https://academy.claude.com/ja/courses/x)\n\n", new)
        self.assertNotIn("入力 Markdown の複製", new)
        self.assertIn("- [02](./02.md)", new)

    def test_idempotent_and_hand_notes_are_kept(self):
        r = {"url": "https://academy.claude.com/ja/courses/x"}
        done = "## 本文\n- [原本（Claude Academy）](https://academy.claude.com/ja/courses/x)（レッスンごとのリンクは上の一覧）\n"
        self.assertEqual(pr.normalize_source_link(done, r), done)

    def test_other_links_are_not_touched(self):
        r = {"url": "https://academy.claude.com/ja/courses/x"}
        t = "## 解説メモ\n- [01_source.md](./01_source.md)：入力 Markdown の複製（本文は変更していません）\n"
        self.assertEqual(pr.normalize_source_link(t, r), t)             # 「## 本文」の行だけを直す


SECTION_LINES = (
    "## セクション\n入力の見出しによる区切りです。\n\n"
    "- 1 : [L01 サンプリング（sampling）](./01_source.md#l01-sampling)\n"
    "- 2 : [L02 Roots（roots）](./01_source.md#l02-roots)\n")


class SectionLinkTests(unittest.TestCase):
    """scaffold.py が作る表紙のセクション一覧の ./01_source.md#… を、原本の参照 URL に直す（原本は公開しない方針）。"""
    R = {"url": "https://academy.claude.com/ja/courses/x"}

    def test_section_links_point_to_the_source_url(self):
        new = pr.normalize_section_links(f"# 題\n{SECTION_LINES}\n-----\n", self.R)
        self.assertNotIn("01_source.md#", new)
        self.assertIn("- 1 : [L01 サンプリング（sampling）](https://academy.claude.com/ja/courses/x)\n", new)
        self.assertIn("- 2 : [L02 Roots（roots）](https://academy.claude.com/ja/courses/x)\n", new)

    def test_idempotent(self):
        once = pr.normalize_section_links(SECTION_LINES, self.R)
        self.assertEqual(pr.normalize_section_links(once, self.R), once)

    def test_other_links_are_not_touched(self):
        t = ("## 解説メモ\n- [本文の節](./01_source.md#l01)\n- [02](./02_explanation_memo.md#a)\n"
             "## セクション\n分割なし\n")
        self.assertEqual(pr.normalize_section_links(t, self.R), t)        # セクション一覧の行（- 数字 : [..]）だけを直す


class LedgerNewlineTests(unittest.TestCase):
    """ledger.py refresh が台帳を LF のまま書く（CRLF で書くと、中身が同じでも全行が差分になる）。"""

    def test_write_ledger_uses_lf(self):
        import common
        td = tempfile.TemporaryDirectory(); self.addCleanup(td.cleanup)
        old = common.LEDGER
        common.LEDGER = Path(td.name) / "ledger.csv"
        try:
            common.write_ledger([{"id": "x-1", "title": "題名"}, {"id": "x-2", "title": "a,b"}])
            raw = common.LEDGER.read_bytes()
        finally:
            common.LEDGER = old
        self.assertNotIn(b"\r", raw)
        self.assertEqual(raw.count(b"\n"), 3)

    def test_refresh_keeps_the_committed_bytes(self):
        """実物の台帳を読んで書き直しても、バイト列が変わらない（LF のまま）。"""
        import common
        raw = (ROOT / "ledger.csv").read_bytes()
        if b"\r" in raw:
            self.skipTest("手元の台帳が CRLF")
        td = tempfile.TemporaryDirectory(); self.addCleanup(td.cleanup)
        old = common.LEDGER
        try:
            _, rows = read_ledger()
            common.LEDGER = Path(td.name) / "ledger.csv"
            common.write_ledger(rows)
            self.assertEqual(common.LEDGER.read_bytes(), raw)
        finally:
            common.LEDGER = old


class RegenerationTests(unittest.TestCase):
    PAGE = "steps/s1_basics/01_academy-courses-claude-101/07_working-with-skills"

    def setUp(self):
        if not (ROOT / self.PAGE / ".work/intermediate").is_dir():
            self.skipTest("中間ファイルが無い")
        self._td = tempfile.TemporaryDirectory()
        self.page = Path(self._td.name) / "p"
        shutil.copytree(ROOT / self.PAGE, self.page)
        _, rows = read_ledger()
        self.row = next(r for r in rows if r["page_dir"] == self.PAGE)

    def tearDown(self):
        self._td.cleanup()

    def test_update_cover_restores_the_repo_form_after_assemble(self):
        readme = (self.page / "README.md").read_text(encoding="utf-8")
        source = (self.page / "01_source.md").read_text(encoding="utf-8")
        # assemble.py が作り直した直後の形にする
        import re
        broken = re.sub(r"(?m)^- \[原本（[^）]*）\]\([^)]*\)$", ASSEMBLE_LINE, readme, count=1)
        self.assertNotEqual(broken, readme)
        (self.page / "README.md").write_text(broken, encoding="utf-8")
        (self.page / "01_source.md").write_text(sn.strip_nav(source), encoding="utf-8")
        self.assertNotEqual(sn.strip_nav(source), source)
        pr.update_cover(self.row, self.page)
        self.assertEqual((self.page / "README.md").read_text(encoding="utf-8"), readme)
        self.assertEqual((self.page / "01_source.md").read_text(encoding="utf-8"), source)

    def test_update_cover_is_a_no_op_on_a_page_already_in_the_repo_form(self):
        readme = (self.page / "README.md").read_text(encoding="utf-8")
        source = (self.page / "01_source.md").read_text(encoding="utf-8")
        pr.update_cover(self.row, self.page)
        self.assertEqual((self.page / "README.md").read_text(encoding="utf-8"), readme)
        self.assertEqual((self.page / "01_source.md").read_text(encoding="utf-8"), source)


class CourseCoverTests(unittest.TestCase):
    """実物のコース（セクション一覧がある表紙）で、update_cover がセクション一覧のリンクを参照 URL に直す。"""
    PAGE = "courses/c2_products/07_introduction-to-model-context-protocol/00_course-overview"

    def test_update_cover_fixes_section_links_of_a_real_course(self):
        if not (ROOT / self.PAGE / "README.md").is_file():
            self.skipTest("ページが無い")
        td = tempfile.TemporaryDirectory(); self.addCleanup(td.cleanup)
        page = Path(td.name) / self.PAGE          # コース表紙と判定される階層に写す
        shutil.copytree(ROOT / self.PAGE, page, ignore=shutil.ignore_patterns(".work", "00_lessons"))
        _, rows = read_ledger()
        row = next(r for r in rows if r["page_dir"] == self.PAGE)
        readme = (page / "README.md").read_text(encoding="utf-8")
        import re
        broken = re.sub(r"(?m)^(- \d+ : \[[^\]]*\])\([^)]*\)$", r"\1(./01_source.md#x)", readme)
        self.assertNotEqual(broken, readme, "表紙にセクション一覧が無い")
        (page / "README.md").write_text(broken, encoding="utf-8")
        pr.update_cover(row, page)
        self.assertEqual((page / "README.md").read_text(encoding="utf-8"), readme)


if __name__ == "__main__":
    unittest.main(verbosity=2)
