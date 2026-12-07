#!/usr/bin/env python3
"""ページの README.md（表紙）を作る・更新する。作業ログ（working-log.md）は作らない（v0-0-2 追補 R2 で廃止）。

ページのフォルダの形（解説メモがあるページ）:
  README.md        表紙（解説メモの入口。ced-craft-explanation-docs が作る）。「## 本文」の行を原本へのリンクだけにし
                   （assemble.py は [01_source.md](./01_source.md)：入力 Markdown の複製… と作る）、冒頭のリンクを直し、末尾に
                   「解説資料」（スライドの HTML と原稿 MD へのリンク）を足す（このスクリプト）。「状態と関連資料」は置かない（作業ログを見る）
  01_source.md     本文に toTop の区切りを置く（tools/source_nav.py。assemble.py は置かない）
  解説メモ 5 本    冒頭は toTopPage＝../README.md（1 つ上のまとまりの README）、toREADME＝./README.md（README 自身も自分を指す）
  検査の結果     表紙には書かない。このスクリプトは実行したときに画面へ出す（台帳の状態が正）
解説メモが無いページ（薄いページ・失敗・重複・取得済み）は、README.md をこのスクリプトの render が作る（ページ README）。

使い方:
  python3 tools/page_readme.py <ID>            解説メモがあるページ：表紙末尾の「解説資料」を更新し、検査の結果を画面に出す
                                               解説メモが無いページ：README が無いときだけ作る（作り直すなら --force）
  python3 tools/page_readme.py --all           台帳の、解説メモがあるページすべて
何度実行しても同じ結果になる（印のコメントの間だけを書き換える。手で書いた部分は触らない）。
状態の言葉は 作成中／検査済み／確定。検査済み＝台帳が「完了」（機械検査がすべて通った）、確定＝さらに学習済みの日がある。
"""
import os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (ROOT, read_ledger, today, has_memo, slide_mds, slide_htmls, MEMO_FILES,
                    NAV_RE, NAV_NEW, SLIDES_START, SLIDES_END, SEP_LINES, SLIDES_BLOCK_RE,
                    LESSONS_HEADING, LESSONS_INTRO)
from page_status import page_status
import source_nav
from course_intake import course_id_from_paths, read_lessons_csv

STATUS_START, STATUS_END = "<!-- page-status:start -->", "<!-- page-status:end -->"
SEP = "-----\n[toTop](#totoppage)"
DEFAULT_UNVERIFIED = ["原本のリンク先の中身、画像・動画", "手順を実際に自分のアカウントで操作した結果",
                      "読み合わせは作成者（AI）が行ったもの（第三者の確認ではない）"]


# ------------------------------------------------------------ 解説メモが無いページの README（従来どおり）

def nav(page):
    return NAV_NEW + "\n"                                # toTopPage＝../README.md、toREADME＝./README.md（ページのフォルダ）


def head(r, page):
    # 索引へのリンクは、ページの深さに合わせる（step/まとまり/ページ は 3 段、courses/分野/コース/ページ は 4 段）
    depth = len(Path(page).resolve().relative_to(ROOT.resolve()).parts)
    up = "../" * depth
    orig = sorted((page / "00_originals").glob("*.md"))
    got = ""
    if orig:
        m = re.search(r"^retrieved_at: (\S+)", orig[0].read_text(encoding="utf-8"), re.M)
        got = m.group(1)[:10] if m else ""
    mins = f"{r['minutes']} 分（学習メモの値。本文に分数が無いことがある）" if r["minutes"] else "本文に書かれていない"
    return (f"# {r['id']} {r['title']}\n- 元ページ: {r['url']}（取得: {got or '未取得'}）\n"
            f"- 所要: {mins}　内容の種類: {r['kind']}　状態: {r['status']}（現在の状態は[台帳]({up}00_index.md)が正）\n")


