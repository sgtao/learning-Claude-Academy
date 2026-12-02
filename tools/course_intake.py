#!/usr/bin/env python3
"""コース 1 件のレッスン原本を取得し、courses/ の木に置いて連結する（v0-0-2-M1。変更 2）。

使い方:  python3 tools/course_intake.py <コースの slug> [--refetch]
  例:    python3 tools/course_intake.py introduction-to-subagents

やること（順に。取得が止まったら、そこで止まって理由を出す）:
  1. 1_sources の一覧（courses.json）から、コースとレッスンを読む。レッスンは kind=lesson だけ（クイズ・バッジ・complete は数えない）
  2. 分野・番号から ID を決める（例：サブエージェント入門 → c2-09。分野 c2_products、フォルダ 09_<slug>）
  3. レッスンを 1 件ずつ取る（ced-url-to-md の fetch_convert → add_frontmatter。1 秒の待ち）
     → courses/<分野>/<NN>_<コース>/00_course-overview/00_lessons/NN_<レッスンの slug>.md
  4. 本文の字数を数える（tools/common.py の body_text_chars。300 字未満は「薄い」）
  5. 連結する → 00_course-overview/00_originals/<コースの slug>.md。レッスンごとに「## Lnn 題名（slug）」の見出し
  6. courses/lessons.csv の、このコースの行を作り直す（ほかのコースの行は触らない）

ID・フォルダの形は PLAN.md の 4 節。台帳（ledger.csv）には足さない（コースの行は別に足す）。
終了コード: 0＝全件取れた / 1＝取得が止まった / 2＝引数の誤り
"""
import csv, json, re, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, body_text_chars, body_of, find_ced, today   # noqa: E402

COURSES_DIR = ROOT / "courses"
LESSONS_CSV = COURSES_DIR / "lessons.csv"
CATALOG = ROOT.parent / "01_sources" / "1202-02_academy-courses-catalog"
LESSON_COLS = ["course_id", "no", "slug", "title", "section", "url", "status", "chars", "fetched_on"]
LESSON_STATUSES = ["取得済", "薄い", "失敗"]
NON_LESSON_SLUGS = {"complete", "badge", "certificate-of-completion", "course-quiz"}
THIN_CHARS = 300
OVERVIEW = "00_course-overview"

# 分野（一覧の表の「分野」の列）→ フォルダ名と番号（ID の c<番号>）
BUNYA = {
    "旅を始める": ("c1_getting-started", 1),
    "製品を学ぶ": ("c2_products", 2),
    "AI に精通する": ("c3_ai-fluency", 3),
    "API で構築する": ("c4_api", 4),
}
LESSON_HEADING_RE = re.compile(r"^## L(\d{2}) .+（[a-z0-9\-]+）$", re.M)


# ---- 純粋な関数（検査から使う）----

def is_lesson_kind(lesson):
    """レッスンか。クイズ・バッジ・修了の印は、レッスンに数えない。"""
    return lesson.get("kind") == "lesson" and lesson.get("slug") not in NON_LESSON_SLUGS


def lesson_heading(no, slug, title):
    return f"## L{no:02d} {title}（{slug}）"


def build_concat(course_slug, lessons, course_title="", course_url=""):
    """レッスン（no・slug・title・body）を順に連結した原本の本文（frontmatter 付き）。"""
    out = ["---", f'title: "{course_title or course_slug}（レッスン原本の連結）"', f'source_url: "{course_url}"',
           "source_format: html", "conversion: direct", f"lessons: {len(lessons)}",
           f"retrieved_at: {today()}", "---", "", f"# {course_slug}（レッスン原本の連結）", ""]
    for l in lessons:
        out += [lesson_heading(l["no"], l["slug"], l["title"]), "", l["body"].strip(), ""]
    return "\n".join(out).rstrip() + "\n"


