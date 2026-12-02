---
title: 最初のスキルを作成する（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# 最初のスキルを作成する
subtitle: Agent Skills入門のレッスン 2。個人用の PR 説明文スキルを作る（取得日 2026-12-02）
badges: [レッスン, 製品を学ぶ]
---
<!-- slide: points -->
## スキルは、SKILL.md を含むディレクトリ
- **構造**：フロントマターに名前と説明、その下に指示を書く
- **name**：スキルを識別する。ディレクトリ名と一致させる
- **description**：Claude にいつ使うべきかを伝える。マッチングの基準になる
- **例**：個人用の pr-description。ホームディレクトリの ~/.claude/skills に置き、すべてのプロジェクトで使える
> 2 つ目のダッシュの組以降が、有効化されたときに Claude が従う指示
---
<!-- slide: points -->
## 作って試す流れ
- **作る**：skills フォルダの中にスキル用のディレクトリを作り、SKILL.md を書く
- **確かめる**：利用可能なスキルの一覧に出ることを見る。出ないときは /reload-skills
- **試す**：ブランチ上で変更をコミットし、「自分の変更についてPR説明文を書いて」と依頼する
- **注意**：git diff はコミット済みの作業しか見ない。デフォルトブランチが main でなければ、コマンドを更新する
> Claude Code はスキルディレクトリを監視しているので、再起動は要らない
---
<!-- slide: points -->
## Claude は、どうスキルを見つけるか
- **起動時**：複数の場所をスキャンし、読み込むのは名前と説明のみ
- **リクエスト時**：メッセージを、利用可能なすべてのスキルの説明と比較する
- **マッチしたら**：完全な SKILL.md を読み込み、その指示に従う
- **確認**：名前・説明・指示だけのスキルは、確認なしで読み込まれる。ツールの事前承認やフックがあると、先に承認を求めることがある
> 廃止された承認ステップは、Claude Code v2.1.19 の画像で示されている
---
<!-- slide: table -->
## 名前が競合したときの優先順位
| 順位 | 種類 | 場所・内容 |
|---|---|---|
| 1 | Enterprise | 管理された設定。最も優先度が高い |
| 2 | Personal | ホームディレクトリの ~/.claude/skills |
| 3 | Project | リポジトリ内の .claude/skills |
> プラグインのスキルは順序の外。/plugin-name:skill-name の名前空間で、同じ名前でも両方読み込まれる
---
<!-- slide: points -->
## 更新・削除と、名前の付け方
- **更新**：SKILL.md を編集する
- **削除**：そのディレクトリを削除する
- **反映**：現在のセッション内で反映される。~/.claude/skills が新しく作られたときは、変更のたびに /reload-skills
- **名前**：review ではなく、frontend-review や backend-review のように分かりやすく
> 高度な設定（allowed-tools、段階的開示、マルチファイル構成）は次のレッスン
---
<!-- slide: summary -->
## まとめ
1. スキルは名前と説明で見つけられ、マッチしたときだけ指示が読み込まれる
2. 名前の競合は Enterprise → Personal → Project の順で決まる
3. 更新は編集、削除はディレクトリの削除。再起動は要らない
---
<!-- slide: sources -->
## 出典と解説メモ
- [レッスンのページ（取得元）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/creating-your-first-skill) — 取得日 2026-12-02
- [解説メモ（README）](../README.md) — 要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 根拠の引用
