###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Model Context Protocol入門（レッスン原本の連結）
- `title`: Model Context Protocol入門（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/introduction-to-model-context-protocol
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
入力の見出しによる区切りです。

- 1 : [L01 MCPの紹介（introducing-mcp）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol)
- 2 : [L02 MCPクライアント（mcp-clients）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol)
- 3 : [L03 MCPでツールを定義する（defining-tools-with-mcp）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol)
- 4 : [L04 サーバーインスペクター（the-server-inspector）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol)
- 5 : [L05 クライアントの実装（implementing-a-client）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol)
- 6 : [L06 リソースの定義（defining-resources）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol)
- 7 : [L07 リソースへのアクセス（accessing-resources）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol)
- 8 : [L08 プロンプトを定義する（defining-prompts）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol)
- 9 : [L09 クライアントでのプロンプト（prompts-in-the-client）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol)
- 10 : [L10 MCPの振り返り（mcp-review）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol)

-----
[toTop](#totoppage)
## 概要
このコースは、Model Context Protocol（MCP）の仕組みと、自分でサーバーとクライアントを作る方法を 10 のレッスンで説明します。MCP は、ツールの定義と実行を専用のサーバーに任せ、クライアントとサーバーが決まった形式のメッセージを交わす仕組みです。第 1 と第 2 レッスンは仕組みと通信の流れ、第 3 と第 4 レッスンはツールの定義とインスペクターでの検証、第 5 レッスンはクライアントの実装、第 6 から第 8 レッスンはリソースとプロンプトの定義、第 9 と第 10 レッスンはクライアント側でのプロンプトと振り返りです。本文は動画の説明と、Python SDK のコード例で、取得日（2026-12-02）時点の記載です。SDK やインスペクターの版によって画面が変わることがあります。

-----
[toTop](#totoppage)
## 生成AIの総括
### MCP は、ツールとデータとプロンプトを、標準の形で渡す仕組み

- 横断分析：
  - 仕組み：統合の負担を専用サーバーに移し、クライアントと標準のメッセージで通信する。
  - 実装：サーバーはツール・リソース・プロンプトをデコレータで定義し、クライアントから呼ぶ。
  - 検証：インスペクターで、ツール・リソース・プロンプトを個別に試せる。
  - 使い分け：ツールは Claude が呼び、リソースはアプリが取り、プロンプトはユーザーが選ぶ。
- 一言まとめ：三つの仕組みを役割で分け、インスペクターで確かめてから使う。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/introduction-to-model-context-protocol-explained-slides.html)
- [スライド原稿](./docs/introduction-to-model-context-protocol-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
