#!/usr/bin/env python3
"""LLM 用プロンプト（12）の字数の上限を、このリポジトリでは 2000 字から SYSTEM_PROMPT_LIMIT に緩めた検査（標準ライブラリのみ）。

ced-craft-explanation-docs の check_docs.py は上限を 2000 字に決め打ちしている（スキル側は変えない）。
tools/common.py の find_checker() が、その写しの上限だけを書き換えたものを返す。ここでは次を確かめる。
  - 上限の内側（3000 字）では、字数の不合格が出ない
  - 上限を超える（上限 + 1000 字）と、字数の不合格が出る（わざと壊した入力で落ちる）
  - 写しは、上限の数字の行だけがもとと違う

使い方:  python3 tools/test_prompt_limit.py
"""
import re, shutil, sys, tempfile, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common
from common import ROOT, find_checker, run_check_docs

PAGE = ROOT / "courses/c2_products/07_introduction-to-model-context-protocol/00_course-overview"
MSG = re.compile(r"システムプロンプトが (\d+) 字（上限 (\d+) 字）")


def with_prompt_of(n_extra):
    """c2-07 の 12 のコードブロックに、字数が n_extra だけ増えるように文を足した写しで check_docs を動かす。"""
    td = tempfile.TemporaryDirectory()
    page = Path(td.name) / "p"
    shutil.copytree(PAGE, page, ignore=shutil.ignore_patterns("00_lessons", "00_originals", "docs", "intermediate-old*"))
    # 中間ファイルは、run_check_docs が本物の場所（page/.work/intermediate）を --out-dir で渡す
    f = page / "12_LLM_prompts_as_guide.md"
    t = f.read_text(encoding="utf-8")
    m = re.search(r"(```\n)(.*?)(\n```)", t, re.S)
    pad = "\n- 字数の検査のための足し文です。" * (n_extra // 16) if n_extra else ""
    f.write_text(t[:m.end(2)] + pad + t[m.end(2):], encoding="utf-8")
    r = run_check_docs(page, find_checker())
    td.cleanup()
    return r.stdout + r.stderr


class PromptLimitTests(unittest.TestCase):
    def setUp(self):
        if not (PAGE / ".work/intermediate").is_dir():
            self.skipTest("中間ファイルが無い")

    def test_limit_is_relaxed_in_the_checker_copy(self):
        src = Path(find_checker()).read_text(encoding="utf-8")
        self.assertRegex(src, rf"(?m)^LIMIT_SYSTEM_PROMPT = {common.SYSTEM_PROMPT_LIMIT}$")

    def test_copy_differs_only_in_the_limit_line(self):
        import glob
        orig = sorted(glob.glob(str(Path.home() / ".claude/plugins/cache/ced-skills/ced-skills/*/ced-craft-explanation-docs/scripts/check_docs.py")))[-1]
        a = Path(orig).read_text(encoding="utf-8").splitlines()
        b = Path(find_checker()).read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(a), len(b))
        diff = [(x, y) for x, y in zip(a, b) if x != y]
        self.assertEqual(len(diff), 1)
        self.assertTrue(diff[0][0].startswith("LIMIT_SYSTEM_PROMPT"))

    def test_inside_the_limit_no_length_failure(self):
        """スキルの上限（2000 字）は超え、このリポジトリの上限の内側にある、今の 12 のまま。"""
        t = (PAGE / "12_LLM_prompts_as_guide.md").read_text(encoding="utf-8")
        n = len(re.sub(r"\s+", "", re.search(r"```\n(.*?)\n```", t, re.S).group(1)))
        self.assertTrue(2000 < n <= common.SYSTEM_PROMPT_LIMIT, f"前提：今の 12 は {n} 字")
        out = with_prompt_of(0)
        self.assertIsNone(MSG.search(out), out[-600:])

    def test_over_the_limit_fails(self):
        out = with_prompt_of(common.SYSTEM_PROMPT_LIMIT)       # もと + 上限ぶん → 上限を超える
        m = MSG.search(out)
        self.assertIsNotNone(m, out[-600:])
        self.assertEqual(int(m.group(2)), common.SYSTEM_PROMPT_LIMIT)


if __name__ == "__main__":
    unittest.main(verbosity=2)
