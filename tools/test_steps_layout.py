#!/usr/bin/env python3
"""ステップのフォルダの配置の検査（v0-0-2 追補 R-1。標準ライブラリのみ）。

決めていること（PLAN 10 節・PLAYBOOK「v0-0-2 追補」）:
  - ステップは steps/s<N>_<名前>/ の下にある（0 入口・1 基礎・2 道具・3 職種・4 発展・9 追加）。
    旧い step<N>_<名前>/ が 03_outputs/ の直下に残っていてはいけない。
  - 台帳（ledger.csv）の page_dir は、すべて実在するフォルダを指す。
  - ページ数は、台帳の数で数える（フォルダの数では数えない。node_modules などを含むため）。steps 73・courses 72。
  - （R-2）作業ログ（.work/working-log.md）は、追跡中も手元にも 0 本。.work/intermediate/ は対象外。
  - （R-3）steps/README.md があり、6 ステップの名前・ページ数・完了数が台帳と一致し、各 sN_*/README.md と 00_index.md へのリンクが切れていない。

使い方:  python3 tools/test_steps_layout.py
"""
import csv, re, subprocess, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "ledger.csv"
STEP_DIRS = ["s0_intro", "s1_basics", "s2_tools", "s3_roles", "s4_advanced", "s9_added"]
OLD_STEP_RE = re.compile(r"^step\d+_")


def read_rows(path=LEDGER):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def layout_problems(root, rows):
    """配置の不具合を文字列のリストで返す。空なら合格。root の下だけを見る（テストは一時フォルダでも使う）。"""
    root = Path(root)
    bad = []
    for name in STEP_DIRS:
        if not (root / "steps" / name).is_dir():
            bad.append(f"steps/{name}/ が無い")
    for p in root.iterdir() if root.is_dir() else []:
        if p.is_dir() and OLD_STEP_RE.match(p.name):
            bad.append(f"旧い場所に残っている: {p.name}/")
    for r in rows:
        d = r.get("page_dir", "")
        if not d.startswith("steps/") and not d.startswith("courses/"):
            bad.append(f"{r.get('id')}: page_dir が steps/ の下でない: {d}")
        if not (root / d).is_dir():
            bad.append(f"{r.get('id')}: page_dir のフォルダが無い: {d}")
    return bad


def working_logs(root):
    """ステップ・コースのページの working-log.md（R-2 で無くす）。"""
    root = Path(root)
    return sorted(root.glob("steps/*/*/*/.work/working-log.md")) + sorted(root.glob("courses/*/*/*/.work/working-log.md"))


def tracked_working_logs(root):
    out = subprocess.run(["git", "-C", str(root), "ls-files"], capture_output=True, text=True)
    if out.returncode != 0:
        return None                                   # git が無い・リポジトリでない（テストはそのとき飛ばす）
    return [f for f in out.stdout.split("\n") if f.endswith("/.work/working-log.md") or f == ".work/working-log.md"]


STEP_NUMS = ["0", "1", "2", "3", "4", "9"]
STEP_LINK_RE = re.compile(r"\]\((\./)?(s\d+_[^/)]+)/README\.md\)")


def steps_index_problems(root, rows):
    """R-3：steps/README.md の表（名前・ページ数・完了数）が台帳と一致し、リンクが切れていない。"""
    root = Path(root)
    f = root / "steps" / "README.md"
    if not f.is_file():
        return ["steps/README.md が無い"]
    t = f.read_text(encoding="utf-8")
    bad = []
    for s in STEP_NUMS:
        folder = {"0": "s0_intro", "1": "s1_basics", "2": "s2_tools", "3": "s3_roles", "4": "s4_advanced", "9": "s9_added"}[s]
        pages = [r for r in rows if r.get("step") == s]
        done = [r for r in pages if r.get("status") == "完了"]
        m = re.search(r"^\|\s*\[" + folder + r"\]\([^)]*\)\s*\|[^|]*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", t, re.M)
        if not m:
            bad.append(f"steps/README.md に {folder} の行が無い")
            continue
        if int(m.group(1)) != len(pages):
            bad.append(f"{folder} のページ数 {m.group(1)} が台帳の {len(pages)} と違う")
        if int(m.group(2)) != len(done):
            bad.append(f"{folder} の完了数 {m.group(2)} が台帳の {len(done)} と違う")
        if not (root / "steps" / folder / "README.md").is_file():
            bad.append(f"{folder}/README.md が無い")
    if not (root / "00_index.md").is_file() or "../00_index.md" not in t:
        bad.append("steps/README.md から 00_index.md へのリンクが無い")
    for m in STEP_LINK_RE.finditer(t):
        if not (root / "steps" / m.group(2) / "README.md").is_file():
            bad.append(f"リンク切れ: {m.group(2)}/README.md")
    return bad


