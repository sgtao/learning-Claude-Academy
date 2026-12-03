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
import shutil, sys, tempfile, unittest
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


if __name__ == "__main__":
    unittest.main(verbosity=2)
