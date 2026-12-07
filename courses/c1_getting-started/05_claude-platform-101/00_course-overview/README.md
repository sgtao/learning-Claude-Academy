###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Claude Platform 101（レッスン原本の連結）
- `title`: Claude Platform 101（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/claude-platform-101
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 技術・ハウツー

-----
[toTop](#totoppage)
## レッスン一覧
Claude Academy の該当レッスンです。

- 1 : [L01 Claude Platformとは？（what-is-the-claude-platform）](https://academy.claude.com/ja/courses/claude-platform-101/what-is-the-claude-platform)
- 2 : [L02 はじめてのAPI呼び出し（your-first-api-call）](https://academy.claude.com/ja/courses/claude-platform-101/your-first-api-call)
- 3 : [L03 適切なモデルを選ぶ（choosing-the-right-model）](https://academy.claude.com/ja/courses/claude-platform-101/choosing-the-right-model)
- 4 : [L04 エージェントループの仕組み（the-agent-loop-explained）](https://academy.claude.com/ja/courses/claude-platform-101/the-agent-loop-explained)
- 5 : [L05 ツール使用とは?（what-is-tool-use）](https://academy.claude.com/ja/courses/claude-platform-101/what-is-tool-use)
- 6 : [L06 思考とは何か？（what-is-thinking）](https://academy.claude.com/ja/courses/claude-platform-101/what-is-thinking)
- 7 : [L07 組み込みツール（built-in-tools）](https://academy.claude.com/ja/courses/claude-platform-101/built-in-tools)
- 8 : [L08 Skills（skills）](https://academy.claude.com/ja/courses/claude-platform-101/skills)
- 9 : [L09 MCP（mcp）](https://academy.claude.com/ja/courses/claude-platform-101/mcp)
- 10 : [L10 コンテキスト管理（context-management）](https://academy.claude.com/ja/courses/claude-platform-101/context-management)
- 11 : [L11 Managed Agentsとは?（what-are-managed-agents）](https://academy.claude.com/ja/courses/claude-platform-101/what-are-managed-agents)
- 12 : [L12 最初の Managed Agent を構築する（building-your-first-managed-agent）](https://academy.claude.com/ja/courses/claude-platform-101/building-your-first-managed-agent)
- 13 : [L13 Claude Codeで構築する（building-with-claude-code）](https://academy.claude.com/ja/courses/claude-platform-101/building-with-claude-code)

-----
[toTop](#totoppage)
## 概要
Claude Platform 101 の13レッスンの原本を連結したものです。プラットフォームを「プリミティブ・インフラストラクチャ・コントロール」の3つの層で捉え、messages.create による最初のAPI呼び出し、4つのモデルティアの選び方、エージェントループとツール使用（ツールランナーを含む）、拡張思考とeffortパラメータ、サーバーツールとクライアントツール、Skills、MCP、コンテキスト管理の4つのパターン、Managed Agents の4つのプリミティブ（Agent・Environment・Session・Events）、Claude Code での構築までを、ヘルプデスクやコンプライアンスレビューなどの例とコードで扱います。クイズと修了バッジに本文はありません。画像はURLのリンクだけで、図の中身は再現されていません。

-----
[toTop](#totoppage)
## 生成AIの総括
### 1回の messages.create から、委任できるエージェントまで
- 横断分析：
  - 積み上げの形：すべては `messages.create` のパターン（L02）の上に積み上がり、ツールを添えてループさせるとエージェントになり（L04）、そのループを Anthropic に任せると Managed Agents になります（L12）。
  - 実行の分担：推論は Claude、ループとツールはあなたが所有し（L04）、ツールランナー（L05）、サーバーツール（L07）、Managed Agents（L11・L12）と進むほど、実行を Anthropic 側に委ねます。
  - 選び方の基準：モデルは出荷できる最も安いもの（L03）、思考は難しい問題だけ（L06）、ツール・Skills・MCP は自分のもの・自分のプロセス・他の誰かのもの（L09）、で選びます。
  - 本番への橋渡し：各レッスンは、ヘルプデスク、会議の要約、コンプライアンスレビュー、ファイル共有のクリーンアップのような本番アプリの姿で締めくくられます。
- 一言まとめ：同じループの形を保ったまま、どこまでを自分で実行し、どこからを Claude と Anthropic に任せるかを選ぶのが、このコースの軸です。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-platform-101)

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
