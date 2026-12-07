"""台帳・索引・ページ検査で共通に使うもの（標準ライブラリのみ。Python 3.9 以上）。"""
import csv, re, subprocess, shutil, glob, json, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # 03_outputs/
LEDGER = ROOT / "ledger.csv"
INDEX = ROOT / "00_index.md"
COLS = ["id", "step", "group", "page_dir", "slug", "title", "minutes", "kind", "fetch", "url",
        "status", "memo", "slides", "learned_on", "note"]
STATUSES = ["未着手", "取得済", "作成中", "完了", "薄いページ", "重複", "失敗", "要確認"]
STEPS = {
    "0": ("steps/s0_intro", "入口"),
    "1": ("steps/s1_basics", "基礎（Claude 101）"),
    "2": ("steps/s2_tools", "道具を整える"),
    "3": ("steps/s3_roles", "職種で習熟"),
    "4": ("steps/s4_advanced", "発展"),
    "9": ("steps/s9_added", "追加（台帳の対象外で、URL を渡して作ったもの）"),
    # v0-0-2：Academy 全コース（分野の 4 つ。フォルダは courses/ の下の 2 段目）
    "c1_getting-started": ("courses/c1_getting-started", "旅を始める"),
    "c2_products": ("courses/c2_products", "製品を学ぶ"),
    "c3_ai-fluency": ("courses/c3_ai-fluency", "AI に精通する"),
    "c4_api": ("courses/c4_api", "API で構築する"),
}
# ページの ID の形：1-1・3-01-02・9-add-072（ステップ 0〜9。置き場所は steps/s<N>_<名前>/）と、c2-09（コースの ID。分野の番号 c1〜c4）・c2-09-01（フェーズ B のレッスンの ID）
ID_RE = r"^\| (?:\d+(?:-[^ |]+)*|c\d-\d\d(?:-\d\d)?) \|"


# ---- ページのフォルダの形（新構造）----
#   <ページ>/README.md（表紙）・00_originals/・解説メモ 5 本（直下）・docs/（スライド）・.work/（intermediate/ のみ。作業ログは v0-0-2 追補 R2 で廃止）
MEMO_FILES = ["README.md", "01_source.md", "02_explanation_memo.md", "11_question_and_answer.md", "12_LLM_prompts_as_guide.md"]
WORK = ".work"
INTERMEDIATE = ".work/intermediate"
DOCS = "docs"


# ---- 解説メモ 5 本の冒頭リンクと「解説資料」の節 ----
# 冒頭：toTopPage は 1 つ上（まとまり）の README、toREADME は同じフォルダの README（README 自身も自分を指す）。
NAV_RE = re.compile(r"\A###### \[toTopPage\]\([^)]*\)\n###### \[toREADME\]\([^)]*\)")
NAV_NEW = "###### [toTopPage](../README.md)\n###### [toREADME](./README.md)"
NAV_CHECKER = "###### [toTopPage](./README.md)\n###### [toREADME](./README.md)"   # check_docs が決め打ちしている形
SLIDES_START, SLIDES_END = "<!-- slides:start -->", "<!-- slides:end -->"
SEP_LINES = "-----\n[toTop](#totoppage)\n"
# 2026-12-02 決定：原本（01_source.md）は公開せず、表紙の「本文」は参照 URL を指す。
# check_docs の C-11 は「## 本文」に ./01_source.md へのリンクを求めるため、検査の写しだけリンク先を戻す（実物は変えない）
SOURCE_LINK_RE = re.compile(r"(?<=## 本文\n- )\[原本（(?:Claude Academy|claude\.ai)）\]\([^)]*\)(?:：入力 Markdown の複製)?")   # 「## 本文」の行のリンクだけ
SOURCE_LINK_CHECKER = "[01_source.md](./01_source.md)"
# 解説資料の節。後ろの区切りは、あってもなくてもよい（版によって違うため）
SLIDES_BLOCK_RE = re.compile(re.escape(SLIDES_START) + r".*?" + re.escape(SLIDES_END) + r"\n(?:\n?" + re.escape(SEP_LINES) + r")?", re.S)

# コース表紙の一覧の見出しと紹介文（2026-12-08 決定）。check_docs は見出し「## セクション」を必須にするので、検査の写しだけ戻す
LESSONS_HEADING = "## レッスン一覧"
LESSONS_INTRO = "Claude Academy の該当レッスンです。"
LESSONS_RE = re.compile(r"(?m)^" + LESSONS_HEADING + r"$(?=\n" + LESSONS_INTRO + r"$)")

from source_nav import strip_nav as strip_source_nav   # noqa: E402


def checker_view_text(text):
    """check_docs に渡すための写し。冒頭リンクを check_docs が期待する形に戻し、「解説資料」の節（印の間）を外す。
    check_docs（ced-skills）は、冒頭を ./README.md と決め打ちし、フォルダの外を指すリンクを不合格にするため。
    それ以外は 1 字も変えない（ほかの検査項目は、本物のファイルのまま確かめる）。"""
    t = NAV_RE.sub(NAV_CHECKER, text, count=1)
    t = SOURCE_LINK_RE.sub(SOURCE_LINK_CHECKER, t, count=1)
    t = LESSONS_RE.sub("## セクション", t, count=1)
    t = strip_source_nav(t)                      # 01_source.md の本文の toTop の区切り（本文のハッシュを照合するため取り除く）
    return SLIDES_BLOCK_RE.sub("", t, count=1)


