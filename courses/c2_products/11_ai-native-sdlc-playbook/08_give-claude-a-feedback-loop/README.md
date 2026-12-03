###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Claudeにフィードバックループを与える（AIネイティブSDLCプレイブック レッスン 8）
- `title`: Claudeにフィードバックループを与える（AIネイティブSDLCプレイブック レッスン 8）
- `url`: https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:47+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Claude に、テスト、ビルド、スクリーンショットの差分など、自分の作業を検証する手段を常に与える手順を説明します。ローカルで 1 つのコマンドで動くテストとビルドを用意し、CLAUDE.md に各コマンドと、完了を報告する前に実行して出力を貼る指示を書きます。バグ修正では、まず失敗するテストを書いてコミットし、テストを編集せずに通します。UI では、ブラウザかスクリーンショットのツールとモックで反復します。フックで修正中のテスト編集を止めます。強制される内容、証拠、記録場所、承認者、先行指標と遅行指標も示します。本文に図はなく、コードは原文のままです。取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### 人が確かめる前に、Claude 自身に確かめさせ、その基準を守る

- 横断分析：
  - 速さ：テスト、ビルド、スクリーンショットで、人の確認の前に自分の作業をチェックし、シグナルの遅れをなくす。
  - 明確さ：コマンドを 1 つのターゲットにし、CLAUDE.md に書き、目標を定量化して、Claude が尋ねずに確かめられるようにする。
  - 信頼：バグ修正は失敗するテストから始め、修正前から存在して書き換えられなかったテストを、解消の証拠にする。
  - 保護：テストの編集をブロックするフックなどで、直すエージェントが基準を弱められないようにする。
- 一言まとめ：自分で確かめさせ、確かめる基準を守らせることで、人は意図とリスクに集中できる。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/give-claude-a-feedback-loop-explained-slides.html)
- [スライド原稿](./docs/give-claude-a-feedback-loop-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
