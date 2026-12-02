---
title: GitHub Actionsとコードレビュー（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# GitHub Actionsと<br>コードレビュー
subtitle: 実践Claude Code のレッスン 7。プルリクエストで Claude に任せる 2 つの方法（取得日 2026-12-02）
badges: [レッスン, 製品を学ぶ]
---
<!-- slide: table -->
## 2 つの方法の使い分け
| | コードレビュー | GitHub Action |
|---|---|---|
| 何をするか | プルリクエストに所見を投稿する | ワークフローを書けばどんなジョブでも実行する |
| 誰が設定するか | Claude 組織の Owner | リポジトリの管理者 |
| 必要なもの | Team または Enterprise プラン | API キーなどのサインイン手段 |
| 保守するもの | なし | ワークフローファイル |

point: 所見がほしければコードレビュー、CI で作業をさせたいなら GitHub Action
---
<!-- slide: points -->
## コードレビュー：付箋を貼る査読者
- **設定**：Owner が一度だけ。Anthropic のインフラ上で動くので、構築やホスティングは要らない
- **タイミング**：初期はプッシュのたび。PR が開かれたとき 1 回、または @claude review のコメントのときだけにも変えられる
- **出力**：深刻度・説明・修正案つきのインラインコメント。承認もブロックも、修正のプッシュもしない
- **判断**：マージはブランチルールが決める。自分のターミナルでは /code-review
> 初期のプッシュのたびのレビューは、回数もコストも最も多い
---
<!-- slide: points -->
## GitHub Action：prompt が実行のきっかけを決める
- **導入**：Claude Code で /install-github-app。リポジトリの管理者権限が要る
- **prompt なし**：@claude のメンションを待つ。例は claude.yml（すでにあれば 2 つ目は追加しない）
- **prompt あり**：イベントが起きるとすぐ実行。例は毎日 UTC 9:00 のレポート
- **結果**：スケジュール実行はコメントを投稿しない。Actions タブの実行ログで確認する
> 本文の例のうち、レポートはチェックアウトが無いので、prompt にリポジトリ名を書く
---
<!-- slide: points -->
## 無人ジョブには必要なものだけを与える
- **--max-turns**：エージェントループの上限。超えた実行は失敗する。小さな変更でも 5 ターンを超えることがある
- **--allowedTools**：確認なしに使えるツール。レポートなら読み取り専用だけ
- **--permission-mode dontAsk**：承認が必要なその他すべてを拒否する
> 本文は --max-turns を説明するが、2 つの例には使われていない
---
<!-- slide: table -->
## サインインを変えたいとき
| やりたいこと | 使うもの |
|---|---|
| Claude サブスクリプションでサインイン | claude_code_oauth_token |
| シークレットを保存しない | Workload Identity 連携 |
| Bedrock・Google Cloud・Foundry で実行 | use_bedrock・use_vertex・use_foundry |
| アプリ以外として動作 | github_token |
| 別のフレーズを待ち受ける | trigger_phrase |

point: 例の 2 つはどちらも API キーでサインインし、Claude GitHub アプリとして動く
---
<!-- slide: summary -->
## まとめ
1. 所見はコードレビュー、CI での作業は GitHub Action
2. コードレビューは Owner が設定し、判断と修正は人に残る
3. Action は prompt の有無で動き方が変わり、claude_args で権限を絞る
---
<!-- slide: sources -->
## 出典と解説メモ
- [レッスンのページ（取得元）](https://academy.claude.com/ja/courses/claude-code-in-action/github-actions-and-code-review) — 取得日 2026-12-02
- [解説メモ（README）](../README.md) — 要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 根拠の引用
