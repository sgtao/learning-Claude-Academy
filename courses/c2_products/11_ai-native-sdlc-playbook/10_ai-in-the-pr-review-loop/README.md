###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：PRレビューループにおけるAI（AIネイティブSDLCプレイブック レッスン 10）
- `title`: PRレビューループにおけるAI（AIネイティブSDLCプレイブック レッスン 10）
- `url`: https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/ai-in-the-pr-review-loop
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:50+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Claude が PR のレビューを行う側にも、受ける側にもなる流れを説明します。マネージドの Code Review サービスか、自身の CI で動かす claude-code-action で、組織のポリシーに照らして PR をレビューし、レビューコメントにも対応します。テックリードが REVIEW.md にパスと Important の基準を書き、指摘だけでは承認もブロックもせず、コードオーナーの承認を必須にして職務分掌を保ちます。同じ誤りは CLAUDE.md に戻し、月に一度見直します。REVIEW.md と指摘の例、先行・遅行指標も出ます。本文はテキストだけで、取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### レビューは AI がそろえ、承認は人間が持つ。指摘は CLAUDE.md に戻す

- 横断分析：
  - 分担：Claude が全 PR に同じパスでレビューし、レビューコメントにも対応する。人間は意図とリスクを判断する。
  - ポリシー：REVIEW.md に、パス、Important の基準、Nit の上限、報告しない対象を書き、仕様と計画への準拠も見る。
  - 統制：指摘は承認もブロックもしない。コードオーナーの承認を必須にし、オーナーが人間であることを確かめる。
  - 改善：同じ誤りは CLAUDE.md に戻し、月に一度の見直しと、先行・遅行指標で測る。
- 一言まとめ：機械が全 PR に同じレビューをかけ、人間は意図とリスクの判断と承認に集中し、PR 履歴を監査記録にする。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/ai-in-the-pr-review-loop)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/ai-in-the-pr-review-loop-explained-slides.html)
- [スライド原稿](./docs/ai-in-the-pr-review-loop-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
