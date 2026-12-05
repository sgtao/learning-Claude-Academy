#!/usr/bin/env python3
"""tools/compare_memo.py（現行の解説メモと作り直した解説メモの機械比較）の検査（標準ライブラリのみ）。

わざと壊した入力（原本に無い数字、原本のコード名の取りこぼし、ファイルの欠け）で、報告に出ることを確かめる。

使い方:  python3 tools/test_compare_memo.py
"""
import subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import compare_memo as cm

SOURCE = ("# 資料\n\n<!-- source-body:start -->\n"
          "## L01 はじめ\n`mcp_server` は 3 つの機能を持つ。`list_roots` を呼ぶと 120 件返る。タイムアウトは 30.5 秒。\n")


def make(root, name, memo, qa="## Q&A\n", source=SOURCE):
    d = Path(root) / name
    d.mkdir(exist_ok=True)
    (d / "01_source.md").write_text(source, encoding="utf-8")
    (d / "02_explanation_memo.md").write_text(memo, encoding="utf-8")
    (d / "11_question_and_answer.md").write_text(qa, encoding="utf-8")
    return d


GOOD = "## 解説\n### L01\n`mcp_server` は 3 つの機能。`list_roots` は 120 件を返し、30.5 秒で切れる。【補足】あり\n"


class CompareTests(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory(); self.addCleanup(self._td.cleanup)
        self.root = self._td.name

    def result(self, cur_memo, new_memo, **kw):
        cur = make(self.root, "cur", cur_memo)
        new = make(self.root, "new", new_memo, **kw)
        return cm.compare(cur, new)

    def memo_of(self, res, side):
        return res["解説メモ"][side]

    def test_good_memo_has_no_extra_numbers_and_all_code_names(self):
        res = self.result(GOOD, GOOD)
        m = self.memo_of(res, "新版")
        self.assertEqual(m["原本に無い数字"], [])
        self.assertEqual((m["コード名"], m["コード名の総数"]), (2, 2))
        self.assertEqual((m["数字"], m["数字の総数"]), (3, 3))

    def test_number_not_in_source_is_reported(self):
        bad = GOOD + "料金は 777 ドルである。\n"
        m = self.memo_of(self.result(GOOD, bad), "新版")
        self.assertIn("777", m["原本に無い数字"])
        self.assertTrue(cm.has_problem(self.result(GOOD, bad)))
        self.assertFalse(cm.has_problem(self.result(GOOD, GOOD)))

    def test_missed_code_name_is_counted(self):
        thin = "## 解説\n`mcp_server` だけを説明する。3 と 120 と 30.5。\n"
        m = self.memo_of(self.result(GOOD, thin), "新版")
        self.assertEqual((m["コード名"], m["コード名の総数"]), (1, 2))

    def test_numbers_inside_the_headings_and_ids_are_not_extra(self):
        memo = "## 解説\n### 1. L01 の説明\n1) `mcp_server` と `list_roots` と 3 と 120 と 30.5\n"
        self.assertEqual(self.memo_of(self.result(GOOD, memo), "新版")["原本に無い数字"], [])

    def test_missing_files_are_zero_not_a_crash(self):
        cur = Path(self.root) / "cur"; cur.mkdir()
        new = make(self.root, "new", GOOD)
        res = cm.compare(cur, new)
        self.assertEqual(self.memo_of(res, "現行")["行"], 0)

    def test_cli_exit_code(self):
        cur = make(self.root, "cur", GOOD)
        ok = make(self.root, "ok", GOOD)
        ng = make(self.root, "ng", GOOD + "777 ドル\n")
        run = lambda a, b: subprocess.run([sys.executable, str(HERE / "compare_memo.py"), str(a), str(b)],
                                          capture_output=True, text=True)
        r_ok, r_ng = run(cur, ok), run(cur, ng)
        self.assertEqual(r_ok.returncode, 0, r_ok.stdout + r_ok.stderr)
        self.assertEqual(r_ng.returncode, 1)
        self.assertIn("777", r_ng.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
