#!/usr/bin/env python3
"""講義メモの索引を作る。解説メモ（02_explanation_memo.md）の「## テーマ：…」の見出しが元。

出力は 2 つ。
  topics.md                    全部の解説メモとテーマの一覧
  exams/ccao-f/guide_index.md  CCAO-F 試験ガイドの 21 項目から、講義のテーマと問題番号へ（対応は guide_map.json）

使い方:  python3 tools/build_topics.py           作り直す
         python3 tools/build_topics.py --check   古ければ終了コード 1
"""
import json, re, subprocess, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE_DIR = ROOT / "exams/ccao-f"
THEME = re.compile(r"^テーマ[：:]\s*")
AREAS = {"c1": "コース：旅を始める", "c2": "コース：製品を学ぶ", "c3": "コース：AI に精通する", "c4": "コース：API で構築する"}
STEPS = {"0": "ステップ 0：入口", "1": "ステップ 1：基礎", "2": "ステップ 2：道具を整える", "3": "ステップ 3：職種で習熟",
         "4": "ステップ 4：発展", "9": "ステップ 9：追加"}


def slugify(s):
    """VitePress の見出しの印（id）と同じ規則。違うと test_site.py が不合格になる。"""
    s = re.sub(r"[\u0300-\u036f\x00-\x1f]", "", unicodedata.normalize("NFKD", s))
    s = re.sub(r"[\s~`!@#$%^&*()\-_+=\[\]{}|\\;:\"'“”‘’<>,.?/]+", "-", s).strip("-")
    return re.sub(r"^(\d)", r"_\1", s).lower()


def headings(md):
    """(行番号, 段, 見出しの文)。コードの枠の中は見ない。"""
    code = False
    for n, line in enumerate(md.split("\n")):
        if line.lstrip().startswith("```"):
            code = not code
        m = None if code else re.match(r"(#{1,6})\s+(.+?)\s*$", line)
        if m:
            yield n, len(m.group(1)), m.group(2)


def slugs(md):
    """行番号 → 印。同じ文の見出しは、サイトと同じく -1、-2 を足す。"""
    out, used = {}, set()
    for n, _, text in headings(md):
        base = slug = slugify(re.sub(r"`|\*\*|\[([^\]]*)\]\([^)]*\)", r"\1", text))
        i = 1
        while slug in used:
            slug, i = f"{base}-{i}", i + 1
        used.add(slug)
        out[n] = slug
    return out


def memos():
    """フォルダ → {title, themes: {テーマ名: 印}}。コースが先、次がステップ。"""
    out = {}
    for top in ("courses", "steps"):
        for f in sorted((ROOT / top).glob("**/02_explanation_memo.md")):
            md = f.read_text(encoding="utf-8")
            ids = slugs(md)
            title = next((t for _, lv, t in headings(md) if lv == 1), f.parent.name)
            out[f.parent.relative_to(ROOT).as_posix()] = {
                "title": re.sub(r"^解説メモ[：:]\s*", "", title),
                "themes": {THEME.sub("", t): ids[n] for n, lv, t in headings(md) if lv == 2 and THEME.match(t)}}
    return out


def link(text, path):
    return f"[{text.replace('[', '［').replace(']', '］')}]({path})"


