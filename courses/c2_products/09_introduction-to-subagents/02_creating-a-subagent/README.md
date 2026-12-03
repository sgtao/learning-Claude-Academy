###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：サブエージェントを作成する（サブエージェント入門 レッスン 2）
- `title`: サブエージェントを作成する（サブエージェント入門 レッスン 2）
- `url`: https://academy.claude.com/ja/courses/introduction-to-subagents/creating-a-subagent
- `source_format`: html
- `retrieved_at`: 2026-12-02T08:47:23+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Claude Code のカスタムサブエージェントの作り方を説明します。サブエージェントは YAML フロントマターを含む Markdown ファイルで、Claude に書いてもらうのが最も簡単です。決めるのは、スコープ（プロジェクトレベルかユーザーレベル）、ツール、モデル、色です。フィールドは name、description、tools、model、color で、本体がシステムプロンプトです。description は使うタイミングを決め、proactively を含めると自動で委任されます。作ったら試し、使われなければ description を見直します。本文は取得日（2026-12-02）時点の記載で、画像と動画の中身は確認していません。

-----
[toTop](#totoppage)
## 生成AIの総括
### サブエージェントは、Claude に書いてもらい、description で使われ方を決める

- 横断分析：
  - 作り方：Claude に依頼すれば、スコープ・ツール・モデル・色の選択を含めてファイルを書いてもらえる。
  - 設計：ツールは必要なものだけにし、本体のシステムプロンプトに、探すものと出力の形を具体的に書く。
  - 使われ方：description が使うタイミングを決め、proactively と会話例で自動の委任を促せる。
  - 運用：作ったら試し、使われなければ description を見直す。agents フォルダが無かったなら再起動する。
- 一言まとめ：頼んで作り、description を具体的にし、試して直す。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/introduction-to-subagents/creating-a-subagent)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/creating-a-subagent-explained-slides.html)
- [スライド原稿](./docs/creating-a-subagent-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
