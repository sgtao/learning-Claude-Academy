---
title: Amazon BedrockでのClaude
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# Amazon BedrockでのClaude
subtitle: 解説スライド（レッスン原本の連結 65 レッスン）
badges: [学習・ビジネス, 入門]
---
<!-- slide: points -->
## 基準との違いは、接続の形
- **位置づけ**：基準（Claude APIで構築する）と同じ slug は 45 件、違いは 20 件
- **接続**：boto3 の Bedrock Runtime Client と `converse()`。AWS の認証情報が先に必要
- **推論プロファイル**：モデルがあるリージョンへ、自動でルーティングする
- **system**：text キーの辞書のリスト。会話途中の system ロールは使えない
point: 基準は Anthropic の SDK。Bedrock では呼び出しの形が変わる
note: 出典は L02・L03・L05。区分は slug の照合による
---
<!-- slide: points -->
## このコースだけの、出力とツール
- **出力の制御**：プリフィルと停止シーケンスを、独立したレッスンで扱う（L08）
- **バッチツール**：複数のツール呼び出しを、1 回にまとめる（L29）
- **構造化データ**：ツールと `toolChoice` で取り出す。汎用の `to_json` も使える（L30・L31）
- **テキストエディタ**：スキーマは組み込み、処理は自分で書く（L32）
point: ツールの形は、Bedrock の `toolSpec` と `toolUseId` に合わせる
note: 出典は L08・L23〜L32
---
<!-- slide: points -->
## RAG は、検索を重ねて精度を上げる
- **基本**：チャンク化、埋め込み、コサイン類似度で、関連するチャンクを探す
- **埋め込み**：Bedrock の `amazon.titan-embed-text-v2:0`（次元 1024）
- **ハイブリッド**：BM25 を並行して動かし、RRF でマージする
- **追加の工夫**：Claude による ID のリランキングと、コンテキスト取得（L40・L41）
point: リランキングは、精度が上がる代わりにレイテンシが増える
note: 出典は L33〜L41。L36 の 0.398 は、計算し直すと約 0.434
---
<!-- slide: points -->
## モデルの機能は、制限の数字が違う
- **拡張思考**：Haiku 4.5 は手動のバジェット。新しいモデルは適応的思考と `effort`
- **画像**：最大 20 枚、3.75MB、高さと幅 8000px まで
- **PDF と引用**：`document` で送り、`citations` を有効にする
- **キャッシュ**：`cachePoint` を置き、最小 4,096 トークン（Haiku 4.5）、有効期間は 5 分
point: 拡張思考は、評価で必要を確かめてから使う
note: 出典は L42〜L47。基準は画像が最大 600 枚、1 枚 10MB
---
<!-- slide: points -->
## MCP は、誰が制御するかで使い分ける
- **ツール**：Claude が呼ぶ。Claude の能力を広げる
- **リソース**：アプリのコードが取得する。UI にデータを取り込む
- **プロンプト**：ユーザーが選ぶ。定義済みのワークフローを渡す
- **Bedrock 向け**：MCP のツール定義を、Bedrock の形に直す（L53）
point: MCP の本体は基準と共通。違いは、Bedrock への変換
note: 出典は L48〜L58
---
<!-- slide: points -->
## Claude Code とエージェントは、低リスクから
- **並列化**：Git worktree で独立したワークスペースを与える（L61）
- **自動デバッグ**：GitHub Action が CloudWatch のログから、修正の PR を作る（L62）
- **コンピューター操作**：分離した環境で動かし、重要な結果は手動でも確かめる（L63・L64）
- **特性**：少数のツール、環境の把握、低リスクの仕事、厳密なテスト（L65）
point: 「まず観察し、それから行動する」が、共通のパターン
note: 出典は L59〜L65
---
<!-- slide: sources -->
## 出典
- [Amazon BedrockでのClaude（コースのページ）](https://academy.claude.com/ja/courses/claude-with-amazon-bedrock) — 原本（取得日 2026-12-02）
