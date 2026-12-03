###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：信頼する：無人実行の検証（実践Claude Code レッスン 8）
- `title`: 信頼する：無人実行の検証（実践Claude Code レッスン 8）
- `url`: https://academy.claude.com/ja/courses/claude-code-in-action/trust-it-verifying-unsupervised-runs
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:34:45+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Claude に任せた無人実行の成果物を、出荷の前にどう検証するかを説明します。考え方は、見ていなかった分だけ検証することです。仕事の無人実行では権限バイパスではなく auto モードを保ちますが、分類器は危険なアクションにフラグを立てるだけで、コードの正しさは判断しません。検証は、要約ではなく差分から始め、/code-review と git diff で読みます。テストは、失敗でターンの終了を拒否する stop フックと、編集のたびに lint と型チェックをする post-tool-use フックで強制し、exit 2 で失敗を Claude に返します。最後に、新しいセッションかサブエージェントで第二のレビューをします。本文はテキストだけで、取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### 信頼は、見ていなかった分の検証で作る。要約ではなく差分とフックで

- 横断分析：
  - 比例：検証の厳しさは、実行にどれだけ自由を与えたか、どれだけ監督しなかったかで決まる。
  - 順序：要約ではなく差分から読み、まず計画のファイル、次にそれ以外を見る。
  - 自動化：テストと lint は、スキップできないフックにして、失敗を exit 2 で Claude に返す。
  - 別の目：記憶のない新しいセッションかサブエージェントが、作成者の正当化を見つける。
- 一言まとめ：見ていなかった分だけ、差分とフックと第二の目で確かめる。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-code-in-action/trust-it-verifying-unsupervised-runs)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/trust-it-verifying-unsupervised-runs-explained-slides.html)
- [スライド原稿](./docs/trust-it-verifying-unsupervised-runs-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
