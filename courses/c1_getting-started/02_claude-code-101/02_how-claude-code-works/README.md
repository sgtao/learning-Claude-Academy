###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Claude Codeの仕組み（Claude Code 101 レッスン 2）
- `title`: Claude Codeの仕組み（Claude Code 101 レッスン 2）
- `url`: https://academy.claude.com/ja/courses/claude-code-101/how-claude-code-works
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:33:38+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Claude Code の内部の仕組みを、エージェンティックループを軸に説明します。プロンプトの入力、コンテキストの収集、行動、結果の検証を、目的が達成されるまで繰り返し、その間いつでも介入できます。コンテキスト ウィンドウの上限に達すると会話を圧縮し、ツールで、コードをいつ実行するかを判断します。権限モードには手動、編集を承認、プランモード、自動モードがあり、権限確認のスキップには注意が必要です。本文には図が 2 点ありますが、図の中身は再現していません（代替テキストのみ）。本文は取得日（2026-12-02）時点の記載で、Claude Code の操作は版で変わることがあります。

-----
[toTop](#totoppage)
## 生成AIの総括
### Claude Code は、ループで動き、人がいつでも介入できる

- 横断分析：
  - 動き方：プロンプト、コンテキストの収集、行動、検証を、目的が達成されるまで繰り返す。
  - 資源：コンテキスト ウィンドウは上限で圧縮され、ツールが、いつコードを実行するかを決める。
  - 任せ方：権限モードで確認の度合いを選べ、スキップするほど、ミスの発見が難しくなる。
- 一言まとめ：自分で動いて検証するから、チャットウィンドウとは根本的に違う。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-code-101/how-claude-code-works)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/how-claude-code-works-explained-slides.html)
- [スライド原稿](./docs/how-claude-code-works-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
