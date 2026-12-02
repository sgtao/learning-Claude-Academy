#!/usr/bin/env python3
"""コース単位の解説メモの検査（v0-0-2 の合格条件 4・5。標準ライブラリだけ）。

  条件 4: 台帳で「完了」のコースごとに、kind=lesson を 1 つ以上含むモジュール（section）の名前が、
          解説メモ（02_explanation_memo.md）か表紙（README.md）に 1 つも漏れずにある。
          section が仮の名前「レッスン」だけのコースは、モジュール 1 つとして扱い、検査しない
  条件 5: 差分の形の 11 コース（c3-16〜c3-24、c4-28、c4-29）の表紙に、「## 共通／差分」の節、
          その中の表（区分の列と 1 行以上）、基準のメモ（4-1・c3-13 または c4-25）への言及がある

使い方:  python3 tools/check_courses_memo.py        終了コード: 0＝合格 / 1＝不合格
"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAT = ROOT.parent / "01_sources" / "1202-02_academy-courses-catalog" / "courses.json"
DIFF_IDS = [f"c3-{n}" for n in range(16, 25)] + ["c4-28", "c4-29"]
BASE_WORDS = {"c3": ("4-1", "c3-13"), "c4": ("c4-25",)}
NON_LESSON = {"complete", "badge", "certificate-of-completion", "course-quiz"}


def modules(course):
    secs = []
    for l in course["lessons"]:
        if l.get("kind") == "lesson" and l.get("slug") not in NON_LESSON and l["section"] not in secs:
            secs.append(l["section"])
    return secs


def norm(s):
    return re.sub(r"\s+", "", s)


def check_modules(text, secs):
    t = norm(text)
    if secs == ["レッスン"]:
        return []
    return [s for s in secs if norm(s) not in t]


def check_diff(readme):
    errs = []
    m = re.search(r"^## 共通／差分\s*$(.*?)(?=^## |\Z)", readme, re.S | re.M)
    if not m:
        return ["「## 共通／差分」の節が無い"]
    body = m.group(1)
    if not re.search(r"^\|.*区分.*\|", body, re.M) or len(re.findall(r"^\|", body, re.M)) < 3:
        errs.append("節の中に、区分の列のある表（見出し・区切り・1 行以上）が無い")
    return errs


def main():
    cat = {c["slug"]: c for c in json.load(open(CAT, encoding="utf-8"))["courses"]}
    rows = [r for r in csv.DictReader(open(ROOT / "ledger.csv", encoding="utf-8")) if re.match(r"c\d-\d\d$", r["id"])]
    bad = 0
    n4 = n5 = 0
    for r in rows:
        if r["status"] != "完了":
            continue
        d = ROOT / r["page_dir"]
        text = "".join((d / f).read_text(encoding="utf-8") for f in ("02_explanation_memo.md", "README.md") if (d / f).is_file())
        miss = check_modules(text, modules(cat[r["slug"]]))
        n4 += 1
        for s in miss:
            bad += 1; print(f"不合格（条件 4）{r['id']}: モジュール「{s}」が解説メモにも表紙にも無い")
        if r["id"] in DIFF_IDS:
            n5 += 1
            readme = (d / "README.md").read_text(encoding="utf-8")
            errs = check_diff(readme)
            base = BASE_WORDS[r["id"][:2]]
            if not any(w in readme for w in base):
                errs.append(f"基準のメモ（{'・'.join(base)}）への言及が無い")
            for e in errs:
                bad += 1; print(f"不合格（条件 5）{r['id']}: {e}")
    print(f"条件 4：{n4} コースを照合 ／ 条件 5：{n5} コースを照合 ／ 不合格 {bad} 件")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
