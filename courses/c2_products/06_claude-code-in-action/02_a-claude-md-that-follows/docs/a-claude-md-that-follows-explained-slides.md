---
title: Claudeが実際に従うCLAUDE.mdの書き方（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# Claudeが実際に従うCLAUDE.mdの書き方
subtitle: 実践Claude Code のレッスン 2。引き締めるほど従われる、という考え方（取得日 2026-12-02）
badges: [レッスン, 製品を学ぶ]
---
<!-- slide: points -->
## なぜ CLAUDE.md は無視されるのか
- **肥大化**：問題のたびにルールを足し、巨大な 1 つのファイルになる
- **ガイダンス**：CLAUDE.md は強制される設定ではない
- **競合**：すべての行が、注意を引くために他のすべての行と競合する
- **結論**：目標は、すべてを書くことではなく、ファイルを引き締めること
> ファイルの仕組み上そうなる。Claude のバグではない
---
<!-- slide: points -->
## どこに書くか
- **絶対的なルール**：pre-tool-use フックに置く。行動の前に実行され、実際にブロックできる
- **柔らかい慣習**：CLAUDE.md に置く
- **置き場所は 4 か所**：Managed policy、User、Project、Local。起動時にすべて読み込まれる
- **import**：整理のため。読み込み量は減らない
---
<!-- slide: points -->
## ルールの書き方
- **具体的に**：守られたかを、結果から確認できる形にする
- **代わりを示す**：禁止だけでなく、代わりに何をするかも書く
- **平易に**：IMPORTANT や YOU MUST を重ねない。過剰適用が増える
- **曲げられないなら**：フックにする。見落とされるなら、ファイルを短くする
---
<!-- slide: points -->
## 育て方
- **完成しない**：編集され続ける生きたコードのように扱う
- **バグレポート**：Claude が間違えたら、CLAUDE.md に対するバグレポートとして扱う
- **頼める**：Claude に、それを CLAUDE.md に追加して、と頼める
- **削る**：ある行を正当化できないなら、削除する
---
<!-- slide: summary -->
## まとめ
1. CLAUDE.md は強制ではなくガイダンス。引き締めるほど従われる
2. 絶対的なルールはフック、慣習は CLAUDE.md。import は整理用
3. 具体的に、代わりを示し、平易に書き、間違いのたびに改訂する
---
<!-- slide: sources -->
## 出典と解説メモ
- [レッスンのページ（取得元）](https://academy.claude.com/ja/courses/claude-code-in-action/a-claude-md-that-follows) — 取得日 2026-12-02
- [解説メモ（README）](../README.md) — 要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 根拠の引用
