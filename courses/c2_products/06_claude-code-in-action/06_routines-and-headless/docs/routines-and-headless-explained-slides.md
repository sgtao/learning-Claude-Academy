---
title: スケジュールタスクとヘッドレス（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# スケジュールタスクとヘッドレス
subtitle: 実践Claude Code のレッスン 6。繰り返し作業を手動で起動しないための方法（取得日 2026-12-02）
badges: [レッスン, 製品を学ぶ]
---
<!-- slide: points -->
## クラウドスケジュールタスク
- **ひとまとめ**：プロンプト、対象のリポジトリ、必要なコネクタを、トリガーのたびにクラウドで実行する
- **インフラ**：Anthropic のもの。自分のマシンを起動しておく必要はなく、ワークフローファイルも不要
- **トリガー**：cron（毎朝 9 時など）、API エンドポイントへの HTTP POST、GitHub のイベント
- **作り方**：claude.ai/code/routines か、Claude Code の /schedule コマンド
> 以前は routines と呼ばれていた
---
<!-- slide: points -->
## 頼る前の 3 つの制限
- **リサーチプレビュー**：動作や制限は今後も変わり続ける
- **最短でも 1 時間に 1 回**：それより高頻度なら、適したツールではない
- **ブランチ**：デフォルトブランチの新しいクローンから開始し、別の指定がなければ claude/ ブランチにプッシュする
> プッシュできるブランチは、GitHub のブランチ保護ルールやルールセットで制御する
---
<!-- slide: points -->
## ヘッドレスモード（-p）
- **ワンショット**：対話型 UI なしで実行する。標準入力を読み、標準出力に書くのでパイプできる
- **コンテキスト**：-p 単体では、フック、Skills、プラグイン、MCP サーバー、CLAUDE.md も読み込む
- **構造化出力**：JSON スキーマと JSON 出力で、structured_output を jq で取り出す
- **再開**：JSON 出力のセッション ID を --resume に渡し、計画と実行を分ける
---
<!-- slide: points -->
## --bare と Agent SDK
- **--bare**：フック、Skills、プラグイン、MCP サーバー、CLAUDE.md の自動検出をスキップする
- **API キー**：サブスクリプションのログインを使わないので、先に ANTHROPIC_API_KEY を設定する
- **Agent SDK**：TypeScript か Python のアプリに Claude Code を組み込み、query 関数で呼ぶ
> CLI と同じエンジンを、自分の製品の内部から呼び出す
---
<!-- slide: points -->
## どれを選ぶか
- **クラウドスケジュールタスク**：繰り返し作業のデフォルトの選択肢
- **-p**：ジョブが自分のパイプラインを必要とするとき
- **--bare**：CI の各マシンのセットアップへの依存を減らしたいとき
- **Agent SDK**：その作業が自分の製品の内部に属するとき
> 本文の冒頭は「2 つの方法」だが、判断ガイドは 4 項目（後半の 3 つはヘッドレス側と読める【推測】）
---
<!-- slide: summary -->
## まとめ
1. まずクラウドスケジュールタスクから始める
2. 制限を先に確かめる：リサーチプレビュー、最短 1 時間に 1 回
3. 追加の制御が必要なときだけ、-p、--bare、Agent SDK へ下る
---
<!-- slide: sources -->
## 出典と解説メモ
- [レッスンのページ（取得元）](https://academy.claude.com/ja/courses/claude-code-in-action/routines-and-headless) — 取得日 2026-12-02
- [解説メモ（README）](../README.md) — 要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 根拠の引用
