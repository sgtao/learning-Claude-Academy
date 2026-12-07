###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Claude Enterpriseを自信を持って導入する：ロールアウトを形作る5つの決定（レッスン原本の連結）
- `title`: Claude Enterpriseを自信を持って導入する：ロールアウトを形作る5つの決定（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## レッスン一覧
Claude Academy の該当レッスンです。

- 1 : [L01 5つの決定事項とフレーム（five-decisions-and-the-frame）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/five-decisions-and-the-frame)
- 2 : [L02 オーナーとインテーク（owners-and-intake）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/owners-and-intake)
- 3 : [L03 前提条件（prerequisites）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/prerequisites)
- 4 : [L04 組織は1つか、複数か（one-organization-or-many）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/one-organization-or-many)
- 5 : [L05 あなたのグループ（your-groups）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/your-groups)
- 6 : [L06 各グループが利用できるサーフェス（surfaces-each-group-gets）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/surfaces-each-group-gets)
- 7 : [L07 コネクタ（connectors）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/connectors)
- 8 : [L08 カスタマイズのガバナンス（governing-customizations）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/governing-customizations)
- 9 : [L09 支出上限（spend-caps）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/spend-caps)
- 10 : [L10 支出の管理（managing-spend）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/managing-spend)
- 11 : [L11 可視性:測定できる範囲（visibility-what-you-can-measure）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/visibility-what-you-can-measure)
- 12 : [L12 導入シグナル（adoption-signals）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/adoption-signals)
- 13 : [L13 意思決定のつながり（how-the-decisions-connect）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/how-the-decisions-connect)
- 14 : [L14 新しい製品が登場したとき（when-a-new-product-arrives）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence/when-a-new-product-arrives)

-----
[toTop](#totoppage)
## 概要
Claude Enterpriseのロールアウトを主導する管理者（Owner）に向けて、どの企業も答える必要がある5つの決定事項を、決める順に説明するコース。構造とアイデンティティ（組織の数とグループ）、アクセス（サーフェスとコネクタ）、ガバナンス（カスタマイズ）、支出（上限と支出の管理）、可視性（Compliance API・OpenTelemetry・保持期間と導入シグナル）を扱う。決定を扱う各レッスンは「あなたの決定／選べる選択肢／後で変更する場合」の3ステップで進み、架空の例企業Plutoの適用例と、ワークアロングコンパニオンに記録する演習が付く。操作手順そのものは扱わず、ヘルプセンターの記事にリンクする。

注意：変換は direct で、各レッスンのインタラクティブウィジェットとダウンロード資料は本文に含まれない。各レッスン末尾の「## ダウンロード」の下は次のレッスンの予告文。

-----
[toTop](#totoppage)
## 生成AIの総括
### 順序とオーナーで進める、元に戻しにくい所から固めるロールアウト
- 横断分析：
  - 順序：5つの決定事項は、構造とアイデンティティで決めたグループを他のすべての制御が範囲とし、可視性がすべてを横断して読み取るため、この順で決める。
  - 変更のしやすさ：サーフェスやコネクタの付与、支出上限、方針を緩めることは自由に変えられるが、ドメインクレーム、組織の数、グループマッピング、保持期間は元に戻しにくい。
  - オーナー：各決定にオーナーを指名し、支出は予算をコミットする人、可視性はデータリスクに責任を持つ人に、ワークアロングコンパニオンの節をブリーフとして渡す。
  - 規制対象部門：Plutoは組織を分けず、専用のグループと通常の設定の組み合わせで、Payments & Trustの厳しい制約を1つの姿勢として扱った。
- 一言まとめ：目標を先に書き、元に戻しにくい設定から順に、オーナーと一緒に決めれば、新しい製品が出ても同じ問いで判断できる。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/deploying-claude-enterprise-with-confidence)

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
- [解説スライド](./docs/deploying-claude-enterprise-with-confidence-explained-slides.html)
- [スライド原稿](./docs/deploying-claude-enterprise-with-confidence-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
