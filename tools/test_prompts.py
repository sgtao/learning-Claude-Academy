#!/usr/bin/env python3
"""check_prompts.py の検査。壊した入力が不合格になることを見る。"""
import unittest

import check_prompts as cp

SRC = "料金は扱わない話。\n```python\nclient.messages.create(\n    model=model,\n)\n```\n" + "あ" * 400


def doc(knowledge="あ" * 320 + "\n```python\nclient.messages.create(\n    model=model,\n)\n```",
        example="特定の会計ソフトの設定方法、契約書の読み方", model="Claude Sonnet 5.5", extra=""):
    return ("## システムプロンプト\n~~~~\n# Role\n講師。\n# Input Assets（知識）\n" + knowledge +
            "\n# Mission\n説明する。" + extra + "\n# Constraints\n- 全体が知識に無い（例：" + example +
            "）ときは断る。\n~~~~\n生成したモデル：" + model + "\n")


class PromptTests(unittest.TestCase):
    def bad(self, word, src=SRC, **kw):
        errors = cp.check_text(doc(**kw), src)
        self.assertTrue(any(word in e for e in errors), errors)

    def test_good(self):
        self.assertEqual(cp.check_text(doc(), SRC), [])

    def test_broken_inputs(self):
        self.bad("依存", extra="01_source.md を見る。")
        self.bad("依存", extra="資料を添付して質問してください。")
        self.bad("依存", extra="添付ファイルを読んで答える。")
        self.assertTrue(cp.check_text(doc(example="料金").replace("知識に無い（例：", "知識に無いとき（例："), SRC))
        self.assertTrue(cp.check_text(doc(example="料金").replace("知識に無い（", "知識にない（"), SRC))
        self.assertTrue(cp.check_text(doc(knowledge="短い").replace("\n# ", "\n## "), SRC))     # 見出しの深さが違っても未移行にしない
        self.bad("300 字", knowledge="短い")
        self.bad("上限", knowledge="あ" * 7000)
        self.bad("Haiku", model="Claude Haiku 5.5")
        self.bad("モデルの行", model="")
        self.bad("範囲外の例", example="料金、会計ソフト")
        self.bad("原本に無いコード", knowledge="あ" * 320 + "\n```\nclient.delete()\n```")
        self.bad("括弧", knowledge="あ" * 320 + "\n```\nclient.messages.create(\n    model=model,\n```")

    def test_other_layouts_are_still_checked(self):
        short = doc(knowledge="短い")
        for text in (short.replace("# Input Assets（知識）", "# 知識"), short.replace("# Mission", "# 任務"),
                     short.replace("# Role\n講師。\n", "# Mission\n説明する。\n")):
            self.assertTrue(any("300 字" in e for e in cp.check_text(text, SRC)), text)

    def test_line_and_box_forms(self):
        for head, tail in (("知識：", "順序：x"), ("【Input Assets：知識】\n", "【Mission】")):
            text = "## システムプロンプト\n```\n" + head + "短い\n" + tail + "\n```\n生成したモデル：Claude Sonnet 5.5\n"
            self.assertEqual([e[:7] for e in cp.check_text(text, SRC)], ["知識が 300"], head)

    def test_missing_end_mark(self):
        text = "## システムプロンプト\n```\n【資料の要点】\n短い\n" + "あ" * 400 + "\n```\n生成したモデル：Claude Sonnet 5.5\n"
        self.assertTrue(any("300 字" in e for e in cp.check_text(text, SRC)))

    def test_unmigrated_and_no_source(self):
        self.assertIsNone(cp.check_text("## システムプロンプト\n```\n古い形\n```\n", SRC))
        self.assertEqual(cp.check_text(doc(example="料金"), None), [])    # 原本が無ければ照合しない（main が未確認に数える）


if __name__ == "__main__":
    unittest.main()
