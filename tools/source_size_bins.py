#!/usr/bin/env python3
"""01_source.md の行数で、解説フォルダ（解説メモ 1 件 = 1 フォルダ）を 3 つに分けて数える。

使い方:
  python3 tools/source_size_bins.py                 # 分布の表（領域 × 区分）と、区分ごとの件数
  python3 tools/source_size_bins.py --list          # 区分ごとのフォルダ一覧（行数の大きい順）
  python3 tools/source_size_bins.py --csv out.csv   # 全フォルダの行数と区分を CSV に書く
  python3 tools/source_size_bins.py --json          # 機械で読む用
  python3 tools/source_size_bins.py --lo 300 --hi 800   # 境目を変える（既定：300・800）

区分（行数 n。n は 01_source.md の行数 = 改行で区切った行の数。空行も数える）
  1 = n < 300 ／ 2 = 300 <= n < 800 ／ 3 = n >= 800
数える対象：courses/・steps/ の下で、解説メモ（02_explanation_memo.md）と 01_source.md が同じフォルダにあるもの。
            .work/ の下（作業の残り）は数えない。
"""
import argparse, csv, json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = "01_source.md"
MEMO = "02_explanation_memo.md"


def count_lines(path):
    """行数。末尾に改行が無い最後の行も 1 行と数える。"""
    return len(Path(path).read_text(encoding="utf-8").splitlines())


def bin_of(n, lo=300, hi=800):
    if lo >= hi:
        raise ValueError("lo は hi より小さくする")
    return 1 if n < lo else (2 if n < hi else 3)


def area_of(rel):
    """courses/c2_products/... → c2_products、steps/s9_added/... → s9_added"""
    parts = rel.parts
    return parts[1] if len(parts) > 1 else parts[0]


def kind_of(rel):
    return "コース概要" if rel.name == "00_course-overview" else ("コースのレッスン" if rel.parts[0] == "courses" else "ステップのページ")


def collect(root=ROOT, lo=300, hi=800):
    rows = []
    for top in ("courses", "steps"):
        base = Path(root) / top
        if not base.is_dir():
            continue
        for src in sorted(base.rglob(SOURCE)):
            if ".work" in src.relative_to(root).parts:
                continue
            folder = src.parent
            if not (folder / MEMO).is_file():
                continue
            rel = folder.relative_to(root)
            n = count_lines(src)
            rows.append({"folder": str(rel), "area": area_of(rel), "kind": kind_of(rel), "lines": n, "bin": bin_of(n, lo, hi)})
    return rows


def summarize(rows):
    total = Counter(r["bin"] for r in rows)
    by_area = {}
    for r in rows:
        by_area.setdefault(r["area"], Counter())[r["bin"]] += 1
    by_kind = {}
    for r in rows:
        by_kind.setdefault(r["kind"], Counter())[r["bin"]] += 1
    lines = sorted(r["lines"] for r in rows)
    return {"n": len(rows), "total": dict(total), "by_area": {k: dict(v) for k, v in by_area.items()},
            "by_kind": {k: dict(v) for k, v in by_kind.items()},
            "lines": {"min": lines[0], "median": lines[len(lines) // 2], "max": lines[-1], "sum": sum(lines)} if lines else {}}


def table(title, groups, labels):
    out = [title, "  " + "区分".ljust(20) + "".join(f"{l:>8}" for l in labels) + f"{'計':>8}"]
    for name, c in groups:
        out.append("  " + name.ljust(20 - sum(1 for ch in name if ord(ch) > 255)) + "".join(f"{c.get(i, 0):>8}" for i in (1, 2, 3)) + f"{sum(c.values()):>8}")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("--lo", type=int, default=300)
    ap.add_argument("--hi", type=int, default=800)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--csv")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    rows = collect(a.root, a.lo, a.hi)
    s = summarize(rows)
    if a.csv:
        with open(a.csv, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["folder", "area", "kind", "lines", "bin"])
            w.writeheader()
            w.writerows(sorted(rows, key=lambda r: (r["bin"], -r["lines"])))
    if a.json:
        print(json.dumps({"lo": a.lo, "hi": a.hi, **s}, ensure_ascii=False, indent=2))
        return 0
    labels = [f"1:<{a.lo}", f"2:<{a.hi}", f"3:{a.hi}+"]
    print(f"対象：解説フォルダ {s['n']} 件（01_source.md の行数。境目 {a.lo}・{a.hi}）")
    if s["lines"]:
        print(f"行数：最小 {s['lines']['min']}／中央値 {s['lines']['median']}／最大 {s['lines']['max']}／合計 {s['lines']['sum']}")
    print(table("\n全体", [("全体", Counter(s["total"]))], labels))
    print(table("\n領域別", sorted((k, Counter(v)) for k, v in s["by_area"].items()), labels))
    print(table("\n種類別", sorted((k, Counter(v)) for k, v in s["by_kind"].items()), labels))
    if a.list:
        for b in (1, 2, 3):
            print(f"\n区分 {b}（{sum(1 for r in rows if r['bin'] == b)} 件）")
            for r in sorted((r for r in rows if r["bin"] == b), key=lambda r: -r["lines"]):
                print(f"  {r['lines']:>5}  {r['folder']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
