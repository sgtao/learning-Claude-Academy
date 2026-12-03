###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Skillsとは？（Agent Skills入門 レッスン 1）
- `title`: Skillsとは？（Agent Skills入門 レッスン 1）
- `url`: https://academy.claude.com/ja/courses/introduction-to-agent-skills/what-are-skills
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:26+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Claude Code に特定のタスクの処理方法を教える再利用可能な Markdown ファイル、Skills を紹介します。各 Skill は、フロントマターに名前と説明を持つ SKILL.md に書き、Claude は説明を使ってリクエストに一致するものを有効化します。個人用 Skill は ~/.claude/skills、プロジェクト Skill はリポジトリの .claude/skills に置きます。CLAUDE.md は毎回読み込まれ、Skills はオンデマンドで読み込まれます。同じ説明の繰り返しが Skill の目安です。本文に画像が 2 枚ありますが、中身は再現されていません。取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### Skills は、繰り返す説明を、必要なときだけ読み込まれる指示にする仕組み

- 横断分析：
  - 目的：同じ指示を毎回説明する手間を、一度書いた Markdown ファイルに置き換える。
  - 選ばれ方：Claude が、リクエストと Skill の説明を比べて、一致したものを有効化する。
  - 置き場所：個人用は自分のすべてのプロジェクトに、プロジェクト用はクローンした人に届く。
  - 使い分け：常に必要なことは CLAUDE.md、特定のタスクの専門知識は Skills に置く。
- 一言まとめ：同じ説明を繰り返したら、それを Skill にして、置き場所は届けたい相手で選ぶ。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/what-are-skills)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/what-are-skills-explained-slides.html)
- [スライド原稿](./docs/what-are-skills-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
