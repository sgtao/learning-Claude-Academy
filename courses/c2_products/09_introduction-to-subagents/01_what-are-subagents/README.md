###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：サブエージェントとは?（サブエージェント入門 レッスン 1）
- `title`: サブエージェントとは?（サブエージェント入門 レッスン 1）
- `url`: https://academy.claude.com/ja/courses/introduction-to-subagents/what-are-subagents
- `source_format`: html
- `retrieved_at`: 2026-12-02T08:47:21+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Claude Code のサブエージェントを説明します。サブエージェントは、タスクを委任できる専門のアシスタントで、独立したコンテキストウィンドウで作業し、メインの会話には要約だけを返します。メインのコンテキストがツール呼び出しや検索結果で埋まる問題を、中間作業の分離で解決します。開始時のコンテキストは、カスタムシステムプロンプトとタスクの説明です。組み込みは汎用・Explore・Plan で、独自のものも作れます。メリットは 3 つで、トレードオフは、結論に至った過程を確認できないことです。本文はテキストだけで、取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### サブエージェントは、過程を分離して、答えだけをメインに返す仕組み

- 横断分析：
  - 問題：メインのコンテキストは有限で、中間作業で埋まると Claude が会話の前半を見失い始める。
  - 仕組み：別個のコンテキストで、カスタムシステムプロンプトとタスクの説明から始まり、要約だけが返る。
  - 選択肢：組み込みの汎用・Explore・Plan と、独自に定義するサブエージェントがある。
  - 代償：メインの会話では、結論に至った過程を確認できない。
- 一言まとめ：雑音の多い調査はサブエージェントに任せ、メインのコンテキストを長く保つ。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/introduction-to-subagents/what-are-subagents)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/what-are-subagents-explained-slides.html)
- [スライド原稿](./docs/what-are-subagents-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
