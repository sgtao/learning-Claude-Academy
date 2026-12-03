###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：承認ゲートとしてのフック（AIネイティブSDLCプレイブック レッスン 11）
- `title`: 承認ゲートとしてのフック（AIネイティブSDLCプレイブック レッスン 11）
- `url`: https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/hooks-as-approval-gates
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:52+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
スキルが区切ったセクションです。

- 1 : 位置づけと前提・4 つの手順 ｜ スキルが区切った・「ビルドフェーズでは、フックをガードレール」
- 2 : リリースゲートの登録 ｜ スキルが区切った・「この例は保険会社の顧客ポータルで、」
- 3 : ゲートのスクリプト ｜ スキルが区切った・「ゲート自体は」
- 4 : スクリプトの前提と 3 つの制限 ｜ スキルが区切った・「このスクリプトでは、」
- 5 : ask と deny の出力 ｜ スキルが区切った・「askにおける理由はその人に表示されます」
- 6 : 承認ゲートの条件と記録 ｜ スキルが区切った・「フックが承認ゲートです。エンジニア自身の」
- 7 : 管理設定の例 ｜ スキルが区切った・「規制対象企業向けの管理設定で、」
- 8 : 統制面：権限 ｜ スキルが区切った・「これらの設定が統制面で何を行うか:」
- 9 : 統制面：サンドボックス ｜ スキルが区切った・「サンドボックス:」
- 10 : 統制面：フックとプラグイン ｜ スキルが区切った・「フック:」
- 11 : 統制面：MCP とバージョン ｜ スキルが区切った・「MCP:」
- 12 : 配布の限界と指標 ｜ スキルが区切った・「この例は、自分の環境に合わせてカスタマイ」

-----
[toTop](#totoppage)
## 概要
このレッスンは、フックを人間の承認ゲートとして使う方法を、リリースゲートの例で説明します。保険会社の顧客ポータルを想定し、MCP の release ツールを捕捉する PreToolUse のフックが、dev は許可、staging は確認、production は承認済みの変更チケットがなければブロックします。スクリプトの 3 つの制限、ブロックの理由の見え方、管理設定による統制（権限・サンドボックス・フック・プラグイン・MCP・バージョン）、配布方法の限界、先行指標と遅行指標も扱います。本文に図はありません。バージョンや日付は取得日（2026-12-02）時点の原本の記載で、現在の状態は確認していません。

-----
[toTop](#totoppage)
## 生成AIの総括
### 承認ゲートは、外せない場所に置いて初めて成り立つ

- 横断分析：
  - 設計：環境ごとに許可・確認・拒否を分け、拒否には承認への経路を添えるので、Claude も人も次の行動が分かる。
  - 強制力：管理設定のゲートはエンジニア自身の設定ではオフにできず、プロジェクトの設定のゲートはオフにできる。置き場所がゲートかどうかを決める。
  - 限界：スクリプトの 3 つの制限、サンドボックスの外、管理コンソール配布の回避が残るので、ゲートだけでは守れない。
  - 運用：判断の記録、バージョンの下限、待機時間と違反件数の指標で、効き目を測り続ける。
- 一言まとめ：フックを承認ゲートにするには、外せない場所に置き、残る穴を知り、効き目を測る。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/hooks-as-approval-gates)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/hooks-as-approval-gates-explained-slides.html)
- [スライド原稿](./docs/hooks-as-approval-gates-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