def original_link(page):
    """原本（00_originals/*.md）へのリンク。フォルダ（./00_originals/）を指すと、VitePress のサイトで切れる。
    v0-0-2（2026-12-02 決定）：コースの原本は公開せず、参照 URL（台帳の URL）を指す。"""
    page = Path(page)
    rel = page.resolve().relative_to(ROOT.resolve()).as_posix() if page.is_absolute() else page.as_posix()
    if rel.startswith("courses/"):
        import csv
        with open(ROOT / "ledger.csv", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                if row["page_dir"] == rel:
                    return f"[原本（Claude Academy）]({row['url']})"
        return "（原本（Claude Academy）の URL が台帳に無い）"
    o = sorted((Path(page) / "00_originals").glob("*.md"))
    return f"[00_originals/{o[0].name}](./00_originals/{o[0].name})" if o else "00_originals/"


def render(r, page, state="pending", reason=""):
    """解説メモが無いページ（thin / pending / failed / duplicate）の README。"""
    page = Path(page)
    orig = original_link(page)
    t = nav(page) + head(r, page) + "\n"
    if state == "thin":
        t += f"## 薄いページ\n本文が 300 字未満のため、解説メモとスライドは作っていない（本文に無いことを書くことになるため）。\n- 理由: {reason}\n- 原本: {orig}\n- 文字起こしなど本文を足せたら、`python3 tools/fetch_page.py {r['id']} --redo` で作り直せる\n"
    elif state == "pending":
        t += (f"## 取得済み（解説は未作成）\n- 原本: {orig}\n"
              f"- {reason}\n- 次: 解説メモ（ced-craft-explanation-docs。作ると、この README が解説メモの表紙に置き換わる）とスライド（ced-websearch-slide-ja。docs/ に置く）を作り、`python3 tools/ledger.py refresh`\n")
    elif state == "failed":
        t += f"## 取得できなかった\n- 理由: {reason}\n- 対処: 強制的な取得（--force）は使わない。ブラウザで本文が読めるなら、Claude in Chrome で読む（ボタンは押さない）\n"
    elif state == "duplicate":
        t += f"## 重複\n同じページが別の場所にある。実体: {reason}\n- 解説メモ・スライドは実体のページを見る。ここでは作らない\n"
    else:
        raise ValueError(f"state が不明: {state}")
    return t + "\n-----\n[toTop](#totoppage)\n"


# ------------------------------------------------------------ 検査の結果（画面に出すだけ）

def marks_count(page):
    cnt = {"補足": 0, "推測": 0}
    for n in MEMO_FILES:
        f = page / n
        if f.is_file() and n != "01_source.md":
            x = f.read_text(encoding="utf-8")
            cnt["補足"] += x.count("【補足】"); cnt["推測"] += x.count("【推測】")
    conf = sum(x.read_text(encoding="utf-8").count("（要確認:") for x in slide_mds(page))
    return cnt, conf


def checks_summary(st, cnt, conf):
    """検査の結果の要約（画面に出す）。ファイルには書かない。"""
    return "\n".join([
        f"- 確認日: {today()}",
        f"- 解説メモ: {st.get('memo') or '未実施'}",
        f"- スライド: {st.get('slides') or '未実施'}",
        f"- 数字の照合: 出典の無い数字 {len(st.get('numbers_missing') or [])} 件",
        f"- リンク切れ: {st.get('links_broken')} 件",
        f"- 印の件数: 解説メモの【補足】{cnt['補足']}・【推測】{cnt['推測']}、スライドの（要確認: {conf}",
    ])


def normalize_nav(page):
    """解説メモ 5 本の冒頭リンクをそろえる（toTopPage＝../README.md、toREADME＝./README.md）。変えたファイル名を返す。"""
    changed = []
    for n in MEMO_FILES:
        f = Path(page) / n
        if not f.is_file():
            continue
        t = f.read_text(encoding="utf-8")
        t2 = NAV_RE.sub(NAV_NEW, t, count=1)
        if t2 != t:
            f.write_text(t2, encoding="utf-8"); changed.append(n)
    return changed


def slides_block(page):
    """「解説資料」の節（スライドの HTML と原稿 MD へのリンク）。スライドが無ければ None。"""
    sh, sm = slide_htmls(page), slide_mds(page)
    if not sh and not sm:
        return None
    L = [SLIDES_START, "## 解説資料（別タブで開きます）"]
    if sh:
        L.append(f"- [解説スライド](./docs/{sh[0].name})")
    if sm:
        L.append(f"- [スライド原稿](./docs/{sm[0].name})")
    L.append(SLIDES_END)
    return "\n".join(L)


STATUS_BLOCK_RE = re.compile(re.escape(STATUS_START) + r".*?" + re.escape(STATUS_END) + r"\n\n" + re.escape(SEP_LINES), re.S)


def apply_cover_sections(text, slides):
    """表紙の末尾に「解説資料」の節を置く。何度でも同じ結果。以前の版の「状態と関連資料」の節が残っていれば外す。
    slides が None なら「解説資料」は置かない。"""
    text = STATUS_BLOCK_RE.sub("", text)
    text = SLIDES_BLOCK_RE.sub("", text)
    body = text.rstrip("\n")
    if not body.endswith(SEP):
        raise ValueError("表紙の末尾が区切り（-----／[toTop](#totoppage)）で終わっていない。解説メモの表紙ではない？")
    if slides:
        body += "\n" + slides + "\n\n" + SEP                  # 実際の表紙の形：解説資料のあとにも区切りを 1 つ置く
    return body + "\n"


ASSEMBLE_SOURCE_LINE_RE = re.compile(r"(?<=## 本文\n- )\[01_source\.md\]\(\./01_source\.md\)(?:：入力 Markdown の複製（本文は変更していません）)?")
HOST_LABELS = {"academy.claude.com": "Claude Academy", "claude.ai": "claude.ai"}


def source_link(r):
    """表紙「## 本文」の行のリンク。原本（台帳の url）を指す。リンクの文言は、リンク先のサイトに合わせる。"""
    host = re.sub(r"^https?://([^/]+).*", r"\1", r["url"])
    return f"[原本（{HOST_LABELS.get(host, host)}）]({r['url']})"


def normalize_source_link(text, r):
    """assemble.py が作る「## 本文」の行（[01_source.md](./01_source.md)：入力 Markdown の複製…）を、原本へのリンクだけにする。
    すでにその形なら変えない（手で足した補足も残る）。「## 本文」以外の行は触らない。"""
    return ASSEMBLE_SOURCE_LINE_RE.sub(lambda m: source_link(r), text, count=1)


SECTION_LINK_RE = re.compile(r"(?m)^(- \d+ : \[[^\]\n]*\])\(\./01_source\.md#[^)\n]*\)")


def normalize_section_links(text, r):
    """表紙のセクション一覧（scaffold.py が「- 1 : [L01 …](./01_source.md#…)」と作る）のリンクを、原本の参照 URL（台帳の url）に直す。
    原本（01_source.md）は公開しない方針のため。check_links は手元に 01_source.md があるので見逃す。
    一覧の行（- 数字 : [題名](…)）だけを直し、ほかのリンクは触らない。すでに URL なら変えない。"""
    return SECTION_LINK_RE.sub(lambda m: f"{m.group(1)}({r['url']})", text)


# 見出しと、その直後の紹介の行（一覧の「- 」でも区切りでもない行と空行）
# 消すのは見出しと、その下の空行・道具が書く紹介文だけ。ほかの行（一覧、ひな形の印）には触れない
LESSON_LIST_RE = re.compile(r"(?m)^(?:## セクション|" + LESSONS_HEADING + r")[ \t]*\n"
                            r"(?:(?:入力の見出しによる区切りです[^\n]*|" + LESSONS_INTRO + r")?[ \t]*\n)*")


def normalize_lesson_list(text, page):
    """コース表紙（courses/<分野>/<コース>/00_course-overview）の一覧の見出しと紹介文をそろえる。
    ほかのページ（レッスン単位、steps/）と、一覧の項目の行は変えない。"""
    page = Path(page).resolve()
    if page.name != "00_course-overview" or page.parent.parent.parent.name != "courses":
        return text
    return LESSON_LIST_RE.sub(f"{LESSONS_HEADING}\n{LESSONS_INTRO}\n\n", text, count=1)


# 一覧の 1 行：「- 1 : [題名（slug）](URL)」か、リンクの無い「- 1 : 題名（slug）」
LESSON_ITEM_RE = re.compile(r"(?m)^(- \d+ : )\[?([^\n]*（([a-z0-9-]+)）)(?:\]\([^)\n]*\))?$")


def normalize_lesson_links(text, page):
    """コース表紙の「レッスン一覧」の各行のリンク先を、courses/lessons.csv の各レッスンの URL にする。
    直すのは一覧の節の中の、末尾が（slug）で lessons.csv にある行だけ。ほかのページは変えない。"""
    page = Path(page).resolve()
    if page.name != "00_course-overview" or page.parent.parent.parent.name != "courses":
        return text
    cid = course_id_from_paths(page.parent.parent.name, page.parent.name)
    urls = {x["slug"]: x["url"] for x in read_lessons_csv() if x["course_id"] == cid}
    head, mark, rest = text.partition(f"\n{LESSONS_HEADING}\n") if not text.startswith(LESSONS_HEADING + "\n") \
        else ("", LESSONS_HEADING + "\n", text[len(LESSONS_HEADING) + 1:])
    if not mark:
        return text
    body, sep, tail = rest.partition("\n-----")
    body = LESSON_ITEM_RE.sub(lambda m: f"{m.group(1)}[{m.group(2)}]({urls[m.group(3)]})" if m.group(3) in urls else m.group(0), body)
    for line in body.split("\n"):                      # 直せない行は黙って残さず、画面に出す
        m = LESSON_ITEM_RE.match(line)
        if re.match(r"- \d+ : ", line) and not (m and m.group(3) in urls):
            print(f"[warn] {cid}: lessons.csv の URL を付けられない行：{line}")
    return head + mark + body + sep + tail


def apply_source_nav(page):
    """01_source.md の本文に toTop の区切りを置く（assemble.py は置かない）。置いたら True。印が無いなど置けなければ画面に出す。"""
    f = Path(page) / "01_source.md"
    if not f.is_file():
        return False
    t = f.read_text(encoding="utf-8")
    try:
        new = source_nav.add_nav(t)
    except ValueError as e:
        print(f"注意: {f} に toTop の区切りを置けない: {e}")
        return False
    if new != t:
        f.write_text(new, encoding="utf-8")
        return True
    return False


def update_cover(r, page):
    """解説メモがあるページ：表紙（README.md）の末尾の「解説資料」の節と、5 本の冒頭リンクを更新する。
    作業ログは作らない。検査の結果は返すだけ（表示は main が行う）。"""
    page = Path(page)
    st = page_status(page)
    normalize_nav(page)                                # 5 本の冒頭リンク
    f = page / "README.md"
    new = apply_cover_sections(normalize_section_links(normalize_source_link(f.read_text(encoding="utf-8"), r), r), slides_block(page))
    f.write_text(normalize_lesson_links(normalize_lesson_list(new, page), page), encoding="utf-8")
    apply_source_nav(page)                             # 01_source.md の toTop の区切り
    return st


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(2)
    _, rows = read_ledger()
    if a[0] == "--all":
        n = 0
        for r in rows:
            page = ROOT / r["page_dir"]
            if page.is_dir() and has_memo(page):
                update_cover(r, page); n += 1
        print(f"{n} ページの表紙（解説資料の節と冒頭リンク）を更新しました")
        return
    hit = [x for x in rows if x["id"] == a[0]]
    if not hit:
        print("その ID は台帳にありません"); sys.exit(2)
    r = hit[0]; page = ROOT / r["page_dir"]
    if has_memo(page):
        st = update_cover(r, page)
        cnt, conf = marks_count(page)
        print(f"{page / 'README.md'} の「解説資料」を更新しました。検査の結果（ファイルには書かない）:")
        print(checks_summary(st, cnt, conf))
        return
    if (page / "README.md").exists() and "--force" not in a:
        print("解説メモが無いページ。README.md が既にあります（作り直すなら --force）"); sys.exit(0)
    state = {"薄いページ": "thin", "失敗": "failed", "重複": "duplicate"}.get(r["status"], "pending")
    (page / "README.md").write_text(render(r, page, state, "（理由は台帳の備考を参照）" if state != "pending" else ""), encoding="utf-8")
    print(f"{page / 'README.md'} を作りました（{state}）")


if __name__ == "__main__":
    main()
