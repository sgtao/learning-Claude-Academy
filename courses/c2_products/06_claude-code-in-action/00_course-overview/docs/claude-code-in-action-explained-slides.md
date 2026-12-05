---
title: 実践Claude Code（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# 実践Claude Code
subtitle: 見ていない時間を、仕組みで埋める（取得日 2026-12-02）
badges: [コース, 製品を学ぶ]
---
<!-- slide: points -->
## このコースの地図：任せる範囲を広げる 9 レッスン
lead: 長時間・無人の実行を Claude Code に任せるための、操縦・指示・自動化・検証の手順
- **操作する（L01）**：先に計画を読み、実行中は /compact・Rewind・Goal・Loop・worktree で操縦する
- **設定する（L02〜L05）**：CLAUDE.md、検証スキル、権限モード、フックで、守らせたいことの置き場所を決める
- **自動化する（L06・L07）**：スケジュールタスク、ヘッドレス、GitHub Actions に繰り返しを任せる
- **検証して共有する（L08・L09）**：無人の結果は差分から確かめ、動く設定はプラグインにする
point: 任せる範囲を広げるほど、守らせる仕組みと確かめる手順を先に置く
note: モジュールの区切り（作業を操作する・Claudeを設定する・繰り返しの作業を自動化する・検証して共有する）は、Academy のカタログによる。コースの本文には無い。
---
<!-- slide: steps, layout: grid -->
badge: L01
## 長時間のセッションを、計画 → 操縦 → 自律で進める
lead: 習慣は 2 つ。始める前に作業の範囲を決めることと、実行中に操縦すること
```steps
style: cards
items:
  - icon: "🗺️"
    title: 計画
    desc: プランモードで調査し、計画を読む
  - icon: "🧭"
    title: 操縦
    desc: /compact に指示を添え、Rewind で戻る
  - icon: "🔁"
    title: 自律
    desc: Goal は完了条件まで、Loop は外部をポーリング
  - icon: "🌳"
    title: 並行
    desc: worktree で作業を分ける
    tone: outline
```
point: 計画は流し読みしない。コマンドの後に書いた内容が、要約に残るものを決める
---
<!-- slide: table -->
badge: L02・L03・L05
## 守らせたいことの置き場所は、強制の強さで決める
| 置き場所 | 性質 | 向く内容 |
|---|---|---|
| CLAUDE.md | ガイダンス。強制ではなく、長いほど従う可能性が下がる | 常に適用する慣習 |
| スキル | タスク別の手順。完了時に自動で発動する | 検証など、手順のあるもの |
| フック | 実際に実行されるコード | 飛ばせないルール |
point: 飛ばすことが許容できないルールは、従うかどうかに委ねず、フックにする
note: CLAUDE.md は Managed policy・User・Project・Local の 4 か所がすべて読み込まれる。import は整理のためで、読み込み量は減らない（L02）。
---
<!-- slide: table -->
badge: L04
## 権限モードは 6 つ。見張りの度合いに合わせて選ぶ
| モード | 切り替え・特徴 |
|---|---|
| Manual・Accept edits・Plan・Auto | shift-tab で切り替える |
| Auto | 別の分類器モデルが実行前にレビューする。見るのは意図で、正しさではない |
| Don't ask | 起動時に有効にする。承認する人がいない実行向け |
| Bypass permissions | 隔離されたコンテナか仮想マシンの中でだけ実行する |
point: Auto には、テストを実行する stop フックを足す
---
<!-- slide: points -->
badge: L05
## フック：イベント・マッチャー・コマンドで、必ず実行させる
lead: 設定は .claude/settings.json。いつ・何に・何をするか、の 3 部品
- **ブロック**：終了コード 2 でブロックする。終了コード 1 では通ってしまう
- **細かい応答**：PreToolUse では JSON の permissionDecision（allow・deny・ask）と updatedInput も使える
- **落とし穴**：失敗したフックは通常ブロックしない。実際にコマンドを実行させて確かめる
- **文脈の追加**：compact マッチャーつきの SessionStart で、圧縮後に情報を戻せる
point: フックが働いたことは、動かして確かめるまで信用しない
note: updatedInput は入力オブジェクト全体を置き換えるため、変更しないフィールドも含める必要がある。
---
<!-- slide: points -->
badge: L06・L07
## 繰り返しの作業は、スケジュールタスク・ヘッドレス・GitHub Actions へ
- **クラウドスケジュールタスク**：プロンプト・リポジトリ・コネクタ・トリガーをまとめ、Anthropic のインフラで実行する。リサーチプレビューで、最短 1 時間に 1 回
- **ヘッドレス**：-p で対話 UI なしに実行し、JSON スキーマで構造化出力を受け取る。--bare は CI の依存を減らし、Agent SDK は自分の製品に組み込む
- **使い分け**：PR のコメントにはコードレビュー、CI での作業には GitHub Action
- **制限**：--max-turns、--allowedTools、--permission-mode dontAsk で、各ジョブに必要なものだけを与える
point: まずは、クラウドスケジュールタスクから始める
note: コードレビューは Team または Enterprise プランが必要で、コメントを付けるだけ。判断と修正は人に委ねられる（L07）。
---
<!-- slide: points -->
badge: L08
## 無人の実行は、見ていなかった分だけ検証する
lead: きれいな説明文は、きれいなコードの証明にはならない
- **順序**：要約からでなく差分から。/code-review を実行し、次に git diff を自分で読む
- **ゲート**：テストを実行し、失敗でターンの終了を拒否する stop フックと、編集ごとに lint・型チェックをする post-tool-use フック
- **第二の意見**：作り方の記憶を持たない新しいセッションかサブエージェントに、変更をレビューさせる
point: 実行に与えた自由に比例して、検証を真剣にする
---
<!-- slide: points -->
badge: L09
## プラグイン：動く設定を、1 つにして共有する
- **中身**：Skills・サブエージェント・フック・MCP サーバー設定などを束ねた、1 つのインストール可能な単位
- **使う側**：/plugin install とマーケットプレイス。自分の権限でコードが動くので、先に詳細を読む。フックは自分のものと積み重なる
- **作る側**：.claude の要素をプラグインのフォルダへ移す。フックは hooks/hooks.json に置き、パスを CLAUDE_PLUGIN_ROOT の下にする
- **試す**：claude --plugin-dir で試す。マニフェストは任意で、必須は name だけ
point: 掲載されていることは、信頼できることと同じではない
---
<!-- slide: summary -->
## 任せる前に確かめる 4 つ
1. **範囲**：始める前にプランモードで計画を読み、作業の範囲を決める
2. **置き場所**：慣習は CLAUDE.md、手順はスキル、絶対のルールはフックに置く
3. **見張りの度合い**：権限モードを作業に合わせる。無人なら Don't ask か、Auto と stop フックの組み合わせにする
4. **検証**：終わったら差分から読み、テストをフックでゲートにして、第二のレビュアーに見せる
---
<!-- slide: sources -->
## 出典と解説メモ
- [コースのページ（取得元）](https://academy.claude.com/ja/courses/claude-code-in-action) — 取得日 2026-12-02
- [表紙（README）](../README.md) — 9 レッスンの要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 各レッスンの根拠の引用
- [Q&A](../11_question_and_answer.md) — 内容の確認のための質問と回答
