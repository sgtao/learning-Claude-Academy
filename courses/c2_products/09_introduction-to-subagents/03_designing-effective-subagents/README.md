###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：効果的なサブエージェントの設計（サブエージェント入門 レッスン 3）
- `title`: 効果的なサブエージェントの設計（サブエージェント入門 レッスン 3）
- `url`: https://academy.claude.com/ja/courses/introduction-to-subagents/designing-effective-subagents
- `source_format`: html
- `retrieved_at`: 2026-12-02T08:47:24+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、サブエージェントを効果的にする 4 つのパターンを説明します。説明文は、メインエージェントが起動を判断する手がかりであり、起動時に入力プロンプトを書くときのガイダンスにもなります。システムプロンプトで出力フォーマットを定義すると、自然な停止ポイントができ、実行が長くなりすぎません。フォーマットに障害の節を入れると、回避策や環境の癖が返されます。ツールは、仕事に必要なものだけを与えます。例はコードレビュー用のサブエージェントです。本文には画像が 3 枚あり、その中身は根拠にしていません。取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### サブエージェントは、書き方で予測可能になる

- 横断分析：
  - 入口：説明文が、いつ起動するかと、どんな入力プロンプトを書くかの両方を決める。
  - 出口：出力フォーマットが、止まりどころと、メインスレッドが使える形を決める。
  - 共有：障害の節で、回避策や環境の癖が返り、同じ解決策の再発見を防げる。
  - 権限：ツールを仕事に必要な分だけにして、意図しない副作用を防ぎ、役割を明確にする。
- 一言まとめ：入口の説明、出口のフォーマット、障害の共有、ツールの限定で、漠然とした手伝いが、焦点の定まった作業になる。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/introduction-to-subagents/designing-effective-subagents)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/designing-effective-subagents-explained-slides.html)
- [スライド原稿](./docs/designing-effective-subagents-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
