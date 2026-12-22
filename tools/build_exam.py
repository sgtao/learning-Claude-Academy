#!/usr/bin/env python3
"""模擬テストの正本 exams/<名前>/questions.md から、ブラウザで解く quiz.html を作る。

使い方:  python3 tools/build_exam.py           quiz.html を作り直す
         python3 tools/build_exam.py --check   古ければ終了コード 1
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAMS = ROOT / "exams"
TEMPLATE = Path(__file__).resolve().parent / "exam_template.html"
# 問題集ごとの設定（Markdown に書かないもの）
SETS = {"ccao-f": {"id": "ccao", "short": "CCAO-F", "key": "ccao-quiz-v1",
                   "splits": [["p1", "1回目（Q1〜Q25）", 1, 25], ["p2", "2回目（Q26〜Q48）", 26, 48],
                              ["p3", "3回目（Q49〜Q70）", 49, 70]]}}


def section(md, title):
    """「## 題」の下の本文（次の「## 」か、区切りの「---」まで）。"""
    m = re.search(rf"^## {re.escape(title)}\n(.*?)(?=^## |^---$|\Z)", md, re.M | re.S)
    if not m:
        raise ValueError(f"節がない: {title}")
    return m.group(1).strip()


def blocks(part, head):
    """head に合う見出しごとに、(match, 本文) を返す。"""
    for m in re.finditer(head, part, re.M):
        body = re.split(r"^(?:#{1,3} |---$)", part[m.end():], maxsplit=1, flags=re.M)[0]
        yield m, body.strip()


def parse(md):
    if "\n# 問題編\n" not in md or "\n# 解答・解説編\n" not in md:
        raise ValueError("問題編か解答・解説編がない")
    front, rest = md.split("\n# 問題編\n", 1)
    asked, answered = rest.split("\n# 解答・解説編\n", 1)
    domains = {n: name for n, name in re.findall(r"^## 分野(\d)：(.+)$", asked, re.M)}
    table = {int(i): (a, c, t.strip()) for i, a, c, t in
             re.findall(r"\| (\d+) \| ([A-D]) \| (\d\.\d) ([^|]+?) (?=\|)", answered)}
    explain = {}
    for m, body in blocks(answered, r"^### Q(\d+) 正解 ([A-D])（.*$"):
        explain[int(m[1])] = (m[2], body)
    questions = []
    for m, body in blocks(asked, r"^### Q(\d+)（(.+?)）.*$"):
        i = int(m[1])
        opts = re.findall(r"^- ([A-D])\. (.+)$", body, re.M)
        text = body.split("\n- A. ")[0].strip()
        if [k for k, _ in opts] != list("ABCD") or not text:
            raise ValueError(f"Q{i}: 問題文か選択肢 A〜D がそろっていない")
        if i not in table or i not in explain or table[i][0] != explain[i][0] or not explain[i][1]:
            raise ValueError(f"Q{i}: 正解一覧と解説がそろっていない")
        answer, code, theme = table[i]
        questions.append({"id": i, "domain": int(code[0]), "scene": f"場面：{m[2]}", "v12": False, "text": text,
                          "options": [o for _, o in opts], "answer": answer, "code": code, "theme": theme,
                          "explain": explain[i][1]})
    if not questions or len(questions) != len(table):
        raise ValueError(f"問題の数が合わない: 問題 {len(questions)}、正解一覧 {len(table)}")
    title = re.search(r"^# (.+)$", front, re.M)
    meta = re.search(r"^作成日：.+$", front, re.M)
    if not title or not meta:
        raise ValueError("題か作成日の行がない")
    # HTML は Markdown の相対リンクを扱わないので、題だけを残す（公式の URL は残る）
    plain = lambda s: re.sub(r"\[([^\]]+)\]\((?!https?:)[^)]+\)", r"\1", s)
    return {"title": title[1], "meta": meta[0], "about": section(front, "この問題集について"),
            "review": section(answered, "復習の進め方"), "refs": plain(section(answered, "参照")),
            "domains": domains, "questions": questions}


def render(name, md):
    data = {"sets": [{**SETS[name], **parse(md)}]}
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return TEMPLATE.read_text(encoding="utf-8").replace("__TITLE__", f"{SETS[name]['short']} 非公式の予想問題クイズ").replace("__DATA__", js)


def main():
    stale = 0
    for name in SETS:
        out = EXAMS / name / "quiz.html"
        html = render(name, (EXAMS / name / "questions.md").read_text(encoding="utf-8"))
        if "--check" in sys.argv:
            if not out.exists() or out.read_text(encoding="utf-8") != html:
                print(f"古い: {out.relative_to(ROOT)}")
                stale += 1
        else:
            out.write_text(html, encoding="utf-8")
            print(f"作成: {out.relative_to(ROOT)}")
    sys.exit(1 if stale else 0)


if __name__ == "__main__":
    main()
