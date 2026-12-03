###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：サブエージェント（Claude Code 101 レッスン 9）
- `title`: サブエージェント（Claude Code 101 レッスン 9）
- `url`: https://academy.claude.com/ja/courses/claude-code-101/subagents
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:33:49+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Claude Code のサブエージェントを説明します。コンテキスト ウィンドウは、コードベースの調査やウェブ検索のツール呼び出しで多く消費されます。サブエージェントは、独自のコンテキスト ウィンドウで並列に調査し、発見した内容の要約だけを Claude に返すので、メインのコンテキストを煩雑にしません。サブエージェントは YAML フロントマターを含む Markdown ファイルで定義し、最も簡単なのは Claude に生成してもらう方法です。.claude/agents/ は現在のプロジェクト、~/.claude/agents/ はすべてのプロジェクトで動きます。永続的なメモリと、skills キーによるスキルの事前読み込みでカスタマイズできます。本文はテキストだけで、取得日（2026-12-02）時点の記載です。操作は版で変わることがあります。

-----
[toTop](#totoppage)
## 生成AIの総括
### サブエージェントは、メインのコンテキストを守る調査係

- 横断分析：
  - 目的：コンテキスト ウィンドウを、調査のツール呼び出しで埋めずに、クリーンに保つ。
  - 仕組み：独立したコンテキストで並列に動き、要約だけを返す。
  - 作り方：Markdown ファイルで定義し、Claude に生成させるのが最も簡単。保存場所で適用範囲が変わる。
  - 拡張：永続的なメモリで記憶を保ち、skills でスキルを事前に読み込む。
- 一言まとめ：重い処理は任せて、メインには答えだけを返してもらう。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-code-101/subagents)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/subagents-explained-slides.html)
- [スライド原稿](./docs/subagents-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