def exam(name):
    r = subprocess.run(["node", str(ROOT / "tools/exam_parser.cjs"), "json", str(ROOT / "exams" / name / "questions.md")],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def topics_index():
    refs = {}                                                       # (フォルダ, 印) → ["CCAR-F Q1", …]
    for name in ("ccar-f", "ccao-f"):
        for q in exam(name)["questions"]:
            for href, slug in re.findall(r"\]\(\.\./\.\./([^)#]+)/02_explanation_memo\.md#([^)]+)\)", q["explain"]):
                refs.setdefault((href, slug), {}).setdefault(name.upper(), []).append(f"Q{q['id']}")
    data = memos()
    total = sum(len(m["themes"]) for m in data.values())
    out = ["###### [toTopPage](./README.md)", "# 講義メモの索引（テーマ別）", "",
           f"解説メモ {len(data)} 本の「テーマ」の一覧です（{total} テーマ）。テーマを押すと、解説メモのその見出しが開きます。",
           "このページは `python3 tools/build_topics.py` が作ります。直接は直しません。",
           "CCAO-F の試験ガイドの項目から引くときは、" + link("試験ガイド軸の索引", "exams/ccao-f/guide_index.md") + "を使います。"]
    group = None
    for folder, m in data.items():
        parts = folder.split("/")
        g = AREAS[parts[1][:2]] if parts[0] == "courses" else STEPS[re.match(r"s(\d+)_", parts[1]).group(1)]
        if g != group:
            group = g
            out += ["", "-----", f"## {g}"]
        out += ["", f"### {m['title']}", ""]
        for theme, slug in m["themes"].items():
            used = "／".join(f"{k} {'・'.join(v)}" for k, v in refs.get((folder, slug), {}).items())
            out.append("- " + link(theme, f"{folder}/02_explanation_memo.md#{slug}") + (f"（{used}）" if used else ""))
    return "\n".join(out) + "\n"


def guide_map():
    return json.loads((GUIDE_DIR / "guide_map.json").read_text(encoding="utf-8"))


def guide_index(conf):
    data, bank = memos(), exam("ccao-f")
    out = ["###### [toTopPage](../README.md)", "###### [toREADME](./README.md)",
           "# CCAO-F 試験ガイドから引く講義メモの索引", "",
           f"[公式の試験ガイド]({conf['guide']['url']}) {conf['guide']['version']}（{conf['guide']['effective']} 発効、確認日 {conf['guide']['checked']}）の項目から、関係する講義メモと問題を引きます。",
           "項目の説明は、このリポジトリの言葉で短くまとめたものです。正確な内容は、公式のガイドを読んでください。",
           "どの講義が関係するかは、このリポジトリでの判断です。公式の指定ではありません。",
           "このページは `python3 tools/build_topics.py` が `guide_map.json` から作ります。直接は直しません。"]
    codes = sorted({q["code"] for q in bank["questions"]})
    if codes != sorted(conf["skills"]):
        sys.exit(f"guide_map.json の項目が、問題の項目番号と違います: {sorted(set(codes) ^ set(conf['skills']))}")
    for d, name in sorted(bank["domains"].items(), key=lambda x: int(x[0])):
        out += ["", "-----", f"## 分野{d}：{name}（{conf['weights'][d]}%）"]
        for code in [c for c in codes if c.split(".")[0] == d]:
            skill, qs = conf["skills"][code], [q for q in bank["questions"] if q["code"] == code]
            out += ["", f"### {code} {qs[0]['theme']}", "", skill["summary"], ""]
            for ref in skill["memos"]:
                m = data.get(ref["dir"])
                if not m or ref["theme"] not in m["themes"]:
                    sys.exit(f"guide_map.json の {code}: 見出しがありません: {ref['dir']} / {ref['theme']}")
                out.append("- " + link(f"{m['title']} › {ref['theme']}", f"../../{ref['dir']}/02_explanation_memo.md#{m['themes'][ref['theme']]}"))
            if not skill["memos"]:
                out.append("- 対応する講義なし")
            if skill.get("note"):
                out += ["", f"補足：{skill['note']}"]
            out += ["", f"原本：[試験ガイド]({conf['guide']['url']}) の {code}"]
            out += ["", "問題：" + "・".join(f"Q{q['id']}" for q in qs)]
    return "\n".join(out) + "\n"


def outputs():
    return {ROOT / "topics.md": topics_index(), GUIDE_DIR / "guide_index.md": guide_index(guide_map())}


def main():
    stale = 0
    for path, text in outputs().items():
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                print(f"古い: {path.relative_to(ROOT)}")
                stale += 1
        else:
            path.write_text(text, encoding="utf-8")
            print(f"作成: {path.relative_to(ROOT)}")
    sys.exit(1 if stale else 0)


if __name__ == "__main__":
    main()
