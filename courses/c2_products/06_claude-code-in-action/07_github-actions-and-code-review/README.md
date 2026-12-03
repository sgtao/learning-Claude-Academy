###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：GitHub Actionsとコードレビュー（実践Claude Code レッスン 7）
- `title`: GitHub Actionsとコードレビュー（実践Claude Code レッスン 7）
- `url`: https://academy.claude.com/ja/courses/claude-code-in-action/github-actions-and-code-review
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:34:43+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、プルリクエストで Claude に作業を任せる 2 つの方法として、マネージドのコードレビューと GitHub Action を比べます。所見がほしいならコードレビュー、CI で作業をさせたいなら Action を使います。コードレビューは Claude 組織の Owner が設定し、コメントを付けるだけです。Action は、prompt の有無で実行のきっかけが変わり、claude_args で権限を絞ります。例は @claude に反応するものと毎日のレポートの 2 つで、サインイン方法の切り替えも表にあります。本文はテキストだけで、取得日（2026-12-02）時点の記載です。本文に見出しが無く、リンク先の中身は確認していません。

-----
[toTop](#totoppage)
## 生成AIの総括
### PR の所見は査読者に、作業は絞った権限の実行担当に任せる

- 横断分析：
  - 使い分け：所見だけがほしければコードレビュー、変更や定期作業まで任せるなら GitHub Action。
  - 設定：コードレビューは Owner が一度、Action は管理者がワークフローを書いて保守する。
  - 守り：コードレビューは人が判断し、Action は claude_args で権限を最小に絞る。
- 一言まとめ：所見は付箋、作業は決めた範囲だけ。判断と権限は手放さない。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-code-in-action/github-actions-and-code-review)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/github-actions-and-code-review-explained-slides.html)
- [スライド原稿](./docs/github-actions-and-code-review-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
