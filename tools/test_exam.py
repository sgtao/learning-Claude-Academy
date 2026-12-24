#!/usr/bin/env python3
"""模擬テスト（exams/）の検査。正本の questions.md の書式と偏り、リンク、quiz.html が最新であること、画面の動作を確かめる。

使い方:  python3 tools/test_exam.py      （Node.js 20 以上が要る。npm ci は要らない）
問題の数は決め打ちしない（questions.md を直しても、ここは直さなくてよい）。
"""
import collections, json, re, subprocess, unittest

import build_exam as b
import build_topics as topics

PARSER = b.TOOLS / "exam_parser.cjs"
CONF = json.loads(b.read(b.EXAMS / "sets.json"))
NAMES = [s["dir"] for s in CONF["sets"]]


def node(*args, text=None):
    return subprocess.run(["node", *map(str, args)], input=text, capture_output=True, text=True, encoding="utf-8")


def parse(md):
    r = node("-e", "const p=require(process.argv[1]);process.stdout.write(JSON.stringify(p.parseExam(require('fs').readFileSync(0,'utf-8'))))", PARSER, text=md)
    if r.returncode:
        raise AssertionError(r.stderr)
    return json.loads(r.stdout)


MD = {n: b.read(b.EXAMS / n / "questions.md") for n in NAMES}
EXAM = {n: parse(MD[n]) for n in NAMES}


def pattern(answers):
    """正解の並びに、同じ答えの 4 連続か、短い周期の繰り返し（例：ACBDACBDAC）があれば、その始まりを返す。"""
    for gap in range(1, 7):
        run = 0
        for i in range(gap, len(answers)):
            run = run + 1 if answers[i] == answers[i - gap] else 0
            if run >= (3 if gap == 1 else 6):
                return "Q%d から、%d 問ごとの繰り返し" % (i - run - gap + 2, gap)
    return None


