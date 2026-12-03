#!/usr/bin/env python3
"""01_source.md の toTop の区切りの検査（標準ライブラリのみ）。

決めていること（2026-12-04）:
  - 01_source.md の「本文の開始の印」（<!-- source-body:start -->）より後ろ（複製の本文）で、
    コードブロックの外の「## 」の見出し（記事のタイトル）の直前と、ファイルの末尾に、
    各ページの表紙と同じ区切り（-----／[toTop](#totoppage)）を置く。「###」以下の見出しには置かない。
  - コードブロック（``` と ~~~）の中には置かない（bash のコメントなどの「#」の行がコードの中にあるため）。
  - 冒頭（印より前）は変えない。
  - 区切りは取り除ける。取り除くと、複製の本文が 1 字も違わない元の形に戻る
    （check_docs は本文のハッシュを manifest と照合する。検査の写しでは取り除いてから渡す）。
  - 何度動かしても増えない。

使い方:  python3 tools/test_source_nav.py
"""
import glob, re, shutil, sys, tempfile, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import source_nav as sn
from common import checker_view_text, find_checker, run_check_docs

ROOT = Path(__file__).resolve().parent.parent
MARK = "<!-- source-body:start -->"
PAIR = "-----\n[toTop](#totoppage)\n"

HEAD = "###### [toTopPage](../README.md)\n###### [toREADME](./README.md)\n# 本文：題\n\n" + MARK + "\n"
BODY = ("\n# 題（連結）\n\n## L01 一つ目\n\n本文。\n\n```bash\n# コード内のコメント\n## コード内の「##」\n```\n\n"
        "### 節（対象外）\n\n詳細。\n\n## L02 二つ目\n\n最後の文。\n")
SAMPLE = HEAD + BODY


def real_sources():
    return sorted(glob.glob(str(ROOT / "courses/*/*/*/01_source.md")) + glob.glob(str(ROOT / "steps/*/*/*/01_source.md")))


class AddAndStripTests(unittest.TestCase):
    def test_pairs_go_before_each_h2_outside_code_and_at_the_end(self):
        t = sn.add_nav(SAMPLE)
        body = t.split(MARK + "\n", 1)[1]
        self.assertEqual(body.count(PAIR), 3)                          # ## L01・## L02・末尾
        self.assertIn(PAIR + "## L01 一つ目", body)
        self.assertIn(PAIR + "## L02 二つ目", body)
        self.assertTrue(body.endswith("最後の文。\n\n" + PAIR))
        self.assertNotIn(PAIR + "### 節", body)                        # ### には置かない
        self.assertIn("```bash\n# コード内のコメント\n## コード内の「##」\n```", body)   # コードの中は 1 字も変えない
        self.assertNotIn(PAIR + "## コード内", body)

    def test_head_is_untouched(self):
        self.assertTrue(sn.add_nav(SAMPLE).startswith(HEAD))

    def test_idempotent_and_reversible(self):
        once = sn.add_nav(SAMPLE)
        self.assertEqual(sn.add_nav(once), once)
        self.assertEqual(sn.strip_nav(once), SAMPLE)
        self.assertEqual(sn.strip_nav(SAMPLE), SAMPLE)                 # 無いものを取り除いても変わらない

    def test_body_without_h2_gets_only_the_end_pair(self):
        flat = HEAD + "\n# 題\n\n文だけ。\n"
        t = sn.add_nav(flat)
        self.assertEqual(t, flat + "\n" + PAIR)
        self.assertEqual(sn.strip_nav(t), flat)

    def test_no_marker_is_an_error(self):
        with self.assertRaises(ValueError):
            sn.add_nav("# 印が無い\n\n## 見出し\n")

    def test_existing_pairs_in_the_head_are_not_counted_or_removed(self):
        head = HEAD.replace("# 本文：題\n", "# 本文：題\n\n## セクション目次\n- 1 : [L01](#l01)\n\n" + PAIR)
        t = sn.add_nav(head + BODY)
        self.assertTrue(t.startswith(head))
        self.assertEqual(sn.strip_nav(t), head + BODY)


class ProblemTests(unittest.TestCase):
    """検査が、わざと壊した入力で不合格になる（空振りしない）。"""

    def setUp(self):
        self.good = sn.add_nav(SAMPLE)

    def test_good_has_no_problems(self):
        self.assertEqual(sn.nav_problems(self.good), [])

    def test_unmodified_sample_fails(self):
        self.assertTrue(sn.nav_problems(SAMPLE))

    def test_missing_pair_before_a_heading_fails(self):
        bad = self.good.replace(PAIR + "## L02", "## L02", 1)
        self.assertTrue(any("L02" in p for p in sn.nav_problems(bad)))

    def test_missing_end_pair_fails(self):
        bad = self.good[: -len("\n" + PAIR)]
        self.assertTrue(any("末尾" in p for p in sn.nav_problems(bad)))

    def test_pair_inside_code_fails(self):
        bad = self.good.replace("# コード内のコメント", PAIR + "# コード内のコメント", 1)
        self.assertTrue(sn.nav_problems(bad))

    def test_pair_before_h3_fails(self):
        bad = self.good.replace("### 節", PAIR + "### 節", 1)
        self.assertTrue(sn.nav_problems(bad))

    def test_duplicate_pair_fails(self):
        bad = self.good.replace(PAIR + "## L01", PAIR + PAIR + "## L01", 1)
        self.assertTrue(sn.nav_problems(bad))

    def test_h2_inside_code_is_never_treated_as_a_heading(self):
        self.assertEqual([h for _, h in sn.h2_lines(SAMPLE.split(MARK + "\n", 1)[1])], ["## L01 一つ目", "## L02 二つ目"])


class CheckerViewTests(unittest.TestCase):
    def test_checker_view_gives_back_the_original_body(self):
        """検査の写しは、区切りを取り除いた形（check_docs が本文のハッシュを照合するため）。"""
        t = sn.add_nav(SAMPLE)
        self.assertEqual(checker_view_text(t).split(MARK + "\n", 1)[1], SAMPLE.split(MARK + "\n", 1)[1])


class RealTreeTests(unittest.TestCase):
    def test_every_real_source_has_the_separators(self):
        files = real_sources()
        self.assertGreaterEqual(len(files), 138)
        bad = {Path(f).relative_to(ROOT).as_posix(): sn.nav_problems(Path(f).read_text(encoding="utf-8")) for f in files}
        bad = {k: v[:2] for k, v in bad.items() if v}
        self.assertEqual(bad, {}, list(bad.items())[:3])

    def test_removing_the_separators_restores_a_body_that_check_docs_accepts(self):
        """見本のページ（コースの表紙、本文に「## 」の無いページ、レッスンのページ）で check_docs が 12 PASS（C-9 の本文のハッシュを含む）。"""
        chk = find_checker()
        pages = [ROOT / "courses/c2_products/06_claude-code-in-action/00_course-overview",
                 ROOT / "steps/s1_basics/01_academy-courses-claude-101/07_working-with-skills",
                 ROOT / "courses/c2_products/06_claude-code-in-action/01_steering-long-sessions"]
        pages = [p for p in pages if (p / ".work/intermediate").is_dir()]
        if not chk or not pages:
            self.skipTest("check_docs か中間ファイルが無い")
        for p in pages:
            self.assertTrue(sn.nav_problems((p / "01_source.md").read_text(encoding="utf-8")) == [], p)
            r = run_check_docs(p, chk)
            self.assertIn("12 PASS / 0 FAIL", r.stdout, (p, r.stdout[-400:]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
