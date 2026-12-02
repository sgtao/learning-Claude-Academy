###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：評価（Evals）入門（レッスン原本の連結）
- `title`: 評価（Evals）入門（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/introduction-to-evals
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
- 1 : [L01 どのモデルをいつ使うか（when-to-use-what-model）](./01_source.md#l01-どのモデルをいつ使うかwhen-to-use-what-model)
- 2 : [L02 実用最小限の評価（eval）を構築する（build-a-minimum-viable-eval）](./01_source.md#l02-実用最小限の評価evalを構築するbuild-a-minimum-viable-eval)
- 3 : [L03 モデルをアップグレードする前にプロンプトを反復改善する（iterate-the-prompt-before-you-upgrade-the-model）](./01_source.md#l03-モデルをアップグレードする前にプロンプトを反復改善するiterate-the-prompt-before-you-upgrade-the-model)
- 4 : [L04 本番環境でのEval：CI、バッチ処理、ドリフト（evals-in-production）](./01_source.md#l04-本番環境でのevalciバッチ処理ドリフトevals-in-production)

-----
[toTop](#totoppage)
## 概要
モデルを推測ではなく測って選び、評価（eval）を小さく作り、プロンプトを直してからモデルを上げ、本番でも評価を回し続けるまでの 4 レッスンのコースです。例は架空の会社 Meridian の、プロジェクトレポートから 3 つのフィールドを抽出するプロンプトです。

-----
[toTop](#totoppage)
## 生成AIの総括
### 測り、直し、本番でも測り続ける
- 横断分析：
  - 選び方：精度の下限で候補を絞り、完了タスクあたりのコストで比べる。
  - 作り方：本番に似たケースを小さく作り、採点は、コード・判定者・人に分ける。
  - 直し方：モデルを上げる前に、失敗を種類とフィールドで読み、プロンプトを直す。
  - 運用：プルリクエストで止め、バッチで全量を回し、夜に本番を少量採点する。
- 一言まとめ：評価は、モデルを選ぶ前と変えた後と、本番の間で繰り返し使う測定の仕組みである。

-----
[toTop](#totoppage)
## 本文
- [01_source.md](./01_source.md)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/introduction-to-evals-explained-slides.html)
- [スライド原稿](./docs/introduction-to-evals-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
