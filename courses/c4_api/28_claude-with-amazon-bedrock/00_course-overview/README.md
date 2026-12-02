###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Amazon BedrockでのClaude（レッスン原本の連結）
- `title`: Amazon BedrockでのClaude（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/claude-with-amazon-bedrock
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
- 1 : [L01 Claudeモデルの概要（overview-of-claude-models）](./01_source.md#l01-claudeモデルの概要overview-of-claude-models)
- 2 : [L02 APIへのアクセス（accessing-the-api）](./01_source.md#l02-apiへのアクセスaccessing-the-api)
- 3 : [L03 リクエストを送信する（making-a-request）](./01_source.md#l03-リクエストを送信するmaking-a-request)
- 4 : [L04 マルチターン会話（multi-turn-conversations）](./01_source.md#l04-マルチターン会話multi-turn-conversations)
- 5 : [L05 システムプロンプト（system-prompts）](./01_source.md#l05-システムプロンプトsystem-prompts)
- 6 : [L06 Temperature（temperature）](./01_source.md#l06-temperaturetemperature)
- 7 : [L07 ストリーミング（streaming）](./01_source.md#l07-ストリーミングstreaming)
- 8 : [L08 モデルの出力を制御する（controlling-model-output）](./01_source.md#l08-モデルの出力を制御するcontrolling-model-output)
- 9 : [L09 構造化データ（structured-data）](./01_source.md#l09-構造化データstructured-data)
- 10 : [L10 プロンプト評価（prompt-evaluation）](./01_source.md#l10-プロンプト評価prompt-evaluation)
- 11 : [L11 典型的な評価ワークフロー（a-typical-eval-workflow）](./01_source.md#l11-典型的な評価ワークフローa-typical-eval-workflow)
- 12 : [L12 テストデータセットの生成（generating-test-datasets）](./01_source.md#l12-テストデータセットの生成generating-test-datasets)
- 13 : [L13 評価の実行（running-the-eval）](./01_source.md#l13-評価の実行running-the-eval)
- 14 : [L14 モデルベースの採点（model-based-grading）](./01_source.md#l14-モデルベースの採点model-based-grading)
- 15 : [L15 コードベースの採点（code-based-grading）](./01_source.md#l15-コードベースの採点code-based-grading)
- 16 : [L16 プロンプトエンジニアリング（prompt-engineering）](./01_source.md#l16-プロンプトエンジニアリングprompt-engineering)
- 17 : [L17 明確で直接的であること（being-clear-and-direct）](./01_source.md#l17-明確で直接的であることbeing-clear-and-direct)
- 18 : [L18 具体的であること（being-specific）](./01_source.md#l18-具体的であることbeing-specific)
- 19 : [L19 XMLタグで構造化する（structure-with-xml-tags）](./01_source.md#l19-xmlタグで構造化するstructure-with-xml-tags)
- 20 : [L20 例を提供する（providing-examples）](./01_source.md#l20-例を提供するproviding-examples)
- 21 : [L21 ツール使用の紹介（introducing-tool-use）](./01_source.md#l21-ツール使用の紹介introducing-tool-use)
- 22 : [L22 ツール関数（tool-functions）](./01_source.md#l22-ツール関数tool-functions)
- 23 : [L23 ツール用のJSONスキーマ（json-schema-for-tools）](./01_source.md#l23-ツール用のjsonスキーマjson-schema-for-tools)
- 24 : [L24 ツール使用レスポンスの処理（handling-tool-use-responses）](./01_source.md#l24-ツール使用レスポンスの処理handling-tool-use-responses)
- 25 : [L25 ツール関数を実行する（running-tool-functions）](./01_source.md#l25-ツール関数を実行するrunning-tool-functions)
- 26 : [L26 ツール結果の送信（sending-tool-results）](./01_source.md#l26-ツール結果の送信sending-tool-results)
- 27 : [L27 ツールを使ったマルチターン会話（multi-turn-conversations-with-tools）](./01_source.md#l27-ツールを使ったマルチターン会話multi-turn-conversations-with-tools)
- 28 : [L28 複数のツールの追加（adding-multiple-tools）](./01_source.md#l28-複数のツールの追加adding-multiple-tools)
- 29 : [L29 バッチツール使用（batch-tool-use）](./01_source.md#l29-バッチツール使用batch-tool-use)
- 30 : [L30 ツールを使った構造化データ（structured-data-with-tools）](./01_source.md#l30-ツールを使った構造化データstructured-data-with-tools)
- 31 : [L31 柔軟なツール抽出（flexible-tool-extraction）](./01_source.md#l31-柔軟なツール抽出flexible-tool-extraction)
- 32 : [L32 テキストエディタツール（the-text-editor-tool）](./01_source.md#l32-テキストエディタツールthe-text-editor-tool)
- 33 : [L33 Retrieval Augmented Generation(検索拡張生成)の紹介（introducing-retrieval-augmented-generation）](./01_source.md#l33-retrieval-augmented-generation検索拡張生成の紹介introducing-retrieval-augmented-generation)
- 34 : [L34 テキストチャンキング戦略（text-chunking-strategies）](./01_source.md#l34-テキストチャンキング戦略text-chunking-strategies)
- 35 : [L35 テキスト埋め込み（text-embeddings）](./01_source.md#l35-テキスト埋め込みtext-embeddings)
- 36 : [L36 RAGの全体フロー（the-full-rag-flow）](./01_source.md#l36-ragの全体フローthe-full-rag-flow)
- 37 : [L37 RAGフローを実装する（implementing-the-rag-flow）](./01_source.md#l37-ragフローを実装するimplementing-the-rag-flow)
- 38 : [L38 BM25 レキシカル検索（bm25-lexical-search）](./01_source.md#l38-bm25-レキシカル検索bm25-lexical-search)
- 39 : [L39 マルチサーチRAGパイプライン（a-multi-search-rag-pipeline）](./01_source.md#l39-マルチサーチragパイプラインa-multi-search-rag-pipeline)
- 40 : [L40 結果のリランキング（reranking-results）](./01_source.md#l40-結果のリランキングreranking-results)
- 41 : [L41 コンテキスト取得（contextual-retrieval）](./01_source.md#l41-コンテキスト取得contextual-retrieval)
- 42 : [L42 拡張思考（extended-thinking）](./01_source.md#l42-拡張思考extended-thinking)
- 43 : [L43 画像サポート（image-support）](./01_source.md#l43-画像サポートimage-support)
- 44 : [L44 PDFサポート（pdf-support）](./01_source.md#l44-pdfサポートpdf-support)
- 45 : [L45 引用（citations）](./01_source.md#l45-引用citations)
- 46 : [L46 プロンプトキャッシュ（prompt-caching）](./01_source.md#l46-プロンプトキャッシュprompt-caching)
- 47 : [L47 プロンプトキャッシュのルール（rules-of-prompt-caching）](./01_source.md#l47-プロンプトキャッシュのルールrules-of-prompt-caching)
- 48 : [L48 MCPの紹介（introducing-mcp）](./01_source.md#l48-mcpの紹介introducing-mcp)
- 49 : [L49 MCPクライアント（mcp-clients）](./01_source.md#l49-mcpクライアントmcp-clients)
- 50 : [L50 プロジェクトのセットアップ（project-setup）](./01_source.md#l50-プロジェクトのセットアップproject-setup)
- 51 : [L51 MCPでツールを定義する（defining-tools-with-mcp）](./01_source.md#l51-mcpでツールを定義するdefining-tools-with-mcp)
- 52 : [L52 サーバーインスペクター（the-server-inspector）](./01_source.md#l52-サーバーインスペクターthe-server-inspector)
- 53 : [L53 クライアントの実装（implementing-a-client）](./01_source.md#l53-クライアントの実装implementing-a-client)
- 54 : [L54 リソースを定義する（defining-resources）](./01_source.md#l54-リソースを定義するdefining-resources)
- 55 : [L55 リソースへのアクセス（accessing-resources）](./01_source.md#l55-リソースへのアクセスaccessing-resources)
- 56 : [L56 プロンプトを定義する（defining-prompts）](./01_source.md#l56-プロンプトを定義するdefining-prompts)
- 57 : [L57 クライアント内のプロンプト（prompts-in-the-client）](./01_source.md#l57-クライアント内のプロンプトprompts-in-the-client)
- 58 : [L58 MCPレビュー（mcp-review）](./01_source.md#l58-mcpレビューmcp-review)
- 59 : [L59 実践 Claude Code（claude-code-in-action）](./01_source.md#l59-実践-claude-codeclaude-code-in-action)
- 60 : [L60 Claude CodeへのMCPサーバーの追加（enhancements-with-mcp-servers）](./01_source.md#l60-claude-codeへのmcpサーバーの追加enhancements-with-mcp-servers)
- 61 : [L61 Claude Codeの並列化（parallelizing-claude-code）](./01_source.md#l61-claude-codeの並列化parallelizing-claude-code)
- 62 : [L62 自動デバッグ（automated-debugging）](./01_source.md#l62-自動デバッグautomated-debugging)
- 63 : [L63 コンピューター操作（computer-use）](./01_source.md#l63-コンピューター操作computer-use)
- 64 : [L64 Computer Useの仕組み（how-computer-use-works）](./01_source.md#l64-computer-useの仕組みhow-computer-use-works)
- 65 : [L65 エージェントの特性（qualities-of-agents）](./01_source.md#l65-エージェントの特性qualities-of-agents)

-----
[toTop](#totoppage)
## 概要
AWS の Amazon Bedrock 上で Claude を使って、アプリケーションを作る人向けの 65 レッスンのコースです。モデルの選び方、Bedrock への接続とリクエスト、プロンプトの評価と改善、ツール使用、RAG、拡張思考・画像・PDF・引用・キャッシュ、MCP、Claude Code、コンピューター操作、エージェントの特性を扱います。例は Python と boto3 で書かれ、モデルは Claude Haiku 4.5 を使います。

-----
[toTop](#totoppage)
## 共通／差分
基準：Claude APIで構築する（c4-25）の解説メモ（リポジトリの `courses/c4_api/25_building-with-the-claude-api/00_course-overview/02_explanation_memo.md`。リンクは検査の規則で付けていない）

| レッスン | 区分 | 基準 c4-25 との対応 | このコースの差分 |
|---|---|---|---|
| L01 Claudeモデルの概要 | 差分 | なし | モデルファミリー（Opus、Sonnet、Haiku）の特徴と、アプリの部分ごとの使い分け。コースの例は Claude Haiku 4.5 |
| L02 APIへのアクセス | 共通 | 基準 L01（accessing-the-api） | Bedrock 経由の流れ（サーバーが Bedrock クライアントで、ユーザーメッセージとモデル ID を送る）。基準は Anthropic API へのリクエストの 5 フェーズで説明 |
| L03 リクエストを送信する | 共通 | 基準 L03（making-a-request） | boto3 の Bedrock Runtime Client と `converse()`、AWS の認証情報、リージョン、推論プロファイル ID を扱う。基準は `anthropic` の SDK で `client.messages.create()` |
| L04 マルチターン会話 | 共通 | 基準 L04（multi-turn-conversations） | 履歴を毎回すべて送る点は同じ。このコースは、Bedrock と Claude がメッセージを保存しない、と説明 |
| L05 システムプロンプト | 共通 | 基準 L05（system-prompts） | `system` を、text キーを持つ辞書のリストで渡し、会話途中の system ロールのメッセージは Bedrock で使えない。基準は文字列を渡す |
| L06 Temperature | 共通 | 基準 L06（temperature） | Temperature の考え方（0 から 1）は同じ。このコースは、既定が 1.0 であることと、`chat` 関数の推論設定に渡す書き方を示す |
| L07 ストリーミング | 差分 | なし | `converse_stream` と、`contentBlockDelta` などのイベントの順序。基準は `stream=True` と `client.messages.stream()`。slug が異なるため差分と数えるが、基準 L07 のレスポンスのストリーミングと主題は近い |
| L08 モデルの出力を制御する | 差分 | なし | プリフィルと停止シーケンスを、独立したレッスンで先に扱う。基準は、構造化データのレッスンの中で、この 2 つを組み合わせて使う |
| L09 構造化データ | 共通 | 基準 L08（structured-data） | プリフィルと停止シーケンスで JSON を取る流れは同じ。例は AWS EventBridge のルール |
| L10 プロンプト評価 | 共通 | 基準 L09（prompt-evaluation） | プロンプトエンジニアリングと評価の違い、3 つの選択肢。基準と同じ構成 |
| L11 典型的な評価ワークフロー | 共通 | 基準 L10（a-typical-eval-workflow） | 評価の流れと、例の数値（7.66 と 8.7）は基準と同じ |
| L12 テストデータセットの生成 | 共通 | 基準 L11（generating-test-datasets） | AWS 向けの Python、JSON、正規表現のタスクを生成する例は同じ。このレッスンでは、ノートブックは利用できない |
| L13 評価の実行 | 共通 | 基準 L12（running-the-eval） | 評価パイプラインの 3 つの関数と、固定スコア 10 の仮置きは同じ |
| L14 モデルベースの採点 | 共通 | 基準 L13（model-based-grading） | 3 種類のグレーダー、モデルグレーダーに強み・弱み・理由を求める点は同じ |
| L15 コードベースの採点 | 共通 | 基準 L14（code-based-grading） | `json.loads()` などの構文チェック、format フィールド、2 つのスコアの平均は同じ。このレッスンでは、ノートブックは利用できない |
| L16 プロンプトエンジニアリング | 共通 | 基準 L15（prompt-engineering） | `PromptEvaluator`、並行数を低めから、初期スコア 2.3 は同じ。このレッスンでは、ノートブックは利用できない |
| L17 明確で直接的であること | 共通 | 基準 L16（being-clear-and-direct） | 冒頭の一行を直して 2.32 から 3.92 になる例は同じ |
| L18 具体的であること | 共通 | 基準 L17（being-specific） | 品質のガイドラインで 3.92 から 7.86 になる例は同じ。このコースは、手順を示す方法のスコアを 7.3 と書く |
| L19 XMLタグで構造化する | 共通 | 基準 L18（structure-with-xml-tags） | XML タグで、指示とデータを区切る話は同じ |
| L20 例を提供する | 共通 | 基準 L19（providing-examples） | one-shot と multi-shot、皮肉のツイートの例は同じ |
| L21 ツール使用の紹介 | 共通 | 基準 L20（introducing-tool-use） | ツール使用の 4 段階と、天気の例は同じ。実装の順序が概念上の順序と違う、という説明もある |
| L22 ツール関数 | 共通 | 基準 L22（tool-functions） | リマインダーの 3 つのツールの動機と、`get_current_datetime` を扱う。ノートブックは利用できない |
| L23 ツール用のJSONスキーマ | 差分 | なし | JSON Schema の作り方（サンプル辞書、変換ツール、`$schema` の削除）と、Bedrock の `toolSpec` と `inputSchema`。基準 L23 のツールスキーマと主題は近いが、slug が異なる |
| L24 ツール使用レスポンスの処理 | 差分 | なし | `toolChoice`（auto、any、特定のツール）、ToolUse パート（`toolUseId`、`name`、`input`）、`stopReason`。基準 L24 のメッセージブロックの処理と主題は近いが、slug が異なる |
| L25 ツール関数を実行する | 差分 | なし | `run_tools` と `run_tool`、toolResult の `status`、try-catch でのエラー処理 |
| L26 ツール結果の送信 | 共通 | 基準 L25（sending-tool-results） | ツール結果を全履歴とスキーマとともに返す点は同じ。結果は toolResult（`toolUseId`、`status`）で、基準は `tool_result`（`tool_use_id`、`is_error`） |
| L27 ツールを使ったマルチターン会話 | 共通 | 基準 L26（multi-turn-conversations-with-tools） | 停止理由で分岐する会話ループは同じ。ツールが不要な質問で、空のメッセージが入る問題を説明 |
| L28 複数のツールの追加 | 差分 | なし | 残り 2 つのツールの追加（スキーマと `run_tool` の分岐）。基準 L28 の複数のツールを使うと主題は近いが、slug が異なる |
| L29 バッチツール使用 | 差分 | なし | 複数のツール呼び出しをまとめる、バッチツール（`batch_tool`、`run_batch`） |
| L30 ツールを使った構造化データ | 差分 | なし | ツールと `toolChoice` による、構造化データの抽出（5 手順）。ノートブックは利用できない |
| L31 柔軟なツール抽出 | 差分 | なし | 任意のオブジェクトを受ける汎用の `to_json` ツール。専用のスキーマと使い分ける |
| L32 テキストエディタツール | 差分 | なし | テキストエディタツールの 4 コマンドと、`text_editor_20250728`。基準 L30 のテキスト編集ツールと主題は近いが、slug が異なる |
| L33 Retrieval Augmented Generation(検索拡張生成)の紹介 | 共通 | 基準 L32（introducing-retrieval-augmented-generation） | RAG の動機と、全文を入れる方法の限界は同じ。ノートブックは利用できない |
| L34 テキストチャンキング戦略 | 共通 | 基準 L33（text-chunking-strategies） | チャンク化の 3 方式は同じ。このコースは、`chunk_by_char`、`chunk_by_sentence`、`chunk_by_section` を示す |
| L35 テキスト埋め込み | 共通 | 基準 L34（text-embeddings） | 埋め込みは、Bedrock の `amazon.titan-embed-text-v2:0`（次元 1024）。基準は VoyageAI の利用を勧める |
| L36 RAGの全体フロー | 共通 | 基準 L35（the-full-rag-flow） | RAG 全体の流れと、例の数値（0.983 と 0.398）は基準と同じ。本文の 0.398 は、計算し直すと約 0.434 になる（解説メモの「ツール使用と RAG」の注意点を参照） |
| L37 RAGフローを実装する | 共通 | 基準 L36（implementing-the-rag-flow） | 実装の流れと、距離の例（0.71 と 0.72）は同じ |
| L38 BM25 レキシカル検索 | 共通 | 基準 L37（bm25-lexical-search） | BM25 とセマンティック検索を並行する話は同じ |
| L39 マルチサーチRAGパイプライン | 差分 | なし | `Retriever` と RRF の例（0.833、0.75、0.583）の数値は、基準 L38 のマルチインデックスと同じ。slug が異なるため差分と数える |
| L40 結果のリランキング | 差分 | なし | マージ後の結果を、Claude が ID で並べ替えるリランキング |
| L41 コンテキスト取得 | 差分 | なし | チャンクに文脈を足す、コンテキスト取得 |
| L42 拡張思考 | 共通 | 基準 L39（extended-thinking） | 適応的思考（`effort`、`display`）と、Bedrock の `additionalModelRequestFields`。Haiku 4.5 は手動バジェット。基準は `thinking` に type と `budget_tokens` |
| L43 画像サポート | 共通 | 基準 L40（image-support） | 画像の制限は、最大 20 枚、3.75MB、8000px。基準は最大 600 枚（200k トークンのモデルは 100 枚）、1 枚 10MB |
| L44 PDFサポート | 共通 | 基準 L41（pdf-support） | `document` に `format`、`name`、`source` のバイト列を入れる。基準は type が `document` で media_type が `application/pdf` |
| L45 引用 | 共通 | 基準 L42（citations） | `"citations": {"enabled": True}` で有効にする点は同じ |
| L46 プロンプトキャッシュ | 共通 | 基準 L43（prompt-caching） | キャッシュの仕組みと、5 分の有効期間は同じ。基準は 1 時間への延長にも触れる |
| L47 プロンプトキャッシュのルール | 共通 | 基準 L44（rules-of-prompt-caching） | `cachePoint` で、最小 4,096 トークン（Haiku 4.5）。基準は最大 4 つのブレークポイントを説明 |
| L48 MCPの紹介 | 共通 | 基準 L47（introducing-mcp） | MCP の目的と、ツール使用との違いは同じ |
| L49 MCPクライアント | 共通 | 基準 L48（mcp-clients） | MCP クライアントのメッセージと、通信の流れは同じ |
| L50 プロジェクトのセットアップ | 共通 | 基準 L49（project-setup） | CLI のチャットボットを両方作るプロジェクトの構成は同じ。このレッスンでは、ファイルは利用できない |
| L51 MCPでツールを定義する | 共通 | 基準 L50（defining-tools-with-mcp） | MCP Python SDK のバージョン 1（`mcp[cli]<2`）の `@mcp.tool` は同じ |
| L52 サーバーインスペクター | 共通 | 基準 L51（the-server-inspector） | `mcp dev` が現在バージョン 2 で、Node.js 22.19 以降が必要、という説明は同じ |
| L53 クライアントの実装 | 共通 | 基準 L52（implementing-a-client） | クライアントの実装は同じ。MCP のツール定義を Bedrock の形に直す `to_bedrock_tools` が加わる |
| L54 リソースを定義する | 共通 | 基準 L53（defining-resources） | 直接リソースとテンプレート化リソースは同じ |
| L55 リソースへのアクセス | 共通 | 基準 L54（accessing-resources） | `read_resource` と MIME タイプの扱いは同じ |
| L56 プロンプトを定義する | 共通 | 基準 L55（defining-prompts） | `@mcp.prompt` と `format` プロンプトは同じ |
| L57 クライアント内のプロンプト | 共通 | 基準 L56（prompts-in-the-client） | `list_prompts` と `get_prompt` は同じ |
| L58 MCPレビュー | 差分 | なし | ツール、リソース、プロンプトを、モデル、アプリ、ユーザーのどれが制御するかの整理 |
| L59 実践 Claude Code | 共通 | 基準 L59（claude-code-in-action） | `/init`、`CLAUDE.md`、コンテキスト、計画、実装の流れは同じ |
| L60 Claude CodeへのMCPサーバーの追加 | 共通 | 基準 L60（enhancements-with-mcp-servers） | `claude mcp add` と、既存の MCP サーバーの例は同じ |
| L61 Claude Codeの並列化 | 差分 | なし | Git worktree と、カスタムコマンドによる Claude Code の並列化 |
| L62 自動デバッグ | 差分 | なし | GitHub Action と CloudWatch のログによる、本番エラーの自動デバッグ |
| L63 コンピューター操作 | 差分 | なし | コンピューター操作の QA の例（3 つのテストのうち 1 つが失敗）と、分離環境 |
| L64 Computer Useの仕組み | 差分 | なし | コンピューター操作が通常のツール使用と同じ仕組みであること、Docker と AWS プロファイルを使うリファレンス実装 |
| L65 エージェントの特性 | 差分 | なし | 「まず観察し、それから行動する」パターンと、成功するエージェントの 4 つの特性 |

「共通」は、基準 c4-25 に同じ slug のレッスンがあるものだけ（45 件）。「差分」は、同じ slug が無いもの（20 件）。差分のうち、L07・L23・L24・L28・L32・L39 は、基準の別の slug のレッスンと主題が近いが、slug の照合に従い差分と数えた。

基準にあって、このコースに同じ slug が無いレッスン（22 件）：L02 APIキーを取得する、L07 レスポンスのストリーミング、L21 プロジェクト概要、L23 ツールスキーマ、L24 メッセージブロックの処理、L27 複数ターンの実装、L28 複数のツールを使う、L29 細粒度ツール呼び出し、L30 テキスト編集ツール、L31 ウェブ検索ツール、L38 マルチインデックスRAGパイプライン、L45 プロンプトキャッシュの実践、L46 コード実行とFiles API、L57 Anthropicのアプリ：Claude Codeとコンピューター操作、L58 Claude Codeのセットアップ、L61 エージェントとワークフロー、L62 並列化ワークフロー、L63 ワークフローの連鎖、L64 ルーティングワークフロー、L65 エージェントとツール、L66 環境の検査、L67 ワークフローとエージェントの比較。

このコースは、AWS の Amazon Bedrock 上で、boto3 の `converse` を使う Python の例になっている。基準は Anthropic の SDK を使う。「共通」の行の、基準と同じ点は、基準のメモ（c4-25）の記述と照らして書いた。

-----
[toTop](#totoppage)
## 生成AIの総括
### Bedrock で Claude を使うアプリは、接続から始めて、測りながら足していく
- 横断分析：
  - 接続：認証情報と推論プロファイルで Bedrock に接続し、会話の履歴と system を毎回送る。
  - 評価：データセットとグレーダーで平均スコアを出し、プロンプトの手法の効果を測る。
  - 拡張：ツール使用、RAG、拡張思考、画像・PDF、キャッシュ、MCP は、必要が確かめられてから足す。
  - 自動化：Claude Code とエージェントは、失敗の影響が小さい仕事から任せる。
- 一言まとめ：接続の基本から始め、評価で測りながら機能を足し、エージェントは低リスクの仕事に使う。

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
- [解説スライド](./docs/claude-with-amazon-bedrock-explained-slides.html)
- [スライド原稿](./docs/claude-with-amazon-bedrock-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