def run_check_docs(page, checker):
    """ページのフォルダの解説メモ 5 本を check_docs で検査する。(subprocess の結果)
    ページのフォルダを複製し（リンク先の存在も検査されるため。中間ファイルは除く。中間ファイルは本物の場所を --out-dir で渡す）、
    5 本だけ、冒頭リンクと「解説資料」の節を check_docs が期待する形に戻して検査する。"""
    page = Path(page)
    with tempfile.TemporaryDirectory() as td:
        view = Path(td) / "page"
        shutil.copytree(page, view, ignore=shutil.ignore_patterns("intermediate", "aborted", ".DS_Store"))
        for n in MEMO_FILES:
            f = view / n
            if f.is_file():
                f.write_text(checker_view_text(f.read_text(encoding="utf-8")), encoding="utf-8")
        return run_py(checker, view, "--out-dir", intermediate_dir(page))


def has_memo(page):
    """解説メモ 5 本が、ページのフォルダの直下にそろっているか。"""
    return all((Path(page) / n).is_file() for n in MEMO_FILES)


def intermediate_dir(page):
    return Path(page) / INTERMEDIATE


def slide_mds(page):
    return sorted((Path(page) / DOCS).glob("*-explained-slides.md"))


def slide_htmls(page):
    return sorted((Path(page) / DOCS).glob("*-explained-slides.html"))


def read_ledger():
    with open(LEDGER, encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        return list(rd.fieldnames or []), list(rd)


def write_ledger(rows):
    with open(LEDGER, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")      # 既定は CRLF。LF で書かないと、中身が同じでも全行が差分になる
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in COLS})


def body_of(md_path):
    """frontmatter を除いた本文。"""
    t = Path(md_path).read_text(encoding="utf-8")
    if t.startswith("---"):
        parts = t.split("---", 2)
        if len(parts) == 3:
            return parts[2]
    return t


# 2026-12-05 決定：LLM 用プロンプト（12）の字数の上限を、スキルの 2000 字から 6000 字に緩める（2000 字では、コースの要点・
# コードの形・使い分けの判断を知識に入れ切れず、reviewer の指摘が毎回動いたため。数字は仮。決めたのはユーザー、数字は私の仮置き）。
# スキル側（plugins の check_docs.py）は変えず、写しの上限の 1 行だけを書き換えたものを検査に使う。
SYSTEM_PROMPT_LIMIT = 6000
LIMIT_LINE_RE = re.compile(r"(?m)^LIMIT_SYSTEM_PROMPT = \d+$")
CHECKER_COPY = ROOT / ".work" / "checker"


def find_checker():
    """ced-craft-explanation-docs の check_docs.py の、いちばん新しい版の写し（12 の字数の上限だけ緩めたもの）を返す。
    スキルの scripts/ をそのまま写し（_common.py などを読むため）、LIMIT_SYSTEM_PROMPT の行だけ書き換える。
    上限の行が見つからなければ（スキルの版が変わった）、写さずにもとのファイルを返す。"""
    c = sorted(glob.glob(str(Path.home() / ".claude/plugins/cache/ced-skills/ced-skills/*/ced-craft-explanation-docs/scripts/check_docs.py")))
    if not c:
        return None
    src = Path(c[-1])
    text = src.read_text(encoding="utf-8")
    if not LIMIT_LINE_RE.search(text):
        return str(src)
    CHECKER_COPY.mkdir(parents=True, exist_ok=True)
    for f in src.parent.glob("*.py"):
        shutil.copy2(f, CHECKER_COPY / f.name)
    dst = CHECKER_COPY / "check_docs.py"
    dst.write_text(LIMIT_LINE_RE.sub(f"LIMIT_SYSTEM_PROMPT = {SYSTEM_PROMPT_LIMIT}", text, count=1), encoding="utf-8")
    return str(dst)


def run_py(script, *args):
    """uv があれば Python 3.12、なければ python3 で script を動かす。"""
    base = ["uv", "run", "--python", "3.12"] if shutil.which("uv") else ["python3"]
    return subprocess.run(base + [str(script)] + [str(a) for a in args],
                          capture_output=True, text=True)


def find_ced(name):
    """ced-url-to-md の scripts/<name>（いちばん新しい版）。"""
    c = sorted(glob.glob(str(Path.home() / f".claude/plugins/cache/ced-skills/ced-skills/*/ced-url-to-md/scripts/{name}")))
    return c[-1] if c else None


def today():
    import datetime
    return datetime.date.today().isoformat()


_NAV = re.compile(r"^\s*(\*|-|\d+\.)?\s*\[[^\]]*\]\([^)]*\)\s*$")          # リンクだけの行（ナビ・一覧）
_NOISE = re.compile(r"^\s*(読み込み中|視聴|言語\s*日本語|!\[.*\]\(.*\)|\s*)$")


def body_text_chars(md_path):
    """本文の字数（空白除く）。ナビ・リンクだけの行・画像・フッターを除く。

    薄いページの判定（P-2）に使う。『© 』の行より後ろは、フッターとして数えない。
    """
    lines = body_of(md_path).split("\n")
    # Academy の共通ナビ（「AIについて学ぶ」などの見出しから、フッターまで）は本文ではない
    nav_heads = ("## AIについて学ぶ", "## 対象者別", "## 種類別", "## 製品別", "## ヘルプとドキュメント")
    kept = []
    skip = False
    for ln in lines:
        if ln.strip() in nav_heads:
            skip = True
        if ln.lstrip().startswith("©"):
            skip = False
            break
        if skip:
            continue
        if _NAV.match(ln) or _NOISE.match(ln):
            continue
        kept.append(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", ln))   # 本文中のリンクは文字だけ残す
    return len(re.sub(r"\s", "", "\n".join(kept)))
