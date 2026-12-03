###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：フック（実践Claude Code レッスン 5）
- `title`: フック（実践Claude Code レッスン 5）
- `url`: https://academy.claude.com/ja/courses/claude-code-in-action/hooks
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:34:40+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Claude Code のフックを説明します。CLAUDE.md のルールは依頼なので、Claude が従わないこともあります。フックは Claude のループ内の決まったポイントで実行されるコードで、Claude はスキップできません。フックは、タイミングを決めるイベント、絞り込むマッチャー、作業をするコマンドの 3 つで作り、設定ファイルに書きます。スクリプトは終了コード（2 でブロック、1 ではブロックしない）か、PreToolUse での JSON（permissionDecision と updatedInput）で応答します。例として、コマンドの秘密情報を置き換えるフックと、圧縮後に変更の一覧を戻すフックが出ます。本文はテキストだけで、取得日（2026-12-02）時点の記載です。Claude Code の操作は版で変わることがあります。

-----
[toTop](#totoppage)
## 生成AIの総括
### フックは、Claude にスキップさせない仕組み。ただし動いているかは人が確かめる

- 横断分析：
  - 強制力：CLAUDE.md は依頼で、フックはループ内の決まったポイントで動くコードなので、スキップされない。
  - 設計：イベントで止められるかが決まり、マッチャーで範囲を絞り、終了コードか JSON で応答する。
  - 落とし穴：終了コード 1 ではブロックされず、失敗したフックも通常ブロックしない。
  - 運用：動作確認と、スクリプトと設定ファイルの一緒のコミットで、チーム全員に同じ守りを渡す。
- 一言まとめ：必ず守らせたいことはフックに任せ、効いているかは自分で確かめる。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/claude-code-in-action/hooks)：入力 Markdown の複製（本文は変更していません）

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
