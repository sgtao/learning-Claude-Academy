###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Messages API を使ったツール使用（レッスン原本の連結）
- `title`: Messages API を使ったツール使用（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/tool-use-with-the-messages-api
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
- 1 : [L01 Claudeが選ぶツールを作成する（creating-tools-that-claude-picks）](./01_source.md#l01-claudeが選ぶツールを作成するcreating-tools-that-claude-picks)
- 2 : [L02 厳格なツール使用：自分自身の呼び出しを拒否するのをやめる（strict-tool-use）](./01_source.md#l02-厳格なツール使用自分自身の呼び出しを拒否するのをやめるstrict-tool-use)
- 3 : [L03 並列ツール呼び出し：レイテンシを削減する（parallel-tool-calling）](./01_source.md#l03-並列ツール呼び出しレイテンシを削減するparallel-tool-calling)
- 4 : [L04 ツール呼び出しのストリーミング: 固まったスピナーとはもうお別れ（streaming-tool-calls）](./01_source.md#l04-ツール呼び出しのストリーミング-固まったスピナーとはもうお別れstreaming-tool-calls)
- 5 : [L05 コード実行：Claudeが自ら書いたコードを実行する（code-execution）](./01_source.md#l05-コード実行claudeが自ら書いたコードを実行するcode-execution)
- 6 : [L06 ウェブ検索: 信頼できるサイトからの回答（web-search）](./01_source.md#l06-ウェブ検索-信頼できるサイトからの回答web-search)
- 7 : [L07 コンピューター操作: APIなしでデスクトップソフトウェアを自動化する（computer-use）](./01_source.md#l07-コンピューター操作-apiなしでデスクトップソフトウェアを自動化するcomputer-use)
- 8 : [L08 ツール多用型ワークフローのコストを削減する（cut-the-cost-of-tool-heavy-workflows）](./01_source.md#l08-ツール多用型ワークフローのコストを削減するcut-the-cost-of-tool-heavy-workflows)
- 9 : [L09 自分のツールの修正を始めましょう（next-steps）](./01_source.md#l09-自分のツールの修正を始めましょうnext-steps)

-----
[toTop](#totoppage)
## 概要
Claude API でツールを使うエージェントを作る人向けに、ツール定義の書き方、厳格なツール使用、並列呼び出し、ストリーミング、Anthropic 提供のツール（コード実行・ウェブ検索・コンピューター操作）、コスト削減を 9 レッスンで扱うコースです。例の多くは架空の会社 Meridian の社内アシスタントです。

-----
[toTop](#totoppage)
## 生成AIの総括
### ツールを使うエージェントを、正確に・速く・安く動かす
- 横断分析：
  - 正確さ：説明文とスキーマを直し、評価で測り、厳格な出力で入力を揃える。
  - 待ち時間：独立した呼び出しは並列にし、結果は 1 つのメッセージにまとめ、ストリーミングで進み具合を見せる。
  - 外部のツール：コード実行・ウェブ検索はサーバーツールとして加え、画面操作は隔離と承認を前提に最後の手段とする。
  - コスト：入力トークンを計測し、キャッシュから始め、依存しない呼び出しだけをスクリプトに移す。
- 一言まとめ：ツールの問題は、定義・待ち時間・外部実行・コストの 4 つに分け、測ってから直す。

-----
[toTop](#totoppage)
## 本文
- [01_source.md](./01_source.md)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/tool-use-explained-slides.html)
- [スライド原稿](./docs/tool-use-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
