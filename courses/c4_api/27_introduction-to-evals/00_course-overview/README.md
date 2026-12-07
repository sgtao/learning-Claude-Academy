###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：評価（Evals）入門（レッスン原本の連結）
- `title`: 評価（Evals）入門（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/introduction-to-evals
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 技術・ハウツー

-----
[toTop](#totoppage)
## レッスン一覧
Claude Academy の該当レッスンです。

- 1 : [L01 どのモデルをいつ使うか（when-to-use-what-model）](https://academy.claude.com/ja/courses/introduction-to-evals/when-to-use-what-model)
- 2 : [L02 実用最小限の評価（eval）を構築する（build-a-minimum-viable-eval）](https://academy.claude.com/ja/courses/introduction-to-evals/build-a-minimum-viable-eval)
- 3 : [L03 モデルをアップグレードする前にプロンプトを反復改善する（iterate-the-prompt-before-you-upgrade-the-model）](https://academy.claude.com/ja/courses/introduction-to-evals/iterate-the-prompt-before-you-upgrade-the-model)
- 4 : [L04 本番環境でのEval：CI、バッチ処理、ドリフト（evals-in-production）](https://academy.claude.com/ja/courses/introduction-to-evals/evals-in-production)

-----
[toTop](#totoppage)
## 概要
Claudeのモデルとプロンプトを、勘ではなく評価（eval）で測って決めるコースです。例は架空の会社Meridianで、月50件のプロジェクトレポートから3つのフィールドを抽出するプロンプトを扱います。L01は精度の下限と完了タスクあたりのコストでモデルを選び、L02はコード・LLM判定者・人の3つの採点方法で小さなevalを作り、L03はモデルを上げる前に失敗を読んでプロンプトを直し、L04はプルリクエストごとのスモークeval、Batch API、夜間の本番採点でドリフトを見張ります。画像の中身は読めていません。

-----
[toTop](#totoppage)
## 生成AIの総括
### 測ってから決め、直してから上げ、公開後も測り続ける
- 横断分析：
  - 決める順番：精度の下限を先に決めてからコストを見る（L01）。モデルを上げる前にプロンプトを直す（L03）。【補足】どちらも、高い選択肢より先に、安く確かめられるものを試す順番、という整理です。
  - 採点の分担：正確に確かめられる欄はコード、文章は判定者、判断に委ねられるものは人（L02）。夜間の本番採点でも、判定者に人の目を足します（L04）。
  - 人が先に書く答え：期待される答えは実行前に人が書き、判定者には見せません（L02）。本番の失敗も、人が期待される答えを書いてケースに加えます（L04）。
  - 変化への備え：プロンプトの変更はスモークevalが止め、実際の入力の変化は夜間採点が見つけます。変更後は、直した列以外の列も確かめます（L03、L04）。
- 一言まとめ：evalは、モデル選び、プロンプト修正、公開後の運用のすべてで、判断を意見から数値に置き換える仕組みである。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/introduction-to-evals)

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
