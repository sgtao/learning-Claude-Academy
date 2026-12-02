#!/usr/bin/env python3
"""Academy（ja）の全コースの一覧と、各コースのレッスン一覧を取り、前回との差分を出す（v0-0-2-M2。変更 6）。

使い方:
  python3 tools/course_catalog.py [--date YYYY-MM-DD] [--prev <前回の JSON>] [--html-cache <フォルダ>]

やること:
  1. https://academy.claude.com/ja/courses と各コースのページを取る（01_sources の fetch_courses.py の解析を使う。1 秒の待ち）
  2. catalog/courses-<日付>.json に書く（一覧と、コースごとのレッスン・クイズ・バッジ）
  3. 前回（既定は 01_sources の courses.json）と比べ、コースの追加・削除、レッスンの追加・削除・順序・モジュール名の変化を
     catalog/diff-<日付>.md に書く。差分は報告だけ。台帳・lessons.csv には自動では足さない（PLAYBOOK 判断の基準 7）

終了コード: 0＝取れた（差分の有無は問わない） / 1＝取得が止まった / 2＝引数の誤り
"""
import argparse, datetime, importlib.util, json, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent / "01_sources" / "1202-02_academy-courses-catalog"
CATALOG_DIR = ROOT / "catalog"


def _load_fetch_courses():
    spec = importlib.util.spec_from_file_location("fetch_courses", SRC / "fetch_courses.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def fetch_all(html_cache: Path):
    fc = _load_fetch_courses()
    html_cache.mkdir(parents=True, exist_ok=True)
    idx = fc.parse_index(fc.get(fc.BASE + "/ja/courses", html_cache / "courses.html"))
    slugs = []
    for e in idx:
        if "slug" in e and e["slug"] not in slugs:
            slugs.append(e["slug"])
    courses = []
    for s in slugs:
        c = fc.parse_course(s, fc.get(f"{fc.BASE}/ja/courses/{s}", html_cache / f"c_{s}.html"))
        c["slug"] = s
        c["url"] = f"{fc.BASE}/ja/courses/{s}"
        courses.append(c)
    return {"index": idx, "courses": courses}


def diff(prev, new):
    """前回との差分（コースの追加・削除、レッスンの追加・削除・順序・モジュールの変化）。"""
    pc = {c["slug"]: c for c in prev["courses"]}
    nc = {c["slug"]: c for c in new["courses"]}
    out = {"courses_added": sorted(set(nc) - set(pc)), "courses_removed": sorted(set(pc) - set(nc)), "changed": []}
    for s in sorted(set(pc) & set(nc)):
        a = [(l["slug"], l["kind"], l.get("section", "")) for l in pc[s]["lessons"]]
        b = [(l["slug"], l["kind"], l.get("section", "")) for l in nc[s]["lessons"]]
        if a == b:
            continue
        sa, sb = {x[0] for x in a}, {x[0] for x in b}
        out["changed"].append({
            "slug": s,
            "lessons_before": sum(1 for x in a if x[1] == "lesson"),
            "lessons_after": sum(1 for x in b if x[1] == "lesson"),
            "added": sorted(sb - sa), "removed": sorted(sa - sb),
            "order_or_section_changed": sa == sb and a != b,
        })
    return out


def write_diff_md(path: Path, date: str, prev_label: str, d: dict):
    L = [f"# コース一覧の差分（{date}）", "", f"- 前回：{prev_label}", ""]
    L.append(f"- 追加されたコース：{len(d['courses_added'])} 件 {d['courses_added']}")
    L.append(f"- 消えたコース：{len(d['courses_removed'])} 件 {d['courses_removed']}")
    L.append(f"- 中身が変わったコース：{len(d['changed'])} 件")
    L.append("")
    if d["changed"]:
        L += ["| コース | レッスン数（前→後） | 追加 | 削除 | 順序・モジュールの変化 |", "|---|---|---|---|---|"]
        for c in d["changed"]:
            L.append(f"| {c['slug']} | {c['lessons_before']}→{c['lessons_after']} | {', '.join(c['added']) or '－'} | {', '.join(c['removed']) or '－'} | {'あり' if c['order_or_section_changed'] else '－'} |")
    L += ["", "差分は報告だけ。台帳・lessons.csv には、ここから自動では足さない（人が確かめてから足す）。"]
    path.write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    ap.add_argument("--prev", default=str(SRC / "courses.json"))
    ap.add_argument("--html-cache", default=None)
    a = ap.parse_args()
    cache = Path(a.html_cache) if a.html_cache else Path(f"/tmp/academy-html-{a.date}")
    try:
        new = fetch_all(cache)
    except SystemExit as e:
        print(f"[stop] {e}"); sys.exit(1)
    CATALOG_DIR.mkdir(exist_ok=True)
    out = CATALOG_DIR / f"courses-{a.date}.json"
    out.write_text(json.dumps(new, ensure_ascii=False, indent=1), encoding="utf-8")
    prev = json.loads(Path(a.prev).read_text(encoding="utf-8"))
    d = diff(prev, new)
    write_diff_md(CATALOG_DIR / f"diff-{a.date}.md", a.date, a.prev, d)
    n_less = sum(1 for c in new["courses"] for l in c["lessons"] if l["kind"] == "lesson")
    print(json.dumps({"courses": len(new["courses"]), "lesson_links_kind_lesson": n_less,
                      "added": d["courses_added"], "removed": d["courses_removed"], "changed": len(d["changed"]),
                      "json": str(out.relative_to(ROOT))}, ensure_ascii=False))
    sys.exit(0)


if __name__ == "__main__":
    main()
