---
title: スキルのトラブルシューティング（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# スキルのトラブルシューティング
subtitle: Agent Skills入門のレッスン 6。動かないスキルを、原因の種類ごとに切り分ける（取得日 2026-12-02）
badges: [レッスン, 製品を学ぶ]
---
<!-- slide: points -->
## 問題は 4 つの分類に分かれる
- **トリガーされない**：期待したときに Claude が使ってくれない
- **読み込まれない**：スキルの一覧に出てこない
- **競合がある**：誤ったスキルが使われる、同じ名前のスキルに隠れる
- **実行時に失敗する**：読み込まれても、実行の途中で失敗する
> ほとんどの修正方法は、かなり単純
---
<!-- slide: points -->
## 最初の一手は、構造の検査
- **コマンド**：`claude plugin validate`
- **個人用スキル**：`claude plugin validate ~/.claude/skills`
- **プロジェクトスキル**：`claude plugin validate .claude/skills`
- **必要な版**：Claude Code v2.1.233 以降
> フロントマターが解析できない SKILL.md を、ほかの調査の前に見つけられる
---
<!-- slide: table -->
## 症状ごとの確かめ方
| 症状 | 確かめること | 直し方 |
|---|---|---|
| トリガーされない | 記述（description）と、実際の言い回し | トリガーフレーズを追加する |
| 読み込まれない | SKILL.md の置き場所とファイル名 | 名前付きディレクトリの中に置き、`claude --debug` で確認 |
| 誤ったスキルが使われる | 記述同士の似かたり | 記述を明確に区別する |
| 隠れてしまっている | 優先順位階層 | 必要なら名前を変更する |
> 原因は、ほぼ常に記述（description）にある
---
<!-- slide: points -->
## プラグインのスキルと実行時の失敗
- **プラグインのスキルが見えない**：`/plugin` で Installed と Errors を確認し、`/reload-plugins` を実行
- **構造**：スキルはプラグインのルートの `skills/` から読み込まれる（`.claude-plugin/` の中ではない）
- **依存関係**：外部パッケージはインストールが必要。記述に書いておく
- **権限とパス**：スクリプトに `chmod +x`。パス区切りは Windows でもスラッシュ
> 個人用スキルが無視されるときは、同じ名前のエンタープライズのスキルが優先されている可能性がある
---
<!-- slide: summary -->
## まとめ
1. 最初に `claude plugin validate` で構造の問題を除く
2. 症状を 4 つの分類に当てはめ、記述・置き場所・名前・権限の順に確かめる
3. 最良のスキルは実際の困りごとから生まれる。よく繰り返す指示から始める
---
<!-- slide: sources -->
## 出典と解説メモ
- [レッスンのページ（取得元）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/troubleshooting-skills) — 取得日 2026-12-02
- [解説メモ（README）](../README.md) — 要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 根拠の引用
