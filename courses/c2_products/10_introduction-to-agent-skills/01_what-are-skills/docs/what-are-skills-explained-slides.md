---
title: Skillsとは？（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# Skillsとは？
subtitle: Agent Skills入門のレッスン 1。繰り返す説明を、必要なときだけ読み込まれる指示にする（取得日 2026-12-02）
badges: [レッスン, 製品を学ぶ]
---
<!-- slide: points -->
## Skill は、一度書く指示
- **定義**：Claude に何かのやり方を一度教える Markdown ファイル
- **自動で適用**：一度書けば、Claude が関連する場面でその知識を適用する
- **書き方**：各 Skill は `SKILL.md` に書き、フロントマターに名前と説明を持つ。その下に実際の指示を書く
> PR のレビューやコミットメッセージのたびに、指示を繰り返さずに済む
---
<!-- slide: points -->
## Claude は、説明で Skill を選ぶ
- **比較**：リクエストを、利用可能なすべての Skill の説明と比べる
- **有効化**：一致するものを有効化する
- **見える**：一致すると、ターミナルに読み込みが表示される
- **説明が鍵**：説明は、Claude がその Skill を使うかどうかを判断する方法
> 説明は、どんな場面で使うかが分かる文にする【補足】
---
<!-- slide: table -->
## 置き場所は 2 つ
| 種類 | 置き場所 | 届く範囲 |
|---|---|---|
| 個人用 Skill | `~/.claude/skills`（ホームディレクトリ） | 自分のすべてのプロジェクト |
| プロジェクト Skill | リポジトリの `.claude/skills` | リポジトリをクローンした人 |
> プロジェクト Skill は、コードと共にバージョン管理にコミットされ、チーム全体で共有される。Windows の個人用は `C:/Users/<your-user>/.claude/skills`
---
<!-- slide: table -->
## CLAUDE.md・Skills・スラッシュコマンド
| 方法 | いつ読み込まれるか | 例 |
|---|---|---|
| CLAUDE.md | すべての会話 | TypeScript の strict モードを常に使う |
| Skills | リクエストに一致したとき（最初は名前と説明のみ） | PR レビューのチェックリスト |
| スラッシュコマンド | 自分で入力したとき | カスタムコマンドは Skills に統合された |
> Claude が自分で Skill を実行しないようにするには、フロントマターに `disable-model-invocation: true` を追加する
---
<!-- slide: points -->
## Skill にするもの
- **向く用途**：コードレビューの標準、コミットメッセージのフォーマット、組織のブランドガイドライン
- **ほかにも**：特定の種類のドキュメント用のテンプレート、特定のフレームワーク用のデバッグチェックリスト
- **経験則**：同じことを繰り返し Claude に説明していたら、それは書かれるのを待っている Skill
> 次のレッスンで、最初の Skill をゼロから作る
---
<!-- slide: summary -->
## まとめ
1. Skill は、一度書けば関連する場面で適用される Markdown ファイル
2. Claude は説明で選ぶ。個人用は自分の全プロジェクトに、プロジェクト用はクローンした人に届く
3. 常に必要なことは CLAUDE.md、特定のタスクの専門知識は Skills
---
<!-- slide: sources -->
## 出典と解説メモ
- [レッスンのページ（取得元）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/what-are-skills) — 取得日 2026-12-02
- [解説メモ（README）](../README.md) — 要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 根拠の引用
