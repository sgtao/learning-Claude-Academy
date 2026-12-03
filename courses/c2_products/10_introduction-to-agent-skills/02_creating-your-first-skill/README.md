###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：最初のスキルを作成する（Agent Skills入門 レッスン 2）
- `title`: 最初のスキルを作成する（Agent Skills入門 レッスン 2）
- `url`: https://academy.claude.com/ja/courses/introduction-to-agent-skills/creating-your-first-skill
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:27+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、個人用の PR 説明文スキル pr-description を、ホームディレクトリの ~/.claude/skills に作る手順を説明します。SKILL.md は、名前と説明のフロントマターと、その下の指示でできています。Claude Code は起動時に名前と説明だけを読み、リクエストを説明と照合し、マッチしたときに SKILL.md 全体を読み込みます。名前が競合したときの優先順位は Enterprise → Personal → Project で、プラグインのスキルは名前空間が別です。更新は SKILL.md の編集、削除はディレクトリの削除で、再起動は要りません。本文には画像が 3 枚あり、その中身は根拠にしていません。取得日（2026-12-02）時点の記載で、操作は版で変わることがあります。

-----
[toTop](#totoppage)
## 生成AIの総括
### スキルは、説明で見つけられ、必要なときに読み込まれる指示書

- 横断分析：
  - 構造：スキルは SKILL.md を含むディレクトリで、名前と説明が見つける手がかり、その下の指示が実行の中身になる。
  - 読み込み：起動時は名前と説明だけを読み、リクエストが説明に合ったときに SKILL.md 全体を読み込む。
  - 管理：名前の競合は Enterprise → Personal → Project の順で決まり、プラグインのスキルは名前空間で別になる。
  - 運用：更新は編集、削除はディレクトリの削除で、再起動は要らない。名前は分かりやすく付ける。
- 一言まとめ：説明を的確に書けば、スキルは頼まれたときだけ、毎回同じ形で働く。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/creating-your-first-skill)：入力 Markdown の複製（本文は変更していません）
- 同じ題名のチュートリアル（ステップ 9 の 9-add-072。URL は別）が別にあります。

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
- [解説スライド](./docs/creating-your-first-skill-explained-slides.html)
- [スライド原稿](./docs/creating-your-first-skill-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
