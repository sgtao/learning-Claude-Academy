#!/usr/bin/env python3
"""索引（00_index.md）の更新の検査（標準ライブラリのみ）。

決めていること:
  - build_index.py が書き換えるのは、「## ステップ N：」の節の表だけ。表の外の文章（見出し・注記・フォルダの見方）は、
    手で直してよく、何度 build_index.py を動かしても変わらない（毎回戻されると、手で直した形を保てないため）。
  - 台帳が変わったときだけ、その行の表が変わる。
  - 索引が無いときだけ、ひな形（index_text）から作る。ひな形は、今の索引の形と同じ。
  - ページ内の移動（2026-12-04 追加）：先頭の「toTopPage」（#totoppage の行き先）、冒頭の目次（<!-- toc --> の間）、
    各「## 」の見出しの前の区切り（-----／<a id="…"></a>[toTop](#totoppage)）は、build_index.py が作る。
    見出しの文言を手で直したときは、build_index.py を動かすと目次が追いつく（区切りの id は残る）。

使い方:  python3 tools/test_index.py
"""
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_index as b
from common import read_ledger, INDEX


class IndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.rows = read_ledger()
        cls.text = INDEX.read_text(encoding="utf-8")

    def test_real_index_is_not_rewritten(self):
        """今の索引は、台帳と同じなら 1 字も変わらない（毎回更新されない）。"""
        self.assertEqual(b.update_index(self.text, self.rows), self.text)

    def test_template_equals_the_current_form_and_is_stable(self):
        tpl = b.index_text(self.rows)
        self.assertEqual(tpl, self.text)                              # ひな形は、今の索引の形
        self.assertEqual(b.update_index(tpl, self.rows), tpl)

    def test_course_sections_are_headed_course_and_ordered_c1_to_c4(self):
        """コースの節は「## コース cN_…」で、c1→c2→c3→c4 の順。ステップの節の後ろに並ぶ。"""
        heads = [l for l in self.text.split("\n") if l.startswith("## ")]
        courses = [h for h in heads if h.startswith("## コース ")]
        self.assertEqual([h.split()[2].split("_")[0] for h in courses], ["c1", "c2", "c3", "c4"])
        self.assertFalse([h for h in heads if h.startswith("## 分野 ")])
        last_step = max(i for i, h in enumerate(heads) if h.startswith("## ステップ "))
        self.assertTrue(all(heads.index(h) > last_step for h in courses))
        self.assertEqual(list(b.step_sections(self.rows))[-4:], sorted(k for k in b.step_sections(self.rows) if k.startswith("c")))

    def test_hand_edits_outside_the_tables_survive(self):
        edited = (self.text.replace("# 学習メモ 索引（Claude Academy）", "# 学習メモ 索引（手で直した題）\n\n手書きの補足。")
                  .replace("## note", "## 手書きの節").replace("手で直さない", "表以外は手で直してよい"))
        self.assertNotEqual(edited, self.text)
        once = b.update_index(edited, self.rows)
        self.assertEqual(b.update_index(once, self.rows), once)       # 目次が追いついた後は、何度でも同じ
        for kept in ("手書きの補足。", "## 手書きの節", "表以外は手で直してよい"):
            self.assertIn(kept, once)
        self.assertIn('- [手書きの節](#note)', once)                   # 区切りの id は残り、目次の文言だけ追いつく

    def test_only_the_changed_row_changes_when_the_ledger_changes(self):
        rows = [dict(r) for r in self.rows]
        rows[0]["status"] = "作成中"
        new = b.update_index(self.text, rows)
        old_l, new_l = self.text.split("\n"), new.split("\n")
        self.assertEqual(len(old_l), len(new_l))
        diff = [(a, c) for a, c in zip(old_l, new_l) if a != c]
        self.assertEqual(len(diff), 1, diff)
        self.assertIn(f"| {rows[0]['id']} |", diff[0][1])
        self.assertIn("作成中", diff[0][1])

    def test_new_page_adds_a_row_and_a_missing_step_section_is_added(self):
        rows = [dict(r) for r in self.rows]
        extra = dict(rows[-1]); extra["id"] = "9-add-999"; extra["title"] = "追加ページ"; extra["page_dir"] = "steps/s9_added/01_added/x"
        new = b.update_index(self.text, rows + [extra])
        self.assertIn("| 9-add-999 |", new)
        self.assertEqual(new.count("| 9-add-999 |"), 1)
        self.assertEqual(b.update_index(new, rows + [extra]), new)    # 何度でも同じ
        # ステップ 4 の節を消した索引から、台帳どおりに戻る（位置は最後のステップの後ろ）
        a = self.text.index("## ステップ 4：")
        z = self.text.index("## ステップ 9：")
        cut = self.text[:a] + self.text[z:]
        back = b.update_index(cut, self.rows)
        self.assertIn("## ステップ 4：", back)
        self.assertEqual(back.count("| 4-"), self.text.count("| 4-"))

    def test_check_flags_a_stale_table(self):
        """表の行が台帳と違う索引は、更新後の本文と一致しない（check_index が古いと判定する）。"""
        stale = self.text.replace("| 完了 |", "| 作成中 |", 1)
        self.assertNotEqual(b.update_index(stale, self.rows), stale)


