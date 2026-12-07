#!/usr/bin/env python3
"""一括の変更の後に走らせる全体検査。全 test_*.py、全体を見る check_*.py、台帳で「完了」の全ページの page_status。

使い方:  python3 tools/check_all.py                  （全部）
         python3 tools/check_all.py --page <フォルダ>  （1 ページの page_status の判定だけ）
不合格が 1 つでもあれば終了コードは 1。原本が無いページは「未確認」と数え、合格にしない（手元のマシンでだけ通る）。
check_numbers は page_status の中で見る。check_claims（件数の検査）はまだ無い。
"""
import subprocess
import sys
import time
from pathlib import Path

from common import ROOT, read_ledger
from page_status import page_status

# 全体を見る check_*.py は全部走らせる。check_numbers.py はページが要るので page_status の中で見る
CHECKS = sorted(f.name for f in (ROOT / "tools").glob("check_*.py") if f.name not in ("check_all.py", "check_numbers.py"))


def page_problems(s):
    """page_status の結果から、不合格の理由の一覧を返す。"""
    if not s.get("has_dir"):
        return ["フォルダが無い"]
    p = []
    if not s.get("has_original"):
        p.append("原本が無く未確認")
    if s.get("memo") != "12 PASS":
        p.append(f"解説メモ：{s.get('memo') or '無い'}")
    if s.get("lint") != 0:
        p.append(f"スライド：{s.get('slides') or '無い'}")
    if s.get("numbers_missing") != []:
        p.append(f"出典の無い数字：{s.get('numbers_missing')}")
    if s.get("links_broken") != 0:
        p.append(f"リンク切れ：{s.get('links_broken')}")
    return p


def main():
    a = sys.argv[1:]
    if a[:1] == ["--page"]:
        p = page_problems(page_status(a[1]))
        print("\n".join(p) or "合格")
        sys.exit(1 if p else 0)
    start = time.time()
    failed = []
    for name in sorted(f.name for f in (ROOT / "tools").glob("test_*.py")) + CHECKS:
        r = subprocess.run([sys.executable, str(ROOT / "tools" / name)], cwd=ROOT, capture_output=True, text=True)
        print(f"{'OK' if r.returncode == 0 else 'NG'} {name}", flush=True)
        if r.returncode:
            failed.append(name)
            print("\n".join((r.stdout + r.stderr).strip().split("\n")[-8:]))
    rows = [r for r in read_ledger()[1] if r["status"] == "完了"]
    bad = 0
    for r in rows:
        p = page_problems(page_status(ROOT / r["page_dir"]))
        if p:
            bad += 1
            print(f"NG {r['id']} {r['page_dir']}: " + "／".join(p), flush=True)
    print(f"検査 {len(failed)} 本が不合格／完了ページ {len(rows)} 件中 {bad} 件が不合格／{time.time() - start:.0f} 秒")
    sys.exit(1 if failed or bad else 0)


if __name__ == "__main__":
    main()
