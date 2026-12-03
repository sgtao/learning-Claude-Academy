###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：スキルを共有する（Agent Skills入門 レッスン 5）
- `title`: スキルを共有する（Agent Skills入門 レッスン 5）
- `url`: https://academy.claude.com/ja/courses/introduction-to-agent-skills/sharing-skills
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:32+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、スキルをチームや組織で共有する方法を説明します。配布方法は、リポジトリの .claude/skills へのコミット、プラグイン（マーケットプレイスで配布）、エンタープライズの管理対象設定（最も高い優先度で同名のスキルを上書き）の 3 つです。また、サブエージェントは呼び出し済みのスキルを見られず、組み込みのエージェントはスキルを事前読み込みしないこと、カスタムサブエージェントは skills フィールドで起動時にスキルを読み込めることを、設定例とともに示します。本文に画像が 3 枚ありますが、中身は再現されていません。取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### スキルは、届ける範囲に合わせて配る。サブエージェントには自分で持たせる

- 横断分析：
  - 範囲：リポジトリはチーム、プラグインは広いコミュニティ、管理対象設定は組織全体と、届く範囲が段階的に広がる。
  - 強制力：管理対象設定は最も高い優先度で同名のスキルを上書きするので、必須の基準に向く。
  - 継承：サブエージェントは呼び出し済みのスキルを見られず、カスタムのものだけが起動時に読み込める。
  - 設計：自分で配る手段（Git・マーケットプレイス・管理対象設定）と、サブエージェントの skills フィールドで、標準を徹底する。
- 一言まとめ：誰に届けるかで配り方を選び、サブエージェントには必要なスキルを自分で持たせる。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/sharing-skills)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/sharing-skills-explained-slides.html)
- [スライド原稿](./docs/sharing-skills-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
