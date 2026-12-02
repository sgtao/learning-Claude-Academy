---
title: 設定と複数ファイルスキル（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# 設定と複数ファイルスキル
subtitle: Agent Skills入門のレッスン 3。説明・事前承認・分割でスキルを強くする（取得日 2026-12-02）
badges: [レッスン, 製品を学ぶ]
---
<!-- slide: points -->
## フィールドは任意、推奨は description だけ
- **Claude Code**：すべてのフィールドは任意。推奨されるのは description のみ
- **始める 4 つ**：name、description、allowed-tools、model
- **アップロード時**：Claude.ai か Claude API では、name と description が必須
> description は、Claude がマッチングに使う最も重要なフィールド
---
<!-- slide: table -->
## 始める 4 つのフィールド
| フィールド | 役割 | 条件 |
|---|---|---|
| name | スキルを識別する。デフォルトはディレクトリ名 | 小文字・数字・ハイフンのみ、最大 64 文字 |
| description | いつ使うかを Claude に伝える | 最大 1,024 文字 |
| allowed-tools | 記載したツールを事前承認する | 任意 |
| model | スキルに使う Claude モデルを指定する | 任意 |
> アップロード時に必須なのは name と description
---
<!-- slide: points -->
## 良い説明は 2 つの質問に答える
- **何をするのか**：スキルは何をするのか
- **いつ使うのか**：Claude はいつそれを使うべきか
- **呼ばれないとき**：実際の言い回しに合うキーワードを追加する
> 説明は Claude が関連しているかの判断に使うので、言葉遣いが重要
---
<!-- slide: points -->
## allowed-tools はツールを事前承認する
- **効果**：記載したツールを、許可を求めずに使える
- **限定ではない**：他のツールも、通常の権限設定を通って使える
- **期間**：呼び出したターンの残り。次のメッセージで消える
- **Bash は要注意**：単独で書くとシェルコマンド全般を承認する。信頼できるスキルに限るか、パターンに絞る
> ツールを取り除きたいときは disallowed-tools を使う
---
<!-- slide: table -->
## ファイルを分けて、軽く保つ
| 場所 | 入れるもの |
|---|---|
| SKILL.md | 必須の指示。500 行未満が目安 |
| scripts/ | 実行可能なコード |
| references/ | 追加のドキュメント |
| assets/ | 画像、テンプレート、その他のデータファイル |
> スクリプトは内容を読み込まずに実行され、消費されるのは出力のトークンだけ
---
<!-- slide: summary -->
## まとめ
1. 説明には、何をするかと、いつ使うかを書く
2. allowed-tools は事前承認であり、ツールの限定ではない
3. SKILL.md は 500 行未満に保ち、詳細は別ファイルに分けて、スクリプトは実行する
---
<!-- slide: sources -->
## 出典と解説メモ
- [レッスンのページ（取得元）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/configuration-and-multi-file-skills) — 取得日 2026-12-02
- [解説メモ（README）](../README.md) — 要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 根拠の引用
