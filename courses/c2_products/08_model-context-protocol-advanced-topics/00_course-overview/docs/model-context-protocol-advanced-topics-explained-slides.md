---
title: MCP 上級トピック（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# MCP 上級トピック
subtitle: サンプリング・通知・Roots・トランスポート（取得日 2026-12-02）
badges: [コース, 製品を学ぶ]
---
<!-- slide: points -->
## このコースで学ぶこと
- **サンプリング**：クライアントを通じて Claude を使う
- **通知と Roots**：進捗・ログの表示と、ファイルの範囲
- **トランスポート**：STDIO と StreamableHTTP の仕組みと制限
- **状態の管理**：stateless_http と json_response の代償
> ウォークスルー 3 件（L02・L04・L06）は本文が短く、内容は確かめていない
---
<!-- slide: points -->
## L01 サンプリング
- **仕組み**：サーバーがクライアントに Claude での生成を依頼する
- **利点**：サーバーは APIキーも言語モデルとの統合も要らない
- **注意**：クライアントのコールバックは、すべてのリクエストを受け入れる
---
<!-- slide: points -->
## L03 ログと進捗通知
- **通知**：ツールの中で info と report_progress を送る
- **受け取り**：クライアントの logging_callback と progress_callback
- **表示**：CLI はターミナル、Web は SSE、デスクトップは進捗バー
---
<!-- slide: points -->
## L05 Roots
- **役割**：見てよいファイルとフォルダの範囲を伝える
- **流れ**：list_roots で範囲を確かめ、フルパスでツールを呼ぶ
> SDK は範囲を自動では強制しない。is_path_allowed() のような確認を自分で書く
---
<!-- slide: points -->
## L07 JSON メッセージと双方向
- **種類**：リクエストと結果、応答の要らない通知
- **向き**：MCP は双方向。どちらの側からも通信を始められる
---
<!-- slide: points -->
## L08・L09 トランスポート
- **STDIO**：標準入出力。同じマシンでのみ動く。開発に向く
- **StreamableHTTP**：リモートに接続する。サーバーからの要求が難しい
- **代償**：HTTP の制限を回避する設定は、進捗やサンプリングを失わせる
---
<!-- slide: points -->
## L10・L11 状態と水平スケーリング
- **セッション ID**：初期化で返り、以降のリクエストに含める
- **stateless_http**：初期化が要らないが、サンプリングや進捗が使えない
- **json_response**：ストリーミングを止め、最終の結果だけを返す
---
<!-- slide: sources -->
## 出典と解説メモ
- [コースのページ（取得元）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics) — 取得日 2026-12-02
- [解説メモ（README）](../README.md) — 11 レッスンの要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 各レッスンの根拠の引用
