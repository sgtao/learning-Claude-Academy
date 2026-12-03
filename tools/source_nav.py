#!/usr/bin/env python3
"""01_source.md の複製の本文に、toTop の区切りを置く（標準ライブラリのみ）。

本文の開始の印（<!-- source-body:start -->）より後ろで、コードブロックの外の「## 」の見出し（記事のタイトル）の直前と、
ファイルの末尾に、各ページの表紙と同じ区切りを置く。
    -----
    [toTop](#totoppage)
「###」以下の見出しには置かない。コードブロック（``` と ~~~）の中には置かない。冒頭（印より前）は変えない。
区切りは、取り除くと元の本文に戻り（strip_nav）、何度動かしても増えない（add_nav）。check_docs は本文のハッシュを
manifest と照合するので、検査の写しでは取り除いてから渡す（common.checker_view_text）。

使い方:  python3 tools/source_nav.py                       今の 01_source.md に区切りが過不足なくあるかを確かめる（足りなければ終了コード 1）
         python3 tools/source_nav.py --apply [--backup DIR]  区切りを置く（DIR を渡すと、書き換えるファイルの元の形を写す）
         python3 tools/source_nav.py --strip                区切りを取り除く
         python3 tools/source_nav.py <01_source.md>...      対象のファイルを指定する（省略時は steps/ と courses/ の全部）
"""
import glob
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK = "<!-- source-body:start -->"
SEP = ["-----", "[toTop](#totoppage)"]
END_TAIL = ["", *SEP, ""]                    # ファイルの末尾：空行・区切り・（最後の改行）
FENCE_RE = re.compile(r"^(`{3,}|~{3,})(.*)$")


def split_marker(text):
    """(冒頭の行（印の行まで）, 本文の行) に分ける。印が無ければ ValueError。"""
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        if ln.strip() == MARK:
            return lines[:i + 1], lines[i + 1:]
    raise ValueError(f"本文の開始の印 {MARK} が無い")


def walk(lines):
    """各行について、(行番号, 行, コードの中か) を返す。フェンスの開始・終了の行は「コードの中」として扱う。"""
    fence = None
    for k, ln in enumerate(lines):
        m = FENCE_RE.match(ln)
        if fence is None:
            if m:
                fence = (m.group(1)[0], len(m.group(1)))
                yield k, ln, True
                continue
            yield k, ln, False
        else:
            yield k, ln, True
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= fence[1] and not m.group(2).strip():
                fence = None


def h2_lines(body):
    """本文（文字列）の、コードの外の「## 」の見出し。[(行番号, 行)]。"""
    return [(k, ln) for k, ln, code in walk(body.split("\n")) if not code and ln.startswith("## ")]


def _is_sep_at(lines, k):
    return lines[k:k + 2] == SEP


def add_nav(text):
    """区切りを置いた全文を返す。すでにある区切りは増やさない。"""
    head, body = split_marker(text)
    if not body or body[-1] != "":
        raise ValueError("ファイルが改行で終わっていない")
    out = list(body)
    for k, _ in sorted(((k, ln) for k, ln, code in walk(body) if not code and ln.startswith("## ")), reverse=True):
        if k >= 2 and body[k - 2:k] == SEP:
            continue
        if k == 0 or body[k - 1].strip() != "":
            raise ValueError(f"「## 」の直前が空行でない（区切りが見出しの下線になってしまう）: {body[k]}")
        out[k:k] = SEP
    if out[-4:] != END_TAIL:
        out = out[:-1] + END_TAIL
    return "\n".join(head + out)


def strip_nav(text):
    """区切りを取り除く。置いた区切りだけを取り除き、本文の中身は 1 字も変えない。印が無ければ何もしない。"""
    try:
        head, body = split_marker(text)
    except ValueError:
        return text
    drop = set()
    for k, ln, code in walk(body):
        if not code and body[k:k + 2] == SEP and k + 2 < len(body) and body[k + 2].startswith("## "):
            drop.update((k, k + 1))
    out = [ln for k, ln in enumerate(body) if k not in drop]
    if out[-4:] == END_TAIL:
        out = out[:-4] + [""]
    return "\n".join(head + out)


def nav_problems(text):
    """区切りの過不足を、文字列のリストで返す。空なら合格。"""
    try:
        head, body = split_marker(text)
    except ValueError as e:
        return [str(e)]
    out = []
    if not body or body[-1] != "":
        return ["ファイルが改行で終わっていない"]
    if body[-4:] != END_TAIL:
        out.append("ファイルの末尾に区切りが無い")
    last_sep_end = len(body) - 3 if body[-4:] == END_TAIL else None
    for k, ln, code in walk(body):
        if body[k:k + 2] == SEP:
            if code:
                out.append(f"コードブロックの中に区切りがある（本文 {k + 1} 行目）")
            elif not (k + 2 < len(body) and body[k + 2].startswith("## ")) and k != len(body) - 3:
                out.append(f"「## 」の前でない場所に区切りがある（本文 {k + 1} 行目）")
        if not code and ln.startswith("## ") and not (k >= 2 and body[k - 2:k] == SEP):
            out.append(f"「{ln[:40]}」の前に区切りが無い")
        if not code and ln == SEP[0] and k >= 2 and body[k - 2] == SEP[0] and body[k - 1] == SEP[1]:
            out.append(f"区切りが重なっている（本文 {k + 1} 行目）")
    if not out and add_nav(strip_nav(text)) != text:
        out.append("区切りの形が、決めた形と違う")
    return out


def real_sources():
    return sorted(glob.glob(str(ROOT / "courses/*/*/*/01_source.md")) + glob.glob(str(ROOT / "steps/*/*/*/01_source.md")))


def main(argv):
    apply_, strip_ = "--apply" in argv, "--strip" in argv
    backup = None
    if "--backup" in argv:
        backup = Path(argv[argv.index("--backup") + 1])
    skip = {argv[argv.index("--backup") + 1]} if backup else set()
    files = [a for a in argv if not a.startswith("--") and a not in skip] or real_sources()
    bad, changed = [], 0
    for f in files:
        p = Path(f)
        t = p.read_text(encoding="utf-8")
        if apply_ or strip_:
            new = add_nav(t) if apply_ else strip_nav(t)
            if new != t:
                if backup:
                    dst = backup / p.resolve().relative_to(ROOT)
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    if not dst.exists():
                        shutil.copy2(p, dst)
                p.write_text(new, encoding="utf-8")
                changed += 1
        else:
            probs = nav_problems(t)
            if probs:
                bad.append((f, probs[0]))
    if apply_ or strip_:
        print(f"{'区切りを置いた' if apply_ else '区切りを取り除いた'}: {changed} / {len(files)} ファイル")
        return 0
    for f, p in bad[:10]:
        print("不足:", Path(f).relative_to(ROOT).as_posix(), "—", p)
    print(f"区切りの不足があるファイル: {len(bad)} / {len(files)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
