###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Claude Code 101（レッスン原本の連結）
- `title`: Claude Code 101（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/claude-code-101
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 技術・ハウツー

-----
[toTop](#totoppage)
## レッスン一覧
Claude Academy の該当レッスンです。

- 1 : [L01 Claude Codeとは？（what-is-claude-code）](https://academy.claude.com/ja/courses/claude-code-101/what-is-claude-code)
- 2 : [L02 Claude Codeの仕組み（how-claude-code-works）](https://academy.claude.com/ja/courses/claude-code-101/how-claude-code-works)
- 3 : [L03 Claude Codeのインストール（installing-claude-code）](https://academy.claude.com/ja/courses/claude-code-101/installing-claude-code)
- 4 : [L04 初めてのプロンプト（your-first-prompt）](https://academy.claude.com/ja/courses/claude-code-101/your-first-prompt)
- 5 : [L05 探索 → 計画 → コーディング → コミットのワークフロー（the-explore-plan-code-commit-workflow）](https://academy.claude.com/ja/courses/claude-code-101/the-explore-plan-code-commit-workflow)
- 6 : [L06 コンテキスト管理（context-management）](https://academy.claude.com/ja/courses/claude-code-101/context-management)
- 7 : [L07 コードレビュー（code-review）](https://academy.claude.com/ja/courses/claude-code-101/code-review)
- 8 : [L08 CLAUDE.mdファイル（the-claude-md-file）](https://academy.claude.com/ja/courses/claude-code-101/the-claude-md-file)
- 9 : [L09 サブエージェント（subagents）](https://academy.claude.com/ja/courses/claude-code-101/subagents)
- 10 : [L10 Skills（skills）](https://academy.claude.com/ja/courses/claude-code-101/skills)
- 11 : [L11 MCP（mcp）](https://academy.claude.com/ja/courses/claude-code-101/mcp)
- 12 : [L12 フック（hooks）](https://academy.claude.com/ja/courses/claude-code-101/hooks)

-----
[toTop](#totoppage)
## 概要
Claude Code Academy のコース「Claude Code 101」の 12 レッスン（L01〜L12）の原本を連結したもの。Claude Code は、コードベースを理解し、ファイルを編集し、コマンドを実行するエージェント型コーディングツールである。エージェンティックループ、コンテキスト ウィンドウ、権限モードといった仕組みを学び、インストール、プランモードでの初めてのプロンプト、探索・計画・コーディング・コミットのワークフロー、コンテキスト管理、コードレビューへ進む。後半は、CLAUDE.md、サブエージェント、Skills、MCP、フックによるカスタマイズを扱う。原本は HTML から直接変換したもので、図は画像のリンクのままであり、図の中身は読めていない。

-----
[toTop](#totoppage)
## 生成AIの総括
### 任せる範囲は自分で決め、何がいつ読み込まれるかを設計する
- 横断分析：
  - 動作の土台：行動と検証を繰り返すエージェンティックループと、限りのあるコンテキスト ウィンドウが、どのレッスンの前提にもなっている（L01・L02・L06）。
  - 人の関与：権限モード、プランモード、diff とレビューの二度の確認と、任せる範囲と確かめる場所を、使う人が選べる設計になっている（L02・L04・L05・L07）。
  - 読み込まれる時機（考察。5 つの仕組みの記述の整理）：CLAUDE.md は毎セッション、Skills は名前と説明文が常にあり本体は一致したときに、サブエージェントは独立したコンテキストで要約だけを返し、MCP は使っていなくてもツール名と指示が常に載り、フックは設定したイベントのたびに必ず実行される。
  - チームでの共有：CLAUDE.md、プロジェクトの .claude/skills、`.mcp.json`、`.claude/settings.json` のフックは、バージョン管理に入れて、全員が同じ設定を使える（L08・L10・L11・L12）。
- 一言まとめ：まず計画してから書かせ、確かめ、繰り返す修正は CLAUDE.md・Skills・フックに移して、コンテキストと保証の使い所を選ぶ。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-code-101)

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
- [解説スライド](./docs/claude-code-101-explained-slides.html)
- [スライド原稿](./docs/claude-code-101-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
