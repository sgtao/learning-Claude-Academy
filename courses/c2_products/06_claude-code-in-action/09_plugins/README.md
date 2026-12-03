###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：プラグイン（実践Claude Code レッスン 9）
- `title`: プラグイン（実践Claude Code レッスン 9）
- `url`: https://academy.claude.com/ja/courses/claude-code-in-action/plugins
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:34:47+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Claude Code のプラグインを、チームで設定を配る仕組みとして説明します。プラグインは、Skills、サブエージェント、フック、MCP サーバー設定などを束ねた、インストール可能な 1 つの単位です。使う側では、名前を指定したインストール、プライベートマーケットプレイスの追加、インストール前の詳細確認を扱います。作る側では、.claude ディレクトリの各要素をプラグインのフォルダへ移す手順、フックのパスの書き換え、マニフェスト、公開の順序を扱います。本文はテキストだけで、取得日（2026-12-02）時点の記載です。Claude Code の操作は版で変わることがあります。

-----
[toTop](#totoppage)
## 生成AIの総括
### プラグインは、設定を配る箱。ただし、開ける前に読む

- 横断分析：
  - 配る側：.claude の中身を 1 つの単位に束ね、マーケットプレイスで検出、バージョン管理、更新を一元化する。
  - 受け取る側：自分の権限でコードが動き、フックが積み重なるので、インストール前に詳細を読む。
  - 移行の側：フックだけは hooks/hooks.json へ移し、パスを ${CLAUDE_PLUGIN_ROOT} に変え、試してから元を消す。
- 一言まとめ：使うときは読んでから入れ、作るときは動いたらすぐ束ねる。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-code-in-action/plugins)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/plugins-explained-slides.html)
- [スライド原稿](./docs/plugins-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
