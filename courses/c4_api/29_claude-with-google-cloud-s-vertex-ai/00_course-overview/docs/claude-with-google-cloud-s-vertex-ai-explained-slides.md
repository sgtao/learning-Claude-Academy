---
title: Google Cloud上のClaude（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# Google Cloud上のClaude
subtitle: Vertex AI と AnthropicVertex で、ツール使用・RAG・MCP・エージェントまで（取得日 2026-12-02）
badges: [コース, Vertex AI]
---
<!-- slide: points -->
## コースの構成（L01〜L66）
lead: コードは Python。モデルは claude-haiku-4-5@20251001
- **APIでClaudeにアクセスする（L01〜L09）**：Vertex AI セットアップ
- **プロンプト評価（L10〜L15）**：グレーダーで採点する
- **プロンプトエンジニアリングの手法（L16〜L20）**
- **Claudeでのツール使用（L21〜L33）**：バッチツール、tool_choice
- **検索拡張生成（L34〜L42）**：text-embedding-005
- **Claudeの機能・MCP・エージェント（L43〜L66）**
point: クイズと修了バッジは本文なし。番号は原本のレッスン番号
---
<!-- slide: points -->
badge: L02
## Vertex AI セットアップ
lead: 次の動画で Vertex AI にリクエストを送るためのセットアップ
- **ステップ1**：「Model Garden」の「Search models」に「Anthropic」
- **ステップ2**：モデル情報ページで「Enable」をクリック
- **ステップ3**：gcloud CLI をインストールする
- **ステップ4（ログイン）**：gcloud init、gcloud auth login
- **ステップ4（プロジェクト）**：gcloud config set project YOUR_PROJECT_ID
- **ステップ4（認証情報）**：gcloud auth application-default login
point: 「Enable」ボタンが表示されない場合は、すでにアクセス権がある
---
<!-- slide: points -->
badge: L03
## リクエストを送る
lead: SDKのインストール、クライアントの作成、最初のAPI呼び出しの実行
- **インストール**：%pip install "anthropic[vertex]<1"
- **クライアント**：AnthropicVertex(region="global", project_id=...)
- **モデル**："claude-haiku-4-5@20251001"
- **プロジェクト ID**：プロジェクトセレクターで確認できる
point: このモデルとパッケージのバージョンは、コース全体を通してそのまま使用する
---
<!-- slide: table -->
badge: L04〜L09
## 会話と出力の制御
| 項目 | 書き方 | 注意 |
|---|---|---|
| 会話履歴 | メッセージのリストを毎回送る | Claudeは会話履歴を一切保存しない |
| システムプロンプト | system=system_prompt | system=None は受け付けない |
| Temperature | 0から1の間の小数値 | 異なる出力を保証するものではない |
| ストリーミング | stream=True | テキストは ContentBlockDelta |
| ストップシーケンス | stop_sequences=["5"] | 「1, 2, 3, 4, 」で止まる |
point: プリフィルとストップシーケンスで、説明文なしの JSON を得る（L09）
---
<!-- slide: points -->
badge: L25〜L31
## ツール使用：Claude が要求し、あなたのコードが実行する
- **ツール使用ブロック**：位置ではなくタイプで見つける
- **ツール結果ブロック**：tool_use_id・content・is_error
- **ループ**：stop_reason が "tool_use" でなければ break
- **バッチツール（L30）**：batch_tool と run_batch
- **tool_choice（L31）**：{"type": "tool", "name": ...} で強制する
point: ツールが失敗した場合でも、エラー情報を含むツール結果ブロックを返す（L28）
---
<!-- slide: points -->
badge: L36〜L42
## 検索拡張生成：埋め込みは Vertex AI で作る
- **埋め込み（L36）**：Vertex AIでは text-embedding-005
- **SDK（L36）**：pip install google-genai、vertexai=True
- **BM25（L39）**：INC-2023-Q4-011 のような用語を拾う
- **RRF（L40）**：k は通常は 60。例では 1
- **リランキング（L41）とコンテキストリトリーバル（L42）**
point: Claudeは直接埋め込みを生成することはできません（L36）
---
<!-- slide: table -->
badge: L43〜L48
## Claudeの機能の数字
| 機能 | 書き方 | 数字・条件 |
|---|---|---|
| 拡張思考 | thinking_budget + 3000 | 最小値は 1024 トークン |
| 画像 | base64 の画像ブロック | 最大 100 枚、10MB、1 枚なら 8000px・複数なら 2000px |
| 引用 | citations を enabled | PDF とプレーンテキスト |
| キャッシュ | cache_control の ephemeral | 5 分間、Haiku 4.5 は 4,096 トークン以上 |
point: ブレークポイントは合計で最大 4 つ。順序はツール、システムプロンプト、メッセージ（L47）
---
<!-- slide: points -->
badge: L49〜L66
## MCP とエージェント
- **MCP（L49）**：ツールの実装を作成し保守する作業を誰が行うか
- **バージョン（L52）**："mcp[cli]<2"。FastMCP を使う
- **使い分け（L59）**：ツールは Claude、リソースはアプリケーションコード
- **ワークフロー（L61〜L63）**：並列化、チェーン化、ルーティング
- **環境検査（L65）**：Claudeは盲目的に動作する
point: 可能な限りワークフローに重点を置き、本当に必要な場合にのみエージェント（L66）
---
<!-- slide: summary -->
## 学んだあとに確かめること
1. **準備**：Model Garden で有効にし、gcloud で認証したか
2. **クライアント**：AnthropicVertex に region と project_id を渡したか
3. **埋め込み**：Vertex AI の text-embedding-005 を使ったか
4. **評価**：プロンプトの変更を、評価のスコアで比べたか
---
<!-- slide: sources -->
## 出典と解説メモ
- [コースのページ（取得元）](https://academy.claude.com/ja/courses/claude-with-google-cloud-s-vertex-ai) — 取得日 2026-12-02
- [表紙（README）](../README.md) — レッスンの要点と、基準コース c4-25 との共通／差分
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 各レッスンの根拠の引用
- [Q&A](../11_question_and_answer.md) — 内容の確認のための質問と回答
