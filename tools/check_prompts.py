#!/usr/bin/env python3
"""LLM 用プロンプト（12_LLM_prompts_as_guide.md）の検査。

使い方:  python3 tools/check_prompts.py [ページのフォルダ ...]      （指定が無ければ steps/ と courses/ の全部）
不合格:  01_source や添付への依存の文／知識が 300 字未満／全体が上限超え／生成モデルの行が無いか Haiku／
         「範囲外の例」の語が原本にある（範囲内の質問を断る恐れ）／知識のコードが原本に無い行を持つか、括弧が閉じていない
知識の節（【資料の要点】か「Input Assets」「知識」の見出し）が無いものは未移行として件数だけ数える。
原本（01_source.md）が無いページは、原本との照合を「未確認」に数え、合格にしない。
"""
import re
import sys
from pathlib import Path

from common import ROOT, SYSTEM_PROMPT_LIMIT

FILE = "12_LLM_prompts_as_guide.md"
OUTER_RE = re.compile(r"(?ms)^## システムプロンプト$.*?^(~~~~|````|```)[a-z]*\n(.*?)^\1[ \t]*$")
# 知識の節の始まり。終わりは、同じか上の階層の見出し（【資料の要点】は【ここまで】）。見出しの順や次の節の名前に頼らない
KNOWLEDGE_HEAD_RE = re.compile(r"(?m)^(?:(?P<mark>【資料の要点】)|(?P<box>【Input Assets[^】\n]*】)|(?P<line>知識[：:])|(?P<h>#{1,3}) *(?:Input Assets|知識|参照する知識|資料の要点)[^\n]*)\n?")
DEPEND_RE = re.compile(r"01_source|添付(?:して|した|された|の資料|資料|ファイル)")
CODE_RE = re.compile(r"(?ms)^[ \t]*(```|~~~)[^\n]*\n(.*?)^[ \t]*\1[ \t]*$")
EXAMPLE_RE = re.compile(r"知識に(?:無|な)い[^（\n]{0,8}（例[：:]([^）\n]*)）")


def knowledge_of(prompt):
    """プロンプトの中の知識の節の本文。見つからなければ None。"""
    m = KNOWLEDGE_HEAD_RE.search(prompt)
    if not m:
        return None
    rest = prompt[m.end():]
    if m.group("mark"):
        stop = r"(?m)^【ここまで】"
    elif m.group("box"):
        stop = r"(?m)^【"
    elif m.group("line"):
        stop = r"(?m)^(?:順序|確かめ|注意|進め方|出力|制約)[：:]"
    else:
        stop = r"(?m)^#{1,%d} " % len(m.group("h"))
    end = re.search(stop, rest)
    if m.group("mark") and not end:
        return ""                       # 【ここまで】が無ければ、末尾まで数えず不合格にする
    return rest[:end.start()] if end else rest


def check_text(text, source):
    """12 の中身と原本から、不合格の理由の一覧を返す。未移行なら None。source が None なら原本との照合を省く。"""
    m = OUTER_RE.search(text)
    prompt = m.group(2) if m else ""
    knowledge = knowledge_of(prompt)
    if knowledge is None:
        return None
    size = len(re.sub(r"\s+", "", prompt))           # check_docs と同じ数え方（空白を除く）
    errors = []
    if DEPEND_RE.search(prompt.replace(knowledge, "")):     # 知識の中の「添付」は機能の説明なので見ない
        errors.append("原本や添付への依存の文がある")
    if len(knowledge.strip()) < 300:
        errors.append(f"知識が 300 字未満（{len(knowledge.strip())} 字）")
    if size > SYSTEM_PROMPT_LIMIT:
        errors.append(f"全体が上限 {SYSTEM_PROMPT_LIMIT} 字を超える（{size} 字）")
    model = re.search(r"生成したモデル[：:][ \t]*(\S[^\n]*)", text)
    if not model:
        errors.append("生成したモデルの行が無い")
    elif "haiku" in model.group(1).lower():
        errors.append("生成したモデルが Haiku")
    if source is None:
        return errors
    for ex in EXAMPLE_RE.findall(prompt):
        for word in filter(None, (w.strip(" 「」") for w in re.split(r"[、，]|(?<=方法)・|(?<=料金)・", ex))):
            if word in source:
                errors.append(f"範囲外の例の語が原本にある：{word}")
    lines = {x.strip() for x in source.split("\n")}
    for _, code in CODE_RE.findall(knowledge):
        missing = [x.strip() for x in code.split("\n") if x.strip() and x.strip() not in lines and x.strip() not in source]
        if missing:
            errors.append(f"原本に無いコードの行が {len(missing)} 行：{missing[0][:60]}")
        for a, b in ("()", "[]", "{}"):
            if code.count(a) != code.count(b):
                errors.append(f"コードの括弧 {a}{b} の数が合わない：{code.strip().split(chr(10))[0][:60]}")
    return errors


def main():
    args = sys.argv[1:]
    pages = [Path(a) for a in args] if args else sorted(
        f.parent for top in ("steps", "courses") for f in (ROOT / top).rglob(FILE) if ".work" not in f.parts)
    bad = old = unseen = ok = 0
    for page in pages:
        src = page / "01_source.md"
        if not (page / FILE).is_file():
            print(f"NG {page}: {FILE} が無い")
            bad += 1
            continue
        source = src.read_text(encoding="utf-8") if src.is_file() else None
        errors = check_text((page / FILE).read_text(encoding="utf-8"), source)
        if errors is None:
            old += 1
            continue
        if errors:
            bad += 1
            for e in errors:
                print(f"NG {page}: {e}")
        elif source is None:
            unseen += 1
        else:
            ok += 1
    print(f"プロンプト {len(pages)} 件：合格 {ok}／不合格 {bad}／原本が無く未確認 {unseen}／未移行 {old}")
    sys.exit(1 if bad or unseen else 0)


if __name__ == "__main__":
    main()
