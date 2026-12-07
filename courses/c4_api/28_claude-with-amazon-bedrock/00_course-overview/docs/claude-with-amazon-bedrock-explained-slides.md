---
title: Amazon BedrockでのClaude（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# Amazon BedrockでのClaude
subtitle: boto3 の converse から、ツール使用・RAG・MCP・エージェントまで（取得日 2026-12-02）
badges: [コース, Amazon Bedrock]
---
<!-- slide: points -->
## このコースの地図：9 つのモジュールと 65 レッスン
lead: コードは Python と boto3。このコースの例は Claude Haiku 4.5
- **コース紹介（L01）**：Opus・Sonnet・Haiku の選び方
- **APIの操作（L02〜L09）**：converse と、モデルの出力を制御する
- **評価（L10〜L20）**：プロンプト評価とプロンプトエンジニアリング
- **ツール使用（L21〜L32）**：toolSpec・toolUse・toolChoice
- **RAG・機能（L33〜L47）**：Titan の埋め込み、拡張思考
- **MCP・エージェント（L48〜L65）**：MCP、Claude Code
point: クイズと修了バッジは本文なし。番号は原本のレッスン番号
---
<!-- slide: points -->
badge: L03
## 最初のリクエスト：認証・リージョン・推論プロファイル
lead: 必須は Bedrock Runtime Client・Model ID・User Message の 3 つ
- **認証**：AWS CLI を入れ、aws configure などで認証情報を用意する。無いと NoCredentialsError で止まる
- **リージョン**：すべてのモデルがすべての AWS リージョンで利用できるわけではない
- **推論プロファイル**：モデルが実際にホストされているリージョンへ自動的にルーティングする
- **ID の確認**：Bedrock コンソールの「Cross-region inference」。Haiku 4.5 は us.anthropic.claude-haiku-4-5-20251001-v1:0
point: 呼び出しは client.converse(modelId=model_id, messages=[user_message])
---
<!-- slide: table -->
badge: L04〜L08
## 設定の置き場所
| 設定 | 書き方 | 注意 |
|---|---|---|
| 会話の履歴 | messages を自分で保持し、毎回全体を送る | BedrockとClaudeは、いかなるメッセージも保存しない |
| システムプロンプト | system=[{"text": system_prompt}] | 空の文字列は不可。1 つの messages の途中で変更できない |
| Temperature | inferenceConfig の temperature | デフォルトは 1.0 |
| 停止シーケンス | inferenceConfig の stopSequences | 停止シーケンス自体は応答には含まれない |
| ストリーミング | converse_stream と contentBlockDelta | 順序は messageStart から metadata まで |
point: messages に system ロールを入れる機能は、Amazon Bedrock では利用できない（L05）
---
<!-- slide: points -->
badge: L24〜L27
## ツール使用：Claude が要求し、あなたのコードが実行する
- **ToolUse パート**：toolUseId・name・input
- **toolChoice**：auto（デフォルト）・any・特定のツール
- **ツール結果部分**：toolUseId・content・status（"success" または "error"）。実行は try-catch で囲む
- **ループ**：stopReason が "tool_use" の間、run_tools の結果をユーザーメッセージで送り返す
point: 送り返すときは、完全なメッセージ履歴と元のツールスキーマを含める（L26）
---
<!-- slide: points -->
badge: L34〜L41
## 検索拡張生成：埋め込みと BM25 を融合する
- **埋め込み（L35）**：client.invoke_model で amazon.titan-embed-text-v2:0。dimensions は 1024
- **BM25（L38）**：INC-2023-Q4-011 のような希少な用語を拾う
- **RRF（L39）**：RRF_score(d) = Σ(1 / (k + rank_i(d)))。k は通常は 60
- **リランキング（L40）とコンテキスト取得（L41）**：ID だけを返させて並べ替える／保存前に各チャンクへコンテキストを追加する
point: Titan 埋め込みモデルへのアクセスをリクエストする必要がある場合がある（L35）
---
<!-- slide: table -->
badge: L42〜L47
## Claudeの機能を Bedrock の形で使う
| 機能 | 書き方 | 数字・条件 |
|---|---|---|
| 拡張思考 | additionalModelRequestFields の thinking | Haiku 4.5 は budget_tokens、最小値は 1024 トークン |
| 画像 | image に format と source の bytes | 最大 20 枚、3.75MB、8000px |
| PDF | document に format・name・source | name は拡張子を除いたファイル名 |
| 引用 | document に citations | enabled を True |
| キャッシュ | cachePoint のパート | キャッシュは 5 分間。Haiku 4.5 は 4,096 トークン以上 |
point: キャッシュポイントより前のコンテンツが完全に同一のときだけ、キャッシュが使われる（L47）
---
<!-- slide: points -->
badge: L48〜L58
## Model Context Protocol
- **MCPサーバー**：ツールスキーマと関数をすでに定義済みの状態で提供する
- **ツールの定義（L51）**：MCP Python SDK のバージョン 1。mcp[cli]<2 で固定する
- **インスペクター（L52）**：mcp dev mcp_server.py。現在はバージョン 2 で Node.js 22.19 以降が必要
- **Bedrock への変換（L53）**：core/bedrock.py の to_bedrock_tools
- **使い分け（L58）**：ツールはモデル、リソースはアプリ、プロンプトはユーザーが制御する
---
<!-- slide: points -->
badge: L59〜L65
## Claude Code とエージェント
- **CLAUDE.md（L59）**：/init で作り、自動的に読み込まれる
- **MCP サーバーの追加（L60）**：claude mcp add documents uv run main.py
- **並列化（L61）**：Git worktree で独立したワークスペースを作り、メインにマージする
- **自動デバッグ（L62）**：GitHub Action が過去24時間分の CloudWatch ログから修正し、プルリクエストを作る
- **コンピューター操作（L63・L64）**：Claude が直接制御するのでなく、あなたのインフラがツールリクエストを実際の操作に変換する
point: まず観察し、それから行動する（L65）
---
<!-- slide: summary -->
## 学んだあとに確かめる 4 つ
1. **接続**：認証情報、リージョン、推論プロファイル ID がそろっているか
2. **形**：system・inferenceConfig・toolSpec・toolResult・cachePoint を Bedrock の形で書いたか
3. **評価**：プロンプトの変更を、評価のスコアで比べたか
4. **分担**：ツールの実行と結果の返送を、あなたのコードが担っているか
---
<!-- slide: sources -->
## 出典と解説メモ
- [コースのページ（取得元）](https://academy.claude.com/ja/courses/claude-with-amazon-bedrock) — 取得日 2026-12-02
- [表紙（README）](../README.md) — 65 レッスンの要点と、基準コース c4-25 との共通／差分
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 各レッスンの根拠の引用
- [Q&A](../11_question_and_answer.md) — 内容の確認のための質問と回答
