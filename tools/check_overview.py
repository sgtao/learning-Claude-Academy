#!/usr/bin/env python3
"""courses/README.md（コース全体の概要ページ）の検査（v0-0-2 の合格条件 7。標準ライブラリだけ）。

確かめること:
  1. 一覧（01_sources/1202-02_academy-courses-catalog/README.md）の 29 コースすべてに、表の行が 1 つある
     行には、ID（c1-01 の形）・slug・所要時間（一覧の「時間」の文字）・分野の名前が含まれる
  2. 表の見出しに「学ぶ順」「所要時間」「既存」の列がある
  3. 「既存」の列が、どの行も空でない（対応が無いときは「―」と書く）
  4. 古い文（「今はサブエージェント入門（c2-09）だけ」）が残っていない

使い方:  python3 tools/check_overview.py [README のパス]
終了コード: 0＝合格 / 1＝不合格
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CATALOG = ROOT.parent / "01_sources" / "1202-02_academy-courses-catalog" / "README.md"
BUNYA_NO = {"旅を始める": 1, "製品を学ぶ": 2, "AI に精通する": 3, "API で構築する": 4}
STALE = ["今はサブエージェント入門（c2-09）だけ"]
NEED_COLS = ["学ぶ順", "所要時間", "既存"]


def catalog_courses(text):
    """一覧の表から (ID, 分野, slug, 時間) の一覧を返す。"""
    out = []
    for line in text.split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) > 6 and cells[0].isdigit() and cells[1] in BUNYA_NO:
            out.append((f"c{BUNYA_NO[cells[1]]}-{int(cells[0]):02d}", cells[1],
                        cells[3].strip("`"), cells[5]))
    return out


def check(readme_text, courses):
    errors = []
    lines = readme_text.split("\n")
    header = next((l for l in lines if l.startswith("|") and all(c in l for c in NEED_COLS)), None)
    if header is None:
        errors.append(f"表の見出しに {'・'.join(NEED_COLS)} の列が無い")
        hcells = []
    else:
        hcells = [c.strip() for c in header.strip().strip("|").split("|")]
    ex_col = next((i for i, c in enumerate(hcells) if "既存" in c), None)
    for cid, bunya, slug, tm in courses:
        rows = [l for l in lines if l.startswith("|") and f"{cid}" in l and slug in l]
        if len(rows) != 1:
            errors.append(f"{cid} {slug}: 表の行が {len(rows)} 件（1 件のはず）")
            continue
        row = rows[0]
        if tm not in row:
            errors.append(f"{cid}: 所要時間「{tm}」が行に無い")
        if bunya not in row and bunya not in _section_of(lines, row):
            errors.append(f"{cid}: 分野「{bunya}」が行にも見出しにも無い")
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if ex_col is not None and (len(cells) <= ex_col or not cells[ex_col]):
            errors.append(f"{cid}: 「既存」の列が空（対応が無いときは「―」）")
    for s in STALE:
        if s in readme_text:
            errors.append(f"古い文が残っている: {s}")
    return errors


def _section_of(lines, row):
    """表の行の直前にある見出し（#）の行。"""
    idx = lines.index(row)
    for i in range(idx, -1, -1):
        if lines[i].startswith("#"):
            return lines[i]
    return ""


def main(argv):
    path = Path(argv[1]) if len(argv) > 1 else ROOT / "courses" / "README.md"
    courses = catalog_courses(CATALOG.read_text(encoding="utf-8"))
    if len(courses) != 29:
        print(f"不合格: 一覧から読めたコースが {len(courses)} 件（29 件のはず）")
        return 1
    errors = check(path.read_text(encoding="utf-8"), courses)
    for e in errors:
        print(f"不合格: {e}")
    print(f"{path.name}: コース {len(courses)} 件を照合 ／ 不合格 {len(errors)} 件")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
