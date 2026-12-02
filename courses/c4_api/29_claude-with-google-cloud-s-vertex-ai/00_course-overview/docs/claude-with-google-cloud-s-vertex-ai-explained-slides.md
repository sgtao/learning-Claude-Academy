---
title: Google Cloud上のClaude
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# Google Cloud上のClaude
subtitle: 解説スライド（レッスン原本の連結 66 レッスン）
badges: [学習・ビジネス, 中級]
---
<!-- slide: points -->
## 基準との違いは、入り口にある
- **共通**：66 レッスンのうち 59 は、基準（Claude APIで構築する）と同じ題目
- **差分**：Vertex AI セットアップ、モデル出力の制御など 7 レッスン
- **入り口**：認証は Google Cloud、呼び出しは `AnthropicVertex`
point: 違いは、準備と呼び出しに集まっている
note: 出典は L01〜L03 と、基準との対応表
---
<!-- slide: points -->
## 呼び出す前に、準備を済ませる
- **有効化**：Model Garden で Anthropic のモデルを開き、Enable を押す
- **認証**：gcloud でログインし、プロジェクト ID と認証情報を設定する
- **呼び出し**：`anthropic[vertex]<1` と `claude-haiku-4-5@20251001`
point: クライアントのコードからは、直接呼ばない
note: 出典は L01（APIへのアクセス）・L02（Vertex AI セットアップ）・L03（リクエストを送る）
---
<!-- slide: points -->
## 出力は、測って直す
- **制御**：プリフィルとストップシーケンスで、中身だけを受け取る
- **評価**：データセットとグレーダーで、平均スコアを出す
- **手法**：明確な書き出し、具体的な指示、XML タグ、例の提示
point: プロンプトは、一つずつ直して同じデータで測る
note: 出典は L08〜L20
---
<!-- slide: points -->
## ツールは、まとめて使う
- **ループ**：stop_reason が tool_use でなくなるまで続ける
- **バッチ**：複数の呼び出しを、1 回のバッチツールにまとめる
- **構造化**：`tool_choice` で、ツールの使用を強制する
point: 失敗したときも、結果ブロックを返す
note: 出典は L25〜L31（独自は L30・L31）
---
<!-- slide: points -->
## 検索は、重ねて精度を上げる
- **埋め込み**：Vertex AI の `text-embedding-005` と Google GenAI SDK
- **融合**：セマンティック検索と BM25 を、RRF で順位として融合する
- **後処理**：リランキングとコンテキストリトリーバル（独自）
point: 精度を上げるほど、コストと時間が増える
note: 出典は L34〜L42（独自は L41・L42）
---
<!-- slide: points -->
## 機能は、必要を確かめて足す
- **拡張思考**：評価で基準に届かないときに検討する
- **画像と引用**：base64 で送り、引用で根拠を示す
- **キャッシュ**：ブレークポイントを足し、usage の数字で確かめる
point: 評価の結果を見てから、機能を足す
note: 出典は L43〜L48
---
<!-- slide: points -->
## MCP とエージェントで、構成を選ぶ
- **MCP**：ツール・リソース・プロンプトを、制御者で使い分ける（L59 は独自）
- **ワークフロー**：並列化・連鎖・ルーティングで、手順を決める
- **エージェント**：手順が読めないときだけ、ツールを渡して任せる
point: 可能な限り、ワークフローを先に選ぶ
note: 出典は L49〜L66
---
<!-- slide: sources -->
## 出典
- [Google Cloud上のClaude（コースのページ）](https://academy.claude.com/ja/courses/claude-with-google-cloud-s-vertex-ai) — 原本（取得日 2026-12-02）
