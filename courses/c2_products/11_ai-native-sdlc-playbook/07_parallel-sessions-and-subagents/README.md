###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：並列セッションとサブエージェント（AIネイティブSDLCプレイブック レッスン 7）
- `title`: 並列セッションとサブエージェント（AIネイティブSDLCプレイブック レッスン 7）
- `url`: https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/parallel-sessions-and-subagents
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:45+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、1 人のエンジニアが複数の作業ストリームを同時に進める方法を説明します。並列セッションは、別個の Git ワークツリーで動くもう 1 つの完全な Claude Code です。サブエージェントは、単一のセッション内で動く、コンテキストとツール制限を持つ専用のヘルパーです。手順は、独立した作業の分割、タスクごとのワークツリー、2 つか 3 つのセッションから始めること、繰り返しの作業のサブエージェント化の 4 つです。.claude/agents/verifier.md の例と、先行指標・遅行指標も示します。本文に図はなく、コードは原文のままです。取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### 並べて進め、任せて集中し、人は操縦とレビューに回る

- 横断分析：
  - 分離：ワークツリーで作業台を分け、独立したタスクだけを並列にして、ファイルの衝突を避ける。
  - 役割：並列セッションは同時のタスク数を増やし、サブエージェントは各セッションを集中させる。
  - 上限：数は 2 つか 3 つから始め、レビューが追いつく範囲で増やす。人のレビューが、上限を決める。
  - 統制：フックと権限設定をリポジトリに置き、すべてのセッションに効かせ、内容を記録して、動かした人に帰属させる。
- 一言まとめ：独立した作業を並列に回し、繰り返しはサブエージェントに任せ、エンジニアは操縦とレビューに専念する。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/parallel-sessions-and-subagents)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/parallel-sessions-and-subagents-explained-slides.html)
- [スライド原稿](./docs/parallel-sessions-and-subagents-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
