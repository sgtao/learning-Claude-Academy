###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：CIにおける継続的評価（AIネイティブSDLCプレイブック レッスン 9）
- `title`: CIにおける継続的評価（AIネイティブSDLCプレイブック レッスン 9）
- `url`: https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/continuous-evals-in-ci
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:48+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、エージェントの設定（CLAUDE.md、Skills、hooks）が変わるたびに、評価（evals）のスイートを CI で非対話的に実行し、結果で設定変更をゲートする手順を説明します。実際のタスク 20～50 件を評価として書き、スケジュールと設定変更ごとに実行し、本番インシデントごとに評価を足します。保険会社の請求状況 API を例に、評価ファイル、`.github/workflows/` のワークフロー、通常の夜と失敗の夜の出力、先行指標と遅行指標を示します。本文に図はなく、コードは原文のままです。取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### エージェントの設定は、コードと同じように回帰テストで守る

- 横断分析：
  - 対象：評価の対象は、コードではなく、エージェントを操作する設定（CLAUDE.md・Skills・hooks）とモデルで、変わるたびに実行する。
  - 構造：実際のタスク 20～50 件を、プロンプトとチェックの組にして、CI で非対話的に回す。基準は機械で判定できるチェックに置く。
  - 運用：合格率はマージチェックとして強制し、本番インシデントごとに評価を足して、スイートを生きたものに保つ。
  - 教訓：1 つの守り（ポリシースクリプト）が通っても、別の守り（CLAUDE.md の 1 行）が抜ければ破れる。評価はその穴を、マージ前に見せる。
- 一言まとめ：設定変更を評価スイートでゲートし、インシデントごとにスイートを育てる。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/continuous-evals-in-ci)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/continuous-evals-in-ci-explained-slides.html)
- [スライド原稿](./docs/continuous-evals-in-ci-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
