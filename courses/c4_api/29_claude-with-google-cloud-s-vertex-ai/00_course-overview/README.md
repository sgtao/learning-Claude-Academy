###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Google Cloud上のClaude（レッスン原本の連結）
- `title`: Google Cloud上のClaude（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/claude-with-google-cloud-s-vertex-ai
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
- 1 : [L01 APIへのアクセス（accessing-the-api）](./01_source.md#l01-apiへのアクセスaccessing-the-api)
- 2 : [L02 Vertex AI セットアップ（vertex-ai-setup）](./01_source.md#l02-vertex-ai-セットアップvertex-ai-setup)
- 3 : [L03 リクエストを送る（making-a-request）](./01_source.md#l03-リクエストを送るmaking-a-request)
- 4 : [L04 マルチターン会話（multi-turn-conversations）](./01_source.md#l04-マルチターン会話multi-turn-conversations)
- 5 : [L05 システムプロンプト（system-prompts）](./01_source.md#l05-システムプロンプトsystem-prompts)
- 6 : [L06 Temperature（temperature）](./01_source.md#l06-temperaturetemperature)
- 7 : [L07 レスポンスストリーミング（response-streaming）](./01_source.md#l07-レスポンスストリーミングresponse-streaming)
- 8 : [L08 モデル出力の制御（controlling-model-output）](./01_source.md#l08-モデル出力の制御controlling-model-output)
- 9 : [L09 構造化データ（structured-data）](./01_source.md#l09-構造化データstructured-data)
- 10 : [L10 プロンプト評価（prompt-evaluation）](./01_source.md#l10-プロンプト評価prompt-evaluation)
- 11 : [L11 典型的な評価ワークフロー（a-typical-eval-workflow）](./01_source.md#l11-典型的な評価ワークフローa-typical-eval-workflow)
- 12 : [L12 テストデータセットの生成（generating-test-datasets）](./01_source.md#l12-テストデータセットの生成generating-test-datasets)
- 13 : [L13 評価の実行（running-the-eval）](./01_source.md#l13-評価の実行running-the-eval)
- 14 : [L14 モデルベースの採点（model-based-grading）](./01_source.md#l14-モデルベースの採点model-based-grading)
- 15 : [L15 コードベースの採点（code-based-grading）](./01_source.md#l15-コードベースの採点code-based-grading)
- 16 : [L16 プロンプトエンジニアリング（prompt-engineering）](./01_source.md#l16-プロンプトエンジニアリングprompt-engineering)
- 17 : [L17 明確かつ直接的に伝える（being-clear-and-direct）](./01_source.md#l17-明確かつ直接的に伝えるbeing-clear-and-direct)
- 18 : [L18 具体的に伝える（being-specific）](./01_source.md#l18-具体的に伝えるbeing-specific)
- 19 : [L19 XMLタグで構造化する（structure-with-xml-tags）](./01_source.md#l19-xmlタグで構造化するstructure-with-xml-tags)
- 20 : [L20 例の提示（providing-examples）](./01_source.md#l20-例の提示providing-examples)
- 21 : [L21 ツール使用の紹介（introducing-tool-use）](./01_source.md#l21-ツール使用の紹介introducing-tool-use)
- 22 : [L22 プロジェクト概要（project-overview）](./01_source.md#l22-プロジェクト概要project-overview)
- 23 : [L23 ツール関数（tool-functions）](./01_source.md#l23-ツール関数tool-functions)
- 24 : [L24 ツールスキーマ（tool-schemas）](./01_source.md#l24-ツールスキーマtool-schemas)
- 25 : [L25 メッセージブロックの処理（handling-message-blocks）](./01_source.md#l25-メッセージブロックの処理handling-message-blocks)
- 26 : [L26 ツール結果の送信（sending-tool-results）](./01_source.md#l26-ツール結果の送信sending-tool-results)
- 27 : [L27 ツールを使ったマルチターン会話（multi-turn-conversations-with-tools）](./01_source.md#l27-ツールを使ったマルチターン会話multi-turn-conversations-with-tools)
- 28 : [L28 複数ターンの実装（implementing-multiple-turns）](./01_source.md#l28-複数ターンの実装implementing-multiple-turns)
- 29 : [L29 複数のツールを使用する（using-multiple-tools）](./01_source.md#l29-複数のツールを使用するusing-multiple-tools)
- 30 : [L30 バッチツール（the-batch-tool）](./01_source.md#l30-バッチツールthe-batch-tool)
- 31 : [L31 構造化データのためのツール（tools-for-structured-data）](./01_source.md#l31-構造化データのためのツールtools-for-structured-data)
- 32 : [L32 テキスト編集ツール（the-text-edit-tool）](./01_source.md#l32-テキスト編集ツールthe-text-edit-tool)
- 33 : [L33 ウェブ検索ツール（the-web-search-tool）](./01_source.md#l33-ウェブ検索ツールthe-web-search-tool)
- 34 : [L34 Retrieval Augmented Generationの紹介（introducing-retrieval-augmented-generation）](./01_source.md#l34-retrieval-augmented-generationの紹介introducing-retrieval-augmented-generation)
- 35 : [L35 テキストのチャンク分割戦略（text-chunking-strategies）](./01_source.md#l35-テキストのチャンク分割戦略text-chunking-strategies)
- 36 : [L36 テキスト埋め込み（text-embeddings）](./01_source.md#l36-テキスト埋め込みtext-embeddings)
- 37 : [L37 RAGの完全なフロー（the-full-rag-flow）](./01_source.md#l37-ragの完全なフローthe-full-rag-flow)
- 38 : [L38 RAGフローの実装（implementing-the-rag-flow）](./01_source.md#l38-ragフローの実装implementing-the-rag-flow)
- 39 : [L39 BM25 レキシカル検索（bm25-lexical-search）](./01_source.md#l39-bm25-レキシカル検索bm25-lexical-search)
- 40 : [L40 マルチインデックスRAGパイプライン（a-multi-index-rag-pipeline）](./01_source.md#l40-マルチインデックスragパイプラインa-multi-index-rag-pipeline)
- 41 : [L41 結果のリランキング（reranking-results）](./01_source.md#l41-結果のリランキングreranking-results)
- 42 : [L42 コンテキストリトリーバル（contextual-retrieval）](./01_source.md#l42-コンテキストリトリーバルcontextual-retrieval)
- 43 : [L43 拡張思考（extended-thinking）](./01_source.md#l43-拡張思考extended-thinking)
- 44 : [L44 画像サポート（image-support）](./01_source.md#l44-画像サポートimage-support)
- 45 : [L45 引用（citations）](./01_source.md#l45-引用citations)
- 46 : [L46 プロンプトキャッシュ（prompt-caching）](./01_source.md#l46-プロンプトキャッシュprompt-caching)
- 47 : [L47 プロンプトキャッシュのルール（rules-of-prompt-caching）](./01_source.md#l47-プロンプトキャッシュのルールrules-of-prompt-caching)
- 48 : [L48 プロンプトキャッシュの実践（prompt-caching-in-action）](./01_source.md#l48-プロンプトキャッシュの実践prompt-caching-in-action)
- 49 : [L49 MCPの紹介（introducing-mcp）](./01_source.md#l49-mcpの紹介introducing-mcp)
- 50 : [L50 MCPクライアント（mcp-clients）](./01_source.md#l50-mcpクライアントmcp-clients)
- 51 : [L51 プロジェクトのセットアップ（project-setup）](./01_source.md#l51-プロジェクトのセットアップproject-setup)
- 52 : [L52 MCPでツールを定義する（defining-tools-with-mcp）](./01_source.md#l52-mcpでツールを定義するdefining-tools-with-mcp)
- 53 : [L53 サーバーインスペクター（the-server-inspector）](./01_source.md#l53-サーバーインスペクターthe-server-inspector)
- 54 : [L54 クライアントの実装（implementing-a-client）](./01_source.md#l54-クライアントの実装implementing-a-client)
- 55 : [L55 リソースを定義する（defining-resources）](./01_source.md#l55-リソースを定義するdefining-resources)
- 56 : [L56 リソースへのアクセス（accessing-resources）](./01_source.md#l56-リソースへのアクセスaccessing-resources)
- 57 : [L57 プロンプトを定義する（defining-prompts）](./01_source.md#l57-プロンプトを定義するdefining-prompts)
- 58 : [L58 クライアントにおけるプロンプト（prompts-in-the-client）](./01_source.md#l58-クライアントにおけるプロンプトprompts-in-the-client)
- 59 : [L59 MCPのレビュー（mcp-review）](./01_source.md#l59-mcpのレビューmcp-review)
- 60 : [L60 エージェントとワークフロー（agents-and-workflows）](./01_source.md#l60-エージェントとワークフローagents-and-workflows)
- 61 : [L61 並列化ワークフロー（parallelization-workflows）](./01_source.md#l61-並列化ワークフローparallelization-workflows)
- 62 : [L62 ワークフローのチェーン化（chaining-workflows）](./01_source.md#l62-ワークフローのチェーン化chaining-workflows)
- 63 : [L63 ルーティングワークフロー（routing-workflows）](./01_source.md#l63-ルーティングワークフローrouting-workflows)
- 64 : [L64 エージェントとツール（agents-and-tools）](./01_source.md#l64-エージェントとツールagents-and-tools)
- 65 : [L65 環境検査（environment-inspection）](./01_source.md#l65-環境検査environment-inspection)
- 66 : [L66 ワークフロー対エージェント（workflows-vs-agents）](./01_source.md#l66-ワークフロー対エージェントworkflows-vs-agents)

-----
[toTop](#totoppage)
## 概要
Google Cloud の Vertex AI 経由で Claude を使うアプリを作る人向けに、Vertex AI の準備と最初の呼び出しから、評価、プロンプトエンジニアリング、ツール使用、RAG、拡張思考・画像・引用・プロンプトキャッシュ、MCP、ワークフローとエージェントまでを 66 レッスンで扱うコースです。コードの例は Python です。

-----
[toTop](#totoppage)
## 共通／差分
基準：Claude APIで構築する（c4-25）の解説メモ（リンクは検査の規則で付けていない）

| レッスン | 区分 | 基準 c4-25 との対応 | このコースの差分 |
|---|---|---|---|
| L01 APIへのアクセス | 共通 | 基準 L01（同じ slug） | 認証情報は Google Cloud Credentials、リクエスト先は Vertex（基準は API Key と Anthropic API） |
| L02 Vertex AI セットアップ | 差分 | なし | Model Garden での Enable、gcloud CLI のログイン、プロジェクト ID とデフォルトの認証情報の設定（基準の L02 は API キーの取得） |
| L03 リクエストを送る | 共通 | 基準 L03（同じ slug） | `anthropic[vertex]<1` と `AnthropicVertex(region, project_id)` を使い、モデルは `claude-haiku-4-5@20251001`（基準は `anthropic<1`、`.env` の API キー、`claude-haiku-4-5`） |
| L04 マルチターン会話 | 共通 | 基準 L04（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L05 システムプロンプト | 共通 | 基準 L05（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L06 Temperature | 共通 | 基準 L06（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L07 レスポンスストリーミング | 共通 | 基準 L07（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L08 モデル出力の制御 | 差分 | なし | プリフィルとストップシーケンスを、独立のレッスンで扱う（基準は、構造化データのレッスンの中で、組み合わせとして扱う） |
| L09 構造化データ | 共通 | 基準 L08（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L10 プロンプト評価 | 共通 | 基準 L09（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L11 典型的な評価ワークフロー | 共通 | 基準 L10（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L12 テストデータセットの生成 | 共通 | 基準 L11（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L13 評価の実行 | 共通 | 基準 L12（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L14 モデルベースの採点 | 共通 | 基準 L13（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L15 コードベースの採点 | 共通 | 基準 L14（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L16 プロンプトエンジニアリング | 共通 | 基準 L15（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L17 明確かつ直接的に伝える | 共通 | 基準 L16（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L18 具体的に伝える | 共通 | 基準 L17（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L19 XMLタグで構造化する | 共通 | 基準 L18（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L20 例の提示 | 共通 | 基準 L19（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L21 ツール使用の紹介 | 共通 | 基準 L20（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L22 プロジェクト概要 | 共通 | 基準 L21（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L23 ツール関数 | 共通 | 基準 L22（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L24 ツールスキーマ | 共通 | 基準 L23（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L25 メッセージブロックの処理 | 共通 | 基準 L24（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L26 ツール結果の送信 | 共通 | 基準 L25（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L27 ツールを使ったマルチターン会話 | 共通 | 基準 L26（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L28 複数ターンの実装 | 共通 | 基準 L27（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L29 複数のツールを使用する | 共通 | 基準 L28（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L30 バッチツール | 差分 | なし | 複数のツール呼び出しを 1 回にまとめるバッチツール |
| L31 構造化データのためのツール | 差分 | なし | `tool_choice` でツールを強制して、構造化データを取り出す |
| L32 テキスト編集ツール | 共通 | 基準 L30（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L33 ウェブ検索ツール | 共通 | 基準 L31（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L34 Retrieval Augmented Generationの紹介 | 共通 | 基準 L32（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L35 テキストのチャンク分割戦略 | 共通 | 基準 L33（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L36 テキスト埋め込み | 共通 | 基準 L34（同じ slug） | 埋め込みは Vertex AI の `text-embedding-005` と Google GenAI SDK（基準の解説メモは、VoyageAI の利用を推奨と記載） |
| L37 RAGの完全なフロー | 共通 | 基準 L35（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L38 RAGフローの実装 | 共通 | 基準 L36（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L39 BM25 レキシカル検索 | 共通 | 基準 L37（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L40 マルチインデックスRAGパイプライン | 共通 | 基準 L38（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L41 結果のリランキング | 差分 | なし | 検索結果を Claude に並べ替えさせるリランキング |
| L42 コンテキストリトリーバル | 差分 | なし | チャンクに文脈の説明を足してから、インデックスに入れる |
| L43 拡張思考 | 共通 | 基準 L39（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L44 画像サポート | 共通 | 基準 L40（同じ slug） | base64 でのみ送れる。最大 100 枚、1 枚 10MB、1 枚なら 8000px・複数なら 2000px、トークン数の式あり（基準の解説メモは、base64 または URL、最大 600 枚と記載） |
| L45 引用 | 共通 | 基準 L42（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L46 プロンプトキャッシュ | 共通 | 基準 L43（同じ slug） | 有効期間は 5 分の説明のみ（基準の解説メモにある、1 時間への延長の記述は、このコースの本文にない） |
| L47 プロンプトキャッシュのルール | 共通 | 基準 L44（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L48 プロンプトキャッシュの実践 | 共通 | 基準 L45（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L49 MCPの紹介 | 共通 | 基準 L47（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L50 MCPクライアント | 共通 | 基準 L48（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L51 プロジェクトのセットアップ | 共通 | 基準 L49（同じ slug） | スターターの `.env` には Anthropic API キーを書く手順（Vertex AI の認証との関係は、本文にない） |
| L52 MCPでツールを定義する | 共通 | 基準 L50（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L53 サーバーインスペクター | 共通 | 基準 L51（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L54 クライアントの実装 | 共通 | 基準 L52（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L55 リソースを定義する | 共通 | 基準 L53（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L56 リソースへのアクセス | 共通 | 基準 L54（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L57 プロンプトを定義する | 共通 | 基準 L55（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L58 クライアントにおけるプロンプト | 共通 | 基準 L56（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L59 MCPのレビュー | 差分 | なし | ツール・リソース・プロンプトを、誰が制御するかで使い分ける |
| L60 エージェントとワークフロー | 共通 | 基準 L61（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L61 並列化ワークフロー | 共通 | 基準 L62（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L62 ワークフローのチェーン化 | 共通 | 基準 L63（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L63 ルーティングワークフロー | 共通 | 基準 L64（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L64 エージェントとツール | 共通 | 基準 L65（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L65 環境検査 | 共通 | 基準 L66（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |
| L66 ワークフロー対エージェント | 共通 | 基準 L67（同じ slug） | 題目は同じ。Vertex 固有の記述は、本文にない |

区分の件数：共通 59、差分 7（計 66）。「共通」は、基準 c4-25 に同じ slug のレッスンがあるもの、「差分」は、無いもの。

基準にあり、このコースにないレッスン（8 件）：L02 APIキーを取得する（getting-an-api-key）、L29 細粒度ツール呼び出し（fine-grained-tool-calling）、L41 PDFサポート（pdf-support）、L46 コード実行とFiles API（code-execution-and-the-files-api）、L57 Anthropicのアプリ：Claude Codeとコンピューター操作（anthropic-apps）、L58 Claude Codeのセットアップ（claude-code-setup）、L59 Claude Codeの実践（claude-code-in-action）、L60 Claude CodeへのMCPサーバーの追加（enhancements-with-mcp-servers）。

「基準では」の記述は、基準 c4-25 の解説メモとの比較で、基準の原本の逐語の照合ではない。差分の列に「Vertex 固有の記述は、本文にない」とした共通のレッスンは、このコースの本文に、Vertex・Google Cloud・gcloud・Google GenAI の語が出ないものである。

-----
[toTop](#totoppage)
## 生成AIの総括
### Vertex AI 上の Claude のアプリは、基本から始めて、測りながら足していく
- 横断分析：
  - 基本：認証情報はサーバーに置き、Vertex AI の準備と呼び出し、会話の履歴の管理、システムプロンプトで土台を作る。
  - 評価：データセットとグレーダーで平均スコアを出し、プロンプトの変更が効いたかを測る。
  - 拡張：ツール使用、RAG、拡張思考、画像、引用、キャッシュ、MCP は、必要が確かめられてから足す。
  - 構成：手順が決まっているならワークフロー、わからないならエージェントを選び、環境の結果を観察させる。
- 一言まとめ：Vertex AI の準備から始め、評価で測りながら機能を足し、タスクの形で構成を選ぶ。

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
- [解説スライド](./docs/claude-with-google-cloud-s-vertex-ai-explained-slides.html)
- [スライド原稿](./docs/claude-with-google-cloud-s-vertex-ai-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
