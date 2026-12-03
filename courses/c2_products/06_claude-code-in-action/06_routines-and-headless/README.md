###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：スケジュールタスクとヘッドレス（実践Claude Code レッスン 6）
- `title`: スケジュールタスクとヘッドレス（実践Claude Code レッスン 6）
- `url`: https://academy.claude.com/ja/courses/claude-code-in-action/routines-and-headless
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:34:41+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、繰り返し行う作業を手動で起動するのをやめるための 2 つの方法を扱います。1 つ目は、プロンプト・リポジトリ・コネクタをひとまとめにし、cron・HTTP POST・GitHub のイベントで Anthropic のインフラ上で実行するクラウドスケジュールタスク（以前は routines）です。2 つ目は、自分のスクリプトから Claude Code を実行するヘッドレスモード（-p、--bare）と、アプリに組み込む Agent SDK です。制限として、リサーチプレビューであることと、定期実行は最短 1 時間に 1 回であることなどを挙げます。本文はテキストだけで、取得日（2026-12-02）時点の記載です。操作や制限は変わることがあります。

-----
[toTop](#totoppage)
## 生成AIの総括
### 繰り返し作業は、構築量の少ないクラウドから任せ、必要なときだけ自分のコードへ下る

- 横断分析：
  - 仕組み：クラウドスケジュールタスクは、プロンプト、リポジトリ、コネクタをトリガーで実行する。ヘッドレスモードは -p で、自分のスクリプトから Claude Code を呼ぶ。
  - 選び方：まずクラウドスケジュールタスク。自分のパイプラインなら -p、CI の各マシンへの依存を減らすなら --bare、自分の製品の内部なら Agent SDK。
  - 注意点：クラウドスケジュールタスクはリサーチプレビューで、定期実行は最短 1 時間に 1 回。プッシュ先は GitHub のブランチ保護で制御する。
- 一言まとめ：まずクラウドで任せ、足りない分だけ自分のコードへ。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-code-in-action/routines-and-headless)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/routines-and-headless-explained-slides.html)
- [スライド原稿](./docs/routines-and-headless-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
