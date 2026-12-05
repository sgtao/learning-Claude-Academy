---
title: Agent Skills入門（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# Agent Skills入門
subtitle: SKILL.md で、Claude Code にタスクの進め方を教える（取得日 2026-12-02）
badges: [コース, 製品を学ぶ]
---
<!-- slide: points -->
## Skills とは：タスクの進め方を、フォルダで教える
lead: 全 6 レッスン（本文あり）。個人用の PR 説明文スキルを作りながら学ぶ
- **中身**：フロントマターに名前と説明を持つ SKILL.md を含む、指示のフォルダ
- **使われ方**：Claude は起動時に名前と説明だけを読み、依頼が説明に一致したときに SKILL.md の全体を読み込む
- **置き場所**：個人用は ~/.claude/skills、プロジェクト用はリポジトリの .claude/skills
- **目安**：同じことを繰り返し Claude に説明していたら、それがスキルの候補
point: 説明が、使うかどうかの判断の手がかり
note: コースのモジュールはカタログ上「レッスン」の 1 つだけ。最後の 1 件（バッジ）は本文がない。
---
<!-- slide: steps, layout: grid -->
badge: L02
## 最初のスキル pr-description を作る
lead: ディレクトリ名はスキル名と一致させる。更新は SKILL.md の編集、削除はディレクトリの削除で、再起動は要らない
```steps
style: cards
items:
  - icon: "📁"
    title: ディレクトリ
    desc: mkdir で pr-description を作る
  - icon: "📝"
    title: SKILL.md
    desc: フロントマターの name と description を書く
  - icon: "📋"
    title: 指示
    desc: 2 つ目のダッシュの組以降が、有効化時に従う内容
  - icon: "✅"
    title: 試す
    desc: ブランチで変更をコミットしてから、依頼が説明に一致すれば読み込まれるかを確かめる
    tone: outline
```
point: 名前が競合したときの優先順位は、Enterprise、Personal、Project の順
note: プラグインのスキルは「/プラグイン名:スキル名」と名前空間化されるため、この順序の外にある。
---
<!-- slide: points -->
badge: L03
## フロントマターと、複数ファイルのスキル
- **推奨は description のみ**：すべて任意。最初の 4 つは name、description、allowed-tools、model
- **良い説明**：「何をするか」と「いつ使うべきか」に答える。トリガーされないときは、実際の依頼の言い回しに合うキーワードを足す
- **allowed-tools**：リストしたツールを事前承認する。許可は、呼び出したターンの残りの間だけ有効
- **プログレッシブディスクロージャー**：必須の指示は SKILL.md に残し、詳細は scripts・references・assets に分ける。SKILL.md は 500 行未満が目安
point: スクリプトは、内容をコンテキストに読み込まずに実行できる
note: Claude.ai や Claude API にアップロードするときは、name（小文字・数字・ハイフンのみ、最大 64 文字）と description（最大 1,024 文字）が必須。
---
<!-- slide: table -->
badge: L04
## Skills と、ほかの機能の違い
| 機能 | 読み込まれ方・動き方 | 向く内容 |
|---|---|---|
| CLAUDE.md | 常にすべての会話に読み込まれる | 常時適用するプロジェクト標準 |
| Skills | 必要に応じて読み込まれる（リクエスト駆動） | タスク固有の専門知識 |
| サブエージェント | 別のコンテキストで独立して作業し、結果を返す | 切り離したい作業 |
| フック | イベント駆動（ファイル保存やツール呼び出しで発火） | ファイル保存のたびの処理、ツール呼び出し前の検証、自動化された副作用 |
| MCP サーバー | 外部ツールと連携機能を提供する | Skills とは別のカテゴリ |
point: 組み合わせて使い、すべてを Skills に押し込まない
---
<!-- slide: points -->
badge: L05
## スキルを共有する 3 つの方法
- **リポジトリ**：.claude/skills をコミットし、クローンした人と共有する
- **プラグイン**：マーケットプレイスで配布する
- **管理対象設定**：エンタープライズ向けで、最も高い優先度。strictKnownMarketplaces で追加できるマーケットプレイスを制限できる
- **サブエージェントとの関係**：サブエージェントは、すでに呼び出されているスキルを見られない。カスタムサブエージェントは、skills フィールドに列挙したスキルを起動時に事前読み込みする
point: tools リストを指定するときは、Skill を含めると、一覧にないスキルも呼び出せる
---
<!-- slide: steps, layout: grid -->
badge: L06
## 動かないときは、最初に validate、その後は症状別
lead: 問題は、トリガーされない・読み込まれない・競合がある・実行時に失敗する、のいずれか。最初に claude plugin validate でフロントマターを調べる
```steps
style: cards
items:
  - icon: "🗣️"
    title: トリガーされない
    desc: description を改善し、実際の依頼の言い回しに合うトリガーフレーズを足す
  - icon: "📂"
    title: 読み込まれない
    desc: パス、ファイル名、YAML 構文を確かめる。claude --debug で読み込みエラーを見る
  - icon: "🙈"
    title: 隠れている
    desc: 優先順位の階層を確かめ、必要なら名前を変える
  - icon: "🔌"
    title: プラグインのスキルが見えない
    desc: /plugin でエラーを確かめ、/reload-plugins を実行する
  - icon: "🐞"
    title: 実行時に失敗する
    desc: 依存関係、chmod +x、パス区切り文字を確かめる
    tone: outline
```
point: 検証には Claude Code v2.1.233 以降が必要
note: 誤ったスキルが使われるときは、description 同士をもっと明確に区別する。
---
<!-- slide: summary -->
## 作る前に確かめる 4 つ
1. **候補**：同じことを繰り返し Claude に説明していないか
2. **説明**：「何をするか」と「いつ使うか」が description に書いてあるか
3. **置き場所**：常時の標準は CLAUDE.md、タスク固有の知識は Skills、保存のたびの処理や呼び出し前の検証はフックか
4. **共有**：リポジトリ・プラグイン・管理対象設定のどれで配るか
---
<!-- slide: sources -->
## 出典と解説メモ
- [コースのページ（取得元）](https://academy.claude.com/ja/courses/introduction-to-agent-skills) — 取得日 2026-12-02
- [表紙（README）](../README.md) — 6 レッスンの要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 各レッスンの根拠の引用
- [Q&A](../11_question_and_answer.md) — 内容の確認のための質問と回答
