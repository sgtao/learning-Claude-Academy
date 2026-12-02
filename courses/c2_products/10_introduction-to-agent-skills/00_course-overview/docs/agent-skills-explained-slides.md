---
title: Agent Skills 入門（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# Agent Skills 入門
subtitle: Claude Code の Skills を、6 レッスンで理解する（取得日 2026-12-02）
badges: [コース, 製品を学ぶ]
---
<!-- slide: points -->
## このコースで学ぶこと
- **仕組み**：説明で一致したときに、SKILL.md が読み込まれる
- **作り方**：SKILL.md に名前と説明を書き、複数ファイルに分ける
- **比較**：CLAUDE.md・サブエージェント・フック・MCP との使い分け
- **共有と直し方**：リポジトリ・プラグイン・エンタープライズ、トラブルの確認
> 本文の記載は取得時点のもの。操作は Claude Code の版で変わることがある
---
<!-- slide: points -->
## L01・L02 Skills の基本
- **置き場所**：個人用は ~/.claude/skills、プロジェクト用は .claude/skills
- **読み込み**：起動時は名前と説明だけ。一致したら SKILL.md 全体を読む
- **競合の優先順位**：Enterprise → Personal → Project
> 本文は、変更が現在のセッションに反映されると書いている
---
<!-- slide: points -->
## L03 設定と複数ファイルスキル
- **任意の項目**：description が推奨。allowed-tools と model は特に有用
- **長さ**：SKILL.md は 500 行未満に保つ
- **分割**：詳しい内容は参照ファイルに分け、必要なときだけ読ませる
---
<!-- slide: points -->
## L04 他の機能との比較
- **CLAUDE.md**：すべての会話に読み込まれる常時の標準
- **Skills**：必要なときだけ読み込まれる、タスク固有の知識
- **サブエージェント**：別の実行コンテキストで作業し、結果を返す
- **フック**：イベントに応じて発火する。**MCP**：外部ツールとの連携
---
<!-- slide: points -->
## L05 スキルを共有する
- **リポジトリ**：.claude/skills をコミットすれば、クローンした人が使える
- **プラグイン**：マーケットプレイスを通じて配布する
- **エンタープライズ**：必須の基準を組織全体に展開する
> サブエージェントは、呼び出し済みのスキルを見られない。skills フィールドで渡す
---
<!-- slide: points -->
## L06 トラブルの直し方
- **最初の確認**：claude plugin validate（Claude Code v2.1.233 以降）
- **呼ばれない**：説明に、実際の言い回しを足す
- **読まれない**：SKILL.md の場所と名前を確かめる
- **実行で失敗**：依存関係・権限（chmod +x）・パスを確かめる
---
<!-- slide: summary -->
## 6 レッスンの流れ
1. Skills とは：説明で読み込まれる指示のフォルダ
2. 最初のスキル：SKILL.md の書き方と競合
3. 設定と分割：任意の項目、500 行未満、参照ファイル
4. 他の機能との比較：役割で組み合わせる
5. 共有：3 つの配布方法
6. トラブル：validate から順に確かめる
---
<!-- slide: sources -->
## 出典と解説メモ
- [コースのページ（取得元）](https://academy.claude.com/ja/courses/introduction-to-agent-skills) — 取得日 2026-12-02
- [解説メモ（README）](../README.md) — 6 レッスンの要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 各レッスンの根拠の引用