class ExamTests(unittest.TestCase):
    def each(self):
        for n in NAMES:
            with self.subTest(n):
                yield n, EXAM[n], EXAM[n]["questions"]

    def test_no_errors_and_no_warnings(self):
        # 選択肢の数、正解一覧との一致、誤答の解説、題と配分の表の問題数は、パーサが見る
        for _, e, _ in self.each():
            self.assertEqual((e["errors"], e["warnings"]), ([], []))

    def test_every_domain_has_questions(self):
        for _, e, qs in self.each():
            self.assertEqual({str(q["domain"]) for q in qs}, set(e["domains"]))

    def test_answers_are_not_guessable(self):
        for _, _, qs in self.each():
            size = len(qs)
            count = collections.Counter(q["answer"] for q in qs)
            for k in "ABCD":
                self.assertTrue(0.14 * size <= count[k] <= 0.36 * size, count)
            longest = top2 = 0
            for q in qs:
                own = len(q["options"]["ABCD".index(q["answer"])])
                longer = sum(len(o) > own for o in q["options"])
                longest += longer == 0
                top2 += longer < 2
            self.assertLessEqual(longest, size * 0.5, "正解がいちばん長い問題が半分を超える")
            self.assertLessEqual(top2, size * 0.6, "長い選択肢を選べば当たる問題が 6 割を超える")
            self.assertGreaterEqual(top2, size * 0.3, "短い選択肢を選べば当たる側に偏っている")

    def test_answers_have_no_pattern(self):
        for _, _, qs in self.each():
            self.assertIsNone(pattern([q["answer"] for q in qs]))

    def test_says_unofficial(self):
        for _, e, _ in self.each():
            self.assertIn("非公式", e["title"])
            self.assertIn("人による確認はしていません", e["about"])

    def test_every_explanation_has_grounds(self):
        for _, _, qs in self.each():
            self.assertEqual([q["id"] for q in qs if not re.search(r"^根拠：.+$", q["explain"], re.M)], [])

    def test_links_point_to_memo_themes_in_this_repository(self):
        """解説のリンクは、解説メモのテーマ見出しへ（README 行きにしない）。印が公開用の HTML にあるかは test_site.py。"""
        for n, _, qs in self.each():
            found = [(q["id"], h) for q in qs for h in re.findall(r"\]\((?!https:)([^)]+)\)", q["explain"])]
            self.assertGreaterEqual(len({i for i, _ in found}), {"ccar-f": 22, "ccao-f": 50}[n], "解説へのリンクがある問題が減った")
            for i, href in found:
                file, _, slug = href.partition("#")
                path = (b.EXAMS / n / file).resolve()
                self.assertTrue(file.endswith("/02_explanation_memo.md") and path.is_file() and b.ROOT in path.parents, (i, href))
                md = b.read(path)
                ids = topics.slugs(md)
                themes = [ids[x] for x, lv, t in topics.headings(md) if lv == 2 and topics.THEME.match(t)]
                self.assertIn(slug, themes, (i, href))

    def test_reference_lines_have_lecture_memos(self):
        """「参照」の各行は、講義メモ（またはガイドの索引）へのリンクを持つ。合う講義がない行は、ここに名前を書く。"""
        none = {"ccar-f": ["公式試験ガイド", "公式ドキュメント「セッション」", "公式ドキュメント「ツール」"],
                "ccao-f": ["公式ヘルプ「シークレットチャット」", "公式ヘルプ「メモリ」", "Anthropic 利用ポリシー",
                           "Academy「エフォートの選び方」"]}
        for n, names in none.items():
            refs = MD[n].partition("\n## 参照")[2]
            lines = [x for x in refs.split("\n") if x.startswith("- ")]
            without = [x for x in lines if not re.search(r"\]\([^)]*(02_explanation_memo\.md|guide_index\.md)[^)]*\)", x)]
            self.assertEqual(len(without), len(names), without)
            for x, name in zip(without, names):
                self.assertTrue(x.startswith("- " + name), (name, x))
            self.assertNotIn("/README.md)", refs)
            for href in re.findall(r"\]\((?!https:)([^)#]+)(?:#[^)]*)?\)", refs):
                self.assertTrue((b.EXAMS / n / href).is_file(), href)

    def test_counts_in_readme(self):
        top = b.read(b.EXAMS / "README.md")
        for n, _, qs in self.each():
            self.assertIn(f"予想問題 {len(qs)}問", b.read(b.EXAMS / n / "README.md"))
            self.assertRegex(top, rf"\| {len(qs)} \| \[ブラウザで解く\]\(\./quiz\.html\?set={n}\)")

    def test_no_private_paths(self):
        for n, _, _ in self.each():
            for word in ("knowledge フォルダ", "01_source", "00_references", "/Users/", "作業台", "ナレッジ外"):
                self.assertNotIn(word, MD[n])

    def test_html_is_up_to_date(self):
        for path, html in b.outputs().items():
            self.assertEqual(b.read(path), html, path)

    def test_footer_buttons_are_easy_to_tap(self):
        """スマホで下の「次へ」などが押せること：高さ、safe-area、連打の拡大を防ぐ指定、回答後に滑らかにスクロールしない。"""
        html = b.read(b.TOOLS / "exam_template.html")
        self.assertRegex(html, r'<meta name="viewport"[^>]*viewport-fit=cover')
        foot = "".join(re.findall(r"^nav\.foot(?: button)?\{[^}]*\}", html, re.M))
        self.assertIn("env(safe-area-inset-bottom)", foot)
        self.assertGreaterEqual(max([int(x) for x in re.findall(r"min-height:(\d+)px", foot)] or [0]), 48)
        self.assertRegex(html, r"(?m)^button\{[^}]*touch-action:manipulation")
        self.assertNotIn('behavior:"smooth"', html)
        for i in ("prev", "skip", "next"):                       # 下の指を離す処理が、実在するボタンを指していること
            self.assertIn(f'<button id="{i}"', html)
        # 指が触れている間にスクロールすると、iOS はクリックを取り消すので、下の 3 ボタンは指を離した時点で動かす
        self.assertRegex(html, r'(?s)for \(const id of \["prev", "skip", "next"\]\).{0,400}"touchend".{0,400}\$\(id\)\.click\(\)')

    def test_page_behaviour(self):
        r = node(b.TOOLS / "test_exam_page.cjs")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class BrokenInputTests(unittest.TestCase):
    """わざと壊した入力で、誤りか注意が出ること。"""

    def check(self, old, new, kind, word, dropped=None):
        md = MD["ccao-f"]
        self.assertIn(old, md)
        e = parse(md.replace(old, new, 1))
        self.assertTrue(any(word in x["msg"] for x in e[kind]), e[kind])
        if dropped:
            self.assertNotIn(dropped, [q["id"] for q in e["questions"]])
            self.assertEqual(len(e["questions"]), len(EXAM["ccao-f"]["questions"]) - 1, "ほかの問題は残る")

    def test_missing_option(self):
        self.check("\n- D. ", "\n- E. ", "errors", "選択肢", 1)

    def test_answer_mismatch(self):
        self.check("### Q1 正解 A（", "### Q1 正解 B（", "errors", "正解一覧", 1)

    def test_missing_explanation(self):
        self.check("### Q2 正解", "#### Q2 正解", "errors", "解説", 2)

    def test_duplicate_number(self):
        self.check("### Q2（", "### Q1（", "errors", "同じ番号")

    def test_bad_heading(self):
        self.check("### Q3（", "### Q3 ", "errors", "見出し", 3)

    def test_count_in_title_and_table(self):
        self.check("予想問題 70問", "予想問題 71問", "warnings", "題は 71問")
        self.check("| 11問 |", "| 12問 |", "warnings", "配分の表")
        self.check("| 70問 |", "| 71問 |", "warnings", "合計")
        self.check("| Q1〜Q", "| Q2〜Q", "warnings", "Q2〜")

    def test_unexplained_option(self):
        self.check("\n- B：", "\n- ", "warnings", "誤答の解説")

    def test_pattern_is_found(self):
        self.assertIsNotNone(pattern("DB" + "ACBD" * 3))
        self.assertIsNotNone(pattern("ABCCCCD"))
        self.assertIsNone(pattern("ACBDBCCBABDABCADBA"))

    def test_empty_or_same_option(self):
        md = MD["ccao-f"]
        first = re.search(r"\n- C\. (.*)", md)
        self.check(first[0], "\n- C. ", "errors", "選択肢 C が空", 1)
        self.check(first[0], "\n- C.", "errors", "選択肢 C が空", 1)
        self.check(re.search(r"\n- D\. .*", md)[0], first[0].replace("- C.", "- D."), "warnings", "同じ文")

    def test_no_stem(self):
        head = re.search(r"### Q1（.*\n", MD["ccao-f"])[0]
        body = re.search(re.escape(head) + r"([\s\S]*?)\n- A\.", MD["ccao-f"])[1]
        self.check(body, "", "errors", "問題文", 1)

    def test_duplicate_explanation(self):
        self.check("### Q2 正解", "### Q1 正解", "errors", "同じ番号の解説", 2)

    def test_markdown_that_is_not_supported(self):
        # 原因の行を指すこと。ほかの問題は巻きこまない
        n = len(EXAM["ccao-f"]["questions"])
        for text, word in [("```\ncode\n```", "コードの枠"), ("## 状況", "分野1"), ("# 状況", "「# 」"), ("---\n続きの文", "「---」の後")]:
            for at in ("\n- A. ", "\n根拠："):
                if text == "## 状況" and at != "\n- A. ":
                    continue
                md = MD["ccao-f"].replace(at, f"\n{text}\n{at}", 1)
                e = parse(md)
                hit = [x for x in e["errors"] if word in x["msg"]]
                self.assertTrue(hit, (text, at, e["errors"][:3]))
                self.assertIn(text.split("\n")[-1 if "続き" in text else 0], md.split("\n")[hit[0]["line"] - 1])
                self.assertGreaterEqual(len(e["questions"]), n - 1)

    def test_answer_table_is_required(self):
        self.check("## 正解一覧", "## 正解の一覧", "errors", "正解一覧")

    def test_wrong_heading_level_does_not_mix(self):
        e = parse(MD["ccao-f"].replace("### Q2 正解", "#### Q2 正解", 1))
        self.assertEqual(e["questions"][0]["explain"], EXAM["ccao-f"]["questions"][0]["explain"])

    def test_same_result_for_windows_files(self):
        md = MD["ccao-f"]
        for other in ("\ufeff" + md[md.index("# CCAO-F"):], md.replace("\n", "\r\n"), md.replace("- A. ", "- A．")):
            e = parse(other)
            self.assertEqual((e["title"], e["errors"], e["questions"]), (EXAM["ccao-f"]["title"], [], EXAM["ccao-f"]["questions"]))

    def test_table_command_uses_the_headings(self):
        # 正解を変えた直後（表は古い）でも、その問題が表から抜けない
        old = EXAM["ccao-f"]["questions"][1]["answer"]
        new = "A" if old != "A" else "B"
        js = "const p=require(process.argv[1]);console.log(p.answerTable(p.parseExam(require('fs').readFileSync(0,'utf-8'))))"
        r = node("-e", js, PARSER, text=MD["ccao-f"].replace(f"### Q2 正解 {old}", f"### Q2 正解 {new}", 1))
        self.assertIn(f"| 2 | {new} |", r.stdout)

    def test_embedded_text_cannot_break_the_page(self):
        text = "`<!--` と `<script>` と </script>"
        self.assertNotIn("<", b.embed({"md": text}))
        self.assertEqual(json.loads(b.embed({"md": text}))["md"], text)
        self.assertNotIn("<", re.search(r"^const DATA = (.*?);   //", b.render(), re.M)[1])

    def test_empty_file_does_not_crash(self):
        self.assertTrue(parse("")["errors"])


if __name__ == "__main__":
    unittest.main()
