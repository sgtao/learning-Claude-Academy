###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：組織の知識としてのSkills（AIネイティブSDLCプレイブック レッスン 6）
- `title`: 組織の知識としてのSkills（AIネイティブSDLCプレイブック レッスン 6）
- `url`: https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/skills-as-institutional-knowledge
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:43+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、Skills で組織の知識（セキュリティ標準、API 設計の規約、ブランドルールなど）を運用可能にする手順を説明します。担当者のいるポリシー 1 つを SKILL.md に書き、.claude/skills/ かプラグインで配り、発動をテストし、ポリシー変更はポリシー担当者の承認で更新します。Skill は助言的な制御なので、常に守るべきポリシーには、フックなどの決定論的な仕組みと、PR 時点の再チェックを重ねます。保険会社の secure-api-review の例で、SKILL.md、PostToolUse のフック、プルリクエストの必須チェック、先行指標と遅行指標を示します。本文に図はなく、コードは原文のままです。取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### 知識は Skill で配り、守らせたいものは決定論的な仕組みで裏付ける

- 横断分析：
  - 所有：担当者のいるポリシー 1 つと、書面の情報源 1 つから始め、変更はポリシー担当者が承認する。
  - 配布：リポジトリはプルで、プラグインは新版のリリースと自動更新で、更新が全員に届く。
  - 強制力：Skill は助言的で、守らせたいものは、編集時のフックと PR の必須チェックを重ねる。
  - 測定：承認から Skill のマージまでの時間と、ポリシーを引用する PR 指摘の件数で、流れと効果を見る。
- 一言まとめ：Skill が違反をまれにし、フックと PR のチェックが、違反をほぼ不可能にする。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/skills-as-institutional-knowledge)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/skills-as-institutional-knowledge-explained-slides.html)
- [スライド原稿](./docs/skills-as-institutional-knowledge-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
