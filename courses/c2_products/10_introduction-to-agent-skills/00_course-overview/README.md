###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Agent Skills入門（レッスン原本の連結）
- `title`: Agent Skills入門（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/introduction-to-agent-skills
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 技術・ハウツー

-----
[toTop](#totoppage)
## レッスン一覧
Claude Academy の該当レッスンです。

- 1 : [L01 Skillsとは？（what-are-skills）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/what-are-skills)
- 2 : [L02 最初のスキルを作成する（creating-your-first-skill）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/creating-your-first-skill)
- 3 : [L03 設定と複数ファイルスキル（configuration-and-multi-file-skills）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/configuration-and-multi-file-skills)
- 4 : [L04 Skillsとその他のClaude Code機能の比較（skills-vs-other-claude-code-features）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/skills-vs-other-claude-code-features)
- 5 : [L05 スキルを共有する（sharing-skills）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/sharing-skills)
- 6 : [L06 スキルのトラブルシューティング（troubleshooting-skills）](https://academy.claude.com/ja/courses/introduction-to-agent-skills/troubleshooting-skills)

-----
[toTop](#totoppage)
## 概要
Claude Code の Skills（SKILL.md を含む指示のフォルダ）を学ぶコース「Agent Skills入門」の、6 レッスン分の原本を連結した資料です。Skills とは何か、置き場所（個人用は ~/.claude/skills、プロジェクト用は .claude/skills）、説明による照合と読み込みを説明します。続いて、最初のスキルの作り方と名前の優先順位（Enterprise、Personal、Project）、フロントマターと allowed-tools、複数ファイル構成を扱います。さらに、CLAUDE.md・サブエージェント・フック・MCP サーバーとの使い分け、共有の 3 つの方法、トラブルシューティングも学びます。画像は URL のリンクのままで、画像の中身は根拠にしていません。

-----
[toTop](#totoppage)
## 生成AIの総括
### 説明で選ばれ、必要なときだけ読まれる知識のフォルダ
- 横断分析：
  - 読み込みの仕組み：名前と説明だけを先に読み、一致したときに SKILL.md の全体を読み、さらに詳細は別ファイルへ分けるという、必要なときに必要な分だけ読む考え方が L01 から L03 まで一貫している。
  - 置き場所と優先順位：個人用、プロジェクト用、管理対象設定（Enterprise）と置き場所が分かれ、同名なら Enterprise、Personal、Project の順に優先され、プラグインのスキルは名前空間で別に扱われる。
  - 他機能との役割分担：常時は CLAUDE.md、必要時は Skills、委任はサブエージェント、イベントはフック、外部ツールは MCP サーバーと分け、組み合わせて使う。
  - 共有と確認の順序：リポジトリ、プラグイン、管理対象設定で配り、動かないときは validate から症状別に確かめる。説明の書き方がトリガーにも競合にも効く。
- 一言まとめ：Skill は、説明が依頼と一致したときだけ読み込まれる手順の束で、説明の書き方と置き場所が、使われるかどうかを決める。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/introduction-to-agent-skills)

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
- [解説スライド](./docs/agent-skills-explained-slides.html)
- [スライド原稿](./docs/agent-skills-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
