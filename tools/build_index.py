#!/usr/bin/env python3
"""台帳（ledger.csv）から、索引（00_index.md）と、各ステップ・各まとまりの README の台帳の表を作る。

索引（00_index.md）は、「## ステップ N：…」「## コース cN_…：…」の節の表と、ページ内の移動（先頭の toTopPage、冒頭の目次、
各「## 」の前の toTop の区切り）だけを書き換える。表の外の文章（見出し・注記・フォルダの見方）は、
手で直してよく、このスクリプトは触らない。索引が無いときだけ、ひな形（index_text）から作る。

使い方:  python3 tools/build_index.py          書き込む
         python3 tools/build_index.py --check  書かずに、今のファイルが台帳と同じかを確かめる（違えば終了コード 1）
README の表は <!-- ledger:start --> と <!-- ledger:end --> の間だけを書き換える（外の文章は触らない）。
README が無いステップ・まとまりは、作る。人が書いた README（印が無いもの）は変えない。
"""
import sys
import re
from collections import OrderedDict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, INDEX, STEPS, read_ledger

START, END = "<!-- ledger:start -->", "<!-- ledger:end -->"


def rel(path_from, target):
    import os
    return os.path.relpath(target, path_from).replace(os.sep, "/")


def table(rows, base):
    out = ["| ID | ページ | 分 | 種類 | 状態 | 学習済みの日 | 備考 |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        readme = ROOT / r["page_dir"] / "README.md"
        title = r["title"].replace("|", "／")
        cell = f"[{title}]({rel(base, readme)})" if readme.exists() else title
        out.append(f"| {r['id']} | {cell} | {r['minutes'] or '－'} | {r['kind']} | {r['status']} | {r['learned_on'] or ''} | {r['note'].replace('|', '／')} |")
    return "\n".join(out)


NOTE = "> このファイルは `tools/build_index.py` が `ledger.csv` から作る。手で直さない（直すなら `ledger.csv`）。"


# v0-0-2：コース（c1_〜c4_）の節は「コース」、従来のステップは「ステップ」と書く
def label(s):
    return "コース" if s.startswith("c") else "ステップ"


def step_sections(rows):
    """節ごとの行。従来のステップは台帳の順、コース（c1_〜c4_）はその後ろに c1→c2→c3→c4 の順。"""
    by = OrderedDict()
    for r in rows:
        by.setdefault(r["step"], []).append(r)
    steps = [k for k in by if not k.startswith("c")]
    courses = sorted(k for k in by if k.startswith("c"))
    return OrderedDict((k, by[k]) for k in steps + courses)


FOLDER_GUIDE = """## コース・フォルダの見方

ここには Claude Academy の学習メモが、2 つの木で入っている。**ステップ**（`steps/s*/`）は「学ぶ順に 1 ページずつ」、**コース**（`courses/`）は「Academy のコース 29 件ごと」の木で、同じ学習を別の切り口で整理している。ページの実体は、どちらか一方にだけ置き、二重には作らない。

| | ステップ（`steps/s*/`） | コース（`courses/`） |
|---|---|---|
| 並べ方 | 学ぶ順（0 入口 → 4 発展）に、ページ 1 件ずつ | Academy のコース（29 件）ごと |
| 1 単位 | ページ 1 件 | コース 1 件（レッスンを連結）。優先のコースは、レッスン 1 件ずつの 1 式も持つ |
| 台帳の ID | `3-01-02` など | コースは `c3-13`、レッスンは `c2-09-01` |
| 解説メモ 5 本・スライド | 各ページの直下 | コースは `00_course-overview/` の直下、レッスンは `<NN>_<レッスン>/` の直下 |
| 原本（git では追跡しない） | 各ページの `00_originals/` | コースは `00_originals/`（連結 1 ファイル）と `00_lessons/`（1 件ずつ）、レッスンは `00_originals/` |
| この索引の節 | 「## ステップ N：…」 | 「## コース cN_…：…」 |

<details><summary>フォルダ構成</summary>

### ステップのフォルダ構成

ルートの直下には、地図の `README.md`、この索引の `00_index.md`、台帳の `ledger.csv`（ページの一覧と状態の正本）、検査と台帳のスクリプトの `tools/`（説明は `tools/README.md`）がある。ステップの中は、次の 3 段になっている。

```
steps/s<N>_<名前>/                  ステップ（0 入口 ／ 1 基礎 ／ 2 道具 ／ 3 職種 ／ 4 発展）
└── <NN>_<まとまり>/              関連するページのまとまり
    └── <NN>_<ページ>/            1 ページ分
        ├── README.md                    表紙
        ├── 00_originals/                原本
        ├── 01_source.md                 本文の複製（解説メモの入力）
        ├── 02_explanation_memo.md       解説メモ
        ├── 11_question_and_answer.md    FAQ
        ├── 12_LLM_prompts_as_guide.md   LLM 用プロンプト
        ├── docs/                        スライド（MD・HTML）
        └── .work/                       中間ファイル（git では追跡しない）
```

### コースのフォルダ構成

`courses/` の直下には、29 コースの概要の `README.md`（学ぶ順・所要時間・既存ステップとの対応）と、レッスン 411 件（Claude 101・Cowork 入門の 27 件を除く）の一覧の `lessons.csv` がある。その下に、コースの区分ごとのフォルダ（c1 旅を始める ／ c2 製品を学ぶ ／ c3 AI に精通する ／ c4 API で構築する）が並ぶ。

```
c<N>_<名前>/                     コースの区分
└── <NN>_<コース>/                1 コース分
    ├── README.md                       コースの表紙
    ├── 00_course-overview/             ★ コース単位の 1 式（全コースにある）
    │   ├── README.md                       表紙
    │   ├── 01_source.md                    本文の複製（解説メモの入力）
    │   ├── 02_explanation_memo.md          解説メモ
    │   ├── 11_question_and_answer.md       FAQ
    │   ├── 12_LLM_prompts_as_guide.md      LLM 用プロンプト
    │   ├── 00_originals/<コース>.md        レッスン原本を連結した 1 ファイル
    │   ├── 00_lessons/NN_<レッスン>.md     レッスン原本 1 件ずつ（取得したままの記事。メモではない）
    │   ├── docs/                           スライド（MD・HTML）
    │   └── .work/                          作業用
    └── <NN>_<レッスン>/                ★ レッスン単位の 1 式（優先のコースだけ）
        └── README.md, 00_originals/, 01_source.md, 02〜12 のメモ, docs/, .work/
```

- コース単位の 1 式だけを持つのは、c3・c4 のコース（c3-13〜24、c4-25〜29）と、c1-04・c1-05、c2-07・08・12。レッスンごとの解説は、コース単位の解説メモの中にまとめてある。
- レッスン単位の 1 式も持つのは、c1-02（12）・c2-06（9）・c2-09（4）・c2-10（6）・c2-11（14）の 45 件。この 5 コースは、`00_course-overview/` と `<NN>_<レッスン>/` の両方がある。
- c1-01（Claude 101）と c1-03（Cowork）は保留で、既存の `steps/s1_basics/`・`steps/s4_advanced/` を使う。

</details>"""


# ---- ページ内の移動（2026-12-04）：先頭の toTopPage、冒頭の目次、各「## 」の前の toTop の区切り ----
TOPPAGE = "###### [toTopPage](./README.md)"          # 見出しなので、#totoppage の行き先になる（各ページの表紙と同じ形）
TOC_START, TOC_END = "<!-- toc:start -->", "<!-- toc:end -->"
SEP_ANCHOR_RE = re.compile(r'<a id="([a-z0-9-]+)"></a>\[toTop\]\(#totoppage\)')


def section_id(head, n):
    """見出しから、ページ内リンクの id を作る。サイトごとに見出しの自動の id が違うため、明示の id を置く。"""
    m = re.match(r"## ステップ (\d+)：", head) or re.match(r"## コース (c\d+)_", head)
    if m:
        return ("s" if "ステップ" in head[:8] else "") + m.group(1)
    if head == "## note":
        return "note"
    if head.startswith("## コース・"):
        return "guide"
    return f"sec-{n}"


def add_navigation(text):
    """先頭の toTopPage・各「## 」の前の区切り・冒頭の目次を、足りなければ足し、目次は見出しから作り直す。
    区切りの id は、すでにあれば残す（見出しの文言を手で直しても、リンクが切れない）。何度動かしても同じ。"""
    lines = text.split("\n")
    if lines[0] != TOPPAGE:
        lines.insert(0, TOPPAGE)
    out, secs, n = [], [], 0
    for l in lines:
        if l.startswith("## "):
            n += 1
            m = SEP_ANCHOR_RE.fullmatch(out[-1]) if len(out) >= 2 and out[-2] == "-----" else None
            if m:
                sid = m.group(1)
            else:
                sid = section_id(l, n)
                if out and out[-1] != "":
                    out.append("")                      # 直前が文字だと、-----が見出し（setext）になってしまう
                out += ["-----", f'<a id="{sid}"></a>[toTop](#totoppage)']
            secs.append((sid, re.sub(r"（`[^`]*`）$", "", l[3:])))
        out.append(l)
    toc = [TOC_START, "**目次**", ""] + [f"- [{t}](#{i})" for i, t in secs] + [TOC_END]
    t = "\n".join(out)
    if TOC_START in t and TOC_END in t:
        a, z = t.index(TOC_START), t.index(TOC_END) + len(TOC_END)
        return t[:a] + "\n".join(toc) + t[z:]
    first = next((i for i, l in enumerate(out) if l.startswith("# ")), 0)
    out[first + 1:first + 1] = ["", *toc]
    return "\n".join(out)


def index_text(rows):
    """索引が無いときの、ひな形。今の索引の形（フォルダの見方 → ステップごとの表 → 末尾の注記）。"""
    L = ["# 学習メモ 索引（Claude Academy）", "", "テーマから探すときは、[講義メモの索引（テーマ別）](topics.md)を使います。", ""]
    L += FOLDER_GUIDE.split("\n") + [""]
    for s, rs in step_sections(rows).items():
        name, jp = STEPS[s]
        L += [f"## {label(s)} {s}：{jp}（`{name}/`）", "", table(rs, ROOT), ""]
    L += ["## note", "", NOTE, "", ""]
    return add_navigation("\n".join(L))


def update_index(old, rows):
    """今の索引の本文のうち、各ステップの表（「## ステップ N：」の節の、| で始まる連続した行）だけを台帳から作り直す。
    表の外は 1 字も変えない。台帳にあるステップの節が無ければ、最後のステップの節の後ろ（無ければ末尾）に足す。何度でも同じ結果。"""
    lines = old.split("\n")
    for s, rs in step_sections(rows).items():
        name, jp = STEPS[s]
        head = f"## {label(s)} {s}："
        tbl = table(rs, ROOT).split("\n")
        at = next((i for i, l in enumerate(lines) if l.startswith(head)), None)
        if at is None:
            ends = [i for i, l in enumerate(lines) if l.startswith("## ステップ ") or l.startswith("## コース ")]
            pos = len(lines)
            if ends:                                       # 最後のステップの節の終わり（次の「## 」の手前）
                pos = next((i for i in range(ends[-1] + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
                if pos >= 2 and lines[pos - 2] == "-----" and SEP_ANCHOR_RE.fullmatch(lines[pos - 1]):
                    pos -= 2                               # 次の節の区切り（-----と toTop）は、次の節のもの。その前に足す
            sec = [f"## {label(s)} {s}：{jp}（`{name}/`）", ""] + tbl + [""]
            lines[pos:pos] = sec
            continue
        i = at + 1
        while i < len(lines) and not lines[i].startswith("|") and not lines[i].startswith("## "):
            i += 1
        j = i
        while j < len(lines) and lines[j].startswith("|"):
            j += 1
        if i == j:                                         # 表が無い節：見出しの後ろに置く
            lines[at + 1:at + 1] = ["", *tbl]
        else:
            lines[i:j] = tbl
    return add_navigation("\n".join(lines))


def block(rows, base):
    return f"{START}\n{table(rows, base)}\n{END}"


def readme_new(kind, d, title, rows):
    top = rel(d, d.parent / "README.md")                 # toTopPage は 1 つ上の README
    if kind == "step":
        head = f"###### [toTopPage]({top})\n###### [toREADME](./README.md)\n# {d.name} — {title}\n\nこのステップのページの台帳。`ledger.csv` から作る（表は自動で更新される。外の文章は手で書いてよい）。\n\n## 台帳\n"
    else:
        head = f"###### [toTopPage]({top})\n###### [toREADME](./README.md)\n# {d.name}\n\nこのまとまりのページ。`ledger.csv` から作る。\n\n"
    return head + block(rows, d) + "\n"


# ---- steps/README.md（ステップの一覧。v0-0-2 追補 R3）----
STEP_ORDER = ["0", "1", "2", "3", "4", "9"]
STEPS_HEAD = ("###### [toTopPage](../README.md)\n###### [toREADME](./README.md)\n# steps — ステップ（学ぶ順）\n\n"
              "ステップは 6 つ。ステップの中は「まとまり／ページ」の 2 段で、ページの表紙（README）は `s<N>_<名前>/<まとまり>/<ページ>/README.md`。\n"
              "ページの一覧と状態は、台帳（[ledger.csv](../ledger.csv)）と索引（[00_index.md](../00_index.md)）が正。下の表は台帳から作る（`tools/build_index.py`）。\n\n"
              "## ステップ\n")


def steps_table(rows):
    out = ["| ステップ | 名前 | ページ | 完了 |", "|---|---|---:|---:|"]
    for s in STEP_ORDER:
        rs = [r for r in rows if r["step"] == s]
        done = sum(1 for r in rs if r["status"] == "完了")
        folder = STEPS[s][0].split("/")[-1]
        out.append(f"| [{folder}](./{folder}/README.md) | {STEPS[s][1]} | {len(rs)} | {done} |")
    return "\n".join(out)


def steps_index(old, rows):
    """steps/README.md の台帳の表だけを作り直す。無ければひな形から作る。印の外の文章は触らない。"""
    block_text = f"{START}\n{steps_table(rows)}\n{END}"
    if old is None:
        return STEPS_HEAD + block_text + "\n"
    if START not in old:
        return old                     # 人が書いた README は触らない
    a, b = old.index(START), old.index(END) + len(END)
    return old[:a] + block_text + old[b:]


def apply(path, kind, title, rows, check, bad):
    base = path.parent
    if path.exists():
        t = path.read_text(encoding="utf-8")
        if START not in t:
            return                     # 人が書いた README は触らない
        a, b = t.index(START), t.index(END) + len(END)
        new = t[:a] + block(rows, base) + t[b:]
    else:
        new = readme_new(kind, base, title, rows)
    if not path.exists() or path.read_text(encoding="utf-8") != new:
        if check:
            bad.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(new, encoding="utf-8")


def main():
    check = "--check" in sys.argv
    _, rows = read_ledger()
    bad = []
    txt = update_index(INDEX.read_text(encoding="utf-8"), rows) if INDEX.exists() else index_text(rows)
    if not INDEX.exists() or INDEX.read_text(encoding="utf-8") != txt:
        if check:
            bad.append("00_index.md")
        else:
            INDEX.write_text(txt, encoding="utf-8")
    sp = ROOT / "steps" / "README.md"
    old = sp.read_text(encoding="utf-8") if sp.exists() else None
    new = steps_index(old, rows)
    if old is None or new != old:
        if check:
            bad.append("steps/README.md")
        else:
            sp.parent.mkdir(parents=True, exist_ok=True)
            sp.write_text(new, encoding="utf-8")
    steps, groups = OrderedDict(), OrderedDict()
    for r in rows:
        steps.setdefault(r["step"], []).append(r)
        groups.setdefault((r["step"], r["group"]), []).append(r)
    for s, rs in steps.items():
        d = ROOT / STEPS[s][0]
        if any((ROOT / r["page_dir"]).exists() for r in rs):
            apply(d / "README.md", "step", f"{label(s)} {s}：{STEPS[s][1]}", rs, check, bad)
    for (s, g), rs in groups.items():
        d = ROOT / STEPS[s][0] / g
        if any((ROOT / r["page_dir"]).exists() for r in rs):
            apply(d / "README.md", "group", g, rs, check, bad)
    if check:
        for b in bad:
            print("古い:", b)
        print(f"古いファイル: {len(bad)}")
        sys.exit(1 if bad else 0)
    print("索引と README の表を作りました")


if __name__ == "__main__":
    main()
