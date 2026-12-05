#!/usr/bin/env python3
"""現行の解説メモと、作り直した解説メモを、機械で比べる（標準ライブラリのみ）。

使い方:  python3 tools/compare_memo.py <現行のページのフォルダ> <新版のフォルダ>
  新版のフォルダの 01_source.md の本文（<!-- source-body:start --> の後ろ）を原本として、次を見る。
  - 行数・字数、見出しの数、【補足】【推測】の数、「根拠」「該当箇所」の数
  - 原本のコード名（`…` で囲まれた語）と数字を、説明文がどれだけ拾ったか
  - 原本に無い数字（要確認。【補足】の数字や、集計で出る数も含むので、目で確かめる）
  比べるファイル：02_explanation_memo.md・11_question_and_answer.md
  終了コード：新版に「原本に無い数字」があれば 1、なければ 0（0 は「正しい」の証明ではない）
検査：tools/test_compare_memo.py
"""
import re, sys, unicodedata
from pathlib import Path

FILES = [("02_explanation_memo.md", "解説メモ"), ("11_question_and_answer.md", "Q&A")]
SOURCE_MARK = "<!-- source-body:start -->"


def norm(s):
    return unicodedata.normalize("NFKC", s)


def read(p):
    p = Path(p)
    return p.read_text(encoding="utf-8") if p.is_file() else ""


def body(t):
    i = t.find("## 解説")
    return t[i:] if i >= 0 else t


def source_body(folder):
    t = read(Path(folder) / "01_source.md")
    i = t.find(SOURCE_MARK)
    return t[i + len(SOURCE_MARK):] if i >= 0 else t


def tokens(t):
    """コード名（`…`）と数字。見出しの番号（L01・「1.」「1)」）は数字に数えない。"""
    t = norm(t)
    code = set(re.findall(r"`([^`\n]{2,60})`", t))
    t2 = re.sub(r"L\d+", "", t)
    t2 = re.sub(r"^\s*(?:#+\s*)?\d+[.)]", "", t2, flags=re.M)
    nums = set(re.findall(r"\d+(?:\.\d+)?", t2))
    return code, nums


def stats(t):
    t = body(t)
    return {
        "行": len(t.splitlines()),
        "字(空白除く)": len(re.sub(r"\s+", "", t)),
        "見出し##": len(re.findall(r"^## ", t, re.M)),
        "見出し###": len(re.findall(r"^### ", t, re.M)),
        "見出し####": len(re.findall(r"^#### ", t, re.M)),
        "【補足】": t.count("【補足】"),
        "【推測】": t.count("【推測】"),
        "根拠の行": len(re.findall(r"\*\*根拠\*\*", t)),
        "該当箇所": len(re.findall(r"該当箇所", t)),
    }


def coverage(t, scode, snums):
    b = norm(body(t))
    _, nums = tokens(body(t))
    return {
        "コード名": sum(1 for c in scode if c in b), "コード名の総数": len(scode),
        "数字": sum(1 for n in snums if re.search(r"(?<![\d.])" + re.escape(n) + r"(?!\d)", b)), "数字の総数": len(snums),
        "原本に無い数字": sorted((n for n in nums if n not in snums), key=lambda x: (len(x), x)),
    }


def compare(cur, new):
    """{ラベル: {"現行": {...}, "新版": {...}}, "原本": {...}}。"""
    cur, new = Path(cur), Path(new)
    scode, snums = tokens(source_body(new))
    res = {"原本": {"コード名": len(scode), "数字": len(snums)}}
    for fn, label in FILES:
        res[label] = {}
        for side, folder in (("現行", cur), ("新版", new)):
            t = read(folder / fn)
            res[label][side] = {**stats(t), **coverage(t, scode, snums)}
    return res


def has_problem(res):
    return any(res[label]["新版"]["原本に無い数字"] for _, label in FILES)


def report(res):
    out = [f"原本：コード名 {res['原本']['コード名']} 種・数字 {res['原本']['数字']} 種（新版の 01_source.md）", ""]
    for fn, label in FILES:
        r = res[label]
        out.append(f"■ {label}（{fn}）")
        out.append(f"  {'項目':<14}{'現行':>8}{'新版':>8}")
        for k in stats("").keys():
            out.append(f"  {k:<14}{r['現行'][k]:>8}{r['新版'][k]:>8}")
        for side in ("現行", "新版"):
            m = r[side]
            extra = m["原本に無い数字"]
            out.append(f"  {side}：原本のコード名を拾った {m['コード名']}/{m['コード名の総数']}、数字を拾った {m['数字']}/{m['数字の総数']}、"
                       f"原本に無い数字 {len(extra)} 件 {extra[:12]}{'…' if len(extra) > 12 else ''}")
        out.append("")
    out.append("要確認：新版に原本に無い数字があります（上の一覧を原本と照らす）" if has_problem(res) else "新版に原本に無い数字はありません")
    return "\n".join(out)


def main():
    a = sys.argv[1:]
    if len(a) != 2:
        print(__doc__); sys.exit(2)
    res = compare(a[0], a[1])
    print(report(res))
    sys.exit(1 if has_problem(res) else 0)


if __name__ == "__main__":
    main()
