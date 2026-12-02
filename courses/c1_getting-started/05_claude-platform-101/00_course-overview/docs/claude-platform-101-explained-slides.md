---
title: Claude Platform 101（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# Claude Platform 101
subtitle: API からエージェントまで、Claude を製品に組み込む（取得日 2026-12-02）
badges: [コース, API で構築する]
---
<!-- slide: points -->
## このコースで学ぶこと
- **三つの層**：プリミティブ、インフラストラクチャ、コントロール
- **基本**：messages.create、モデルの選び方、エージェントループ
- **拡張**：ツール、思考、組み込みツール、Skills、MCP、コンテキスト
- **任せ方**：Managed Agents と、Claude Code での構築
> コード例のモデル名や料金は版で変わる。実行前に公式の一覧で確かめる
---
<!-- slide: points -->
## L01・L02 はじめの一歩
- **構成**：REST API、SDK、CLI、コンソール
- **最初の呼び出し**：model、max_tokens、messages を渡す
- **応答**：content はブロックの配列
---
<!-- slide: points -->
## L03 モデルの選び方
- **四つのティア**：Fable、Opus、Sonnet、Haiku
- **進め方**：評価を作り、Haiku から試し、足りなければ上げる
- **測る**：response.usage で入力と出力のトークン数を見る
---
<!-- slide: points -->
## L04・L05 エージェントループとツール
- **ループ**：stop_reason が tool_use の間、ツールを実行して結果を返す
- **ツール**：利用者のコードが実行する。description が判断の手がかり
- **省く**：ツールランナーが、ループとスキーマの手書きを減らす
---
<!-- slide: points -->
## L06・L07 思考と組み込みツール
- **思考**：難しい問題に使う。effort で深さを決める
- **サーバーツール**：ウェブ検索やコード実行を、Anthropic が実行する
- **確かめる**：検索で得た内容も、真実とは限らない
---
<!-- slide: points -->
## L08・L09 Skills と MCP
- **Skills**：自分の手順を、SKILL.md のフォルダにまとめる
- **MCP**：サービス提供者が保守する統合に接続する
- **使い分け**：自分のデータはツール、手順は Skills、外部は MCP
---
<!-- slide: points -->
## L10 コンテキスト管理
- **中身**：システムプロンプト、履歴、ツール定義と結果など
- **四つのパターン**：ジャストインタイム、圧縮、キャッシング、メモリ
> ウィンドウが満杯になると、リクエストは失敗する
---
<!-- slide: points -->
## L11・L12 Managed Agents
- **仕組み**：エージェントループを Anthropic のインフラで実行する
- **四つの基本**：Agent、Environment、Session、Events
- **確認**：ルーブリックと独立したグレーダーで完了を判定する
---
<!-- slide: sources -->
## 出典と解説メモ
- [コースのページ（取得元）](https://academy.claude.com/ja/courses/claude-platform-101) — 取得日 2026-12-02
- [解説メモ（README）](../README.md) — 13 レッスンの要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 各レッスンの根拠の引用
