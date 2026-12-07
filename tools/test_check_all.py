#!/usr/bin/env python3
"""check_all.py の判定の検査。実物 1 ページは合格し、見出しを消した写しは不合格になる。"""
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from check_all import page_problems
from common import ROOT, read_ledger
from page_status import page_status

GOOD = {"has_dir": True, "has_original": True, "memo": "12 PASS", "lint": 0, "numbers_missing": [], "links_broken": 0}


class CheckAllTests(unittest.TestCase):
    def test_each_item_can_fail(self):
        self.assertEqual(page_problems(GOOD), [])
        for key, value in (("has_original", False), ("memo", "11 PASS／1 FAIL"), ("lint", 2),
                           ("numbers_missing", ["438"]), ("links_broken", 1), ("has_dir", False)):
            self.assertTrue(page_problems({**GOOD, key: value}), key)

    def test_broken_real_page(self):
        row = next(r for r in read_ledger()[1] if r["id"] == "c1-02")
        with tempfile.TemporaryDirectory() as d:
            tree = Path(d) / "tree"                    # 相対リンクが切れないように、木ごと写す
            shutil.copytree(ROOT, tree, ignore=shutil.ignore_patterns(".git", "node_modules", ".vitepress"))
            page = tree / row["page_dir"]
            before = page_problems(page_status(page))
            self.assertEqual(before, [])
            f = page / "02_explanation_memo.md"
            f.write_text(re.sub(r"(?m)^## .*\n", "", f.read_text(encoding="utf-8")), encoding="utf-8")
            after = page_problems(page_status(page))
            self.assertTrue([p for p in after if p.startswith("解説メモ")], after)


if __name__ == "__main__":
    unittest.main()
