###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：フック（Claude Code 101 レッスン 12）
- `title`: フック（Claude Code 101 レッスン 12）
- `url`: https://academy.claude.com/ja/courses/claude-code-101/hooks
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:33:53+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Claude Code のフックを入門として説明します。フックは、ライフサイクルの特定のタイミングでコマンドを実行する仕組みで、Claude が覚えていることに依存せず、決定論的に必ず実行されます。settings.json にイベント、任意のマッチャー、実行するコマンドを書き、/hooks で確かめます。最もよく使う例は、PostToolUse での編集後の Prettier による自動フォーマットです。PreToolUse では、終了コード 2 でツール呼び出しをブロックでき、標準エラーのメッセージが Claude に渡ります。プロジェクトの設定はリポジトリにチェックインして、チームで共有します。本文の画像 2 枚は、画像リンクのままで内容を読めていません。本文はテキスト中心で、取得日（2026-12-02）時点の記載です。操作は版で変わることがあります。

-----
[toTop](#totoppage)
## 生成AIの総括
### フックは、依頼ではなく保証。毎回必ず動かしたいことの置き場所

- 横断分析：
  - 確実さ：CLAUDE.md の指示は忘れられることがあるが、フックは Claude が覚えていることに依存せず、イベントのたびに動く。
  - 構成：イベントでタイミングを、マッチャーで対象のツールを、コマンドで中身を決め、settings.json に書く。
  - 二つの使い方：PostToolUse で整える（自動フォーマット）。PreToolUse で止める（終了コード 2）。
  - 共有：プロジェクトの設定をチェックインし、チーム全員に同じ保証を渡す。
- 一言まとめ：必ずやらせたいことは、プロンプトではなくフックに書く。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-code-101/hooks)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/hooks-explained-slides.html)
- [スライド原稿](./docs/hooks-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
