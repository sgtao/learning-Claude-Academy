---
title: サブエージェントを作成する（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# サブエージェントを作成する
subtitle: サブエージェント入門のレッスン 2。Claude に書いてもらい、使われるタイミングを決める（取得日 2026-12-02）
badges: [レッスン, 製品を学ぶ]
---
<!-- slide: points -->
## 作り方は、Claude に頼むのが簡単
- **サブエージェント**：コードレビュー、テストの作成など、特定のタスクに特化する
- **定義**：YAML フロントマターを含む Markdown ファイル
- **いちばん簡単な作り方**：作りたいサブエージェントと保存先を説明して、Claude に書いてもらう
- **ウィザード**：`/agents` ウィザードは Claude Code v2.1.198 で削除。ファイルとフィールドは変わらない
> スコープ、ツール、モデル、色の選択を、依頼に含める
---
<!-- slide: points -->
## 4 つの選択
- **スコープ**：`.claude/agents/` はプロジェクトレベル、`~/.claude/agents/` はユーザーレベル
- **ツール**：実際に必要なものだけ。コードレビュアーは編集ツールがおそらく不要
- **モデル**：Haiku は高速・軽量、Sonnet はバランス、Opus は複雑な分析、Inherit はメインと同じ
- **色**：UI に表示され、複数同時に動かすときに役立つ
> 保存先は、通常 `.claude/agents/your-agent-name.md`
---
<!-- slide: table -->
## ファイルのフィールド
| フィールド | 役割 |
|---|---|
| name | 一意の識別子。依頼や `@agent-` のメッセージで参照 |
| description | Claude が使うタイミングを制御する |
| tools | アクセスできるツール。いつでも編集できる |
| model | エイリアス、完全なモデル ID、inherit |
| color | UI の色 |
> フロントマターの下の本体が、システムプロンプト
---
<!-- slide: points -->
## 使われるタイミングを決める
- **proactively**：description に含めると、明示の依頼がなくても委任される
- **会話例**：具体的な例を足すほど、Claude が上手く判断する
- **インデント**：改行は `\n` か `description: |`。タブではなくスペース
- **試す**：コードを変えてレビューを頼む。agents フォルダが無かったなら再起動
> 使われないときは、description を見直す
---
<!-- slide: summary -->
## まとめ
1. Claude に頼んで作り、スコープ・ツール・モデル・色を決める
2. 本体に、探すものと出力の形を具体的に書く
3. description で使われ方を決め、試して直す
---
<!-- slide: sources -->
## 出典と解説メモ
- [レッスンのページ（取得元）](https://academy.claude.com/ja/courses/introduction-to-subagents/creating-a-subagent) — 取得日 2026-12-02
- [解説メモ（README）](../README.md) — 要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 根拠の引用
