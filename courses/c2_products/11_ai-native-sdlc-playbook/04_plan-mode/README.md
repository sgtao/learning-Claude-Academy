###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Claude Codeのプランモードをデフォルトの出発点にする（AIネイティブSDLCプレイブック レッスン 4）
- `title`: Claude Codeのプランモードをデフォルトの出発点にする（AIネイティブSDLCプレイブック レッスン 4）
- `url`: https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/plan-mode
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:40+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、実装の前にプランモードで計画を作る流れを説明します。エンジニアは、Claude Code をプランモードで始め、承認済みの spec.md を渡して、変更するファイル、作業の順序、テストを明記した計画を作らせ、壊しうるものやリスクを問いただして、満足のいく計画を plan.md としてコミットします。従来型は、変更の進め方が頭の中にとどまりました。後半は、自動モードがデフォルトになる条件と、既存の SDLC のツールと共存するための 3 つの構成を述べます。plan.md の例と先行・遅行指標も出ます。本文はテキストだけで、取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### 実装の前に、計画を文書にして承認し、ずれたら同じコミットで直す

- 横断分析：
  - 進め方：プランモードで、Claude が読むだけで変更せず、spec.md から計画を作り、エンジニアが問いただして承認する。
  - 記録：承認した計画を plan.md としてコミットし、後続のステージが照合する。実装がずれたら、同じコミットで更新する。
  - 自律化：ガードレールが成熟すると、自動モードが定型的な作業のデフォルトになり、レビューは成果物の確認へ移る。
  - 共存：成果物ごとに信頼できる情報源を 1 つ決め、既存のツールとは、リンクか書き戻しでつなぐ。
- 一言まとめ：コードの前に、人間がレビューできる計画を作って承認し、その計画を、実装と後続のレビューの基準にする。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/plan-mode)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/plan-mode-explained-slides.html)
- [スライド原稿](./docs/plan-mode-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