def check_original_headings(text, expected):
    """連結原本の見出し「## Lnn 題名（slug）」が、expected 件あり、Lnn が 01 から順か。エラーの一覧を返す。"""
    nums = [int(n) for n in LESSON_HEADING_RE.findall(text)]
    errors = []
    if len(nums) != expected:
        errors.append(f"見出し「## Lnn 題名（slug）」が {len(nums)} 件（期待 {expected} 件）")
    if nums != list(range(1, len(nums) + 1)):
        errors.append(f"見出しの番号が 01 から順になっていない: {nums}")
    return errors


def course_meta(course_slug, catalog=CATALOG):
    """コースの ID・分野のフォルダ・グループのフォルダ名を、一覧（README の表）から決める。"""
    rd = (catalog / "README.md").read_text(encoding="utf-8")
    for line in rd.split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) > 3 and f"`{course_slug}`" in cells:
            num = int(cells[0]); bunya, cn = BUNYA[cells[1]]
            return {"id": f"c{cn}-{num:02d}", "bunya": bunya, "group": f"{num:02d}_{course_slug}",
                    "num": num}
    raise SystemExit(f"一覧に無いコース: {course_slug}")


def course_id_for(course_slug, catalog=CATALOG):
    return course_meta(course_slug, catalog)["id"]


def course_id_from_paths(bunya, group):
    """フォルダの名前から ID（c2_products/09_x → c2-09）。lessons.csv との照合に使う。"""
    return f"c{bunya.split('_')[0][1:]}-{group[:2]}"


def page_dir(meta):
    return COURSES_DIR / meta["bunya"] / meta["group"] / OVERVIEW


def read_lessons_csv():
    if not LESSONS_CSV.exists():
        return []
    with open(LESSONS_CSV, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_lessons_csv(rows):
    LESSONS_CSV.parent.mkdir(parents=True, exist_ok=True)
    with open(LESSONS_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=LESSON_COLS)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in LESSON_COLS})


