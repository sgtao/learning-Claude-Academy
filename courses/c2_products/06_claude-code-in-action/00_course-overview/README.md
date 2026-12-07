###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：実践Claude Code（レッスン原本の連結）
- `title`: 実践Claude Code（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/claude-code-in-action
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 技術・ハウツー

-----
[toTop](#totoppage)
## レッスン一覧
Claude Academy の該当レッスンです。

- 1 : [L01 長時間セッションを操縦する（steering-long-sessions）](https://academy.claude.com/ja/courses/claude-code-in-action/steering-long-sessions)
- 2 : [L02 Claudeが実際に従うCLAUDE.mdの書き方（a-claude-md-that-follows）](https://academy.claude.com/ja/courses/claude-code-in-action/a-claude-md-that-follows)
- 3 : [L03 検証スキル（verification-skills）](https://academy.claude.com/ja/courses/claude-code-in-action/verification-skills)
- 4 : [L04 権限モード（permission-modes）](https://academy.claude.com/ja/courses/claude-code-in-action/permission-modes)
- 5 : [L05 フック（hooks）](https://academy.claude.com/ja/courses/claude-code-in-action/hooks)
- 6 : [L06 スケジュールタスクとヘッドレス（routines-and-headless）](https://academy.claude.com/ja/courses/claude-code-in-action/routines-and-headless)
- 7 : [L07 GitHub Actionsとコードレビュー（github-actions-and-code-review）](https://academy.claude.com/ja/courses/claude-code-in-action/github-actions-and-code-review)
- 8 : [L08 信頼する：無人実行の検証（trust-it-verifying-unsupervised-runs）](https://academy.claude.com/ja/courses/claude-code-in-action/trust-it-verifying-unsupervised-runs)
- 9 : [L09 プラグイン（plugins）](https://academy.claude.com/ja/courses/claude-code-in-action/plugins)

-----
[toTop](#totoppage)
## 概要
Claude Code を、見張らずに長時間動かすための手順をまとめたコースの本文（レッスン原本の連結）です。先に計画を読み、/compact・Rewind・/goal・worktree で操縦します。CLAUDE.md は強制ではなく、絶対のルールはフックに移します。検証スキルで確認を自動化し、権限モードの Auto・Don't ask・Bypass を使い分けます。フックは終了コード 2 でブロックし、スケジュールタスク・ヘッドレス・GitHub Actions で繰り返しの作業を任せます。無人実行は差分から検証し、プラグインで共有します。本文は各レッスンのテキストだけで、画像・動画・クイズ・修了バッジの中身は含まれず、図に基づく内容は再現されていません。

-----
[toTop](#totoppage)
## 生成AIの総括
### 見ていない時間を、仕組みで埋める
- 横断分析：
  - 強制の強さで置き場所を分ける：CLAUDE.md はガイダンス、スキルは手順、フックは必ず実行されるコードで、飛ばせないルールほどフックに寄る。
  - 見張りの度合いに合わせて自由を決める：権限モードは Manual から Bypass permissions まで線引きが違い、Auto は意図、stop フックは正しさと、守る対象が分かれる。
  - 手作業を段階的に外す：プランモードの計画から、スケジュールタスク、ヘッドレス、GitHub Action、プラグインへと、人が毎回やることを少しずつ仕組みに移す。
  - 検証は、見ていなかった分だけ：無人の実行ほど、要約ではなく差分とテストの結果で確かめ、第二のレビュアーを置く。
- 一言まとめ：Claude に任せる範囲を広げるほど、守らせる仕組みと確かめる手順を先に置く。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-code-in-action)

-----
[toTop](#totoppage)
## 解説メモ
- [02_explanation_memo.md](./02_explanation_memo.md)

-----
[toTop](#totoppage)
## FAQ
- [11_question_and_answer.md](./11_question_and_answer.md)

-----
[toTop](#totoppage)
## LLM 用プロンプト
- [12_LLM_prompts_as_guide.md](./12_LLM_prompts_as_guide.md)

-----
[toTop](#totoppage)
<!-- slides:start -->
## 解説資料（別タブで開きます）
- [解説スライド](./docs/claude-code-in-action-explained-slides.html)
- [スライド原稿](./docs/claude-code-in-action-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
