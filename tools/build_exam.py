#!/usr/bin/env python3
"""模擬テストの画面 exams/quiz.html を作る。問題の中身は、開くたびに exams/<名前>/questions.md から読む。

quiz.html に入れるもの：ひな形（exam_template.html）、パーサ（exam_parser.cjs）、設定（exams/sets.json）、
questions.md の写し（ネットに出られないときと、ファイルを直接開いたときに使う）。

使い方:  python3 tools/build_exam.py           作り直す
         python3 tools/build_exam.py --check   古ければ終了コード 1
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAMS = ROOT / "exams"
TOOLS = Path(__file__).resolve().parent
# 前の版で公開した URL（exams/ccao-f/quiz.html）は、新しい画面へ送る
MOVED = ["ccao-f"]


def read(path):
    return path.read_text(encoding="utf-8")


def embed(value):
    """<script> の中に置く JSON。問題文に </script> や <!-- があっても、画面が壊れないように、< を \\u003c にする。"""
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c")


def render():
    conf = json.loads(read(EXAMS / "sets.json"))
    for s in conf["sets"]:
        s["md"] = read(EXAMS / s["dir"] / "questions.md")
    html = read(TOOLS / "exam_template.html").replace("__TITLE__", "模擬テスト（非公式の予想問題）")
    return html.replace("__PARSER__", read(TOOLS / "exam_parser.cjs").strip()).replace("__DATA__", embed(conf))


def redirect(name):
    to = f"../quiz.html?set={name}"
    return (f'<!DOCTYPE html>\n<html lang="ja"><head><meta charset="utf-8"><title>模擬テスト</title>'
            f'<meta http-equiv="refresh" content="0; url={to}"></head>\n'
            f'<body><p>場所が変わりました：<a href="{to}">模擬テストを開く</a></p></body></html>\n')


def outputs():
    return {EXAMS / "quiz.html": render(), **{EXAMS / n / "quiz.html": redirect(n) for n in MOVED}}


def main():
    stale = 0
    for path, html in outputs().items():
        if "--check" in sys.argv:
            if not path.exists() or read(path) != html:
                print(f"古い: {path.relative_to(ROOT)}")
                stale += 1
        else:
            path.write_text(html, encoding="utf-8")
            print(f"作成: {path.relative_to(ROOT)}")
    sys.exit(1 if stale else 0)


if __name__ == "__main__":
    main()
