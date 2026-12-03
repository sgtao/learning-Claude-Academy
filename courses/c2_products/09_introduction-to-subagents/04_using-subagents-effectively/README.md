###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：サブエージェントを効果的に使う（サブエージェント入門 レッスン 4）
- `title`: サブエージェントを効果的に使う（サブエージェント入門 レッスン 4）
- `url`: https://academy.claude.com/ja/courses/introduction-to-subagents/using-subagents-effectively
- `source_format`: html
- `retrieved_at`: 2026-12-02T08:47:26+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、サブエージェントが役立つ場面と邪魔になる場面を説明します。違いは、中間作業の内容がメインスレッドにとって重要かどうかです。結果だけが必要なとき、探索でメインスレッドのコンテキストが散らかるとき、新鮮な視点やカスタムのシステムプロンプトが効くときは、委任に向きます。例はリサーチ、コードレビュー、コピーライティング用とスタイリング用のサブエージェントです。避けるべきアンチパターンは、専門性を主張するだけのサブエージェント、順番に引き継ぐパイプライン、テストランナー用のサブエージェントの 3 つです。判断の問いは「中間作業の内容は重要か？」の 1 つです。本文はテキストだけで、取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### サブエージェントは、途中経過が要らない作業のために使う

- 横断分析：
  - 判断の軸：すべての場面は「中間作業の内容は重要か？」の 1 つの問いに戻る。
  - 隠すもの：リサーチは探索を、レビューは書かれた経緯を、サブエージェント側に隠すことで効く。
  - 与えるもの：カスタムシステムプロンプトは、デフォルトにない振る舞いを与える場合にだけ意味を持つ。
  - 失うもの：パイプラインは引き継ぎで情報を失い、テストランナーは診断に必要な出力を失う。
- 一言まとめ：結果だけでよいなら任せ、途中で反応が要るなら手元に残す。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/introduction-to-subagents/using-subagents-effectively)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/using-subagents-effectively-explained-slides.html)
- [スライド原稿](./docs/using-subagents-effectively-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