SEP_RE = re.compile(r'<a id="([a-z0-9-]+)"></a>\[toTop\]\(#totoppage\)')


def sections(text):
    """(行番号, 見出し, 直前の区切りの id) のリスト。区切りが無ければ id は None。"""
    L = text.split("\n")
    out = []
    for i, l in enumerate(L):
        if l.startswith("## "):
            m = SEP_RE.fullmatch(L[i - 1]) if i >= 2 and L[i - 2] == "-----" else None
            out.append((i, l, m.group(1) if m else None))
    return out


def toc_ids(text):
    a, z = text.index(b.TOC_START), text.index(b.TOC_END)
    return re.findall(r"\]\(#([a-z0-9-]+)\)", text[a:z])


class NavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.rows = read_ledger()
        cls.text = INDEX.read_text(encoding="utf-8")

    def test_every_section_has_a_toTop_separator_with_a_unique_id(self):
        secs = sections(self.text)
        self.assertEqual(len(secs), 12)
        self.assertTrue(all(sid for _, _, sid in secs), [h for _, h, sid in secs if not sid])
        ids = [sid for _, _, sid in secs]
        self.assertEqual(len(ids), len(set(ids)))

    def test_toc_lists_every_section_in_order_and_links_resolve(self):
        self.assertEqual(toc_ids(self.text), [sid for _, _, sid in sections(self.text)])

    def test_toTopPage_anchor_exists_on_the_first_line(self):
        self.assertEqual(self.text.split("\n")[0], "###### [toTopPage](./README.md)")

    def test_ids_are_derived_from_the_heading(self):
        ids = {h: sid for _, h, sid in sections(self.text)}
        self.assertEqual(ids["## コース・フォルダの見方"], "guide")
        self.assertEqual(ids["## note"], "note")
        self.assertEqual([v for k, v in ids.items() if k.startswith("## ステップ ")], ["s0", "s1", "s2", "s3", "s4", "s9"])
        self.assertEqual([v for k, v in ids.items() if k.startswith("## コース c")], ["c1", "c2", "c3", "c4"])

    def test_navigation_is_added_to_an_index_that_has_none(self):
        """旧い形（目次・区切り・toTopPage が無い索引）から、今の形に戻る。"""
        bare = self.text.split("\n", 1)[1]
        bare = re.sub(re.escape(b.TOC_START) + r".*?" + re.escape(b.TOC_END) + r"\n\n", "", bare, flags=re.S)
        bare = bare.replace("-----\n", "")
        bare = re.sub(r'<a id="[a-z0-9-]+"></a>\[toTop\]\(#totoppage\)\n', "", bare)
        self.assertNotIn("toTop", bare)
        self.assertEqual(b.update_index(bare, self.rows), self.text)

    def test_a_missing_separator_is_restored_and_flagged_as_stale(self):
        broken = self.text.replace("-----\n" + '<a id="s3"></a>[toTop](#totoppage)\n', "", 1)
        self.assertNotEqual(broken, self.text)
        self.assertEqual(b.update_index(broken, self.rows), self.text)   # 戻る＝check_index が古いと判定できる

    def test_a_new_section_gets_a_separator_and_a_toc_entry(self):
        a = self.text.index('-----\n<a id="s4"></a>')
        z = self.text.index('-----\n<a id="s9"></a>')
        cut = self.text[:a] + self.text[z:]
        back = b.update_index(cut, self.rows)
        self.assertIn("## ステップ 4：", back)
        self.assertIn("s4", [sid for _, _, sid in sections(back)])
        self.assertEqual(toc_ids(back), [sid for _, _, sid in sections(back)])


if __name__ == "__main__":
    unittest.main(verbosity=2)