def check_course_tree(root=ROOT):
    """courses/ の木の検査。各コースで、00_lessons の件数・連結原本の見出し数・lessons.csv の件数が一致するか。"""
    errors = []
    courses = root / "courses"
    rows = []
    lcsv = courses / "lessons.csv"
    if lcsv.exists():
        with open(lcsv, encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
    for r in rows:
        if r.get("status") not in LESSON_STATUSES:
            errors.append(f"lessons.csv: 状態が決まったものでない: {r.get('course_id')} {r.get('slug')} {r.get('status')!r}")
    for bdir in sorted(p for p in courses.glob("c*_*") if p.is_dir()):
        for gdir in sorted(p for p in bdir.iterdir() if p.is_dir() and re.match(r"^\d\d_", p.name)):
            ov = gdir / OVERVIEW
            cid = course_id_from_paths(bdir.name, gdir.name)
            mine = [r for r in rows if r.get("course_id") == cid]
            ok_rows = [r for r in mine if r.get("status") != "失敗"]
            lessons_dir = ov / "00_lessons"
            n_files = len(list(lessons_dir.glob("[0-9][0-9]_*.md"))) if lessons_dir.is_dir() else 0
            orig = ov / "00_originals" / f"{gdir.name[3:]}.md"
            if not orig.is_file():
                errors.append(f"{cid}: 連結原本が無い: {orig.relative_to(root)}")
                continue
            errs = check_original_headings(orig.read_text(encoding="utf-8"), len(ok_rows))
            if n_files != len(ok_rows):
                errors.append(f"{cid}: 00_lessons の件数 {n_files} ≠ lessons.csv の取得済・薄い {len(ok_rows)}")
            errors += [f"{cid}: {e}" for e in errs]
    return errors


# ---- 取得（ネットワークを使う）----

def run(args):
    return subprocess.run(args, capture_output=True, text=True)


def fetch_lesson(url, dest):
    """1 レッスンを取り、frontmatter を付けて dest に置く。失敗なら理由（文字列）を返す。"""
    fetch = find_ced("fetch_convert.py"); addfm = find_ced("add_frontmatter.py")
    if not fetch or not addfm:
        return "ced-url-to-md のスクリプトが見つからない"
    raw = dest.with_name(f".{dest.name}.body.md")
    r = run(["uv", "run", "--python", "3.12", fetch, url, "-o", str(raw)])
    if r.returncode != 0 or not raw.exists():
        return "取得できない: " + (r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "理由不明")
    r2 = run(["uv", "run", "--python", "3.12", addfm, str(raw), "--url", url, "--format", "html",
              "--conversion", "direct", "-o", str(dest)])
    raw.unlink(missing_ok=True)
    if r2.returncode != 0:
        return "frontmatter を付けられない: " + r2.stderr.strip()[-200:]
    return None


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith("-"):
        print(__doc__); sys.exit(2)
    slug = a[0]; refetch = "--refetch" in a
    catalog = json.loads((CATALOG / "courses.json").read_text(encoding="utf-8"))
    course = next((c for c in catalog["courses"] if c.get("slug") == slug), None)
    if not course:
        print(f"[stop] 一覧に無いコース: {slug}"); sys.exit(2)
    meta = course_meta(slug)
    ov = page_dir(meta)
    (ov / "00_lessons").mkdir(parents=True, exist_ok=True)
    (ov / "00_originals").mkdir(parents=True, exist_ok=True)
    lessons = [l for l in course["lessons"] if is_lesson_kind(l)]
    t0 = time.time(); got = []; failed = []; consec = 0; rows_keep = [r for r in read_lessons_csv() if r["course_id"] != meta["id"]]
    for i, l in enumerate(lessons, 1):
        dest = ov / "00_lessons" / f"{i:02d}_{l['slug']}.md"
        url = f"{course['url']}/{l['slug']}"
        ts = time.time()
        if dest.exists() and dest.stat().st_size > 0 and not refetch:
            err = None
        else:
            err = fetch_lesson(url, dest)
            time.sleep(1)                                 # 1 秒の待ち（取得の間隔）
        secs = time.time() - ts
        if err:
            # 失敗は記録して次へ進む。3 件続けて失敗したら、取得がブロックされたとみて止まる（PLAN の止まる条件）
            failed.append({"course_id": meta["id"], "no": str(i), "slug": l["slug"], "title": l["title"],
                           "section": l["section"], "url": url, "status": "失敗", "chars": "", "fetched_on": today()})
            print(f"[fail] {i:02d} {l['slug']}: {err}（{secs:.1f} 秒）")
            consec += 1
            if consec >= 3:
                write_lessons_csv(rows_keep + got_rows(meta, got) + failed)
                print("[stop] 3 件続けて失敗：取得がブロックされた可能性。止まる（lessons.csv に失敗を記録）"); sys.exit(1)
            continue
        consec = 0
        chars = body_text_chars(dest)
        got.append({"no": i, "slug": l["slug"], "title": l["title"], "section": l["section"], "url": url,
                    "chars": chars, "body": body_of(dest), "secs": round(secs, 1), "dest": dest,
                    "status": "薄い" if chars < THIN_CHARS else "取得済"})
        print(f"{i:02d} {l['slug']}: {chars} 字 {secs:.1f} 秒")
    text = build_concat(slug, got, course.get("title", ""), course.get("url", ""))
    (ov / "00_originals" / f"{slug}.md").write_text(text, encoding="utf-8")
    write_lessons_csv(rows_keep + got_rows(meta, got) + failed)
    errs = check_original_headings(text, len(got))
    print(f"ID {meta['id']}：レッスン {len(got)} 件。連結 → {(ov / '00_originals' / (slug + '.md')).relative_to(ROOT)}")
    print(f"取得の合計 {time.time() - t0:.1f} 秒（今回取らなかった件は保存分を使った）")
    print("見出しの検査:", "OK" if not errs else errs)
    sys.exit(0 if not errs else 1)


def got_rows(meta, got):
    return [{"course_id": meta["id"], "no": str(g["no"]), "slug": g["slug"], "title": g["title"],
             "section": g["section"], "url": g["url"], "status": g["status"], "chars": str(g["chars"]),
             "fetched_on": today()} for g in got]


if __name__ == "__main__":
    main()
