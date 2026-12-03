###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：権限モード（実践Claude Code レッスン 4）
- `title`: 権限モード（実践Claude Code レッスン 4）
- `url`: https://academy.claude.com/ja/courses/claude-code-in-action/permission-modes
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:34:38+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、権限モードを、Claude に何を実行させてよいかを一度決めて、確認の手間を減らす仕組みとして説明します。Manual、Accept edits、Plan、Auto、Don't ask、Bypass permissions の 6 つについて、自由に実行させるものと承認を求めるものの線引きを示します。Auto は別の分類器モデルが意図を見張り、stop フックと組み合わせて正しさを守ります。Don't ask は人がいない無人のパイプライン向けで、Bypass permissions は隔離環境だけで使います。本文はテキストだけで、取得日（2026-12-02）時点の記載です。Claude Code の操作は版で変わることがあります。

-----
[toTop](#totoppage)
## 生成AIの総括
### 権限モードは、任せる範囲を先に決める仕組み。範囲が広いほど、見張りが要る

- 横断分析：
  - 線引き：Manual から Bypass permissions まで、確認なしで実行するものが段階的に広がる。
  - 見張り：Auto は分類器が意図を、stop フックが正しさを守る。Don't ask は、人がいない場面で確認の要るものを拒否する。
  - 使い分け：日常は shift-tab、無人の処理は起動時の指定、Bypass permissions は隔離環境だけ。
- 一言まとめ：自分がしていることに合ったモードを選び、そのレベルで動かす。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-code-in-action/permission-modes)：入力 Markdown の複製（本文は変更していません）

-----
[toTop](#totoppage)
## 解説メモ
- [02_explanation_memo.md](./02_explanation_memo.md)

-----
[toTop](#totoppage)
## FAQ
- [11_question_and_answer.md](./11_question_and_answer.md)

-----
[toTop](#totoppage)
## LLM 用プロンプト
- [12_LLM_prompts_as_guide.md](./12_LLM_prompts_as_guide.md)

-----
[toTop](#totoppage)
<!-- slides:start -->
## 解説資料（別タブで開きます）
- [解説スライド](./docs/permission-modes-explained-slides.html)
- [スライド原稿](./docs/permission-modes-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
