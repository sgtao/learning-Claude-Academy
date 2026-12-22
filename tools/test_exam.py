#!/usr/bin/env python3
"""模擬テスト（exams/）の検査。正本の questions.md の形と偏り、quiz.html が正本と一致することを確かめる。

使い方:  python3 tools/test_exam.py
"""
import collections, re, unittest

import build_exam as b

MD = (b.EXAMS / "ccao-f" / "questions.md").read_text(encoding="utf-8")


class ExamTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = b.parse(MD)
        cls.qs = cls.data["questions"]

    def test_count_and_domains(self):
        self.assertEqual([q["id"] for q in self.qs], list(range(1, 71)))
        n = collections.Counter(q["domain"] for q in self.qs)
        self.assertEqual([n[i] for i in range(1, 7)], [11, 14, 10, 13, 10, 12])

    def test_answers_are_not_guessable(self):
        a = collections.Counter(q["answer"] for q in self.qs)
        for k in "ABCD":
            self.assertTrue(10 <= a[k] <= 25, a)
        longest = sum(len(q["options"]["ABCD".index(q["answer"])]) == max(map(len, q["options"])) for q in self.qs)
        self.assertLessEqual(longest, 35, "正解がいちばん長い問題が半分を超える")

    def test_answer_length_is_not_a_clue(self):
        # 正解より長い選択肢が 1 つ以下（長さが上位 2 位以内）の問題は、偏りがなければ約半分
        top2 = sum(sum(len(o) > len(q["options"]["ABCD".index(q["answer"])]) for o in q["options"]) < 2 for q in self.qs)
        self.assertLessEqual(top2, 42, "長い選択肢を選べば当たる問題が 6 割を超える")
        self.assertGreaterEqual(top2, 21, "短い選択肢を選べば当たる側に偏っている")

    def test_says_unofficial(self):
        self.assertIn("非公式", self.data["title"])

    def test_every_wrong_option_is_explained(self):
        for q in self.qs:
            named = set(re.findall(r"^- ([A-D])：", q["explain"], re.M))
            self.assertEqual(named, set("ABCD") - {q["answer"]}, q["id"])

    def test_no_private_paths(self):
        for word in ("knowledge", "01_source", "00_references", "/Users/", "作業台"):
            self.assertNotIn(word, MD)

    def test_html_is_up_to_date(self):
        self.assertEqual((b.EXAMS / "ccao-f" / "quiz.html").read_text(encoding="utf-8"), b.render("ccao-f", MD))


class BrokenInputTests(unittest.TestCase):
    """わざと壊した入力で、不合格になること。"""

    def check(self, old, new):
        self.assertIn(old, MD)
        with self.assertRaises(ValueError):
            b.parse(MD.replace(old, new, 1))

    def test_missing_option(self):
        self.check("\n- D. ", "\n- E. ")

    def test_answer_mismatch_between_table_and_explanation(self):
        self.check("### Q1 正解 A（", "### Q1 正解 B（")

    def test_missing_explanation(self):
        self.check("### Q2 正解", "#### Q2 正解")


if __name__ == "__main__":
    unittest.main()
