###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：設定と複数ファイルスキル（Agent Skills入門 レッスン 3）
- `title`: 設定と複数ファイルスキル（Agent Skills入門 レッスン 3）
- `url`: https://academy.claude.com/ja/courses/introduction-to-agent-skills/configuration-and-multi-file-skills
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:29+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Claude Code のスキルを強力にする設定と構成を説明します。フロントマターのフィールドはすべて任意で、推奨は description だけです。良い説明は、スキルが何をするかと、Claude がいつ使うべきかの 2 つに答えます。allowed-tools は記載したツールを事前承認しますが、Claude をそのツールに限定するものではありません。大きなスキルは、SKILL.md を 500 行未満に保ち、参照資料・スクリプト・アセットを別ファイルに分けるプログレッシブディスクロージャーで整理します。スクリプトは内容を読み込まずに実行でき、消費されるのは出力だけです。本文には画像が 2 点ありますが、画像の中身は読めていません。取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### スキルは、説明で見つけてもらい、分けて軽く保つ

- 横断分析：
  - 見つけてもらう：description が、Claude にそのスキルを使うかどうかを判断させる。何をするかと、いつ使うかに答え、実際の言い回しのキーワードを入れる。
  - 手間を減らす：allowed-tools が、使うツールを事前承認する。ただし限定ではなく、Bash の単独指定は広く承認する。
  - 軽く保つ：SKILL.md は 500 行未満にし、詳細は別ファイルに分け、スクリプトは読まずに実行する。
  - 範囲を知る：許可は次のメッセージで消え、書き方の細部（model の値など）は本文には書かれていない。
- 一言まとめ：説明で呼ばれ、事前承認で手間を減らし、分割と実行でコンテキストを軽く保つ。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/configuration-and-multi-file-skills)：入力 Markdown の複製（本文は変更していません）
- 同じ題名のチュートリアル（ステップ 9 の 9-add-073。URL は別）が別にあります。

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
- [解説スライド](./docs/configuration-and-multi-file-skills-explained-slides.html)
- [スライド原稿](./docs/configuration-and-multi-file-skills-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
