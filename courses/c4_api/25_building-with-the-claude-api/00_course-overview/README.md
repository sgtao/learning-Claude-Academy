###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Claude APIで構築する（レッスン原本の連結）
- `title`: Claude APIで構築する（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/building-with-the-claude-api
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
- 1 : [L01 APIへのアクセス（accessing-the-api）](./01_source.md#l01-apiへのアクセスaccessing-the-api)
- 2 : [L02 APIキーを取得する（getting-an-api-key）](./01_source.md#l02-apiキーを取得するgetting-an-api-key)
- 3 : [L03 リクエストを送信する（making-a-request）](./01_source.md#l03-リクエストを送信するmaking-a-request)
- 4 : [L04 マルチターン会話（multi-turn-conversations）](./01_source.md#l04-マルチターン会話multi-turn-conversations)
- 5 : [L05 システムプロンプト（system-prompts）](./01_source.md#l05-システムプロンプトsystem-prompts)
- 6 : [L06 Temperature（temperature）](./01_source.md#l06-temperaturetemperature)
- 7 : [L07 レスポンスのストリーミング（response-streaming）](./01_source.md#l07-レスポンスのストリーミングresponse-streaming)
- 8 : [L08 構造化データ（structured-data）](./01_source.md#l08-構造化データstructured-data)
- 9 : [L09 プロンプト評価（prompt-evaluation）](./01_source.md#l09-プロンプト評価prompt-evaluation)
- 10 : [L10 一般的な評価ワークフロー（a-typical-eval-workflow）](./01_source.md#l10-一般的な評価ワークフローa-typical-eval-workflow)
- 11 : [L11 テストデータセットの生成（generating-test-datasets）](./01_source.md#l11-テストデータセットの生成generating-test-datasets)
- 12 : [L12 Evalの実行（running-the-eval）](./01_source.md#l12-evalの実行running-the-eval)
- 13 : [L13 モデルベースの採点（model-based-grading）](./01_source.md#l13-モデルベースの採点model-based-grading)
- 14 : [L14 コードベースの採点（code-based-grading）](./01_source.md#l14-コードベースの採点code-based-grading)
- 15 : [L15 プロンプトエンジニアリング（prompt-engineering）](./01_source.md#l15-プロンプトエンジニアリングprompt-engineering)
- 16 : [L16 明確かつ直接的であること（being-clear-and-direct）](./01_source.md#l16-明確かつ直接的であることbeing-clear-and-direct)
- 17 : [L17 具体的に指示する（being-specific）](./01_source.md#l17-具体的に指示するbeing-specific)
- 18 : [L18 XMLタグで構造化する（structure-with-xml-tags）](./01_source.md#l18-xmlタグで構造化するstructure-with-xml-tags)
- 19 : [L19 例を示す（providing-examples）](./01_source.md#l19-例を示すproviding-examples)
- 20 : [L20 ツール使用の紹介（introducing-tool-use）](./01_source.md#l20-ツール使用の紹介introducing-tool-use)
- 21 : [L21 プロジェクト概要（project-overview）](./01_source.md#l21-プロジェクト概要project-overview)
- 22 : [L22 ツール関数（tool-functions）](./01_source.md#l22-ツール関数tool-functions)
- 23 : [L23 ツールスキーマ（tool-schemas）](./01_source.md#l23-ツールスキーマtool-schemas)
- 24 : [L24 メッセージブロックの処理（handling-message-blocks）](./01_source.md#l24-メッセージブロックの処理handling-message-blocks)
- 25 : [L25 ツール結果を送信する（sending-tool-results）](./01_source.md#l25-ツール結果を送信するsending-tool-results)
- 26 : [L26 Multi-turn conversations with tools（multi-turn-conversations-with-tools）](./01_source.md#l26-multi-turn-conversations-with-toolsmulti-turn-conversations-with-tools)
- 27 : [L27 複数ターンの実装（implementing-multiple-turns）](./01_source.md#l27-複数ターンの実装implementing-multiple-turns)
- 28 : [L28 複数のツールを使う（using-multiple-tools）](./01_source.md#l28-複数のツールを使うusing-multiple-tools)
- 29 : [L29 細粒度ツール呼び出し（fine-grained-tool-calling）](./01_source.md#l29-細粒度ツール呼び出しfine-grained-tool-calling)
- 30 : [L30 テキスト編集ツール（the-text-edit-tool）](./01_source.md#l30-テキスト編集ツールthe-text-edit-tool)
- 31 : [L31 ウェブ検索ツール（the-web-search-tool）](./01_source.md#l31-ウェブ検索ツールthe-web-search-tool)
- 32 : [L32 Retrieval Augmented Generationの紹介（introducing-retrieval-augmented-generation）](./01_source.md#l32-retrieval-augmented-generationの紹介introducing-retrieval-augmented-generation)
- 33 : [L33 テキストチャンキング戦略（text-chunking-strategies）](./01_source.md#l33-テキストチャンキング戦略text-chunking-strategies)
- 34 : [L34 テキスト埋め込み（text-embeddings）](./01_source.md#l34-テキスト埋め込みtext-embeddings)
- 35 : [L35 RAGの全体的な流れ（the-full-rag-flow）](./01_source.md#l35-ragの全体的な流れthe-full-rag-flow)
- 36 : [L36 RAGフローの実装（implementing-the-rag-flow）](./01_source.md#l36-ragフローの実装implementing-the-rag-flow)
- 37 : [L37 BM25字句検索（bm25-lexical-search）](./01_source.md#l37-bm25字句検索bm25-lexical-search)
- 38 : [L38 マルチインデックスRAGパイプライン（a-multi-index-rag-pipeline）](./01_source.md#l38-マルチインデックスragパイプラインa-multi-index-rag-pipeline)
- 39 : [L39 拡張思考（extended-thinking）](./01_source.md#l39-拡張思考extended-thinking)
- 40 : [L40 画像サポート（image-support）](./01_source.md#l40-画像サポートimage-support)
- 41 : [L41 PDFサポート（pdf-support）](./01_source.md#l41-pdfサポートpdf-support)
- 42 : [L42 引用（citations）](./01_source.md#l42-引用citations)
- 43 : [L43 プロンプトキャッシュ（prompt-caching）](./01_source.md#l43-プロンプトキャッシュprompt-caching)
- 44 : [L44 プロンプトキャッシュのルール（rules-of-prompt-caching）](./01_source.md#l44-プロンプトキャッシュのルールrules-of-prompt-caching)
- 45 : [L45 プロンプトキャッシュの実践（prompt-caching-in-action）](./01_source.md#l45-プロンプトキャッシュの実践prompt-caching-in-action)
- 46 : [L46 コード実行とFiles API（code-execution-and-the-files-api）](./01_source.md#l46-コード実行とfiles-apicode-execution-and-the-files-api)
- 47 : [L47 MCPの紹介（introducing-mcp）](./01_source.md#l47-mcpの紹介introducing-mcp)
- 48 : [L48 MCPクライアント（mcp-clients）](./01_source.md#l48-mcpクライアントmcp-clients)
- 49 : [L49 プロジェクトのセットアップ（project-setup）](./01_source.md#l49-プロジェクトのセットアップproject-setup)
- 50 : [L50 MCPでツールを定義する（defining-tools-with-mcp）](./01_source.md#l50-mcpでツールを定義するdefining-tools-with-mcp)
- 51 : [L51 サーバーインスペクター（the-server-inspector）](./01_source.md#l51-サーバーインスペクターthe-server-inspector)
- 52 : [L52 クライアントの実装（implementing-a-client）](./01_source.md#l52-クライアントの実装implementing-a-client)
- 53 : [L53 リソースを定義する（defining-resources）](./01_source.md#l53-リソースを定義するdefining-resources)
- 54 : [L54 リソースへのアクセス（accessing-resources）](./01_source.md#l54-リソースへのアクセスaccessing-resources)
- 55 : [L55 プロンプトの定義（defining-prompts）](./01_source.md#l55-プロンプトの定義defining-prompts)
- 56 : [L56 クライアント内のプロンプト（prompts-in-the-client）](./01_source.md#l56-クライアント内のプロンプトprompts-in-the-client)
- 57 : [L57 Anthropicのアプリ：Claude Codeとコンピューター操作（anthropic-apps）](./01_source.md#l57-anthropicのアプリclaude-codeとコンピューター操作anthropic-apps)
- 58 : [L58 Claude Codeのセットアップ（claude-code-setup）](./01_source.md#l58-claude-codeのセットアップclaude-code-setup)
- 59 : [L59 Claude Codeの実践（claude-code-in-action）](./01_source.md#l59-claude-codeの実践claude-code-in-action)
- 60 : [L60 Claude CodeへのMCPサーバーの追加（enhancements-with-mcp-servers）](./01_source.md#l60-claude-codeへのmcpサーバーの追加enhancements-with-mcp-servers)
- 61 : [L61 エージェントとワークフロー（agents-and-workflows）](./01_source.md#l61-エージェントとワークフローagents-and-workflows)
- 62 : [L62 並列化ワークフロー（parallelization-workflows）](./01_source.md#l62-並列化ワークフローparallelization-workflows)
- 63 : [L63 ワークフローの連鎖（chaining-workflows）](./01_source.md#l63-ワークフローの連鎖chaining-workflows)
- 64 : [L64 ルーティングワークフロー（routing-workflows）](./01_source.md#l64-ルーティングワークフローrouting-workflows)
- 65 : [L65 エージェントとツール（agents-and-tools）](./01_source.md#l65-エージェントとツールagents-and-tools)
- 66 : [L66 環境の検査（environment-inspection）](./01_source.md#l66-環境の検査environment-inspection)
- 67 : [L67 ワークフローとエージェントの比較（workflows-vs-agents）](./01_source.md#l67-ワークフローとエージェントの比較workflows-vs-agents)

-----
[toTop](#totoppage)
## 概要
Claude API でアプリケーションを作る開発者向けに、API の基本（リクエスト、会話の管理、システムプロンプト、ストリーミング）、プロンプトの評価とエンジニアリング、ツール使用、RAG、拡張思考・画像・PDF・引用・プロンプトキャッシュ、MCP、Claude Code、ワークフローとエージェントを 67 レッスンで扱うコースです。コードの例は Python です。

-----
[toTop](#totoppage)
## 生成AIの総括
### Claude API のアプリは、基本から始めて、測りながら足していく
- 横断分析：
  - 基本：API キーはサーバーに置き、会話の履歴はコードで管理し、システムプロンプトとストリーミングで体験を整える。
  - 評価：データセットとグレーダーで平均スコアを出し、プロンプトエンジニアリングの変更が効いたかを測る。
  - 拡張：ツール使用、RAG、画像・PDF、引用、キャッシュ、MCP は、必要が確かめられてから足す。
  - 構成：手順が決まっているならワークフロー、わからないならエージェントを選び、環境の結果を観察させる。
- 一言まとめ：基本の呼び出しから始め、評価で測りながら機能を足し、タスクの形で構成を選ぶ。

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
- [解説スライド](./docs/building-with-the-claude-api-explained-slides.html)
- [スライド原稿](./docs/building-with-the-claude-api-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
