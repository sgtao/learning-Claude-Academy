###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Claude Platform 101（レッスン原本の連結）
- `title`: Claude Platform 101（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/claude-platform-101
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
入力の見出しによる区切りです。

- 1 : [L01 Claude Platformとは？（what-is-the-claude-platform）](https://academy.claude.com/ja/courses/claude-platform-101)
- 2 : [L02 はじめてのAPI呼び出し（your-first-api-call）](https://academy.claude.com/ja/courses/claude-platform-101)
- 3 : [L03 適切なモデルを選ぶ（choosing-the-right-model）](https://academy.claude.com/ja/courses/claude-platform-101)
- 4 : [L04 エージェントループの仕組み（the-agent-loop-explained）](https://academy.claude.com/ja/courses/claude-platform-101)
- 5 : [L05 ツール使用とは?（what-is-tool-use）](https://academy.claude.com/ja/courses/claude-platform-101)
- 6 : [L06 思考とは何か？（what-is-thinking）](https://academy.claude.com/ja/courses/claude-platform-101)
- 7 : [L07 組み込みツール（built-in-tools）](https://academy.claude.com/ja/courses/claude-platform-101)
- 8 : [L08 Skills（skills）](https://academy.claude.com/ja/courses/claude-platform-101)
- 9 : [L09 MCP（mcp）](https://academy.claude.com/ja/courses/claude-platform-101)
- 10 : [L10 コンテキスト管理（context-management）](https://academy.claude.com/ja/courses/claude-platform-101)
- 11 : [L11 Managed Agentsとは?（what-are-managed-agents）](https://academy.claude.com/ja/courses/claude-platform-101)
- 12 : [L12 最初の Managed Agent を構築する（building-your-first-managed-agent）](https://academy.claude.com/ja/courses/claude-platform-101)
- 13 : [L13 Claude Codeで構築する（building-with-claude-code）](https://academy.claude.com/ja/courses/claude-platform-101)

-----
[toTop](#totoppage)
## 概要
このコースは、Claude Platform で Claude を自分の製品に組み込む方法を 13 のレッスンで説明します。第 1 から第 3 レッスンは、プラットフォームの構成、最初の API 呼び出し、モデルの選び方です。第 4 から第 7 レッスンは、エージェントループ、ツールの定義、思考、サーバー側の組み込みツールです。第 8 から第 10 レッスンは、Skills、MCP、コンテキスト管理です。第 11 から第 13 レッスンは、Managed Agents の仕組みと、最初のエージェントの構築、Claude Code での構築です。本文はコード例を含み、取得日（2026-12-02）時点の記載です。モデル名、ベータ機能、料金は版と契約で変わるため、実際の値は公式ドキュメントで確かめてください。

-----
[toTop](#totoppage)
## 生成AIの総括
### Claude Platform は、API からエージェントまでを、層を分けて組み立てる基盤

- 横断分析：
  - 始め方：messages.create と評価で、最も安いモデルから試す。
  - 仕組み：エージェントループは停止理由で分岐し、ツールは利用者が実行する。
  - 拡張：Skills は手順、MCP は外部のサービス、コンテキストは四つのパターンで扱う。
  - 任せ方：長い作業は Managed Agents に任せ、完了の基準を決めておく。
- 一言まとめ：小さく始め、基準で確かめ、必要な層だけを増やしていく。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-platform-101)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/claude-platform-101-explained-slides.html)
- [スライド原稿](./docs/claude-platform-101-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
