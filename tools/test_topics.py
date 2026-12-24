#!/usr/bin/env python3
"""講義メモの索引（topics.md と exams/ccao-f/guide_index.md）の検査。

使い方:  python3 tools/test_topics.py
見出しの印（# の後ろ）が、公開用の HTML にあるかは、test_site.py が確かめる。
"""
import copy, re, unittest

import build_topics as t

SKILLS = [f"{d}.{i}" for d, n in enumerate((3, 4, 3, 4, 4, 3), 1) for i in range(1, n + 1)]
MEMOS = sorted([*t.ROOT.glob("courses/**/02_explanation_memo.md"), *t.ROOT.glob("steps/**/02_explanation_memo.md")])
THEME = re.compile(r"(?m)^## テーマ[：:]")


class TopicsTests(unittest.TestCase):
    def test_index_lists_every_memo_and_theme(self):
        md = (t.ROOT / "topics.md").read_text(encoding="utf-8")
        links = re.findall(r"\]\(([^)#]+02_explanation_memo\.md)#([^)]+)\)", md)
        self.assertEqual({p for p, _ in links}, {m.relative_to(t.ROOT).as_posix() for m in MEMOS})
        self.assertEqual(len(links), sum(len(THEME.findall(m.read_text(encoding="utf-8"))) for m in MEMOS))
        self.assertGreaterEqual(len(links), 226)

    def test_guide_index_has_all_skills(self):
        md = (t.ROOT / "exams/ccao-f/guide_index.md").read_text(encoding="utf-8")
        parts = re.split(r"(?m)^### (\d\.\d) ", md)[1:]
        self.assertEqual(parts[::2], SKILLS)
        numbers = []
        for skill, body in zip(parts[::2], parts[1::2]):
            body = body.split("\n## ")[0]
            self.assertTrue("02_explanation_memo.md#" in body or "対応する講義なし" in body, skill)
            line = re.search(r"(?m)^問題：(.+)$", body)
            self.assertTrue(line, skill)
            numbers += [int(x) for x in re.findall(r"Q(\d+)", line.group(1))]
        self.assertEqual(sorted(numbers), list(range(1, 71)))
        self.assertIn("Claude_Certified_Associate", md)

    def test_files_are_up_to_date(self):
        for path, text in t.outputs().items():
            self.assertEqual(path.read_text(encoding="utf-8"), text, path)

    def test_links_point_to_existing_headings(self):
        for path, text in t.outputs().items():
            for href, slug in re.findall(r"\]\(([^)#]+02_explanation_memo\.md)#([^)]+)\)", text):
                memo = (path.parent / href).resolve()
                self.assertIn(slug, t.slugs(memo.read_text(encoding="utf-8")).values(), href)

    def test_a_wrong_theme_name_is_an_error(self):
        conf = copy.deepcopy(t.guide_map())
        conf["skills"]["1.1"]["memos"][0]["theme"] = "ない見出し"
        with self.assertRaises(SystemExit):
            t.guide_index(conf)

    def test_slug_follows_the_site_rule(self):
        self.assertEqual(t.slugify("テーマ：A（B）と C、D"), "テーマ-a-b-と-c、d")
        self.assertEqual(t.slugs("## 同じ\n```\n## 中\n```\n## 同じ\n"), {0: "同し\u3099", 4: "同し\u3099-1"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
