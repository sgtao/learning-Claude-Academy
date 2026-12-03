###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：MCP（Claude Code 101 レッスン 11）
- `title`: MCP（Claude Code 101 レッスン 11）
- `url`: https://academy.claude.com/ja/courses/claude-code-101/mcp
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:33:52+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Model Context Protocol（MCP）を、Claude Code が外部のツールやデータソースに接続できるようにするオープンスタンダードとして説明します。コンテキストの多くはコードベースの外にあり、MCP がそのギャップを埋めます。サーバーは claude mcp add で追加し、HTTP サーバーと Stdio サーバーがあります。スコープは Local、User、Project の 3 つです。使っていないサーバーもコンテキストを占めるため、/mcp で確認して無効にします。本文は文章と画像 6 点で、画像の中身は確認しておらず、説明文だけを見ています。取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### MCP は外部のツールをつなぐ口。スコープで共有し、使わないものは無効にする

- 横断分析：
  - 仕組み：オープンスタンダードで、Claude Code を外部のツールやデータソースにつなぎ、コードベースの外のコンテキストを使えるようにする。
  - 設定：claude mcp add で、HTTP か Stdio のサーバーを追加し、Local、User、Project のスコープを選ぶ。
  - 管理：使っていなくてもコンテキストを占めるため、/mcp で確認し、無効にする。CLI や Skill との組み合わせも考える。
- 一言まとめ：つないで、共有して、使わないものは閉じる。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-code-101/mcp)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/mcp-explained-slides.html)
- [スライド原稿](./docs/mcp-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