def count_pages(rows, prefix):
    return sum(1 for r in rows if r.get("page_dir", "").startswith(prefix))


class StepsLayoutTests(unittest.TestCase):
    rows = read_rows()

    def test_real_layout_has_no_problem(self):
        self.assertEqual(layout_problems(ROOT, self.rows), [])

    def test_step_pages_are_73_and_course_pages_72(self):
        # 台帳の数（ステップ 73・コース 72）。フォルダの数ではない
        self.assertEqual(count_pages(self.rows, "steps/"), 73)
        self.assertEqual(count_pages(self.rows, "courses/"), 72)
        self.assertEqual(len(self.rows), 145)

    def test_steps_index_matches_the_ledger(self):
        """R-3：steps/README.md の数と名前が台帳と一致する（build_index が作る）。"""
        self.assertEqual(steps_index_problems(ROOT, self.rows), [])

    def test_steps_index_catches_a_wrong_count(self):
        """わざと数を変えると不合格になることを確かめる（空振りの検査にしないため）。"""
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            text = (ROOT / "steps" / "README.md").read_text(encoding="utf-8")
            (root / "steps").mkdir()
            (root / "steps" / "README.md").write_text(text.replace("| 15 |", "| 16 |", 1), encoding="utf-8")
            for name in STEP_DIRS:
                (root / "steps" / name).mkdir()
                (root / "steps" / name / "README.md").write_text("x", encoding="utf-8")
            (root / "00_index.md").write_text("x", encoding="utf-8")
            problems = steps_index_problems(root, self.rows)
            self.assertTrue(any("ページ数" in p for p in problems), problems)

    def test_no_working_log_is_left(self):
        """R-2：作業ログが 0 本（手元にも追跡中にも）。削除（git rm）の後に通る。"""
        self.assertEqual([str(p.relative_to(ROOT)) for p in working_logs(ROOT)], [])
        tracked = tracked_working_logs(ROOT)
        if tracked is not None:
            self.assertEqual(tracked, [], "追跡中の working-log.md がある")

    def test_a_working_log_is_found_when_present(self):
        """わざと作業ログを 1 本置いて、見つかることを確かめる（空振りの検査にしないため）。"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "steps/s1_basics/01_g/07_alpha/.work"
            p.mkdir(parents=True)
            (p / "working-log.md").write_text("# log", encoding="utf-8")
            self.assertEqual(len(working_logs(td)), 1)

    def test_old_path_in_ledger_fails(self):
        """わざと旧い page_dir（step1_basics/…）を入れて、不合格になることを確かめる（空振りの検査にしないため）。"""
        rows = [dict(r) for r in self.rows]
        for r in rows:
            if r["page_dir"].startswith("steps/s1_basics/"):
                r["page_dir"] = r["page_dir"].replace("steps/s1_basics/", "step1_basics/", 1)
                break
        self.assertTrue(layout_problems(ROOT, rows), "旧い page_dir を見逃した")

    def test_old_root_folder_fails(self):
        """旧い step1_basics/ が 03_outputs/ の直下にあると不合格になる（一時フォルダで確かめる）。"""
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for name in STEP_DIRS:
                (root / "steps" / name).mkdir(parents=True)
            (root / "step1_basics").mkdir()
            problems = layout_problems(root, [])
            self.assertTrue(any("旧い場所に残っている: step1_basics/" in p for p in problems), problems)

    def test_missing_step_folder_fails(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for name in STEP_DIRS[1:]:
                (root / "steps" / name).mkdir(parents=True)
            problems = layout_problems(root, [])
            self.assertTrue(any("s0_intro" in p for p in problems), problems)


SOURCE_ROW_RE = re.compile(r"\[原本（([^）]*)）\]\(([^)]*)\)")


def source_label_problems(root, rows):
    """表紙の原本リンク（「## 本文」の行と、薄いページの「- 原本:」の行）の文言が、リンク先のサイトと合っているか。
    academy.claude.com は「原本（Claude Academy）」、claude.ai は「原本（claude.ai）」。ほかのサイトは不合格。"""
    labels = {"academy.claude.com": "Claude Academy", "claude.ai": "claude.ai"}
    problems = []
    for r in rows:
        readme = Path(root) / r["page_dir"] / "README.md"
        if not readme.exists():
            continue
        m = SOURCE_ROW_RE.search(readme.read_text(encoding="utf-8"))
        if not m:
            continue                                              # 原本リンクを持たない形のページ（重複・失敗など）は対象外
        label, url = m.groups()
        host = re.sub(r"^https?://([^/]+).*", r"\1", url)
        if labels.get(host) != label:
            problems.append(f"{r['page_dir']}: 文言「{label}」がリンク先 {host} に合わない")
    return problems


class SourceLabelTests(unittest.TestCase):
    def test_real_pages_label_matches_host(self):
        self.assertEqual(source_label_problems(ROOT, read_rows()), [])

    def test_wrong_label_fails(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td) / "p"
            d.mkdir()
            (d / "README.md").write_text("[原本（Claude Academy）](https://claude.ai/learning)：入力 Markdown の複製\n", encoding="utf-8")
            self.assertEqual(len(source_label_problems(td, [{"page_dir": "p"}])), 1)
            (d / "README.md").write_text("[原本（claude.ai）](https://claude.ai/learning)：入力 Markdown の複製\n", encoding="utf-8")
            self.assertEqual(source_label_problems(td, [{"page_dir": "p"}]), [])


BODY_SEC_RE = re.compile(r"^## 本文\n- (.*)$", re.M)
BODY_LINE_OK = re.compile(r"^\[原本（(?:Claude Academy|claude\.ai)）\]\(https://[^)\s]+\)(?:（[^）]*）)?$")


def body_line_problems(root, rows):
    """表紙「## 本文」の行は、原本へのリンクだけ（「：入力 Markdown の複製（本文は変更していません）」は付けない）。
    リンクの後ろに付けてよいのは、全角の括弧の補足だけ。"""
    problems = []
    for r in rows:
        readme = Path(root) / r["page_dir"] / "README.md"
        if not readme.exists():
            continue
        m = BODY_SEC_RE.search(readme.read_text(encoding="utf-8"))
        if m and not BODY_LINE_OK.match(m.group(1)):
            problems.append(f"{r['page_dir']}: 「## 本文」の行がリンクだけでない: {m.group(1)[:60]}")
    return problems


class BodyLineTests(unittest.TestCase):
    def test_real_pages_body_line_is_only_the_link(self):
        self.assertEqual(body_line_problems(ROOT, read_rows()), [])

    def test_suffix_fails_and_link_only_passes(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td) / "p"
            d.mkdir()
            link = "[原本（Claude Academy）](https://academy.claude.com/ja/courses/x)"
            for text, n in ((link + "：入力 Markdown の複製（本文は変更していません）", 1), (link + "：入力 Markdown の複製", 1),
                            (link, 0), (link + "（レッスンごとのリンクは上の一覧）", 0), ("[01_source.md](./01_source.md)", 1)):
                (d / "README.md").write_text(f"## 本文\n- {text}\n\n-----\n", encoding="utf-8")
                self.assertEqual(len(body_line_problems(td, [{"page_dir": "p"}])), n, text)

    def test_checker_view_still_finds_the_link_in_both_forms(self):
        """check_docs（C-11）は「## 本文」に ./01_source.md へのリンクを求める。検査の写しで、そこだけリンク先を戻す。"""
        from common import checker_view_text
        link = "[原本（claude.ai）](https://claude.ai/learning)"
        for tail in ("", "：入力 Markdown の複製（本文は変更していません）", "（レッスンごとのリンクは上の一覧）"):
            t = checker_view_text(f"## 本文\n- {link}{tail}\n\n## 解説メモ\n- [原本（claude.ai）](https://claude.ai/x)\n")
            self.assertIn("## 本文\n- [01_source.md](./01_source.md)", t, tail)
            self.assertIn("[原本（claude.ai）](https://claude.ai/x)", t)       # 「## 本文」以外のリンクは変えない


if __name__ == "__main__":
    unittest.main()
