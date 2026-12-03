###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：スキルのトラブルシューティング（Agent Skills入門 レッスン 6）
- `title`: スキルのトラブルシューティング（Agent Skills入門 レッスン 6）
- `url`: https://academy.claude.com/ja/courses/introduction-to-agent-skills/troubleshooting-skills
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:33+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、スキルが期待どおりに動かないときの切り分けを説明します。問題は、トリガーされない、読み込まれない、競合がある、実行時に失敗する、のいずれかに分かれます。最初に claude plugin validate（Claude Code v2.1.233 以降）でフロントマターの解析を確かめます。トリガーされないときは記述（description）にトリガーフレーズを足し、読み込まれないときは SKILL.md の置き場所とファイル名を確かめて claude --debug を使います。誤ったスキルが使われるときは記述を区別し、同名で優先順位の高いスキルがあれば名前を変えます。実行時の失敗は依存関係・権限・パス区切りを確かめます。本文は取得日（2026-12-02）時点の記載で、画像と動画の中身は確認していません。

-----
[toTop](#totoppage)
## 生成AIの総括
### スキルの不調は、構造の検査から入り、症状の分類で確かめる所を決める

- 横断分析：
  - 順序：最初に `claude plugin validate` で構造の問題を除き、そのあとで症状ごとの原因を調べる。
  - 記述の役割：トリガーされない、誤ったスキルが使われる、競合する、のどれにも記述（description）が関わる。
  - 配置と名前：SKILL.md の置き場所とファイル名、プラグインの `skills/`、同じ名前の優先順位が、読み込みと選択を左右する。
  - 実行時：依存関係、実行権限、スラッシュのパスを確かめれば、多くの失敗は直せる。
- 一言まとめ：まず検査にかけ、症状を 4 つに分け、記述・配置・名前・権限を順に確かめる。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/troubleshooting-skills)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/troubleshooting-skills-explained-slides.html)
- [スライド原稿](./docs/troubleshooting-skills-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
