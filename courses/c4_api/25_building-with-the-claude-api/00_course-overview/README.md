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
- 1 : L01 APIへのアクセス（accessing-the-api）
- 2 : L02 APIキーを取得する（getting-an-api-key）
- 3 : L03 リクエストを送信する（making-a-request）
- 4 : L04 マルチターン会話（multi-turn-conversations）
- 5 : L05 システムプロンプト（system-prompts）
- 6 : L06 Temperature（temperature）
- 7 : L07 レスポンスのストリーミング（response-streaming）
- 8 : L08 構造化データ（structured-data）
- 9 : L09 プロンプト評価（prompt-evaluation）
- 10 : L10 一般的な評価ワークフロー（a-typical-eval-workflow）
- 11 : L11 テストデータセットの生成（generating-test-datasets）
- 12 : L12 Evalの実行（running-the-eval）
- 13 : L13 モデルベースの採点（model-based-grading）
- 14 : L14 コードベースの採点（code-based-grading）
- 15 : L15 プロンプトエンジニアリング（prompt-engineering）
- 16 : L16 明確かつ直接的であること（being-clear-and-direct）
- 17 : L17 具体的に指示する（being-specific）
- 18 : L18 XMLタグで構造化する（structure-with-xml-tags）
- 19 : L19 例を示す（providing-examples）
- 20 : L20 ツール使用の紹介（introducing-tool-use）
- 21 : L21 プロジェクト概要（project-overview）
- 22 : L22 ツール関数（tool-functions）
- 23 : L23 ツールスキーマ（tool-schemas）
- 24 : L24 メッセージブロックの処理（handling-message-blocks）
- 25 : L25 ツール結果を送信する（sending-tool-results）
- 26 : L26 Multi-turn conversations with tools（multi-turn-conversations-with-tools）
- 27 : L27 複数ターンの実装（implementing-multiple-turns）
- 28 : L28 複数のツールを使う（using-multiple-tools）
- 29 : L29 細粒度ツール呼び出し（fine-grained-tool-calling）
- 30 : L30 テキスト編集ツール（the-text-edit-tool）
- 31 : L31 ウェブ検索ツール（the-web-search-tool）
- 32 : L32 Retrieval Augmented Generationの紹介（introducing-retrieval-augmented-generation）
- 33 : L33 テキストチャンキング戦略（text-chunking-strategies）
- 34 : L34 テキスト埋め込み（text-embeddings）
- 35 : L35 RAGの全体的な流れ（the-full-rag-flow）
- 36 : L36 RAGフローの実装（implementing-the-rag-flow）
- 37 : L37 BM25字句検索（bm25-lexical-search）
- 38 : L38 マルチインデックスRAGパイプライン（a-multi-index-rag-pipeline）
- 39 : L39 拡張思考（extended-thinking）
- 40 : L40 画像サポート（image-support）
- 41 : L41 PDFサポート（pdf-support）
- 42 : L42 引用（citations）
- 43 : L43 プロンプトキャッシュ（prompt-caching）
- 44 : L44 プロンプトキャッシュのルール（rules-of-prompt-caching）
- 45 : L45 プロンプトキャッシュの実践（prompt-caching-in-action）
- 46 : L46 コード実行とFiles API（code-execution-and-the-files-api）
- 47 : L47 MCPの紹介（introducing-mcp）
- 48 : L48 MCPクライアント（mcp-clients）
- 49 : L49 プロジェクトのセットアップ（project-setup）
- 50 : L50 MCPでツールを定義する（defining-tools-with-mcp）
- 51 : L51 サーバーインスペクター（the-server-inspector）
- 52 : L52 クライアントの実装（implementing-a-client）
- 53 : L53 リソースを定義する（defining-resources）
- 54 : L54 リソースへのアクセス（accessing-resources）
- 55 : L55 プロンプトの定義（defining-prompts）
- 56 : L56 クライアント内のプロンプト（prompts-in-the-client）
- 57 : L57 Anthropicのアプリ：Claude Codeとコンピューター操作（anthropic-apps）
- 58 : L58 Claude Codeのセットアップ（claude-code-setup）
- 59 : L59 Claude Codeの実践（claude-code-in-action）
- 60 : L60 Claude CodeへのMCPサーバーの追加（enhancements-with-mcp-servers）
- 61 : L61 エージェントとワークフロー（agents-and-workflows）
- 62 : L62 並列化ワークフロー（parallelization-workflows）
- 63 : L63 ワークフローの連鎖（chaining-workflows）
- 64 : L64 ルーティングワークフロー（routing-workflows）
- 65 : L65 エージェントとツール（agents-and-tools）
- 66 : L66 環境の検査（environment-inspection）
- 67 : L67 ワークフローとエージェントの比較（workflows-vs-agents）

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
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/building-with-the-claude-api)：入力 Markdown の複製（本文は変更していません）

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
