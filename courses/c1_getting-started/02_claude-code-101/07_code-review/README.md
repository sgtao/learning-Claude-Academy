###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：コードレビュー（Claude Code 101 レッスン 7）
- `title`: コードレビュー（Claude Code 101 レッスン 7）
- `url`: https://academy.claude.com/ja/courses/claude-code-101/code-review
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:33:46+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Claude による変更を保持する前に、二度確認するやり方を説明します。1 つ目は /diff で自分が読むことで、頼んでいない変更、弱くなったテスト、新しいパッケージやハードコードされた値の 3 点を見ます。誤った変更は /rewind で戻せます。2 つ目は、履歴を持たないクリーンなコンテキストでの /code-review で、指摘は、今すぐ修正する、理由を尋ねる、放置する、の 3 つの山に分けます。本文はテキストだけで、取得日（2026-12-02）時点の記載です。サインアップフォームの 4 件の指摘の中身や、末尾の CLAUDE.md に書くルールの内容が本文に見当たらず、取り込みで落ちた可能性があります。

-----
[toTop](#totoppage)
## 生成AIの総括
### 要約は信じきらず、変更は二度確認してから保持する

- 横断分析：
  - 1 つ目の確認：/diff で、頼んでいない変更、弱くなったテスト、新しい依存や直書きの値を見る。
  - 2 つ目の確認：/code-review をクリーンなコンテキストで受け、指摘を 3 つの山に分ける。
  - 使い分け：1 行だけならざっと見る。大きい、リスクがある、共有予定なら両方行う。
- 一言まとめ：自分の目と、事情を知らない第二の目の両方で確かめてから残す。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-code-101/code-review)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/code-review-explained-slides.html)
- [スライド原稿](./docs/code-review-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
