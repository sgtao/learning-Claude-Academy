###### [toTopPage](./README.md)
# 学習メモ 索引（Claude Academy）

<!-- toc:start -->
**目次**

- [コース・フォルダの見方](#guide)
- [ステップ 0：入口](#s0)
- [ステップ 1：基礎（Claude 101）](#s1)
- [ステップ 2：道具を整える](#s2)
- [ステップ 3：職種で習熟](#s3)
- [ステップ 4：発展](#s4)
- [ステップ 9：追加（台帳の対象外で、URL を渡して作ったもの）](#s9)
- [コース c1_getting-started：旅を始める](#c1)
- [コース c2_products：製品を学ぶ](#c2)
- [コース c3_ai-fluency：AI に精通する](#c3)
- [コース c4_api：API で構築する](#c4)
- [note](#note)
<!-- toc:end -->

テーマから探すときは、[講義メモの索引（テーマ別）](topics.md)を使います。

-----
<a id="guide"></a>[toTop](#totoppage)
## コース・フォルダの見方

ここには Claude Academy の学習メモが、2 つの木で入っている。**ステップ**（`steps/s*/`）は「学ぶ順に 1 ページずつ」、**コース**（`courses/`）は「Academy のコース 29 件ごと」の木で、同じ学習を別の切り口で整理している。ページの実体は、どちらか一方にだけ置き、二重には作らない。

| | ステップ（`steps/s*/`） | コース（`courses/`） |
|---|---|---|
| 並べ方 | 学ぶ順（0 入口 → 4 発展）に、ページ 1 件ずつ | Academy のコース（29 件）ごと |
| 1 単位 | ページ 1 件 | コース 1 件（レッスンを連結）。優先のコースは、レッスン 1 件ずつの 1 式も持つ |
| 台帳の ID | `3-01-02` など | コースは `c3-13`、レッスンは `c2-09-01` |
| 解説メモ 5 本・スライド | 各ページの直下 | コースは `00_course-overview/` の直下、レッスンは `<NN>_<レッスン>/` の直下 |
| 原本（git では追跡しない） | 各ページの `00_originals/` | コースは `00_originals/`（連結 1 ファイル）と `00_lessons/`（1 件ずつ）、レッスンは `00_originals/` |
| この索引の節 | 「## ステップ N：…」 | 「## コース cN_…：…」 |

<details><summary>フォルダ構成</summary>

### ステップのフォルダ構成

ルートの直下には、地図の `README.md`、この索引の `00_index.md`、台帳の `ledger.csv`（ページの一覧と状態の正本）、検査と台帳のスクリプトの `tools/`（説明は `tools/README.md`）がある。ステップの中は、次の 3 段になっている。

```
steps/s<N>_<名前>/                  ステップ（0 入口 ／ 1 基礎 ／ 2 道具 ／ 3 職種 ／ 4 発展）
└── <NN>_<まとまり>/              関連するページのまとまり
    └── <NN>_<ページ>/            1 ページ分
        ├── README.md                    表紙
        ├── 00_originals/                原本
        ├── 01_source.md                 本文の複製（解説メモの入力）
        ├── 02_explanation_memo.md       解説メモ
        ├── 11_question_and_answer.md    FAQ
        ├── 12_LLM_prompts_as_guide.md   LLM 用プロンプト
        ├── docs/                        スライド（MD・HTML）
        └── .work/                       中間ファイル（git では追跡しない）
```

### コースのフォルダ構成

`courses/` の直下には、29 コースの概要の `README.md`（学ぶ順・所要時間・既存ステップとの対応）と、レッスン 411 件（Claude 101・Cowork 入門の 27 件を除く）の一覧の `lessons.csv` がある。その下に、コースの区分ごとのフォルダ（c1 旅を始める ／ c2 製品を学ぶ ／ c3 AI に精通する ／ c4 API で構築する）が並ぶ。

```
c<N>_<名前>/                     コースの区分
└── <NN>_<コース>/                1 コース分
    ├── README.md                       コースの表紙
    ├── 00_course-overview/             ★ コース単位の 1 式（全コースにある）
    │   ├── README.md                       表紙
    │   ├── 01_source.md                    本文の複製（解説メモの入力）
    │   ├── 02_explanation_memo.md          解説メモ
    │   ├── 11_question_and_answer.md       FAQ
    │   ├── 12_LLM_prompts_as_guide.md      LLM 用プロンプト
    │   ├── 00_originals/<コース>.md        レッスン原本を連結した 1 ファイル
    │   ├── 00_lessons/NN_<レッスン>.md     レッスン原本 1 件ずつ（取得したままの記事。メモではない）
    │   ├── docs/                           スライド（MD・HTML）
    │   └── .work/                          作業用
    └── <NN>_<レッスン>/                ★ レッスン単位の 1 式（優先のコースだけ）
        └── README.md, 00_originals/, 01_source.md, 02〜12 のメモ, docs/, .work/
```

- コース単位の 1 式だけを持つのは、c3・c4 のコース（c3-13〜24、c4-25〜29）と、c1-04・c1-05、c2-07・08・12。レッスンごとの解説は、コース単位の解説メモの中にまとめてある。
- レッスン単位の 1 式も持つのは、c1-02（12）・c2-06（9）・c2-09（4）・c2-10（6）・c2-11（14）の 45 件。この 5 コースは、`00_course-overview/` と `<NN>_<レッスン>/` の両方がある。
- c1-01（Claude 101）と c1-03（Cowork）は保留で、既存の `steps/s1_basics/`・`steps/s4_advanced/` を使う。

</details>

-----
<a id="s0"></a>[toTop](#totoppage)
## ステップ 0：入口（`steps/s0_intro/`）

| ID | ページ | 分 | 種類 | 状態 | 学習済みの日 | 備考 |
|---|---|---|---|---|---|---|
| 0-1 | [学ぶ（/learning 入口）](steps/s0_intro/01_claude-ai-learning/01_learning/README.md) | － | 学習・ビジネス | 完了 |  | Chrome で読む。ボタンは押さない |
| 0-2 | [Claude 101（コースのトップ）](steps/s0_intro/02_academy-courses-claude-101/01_claude-101/README.md) | 150 | 学習・ビジネス | 完了 |  |  |
| 0-3 | [Claudeを使い始める](steps/s0_intro/03_academy-tutorials/01_getting-started-with-claude/README.md) | 5 | 技術・ハウツー | 完了 |  |  |
| 0-4 | [Coworkを3つのステップで始める](steps/s0_intro/03_academy-tutorials/02_get-started-in-claude-cowork-in-three-steps/README.md) | 4 | 技術・ハウツー | 完了 |  | 旧名称の題名 |
| 0-5 | [Coworkで最初のタスクを委任する](steps/s0_intro/03_academy-tutorials/03_delegating-your-first-task-in-claude-cowork/README.md) | 4 | 技術・ハウツー | 完了 |  | 旧名称の題名 |
| 0-6 | [Claudeをカスタマイズする](steps/s0_intro/03_academy-tutorials/04_customize-claude-cowork/README.md) | 7 | 技術・ハウツー | 完了 |  | 2-1 と同じページ（実体はここ） |

-----
<a id="s1"></a>[toTop](#totoppage)
## ステップ 1：基礎（Claude 101）（`steps/s1_basics/`）

| ID | ページ | 分 | 種類 | 状態 | 学習済みの日 | 備考 |
|---|---|---|---|---|---|---|
| 1-1 | [Claudeとは何ですか？](steps/s1_basics/01_academy-courses-claude-101/01_what-is-claude/README.md) | 5 | 学習・ビジネス | 完了 |  |  |
| 1-2 | [Claudeとの最初の会話](steps/s1_basics/01_academy-courses-claude-101/02_your-first-conversation-with-claude/README.md) | 15 | 学習・ビジネス | 完了 |  |  |
| 1-3 | [より良い結果を得る](steps/s1_basics/01_academy-courses-claude-101/03_getting-better-results/README.md) | 10 | 学習・ビジネス | 完了 |  |  |
| 1-4 | [デスクトップでClaudeとどのように仕事をするか](steps/s1_basics/01_academy-courses-claude-101/04_claude-desktop-app-chat-cowork-code/README.md) | 10 | 学習・ビジネス | 完了 |  |  |
| 1-5 | [プロジェクト入門](steps/s1_basics/01_academy-courses-claude-101/05_introduction-to-projects/README.md) | 15 | 学習・ビジネス | 完了 |  |  |
| 1-6 | [アーティファクトで作成する](steps/s1_basics/01_academy-courses-claude-101/06_creating-with-artifacts/README.md) | 10 | 学習・ビジネス | 完了 |  |  |
| 1-7 | [スキルを活用する](steps/s1_basics/01_academy-courses-claude-101/07_working-with-skills/README.md) | 15 | 学習・ビジネス | 完了 |  |  |
| 1-8 | [ツールを接続する](steps/s1_basics/01_academy-courses-claude-101/08_connecting-your-tools/README.md) | 15 | 学習・ビジネス | 完了 |  |  |
| 1-9 | [Enterprise Search（Team・Enterprise 向け）](steps/s1_basics/01_academy-courses-claude-101/09_enterprise-search/README.md) | 15 | 学習・ビジネス | 完了 |  | プラン条件（Team・Enterprise）を照合する |
| 1-10 | [深掘り調査のためのリサーチ機能（有料）](steps/s1_basics/01_academy-courses-claude-101/10_research-mode-for-deep-dives/README.md) | 10 | 学習・ビジネス | 完了 |  | プラン条件（有料）を照合する |
| 1-11 | [Claudeの活用例：職種別ユースケース](steps/s1_basics/01_academy-courses-claude-101/11_claude-in-action-use-cases-by-role/README.md) | 2 | 学習・ビジネス | 完了 |  |  |
| 1-12 | [Claudeを活用するその他の方法](steps/s1_basics/01_academy-courses-claude-101/12_other-ways-to-work-with-claude/README.md) | 15 | 学習・ビジネス | 完了 |  |  |
| 1-13 | [次のステップ](steps/s1_basics/01_academy-courses-claude-101/13_what-s-next/README.md) | 2 | 学習・ビジネス | 完了 |  |  |
| 1-14 | [コースクイズ](steps/s1_basics/01_academy-courses-claude-101/14_certificate-of-completion/README.md) | 8 | 学習・ビジネス | 薄いページ |  | 本文なし（題名とクイズ 8 分だけ） |
| 1-15 | [修了バッジ](steps/s1_basics/01_academy-courses-claude-101/15_badge/README.md) | － | 学習・ビジネス | 失敗 |  | 取得できない: REASON=JS_RENDERED |

-----
<a id="s2"></a>[toTop](#totoppage)
## ステップ 2：道具を整える（`steps/s2_tools/`）

| ID | ページ | 分 | 種類 | 状態 | 学習済みの日 | 備考 |
|---|---|---|---|---|---|---|
| 2-1 | [Claudeをカスタマイズする](steps/s2_tools/01_academy-tutorials/01_customize-claude-cowork/README.md) | 7 | 技術・ハウツー | 重複 |  | 0-6 と同じページ（実体は 0-6）。解説は作らない |
| 2-2 | [Projectsの概要](steps/s2_tools/01_academy-tutorials/02_intro-to-projects/README.md) | 7 | 技術・ハウツー | 薄いページ |  | 本文 111 字（薄いページ。解説は作らない） |
| 2-3 | [Skillsを使ってClaudeにあなたの仕事の進め方を教える](steps/s2_tools/01_academy-tutorials/03_teach-claude-your-way-of-working-using-skills/README.md) | － | 技術・ハウツー | 完了 |  | M1 の実例。本文に分数なし（学習メモの目安は 11） |

-----
<a id="s3"></a>[toTop](#totoppage)
## ステップ 3：職種で習熟（`steps/s3_roles/`）

| ID | ページ | 分 | 種類 | 状態 | 学習済みの日 | 備考 |
|---|---|---|---|---|---|---|
| 3-01-01 | [マーケティングの役割ページ](steps/s3_roles/01_marketing/01_roles-marketing/README.md) | － | 学習・ビジネス | 完了 |  | 本文 1053 字（解説はこれから作る。Chrome で読んだ原本） |
| 3-01-02 | [マーケティング：キャンペーンブリーフ（★1）](steps/s3_roles/01_marketing/02_campaign-brief/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1972 字（解説はこれから作る） |
| 3-01-03 | [マーケティング：ブランドに沿ったコンテンツ（★2）](steps/s3_roles/01_marketing/03_on-brand-content/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1716 字（解説はこれから作る） |
| 3-01-04 | [マーケティング：チャネル横断で再利用（★3）](steps/s3_roles/01_marketing/04_repurpose-content/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1613 字（解説はこれから作る） |
| 3-02-01 | [営業の役割ページ](steps/s3_roles/02_sales/01_roles-sales/README.md) | － | 学習・ビジネス | 完了 |  | 本文 834 字（解説はこれから作る。Chrome で読んだ原本） |
| 3-02-02 | [営業：アカウントリサーチ（★1）](steps/s3_roles/02_sales/02_account-research-brief/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 2026 字（解説はこれから作る） |
| 3-02-03 | [営業：商談準備（★2）](steps/s3_roles/02_sales/03_call-prep-sheet/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1943 字（解説はこれから作る） |
| 3-02-04 | [営業：通話記録テーマ抽出（★3）](steps/s3_roles/02_sales/04_transcript-themes/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1806 字（解説はこれから作る） |
| 3-03-01 | [オペレーションの役割ページ](steps/s3_roles/03_operations/01_roles-operations/README.md) | － | 学習・ビジネス | 完了 |  | 本文 702 字（解説はこれから作る。Chrome で読んだ原本） |
| 3-03-02 | [オペレーション：ワークフロー改善プランナー（★1）](steps/s3_roles/03_operations/02_workflow-improvement-planner/README.md) | 16 | 技術・ハウツー | 完了 |  | 本文 3013 字（解説はこれから作る） |
| 3-03-03 | [オペレーション：ベンダー交渉の準備（★2）](steps/s3_roles/03_operations/03_vendor-negotiation/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1543 字（解説はこれから作る） |
| 3-03-04 | [オペレーション：監査向けの文書準備（★3）](steps/s3_roles/03_operations/04_prep-scattered-documents-for-a-compliance-audit/README.md) | 14 | 技術・ハウツー | 完了 |  | 本文 2205 字（解説はこれから作る） |
| 3-04-01 | [人事の役割ページ](steps/s3_roles/04_hr/01_roles-hr/README.md) | － | 学習・ビジネス | 完了 |  | 本文 544 字（解説はこれから作る。Chrome で読んだ原本） |
| 3-04-02 | [人事：オンボーディングガイド（★1）](steps/s3_roles/04_hr/02_create-new-hire-onboarding-guides/README.md) | 15 | 技術・ハウツー | 完了 |  | 本文 2789 字（解説はこれから作る） |
| 3-04-03 | [人事：新ポジション開設（★2）](steps/s3_roles/04_hr/03_open-new-role/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1792 字（解説はこれから作る） |
| 3-04-04 | [人事：サーベイからアクションプラン（★3）](steps/s3_roles/04_hr/04_engagement-survey-themes/README.md) | 11 | 技術・ハウツー | 完了 |  | 本文 1825 字（解説はこれから作る） |
| 3-05-01 | [プロダクトの役割ページ](steps/s3_roles/05_product/01_roles-product/README.md) | － | 学習・ビジネス | 完了 |  | 本文 794 字（解説はこれから作る。Chrome で読んだ原本） |
| 3-05-02 | [プロダクト：PRD 作成（★1）](steps/s3_roles/05_product/02_prd-from-a-one-pager/README.md) | 6 | 技術・ハウツー | 完了 |  | 本文 1551 字（解説はこれから作る） |
| 3-05-03 | [プロダクト：フィードバック統合（★2）](steps/s3_roles/05_product/03_feedback-synthesis/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1870 字（解説はこれから作る） |
| 3-05-04 | [プロダクト：メトリクスのナラティブ化（★3）](steps/s3_roles/05_product/04_metrics-narrative/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1775 字（解説はこれから作る） |
| 3-06-01 | [デザインの役割ページ](steps/s3_roles/06_design/01_roles-design/README.md) | － | 学習・ビジネス | 完了 |  | 本文 854 字（解説はこれから作る。Chrome で読んだ原本） |
| 3-06-02 | [デザイン：ブランドアセット（★1）](steps/s3_roles/06_design/02_create-brand-assets/README.md) | 13 | 技術・ハウツー | 完了 |  | 本文 3048 字（解説はこれから作る） |
| 3-06-03 | [デザイン：デザイン仕様書（★2）](steps/s3_roles/06_design/03_design-spec-from-threads/README.md) | 12 | 技術・ハウツー | 完了 |  | 本文 1743 字（解説はこれから作る） |
| 3-06-04 | [デザイン：インタビュー統合（★3）](steps/s3_roles/06_design/04_uxr-synthesis/README.md) | 12 | 技術・ハウツー | 完了 |  | 本文 1747 字（解説はこれから作る） |
| 3-07-01 | [財務の役割ページ](steps/s3_roles/07_finance/01_roles-finance/README.md) | － | 学習・ビジネス | 完了 |  | 本文 1399 字（解説はこれから作る。Chrome で読んだ原本） |
| 3-07-02 | [財務：差異を説明（★1）](steps/s3_roles/07_finance/02_explain-a-variance/README.md) | 12 | 技術・ハウツー | 完了 |  | 本文 1677 字（解説はこれから作る） |
| 3-07-03 | [財務：ビジネスの財務を整理（★2）](steps/s3_roles/07_finance/03_organize-your-business-finances/README.md) | 13 | 技術・ハウツー | 完了 |  | 本文 2188 字（解説はこれから作る） |
| 3-07-04 | [財務：差異から経営層向けスライド（★3）](steps/s3_roles/07_finance/04_variance-exec-slides/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1606 字（解説はこれから作る） |
| 3-08-01 | [法務の役割ページ](steps/s3_roles/08_legal/01_roles-legal/README.md) | － | 学習・ビジネス | 完了 |  | 本文 761 字（解説はこれから作る。Chrome で読んだ原本） |
| 3-08-02 | [法務：法律リサーチ（★1）](steps/s3_roles/08_legal/02_legal-research-memo/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 2097 字（解説はこれから作る） |
| 3-08-03 | [法務：規制とコンプライアンス（★2）](steps/s3_roles/08_legal/03_regulatory-analysis/README.md) | 11 | 技術・ハウツー | 完了 |  | 本文 2113 字（解説はこれから作る） |
| 3-08-04 | [法務：Projects で法務ワークフロー整理（★3）](steps/s3_roles/08_legal/04_organize-your-legal-workflows-using-projects/README.md) | 16 | 技術・ハウツー | 完了 |  | 本文 3479 字（解説はこれから作る） |
| 3-09-01 | [研究の役割ページ](steps/s3_roles/09_research/01_roles-research/README.md) | － | 学習・ビジネス | 完了 |  | 本文 928 字（解説はこれから作る。Chrome で読んだ原本） |
| 3-09-02 | [研究：文献レビュー計画（★1）](steps/s3_roles/09_research/02_plan-your-literature-review/README.md) | 15 | 技術・ハウツー | 完了 |  | 本文 2685 字（解説はこれから作る） |
| 3-09-03 | [研究：生データから統計を検証（★2）](steps/s3_roles/09_research/03_verify-statistics-from-raw-data/README.md) | 16 | 技術・ハウツー | 完了 |  | 本文 2956 字（解説はこれから作る） |
| 3-09-04 | [研究：助成金の選択肢（★3）](steps/s3_roles/09_research/04_work-through-grant-options-in-chat-with-claude/README.md) | 14 | 技術・ハウツー | 完了 |  | 本文 1797 字（解説はこれから作る） |
| 3-10-01 | [エンジニアリングの役割ページ](steps/s3_roles/10_engineering/01_roles-engineering/README.md) | － | 学習・ビジネス | 完了 |  | 本文 794 字（解説はこれから作る。Chrome で読んだ原本） |
| 3-10-02 | [エンジニアリング：設計書（RFC）（★1）](steps/s3_roles/10_engineering/02_design-doc/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1822 字（解説はこれから作る） |
| 3-10-03 | [エンジニアリング：ポストモーテム（★2）](steps/s3_roles/10_engineering/03_incident-postmortem/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1668 字（解説はこれから作る） |
| 3-10-04 | [エンジニアリング：オンコール引き継ぎ（★3）](steps/s3_roles/10_engineering/04_oncall-handoff-brief/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1745 字（解説はこれから作る） |
| 3-11-01 | [データの役割ページ](steps/s3_roles/11_data/01_roles-data/README.md) | － | 学習・ビジネス | 完了 |  | 本文 425 字（解説はこれから作る。Chrome で読んだ原本） |
| 3-11-02 | [データ：アドホックなデータ質問に答える（★1）](steps/s3_roles/11_data/02_answer-the-adhoc/README.md) | 10 | 技術・ハウツー | 完了 |  | 本文 1885 字（解説はこれから作る） |

-----
<a id="s4"></a>[toTop](#totoppage)
## ステップ 4：発展（`steps/s4_advanced/`）

| ID | ページ | 分 | 種類 | 状態 | 学習済みの日 | 備考 |
|---|---|---|---|---|---|---|
| 4-1 | [AI Fluency: Framework and foundations](steps/s4_advanced/01_academy-courses/01_ai-fluency-framework-foundations/README.md) | 240 | 学習・ビジネス | 完了 |  | 本文 2051 字（解説はこれから作る） |
| 4-2 | [AI capabilities and limitations](steps/s4_advanced/01_academy-courses/02_ai-capabilities-and-limitations/README.md) | 210 | 学習・ビジネス | 完了 |  | 本文 1314 字（解説はこれから作る） |
| 4-3 | [Introduction to Claude Cowork](steps/s4_advanced/01_academy-courses/03_introduction-to-claude-cowork/README.md) | 150 | 学習・ビジネス | 完了 |  | 本文 313 字（解説はこれから作る） |
| 4-4 | [Claude for personal use（コレクション）](steps/s4_advanced/02_academy-collections/01_claude-for-you/README.md) | － | 学習・ビジネス | 薄いページ |  | 本文 182 字（薄いページ。解説は作らない） |
| 4-5 | [Claude for work（コレクション）](steps/s4_advanced/02_academy-collections/02_claude-for-work/README.md) | － | 学習・ビジネス | 薄いページ |  | 本文 180 字（薄いページ。解説は作らない） |

-----
<a id="s9"></a>[toTop](#totoppage)
## ステップ 9：追加（台帳の対象外で、URL を渡して作ったもの）（`steps/s9_added/`）

| ID | ページ | 分 | 種類 | 状態 | 学習済みの日 | 備考 |
|---|---|---|---|---|---|---|
| 9-add-072 | [creating-your-first-skill](steps/s9_added/01_added/01_creating-your-first-skill/README.md) | － | 技術・ハウツー | 薄いページ |  | 本文 138 字（ナビとフッターを除く。動画のみ）。薄いページのため、解説は作らない |
| 9-add-073 | [configuration-and-multi-file-skills](steps/s9_added/01_added/03_configuration-and-multi-file-skills/README.md) | － | 技術・ハウツー | 完了 |  | 本文 380 字（ナビを除く。訂正の注記を含む）。動画が中心。【本文が短い】 |

-----
<a id="c1"></a>[toTop](#totoppage)
## コース c1_getting-started：旅を始める（`courses/c1_getting-started/`）

| ID | ページ | 分 | 種類 | 状態 | 学習済みの日 | 備考 |
|---|---|---|---|---|---|---|
| c1-02 | [Claude Code 101](courses/c1_getting-started/02_claude-code-101/00_course-overview/README.md) | 90 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 21880 字）。解説メモ・スライドは未作成 |
| c1-02-01 | [Claude Codeとは？（Claude Code 101 のレッスン 1）](courses/c1_getting-started/02_claude-code-101/01_what-is-claude-code/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c1-02-02 | [Claude Codeの仕組み（Claude Code 101 のレッスン 2）](courses/c1_getting-started/02_claude-code-101/02_how-claude-code-works/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c1-02-03 | [Claude Codeのインストール（Claude Code 101 のレッスン 3）](courses/c1_getting-started/02_claude-code-101/03_installing-claude-code/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c1-02-04 | [初めてのプロンプト（Claude Code 101 のレッスン 4）](courses/c1_getting-started/02_claude-code-101/04_your-first-prompt/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c1-02-05 | [探索 → 計画 → コーディング → コミットのワークフロー（Claude Code 101 のレッスン 5）](courses/c1_getting-started/02_claude-code-101/05_the-explore-plan-code-commit-workflow/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c1-02-06 | [コンテキスト管理（Claude Code 101 のレッスン 6）](courses/c1_getting-started/02_claude-code-101/06_context-management/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c1-02-07 | [コードレビュー（Claude Code 101 のレッスン 7）](courses/c1_getting-started/02_claude-code-101/07_code-review/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c1-02-08 | [CLAUDE.mdファイル（Claude Code 101 のレッスン 8）](courses/c1_getting-started/02_claude-code-101/08_the-claude-md-file/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c1-02-09 | [サブエージェント（Claude Code 101 のレッスン 9）](courses/c1_getting-started/02_claude-code-101/09_subagents/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c1-02-10 | [Skills（Claude Code 101 のレッスン 10）](courses/c1_getting-started/02_claude-code-101/10_skills/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c1-02-11 | [MCP（Claude Code 101 のレッスン 11）](courses/c1_getting-started/02_claude-code-101/11_mcp/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c1-02-12 | [フック（Claude Code 101 のレッスン 12）](courses/c1_getting-started/02_claude-code-101/12_hooks/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c1-04 | [Claude Tag入門](courses/c1_getting-started/04_introduction-to-claude-tag/00_course-overview/README.md) | 150 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 27220 字）。解説メモ・スライドは未作成 |
| c1-05 | [Claude Platform 101](courses/c1_getting-started/05_claude-platform-101/00_course-overview/README.md) | 90 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 40436 字）。解説メモ・スライドは未作成 |

-----
<a id="c2"></a>[toTop](#totoppage)
## コース c2_products：製品を学ぶ（`courses/c2_products/`）

| ID | ページ | 分 | 種類 | 状態 | 学習済みの日 | 備考 |
|---|---|---|---|---|---|---|
| c2-09 | [サブエージェント入門](courses/c2_products/09_introduction-to-subagents/00_course-overview/README.md) | 45 | 学習・ビジネス | 完了 |  | コース単位。レッスン 4 件を取得・連結し、解説メモ 5 本・スライド 8 枚を作成（レッスンは lessons.csv で管理） |
| c2-09-01 | [サブエージェントとは?（サブエージェント入門 のレッスン 1）](courses/c2_products/09_introduction-to-subagents/01_what-are-subagents/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-09-02 | [サブエージェントを作成する（サブエージェント入門 のレッスン 2）](courses/c2_products/09_introduction-to-subagents/02_creating-a-subagent/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-09-03 | [効果的なサブエージェントの設計（サブエージェント入門 のレッスン 3）](courses/c2_products/09_introduction-to-subagents/03_designing-effective-subagents/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-09-04 | [サブエージェントを効果的に使う（サブエージェント入門 のレッスン 4）](courses/c2_products/09_introduction-to-subagents/04_using-subagents-effectively/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-06 | [実践Claude Code](courses/c2_products/06_claude-code-in-action/00_course-overview/README.md) | 60 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 29402 字）。解説メモ・スライドは未作成 |
| c2-06-01 | [長時間セッションを操縦する（実践Claude Code のレッスン 1）](courses/c2_products/06_claude-code-in-action/01_steering-long-sessions/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-06-02 | [Claudeが実際に従うCLAUDE.mdの書き方（実践Claude Code のレッスン 2）](courses/c2_products/06_claude-code-in-action/02_a-claude-md-that-follows/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-06-03 | [検証スキル（実践Claude Code のレッスン 3）](courses/c2_products/06_claude-code-in-action/03_verification-skills/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-06-04 | [権限モード（実践Claude Code のレッスン 4）](courses/c2_products/06_claude-code-in-action/04_permission-modes/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-06-05 | [フック（実践Claude Code のレッスン 5）](courses/c2_products/06_claude-code-in-action/05_hooks/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-06-06 | [スケジュールタスクとヘッドレス（実践Claude Code のレッスン 6）](courses/c2_products/06_claude-code-in-action/06_routines-and-headless/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-06-07 | [GitHub Actionsとコードレビュー（実践Claude Code のレッスン 7）](courses/c2_products/06_claude-code-in-action/07_github-actions-and-code-review/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-06-08 | [信頼する：無人実行の検証（実践Claude Code のレッスン 8）](courses/c2_products/06_claude-code-in-action/08_trust-it-verifying-unsupervised-runs/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-06-09 | [プラグイン（実践Claude Code のレッスン 9）](courses/c2_products/06_claude-code-in-action/09_plugins/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-07 | [Model Context Protocol入門](courses/c2_products/07_introduction-to-model-context-protocol/00_course-overview/README.md) | 60 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 17058 字）。解説メモ・スライドは未作成 |
| c2-08 | [Model Context Protocol: 高度なトピック](courses/c2_products/08_model-context-protocol-advanced-topics/00_course-overview/README.md) | 90 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 2449 字）。解説メモ・スライドは未作成 |
| c2-10 | [Agent Skills入門](courses/c2_products/10_introduction-to-agent-skills/00_course-overview/README.md) | 60 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 19014 字）。解説メモ・スライドは未作成 |
| c2-10-01 | [Skillsとは？（Agent Skills入門 のレッスン 1）](courses/c2_products/10_introduction-to-agent-skills/01_what-are-skills/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-10-02 | [最初のスキルを作成する（Agent Skills入門 のレッスン 2）](courses/c2_products/10_introduction-to-agent-skills/02_creating-your-first-skill/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-10-03 | [設定と複数ファイルスキル（Agent Skills入門 のレッスン 3）](courses/c2_products/10_introduction-to-agent-skills/03_configuration-and-multi-file-skills/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-10-04 | [Skillsとその他のClaude Code機能の比較（Agent Skills入門 のレッスン 4）](courses/c2_products/10_introduction-to-agent-skills/04_skills-vs-other-claude-code-features/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-10-05 | [スキルを共有する（Agent Skills入門 のレッスン 5）](courses/c2_products/10_introduction-to-agent-skills/05_sharing-skills/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-10-06 | [スキルのトラブルシューティング（Agent Skills入門 のレッスン 6）](courses/c2_products/10_introduction-to-agent-skills/06_troubleshooting-skills/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11 | [AIネイティブSDLCプレイブック](courses/c2_products/11_ai-native-sdlc-playbook/00_course-overview/README.md) | 90 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 55363 字）。解説メモ・スライドは未作成 |
| c2-11-01 | [何が変わり、どこから始めるか（AIネイティブSDLCプレイブック のレッスン 1）](courses/c2_products/11_ai-native-sdlc-playbook/01_introduction/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11-02 | [intent.mdとして記録する（AIネイティブSDLCプレイブック のレッスン 2）](courses/c2_products/11_ai-native-sdlc-playbook/02_capture-intent/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11-03 | [要件と設計（AIネイティブSDLCプレイブック のレッスン 3）](courses/c2_products/11_ai-native-sdlc-playbook/03_requirements-and-design/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11-04 | [Claude Codeのプランモードをデフォルトの出発点にする（AIネイティブSDLCプレイブック のレッスン 4）](courses/c2_products/11_ai-native-sdlc-playbook/04_plan-mode/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11-05 | [CLAUDE.mdについて（AIネイティブSDLCプレイブック のレッスン 5）](courses/c2_products/11_ai-native-sdlc-playbook/05_claude-md/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11-06 | [組織の知識としてのSkills（AIネイティブSDLCプレイブック のレッスン 6）](courses/c2_products/11_ai-native-sdlc-playbook/06_skills-as-institutional-knowledge/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11-07 | [並列セッションとサブエージェント（AIネイティブSDLCプレイブック のレッスン 7）](courses/c2_products/11_ai-native-sdlc-playbook/07_parallel-sessions-and-subagents/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11-08 | [Claudeにフィードバックループを与える（AIネイティブSDLCプレイブック のレッスン 8）](courses/c2_products/11_ai-native-sdlc-playbook/08_give-claude-a-feedback-loop/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11-09 | [CIにおける継続的評価（AIネイティブSDLCプレイブック のレッスン 9）](courses/c2_products/11_ai-native-sdlc-playbook/09_continuous-evals-in-ci/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11-10 | [PRレビューループにおけるAI（AIネイティブSDLCプレイブック のレッスン 10）](courses/c2_products/11_ai-native-sdlc-playbook/10_ai-in-the-pr-review-loop/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11-11 | [承認ゲートとしてのフック（AIネイティブSDLCプレイブック のレッスン 11）](courses/c2_products/11_ai-native-sdlc-playbook/11_hooks-as-approval-gates/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11-12 | [CI/CD統合とデプロイ（AIネイティブSDLCプレイブック のレッスン 12）](courses/c2_products/11_ai-native-sdlc-playbook/12_ci-cd-integration-and-deployment/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11-13 | [メトリクスのループを閉じる（AIネイティブSDLCプレイブック のレッスン 13）](courses/c2_products/11_ai-native-sdlc-playbook/13_closing-the-loop-on-metrics/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-11-14 | [結びの言葉とリソース（AIネイティブSDLCプレイブック のレッスン 14）](courses/c2_products/11_ai-native-sdlc-playbook/14_closing-thoughts-and-resources/README.md) | － | 学習・ビジネス | 完了 |  | フェーズ B：レッスン単位 |
| c2-12 | [Claude Enterpriseを自信を持って導入する：ロールアウトを形作る5つの決定](courses/c2_products/12_deploying-claude-enterprise-with-confidence/00_course-overview/README.md) | 150 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 61698 字）。解説メモ・スライドは未作成 |

-----
<a id="c3"></a>[toTop](#totoppage)
## コース c3_ai-fluency：AI に精通する（`courses/c3_ai-fluency/`）

| ID | ページ | 分 | 種類 | 状態 | 学習済みの日 | 備考 |
|---|---|---|---|---|---|---|
| c3-13 | [AI Fluency: Framework and foundations](courses/c3_ai-fluency/13_ai-fluency-framework-foundations/00_course-overview/README.md) | 240 | 学習・ビジネス | 完了 |  | レッスン 14 件を連結（各レッスン本文の合計 21014 字）。URL は 4-1（コースのトップだけ）と同じで、こちらはレッスンを連結したコース単位。基準コース |
| c3-14 | [AI capabilities and limitations](courses/c3_ai-fluency/14_ai-capabilities-and-limitations/00_course-overview/README.md) | 210 | 学習・ビジネス | 完了 |  | レッスン 13 件を連結（各レッスン本文の合計 15121 字。本文の短いレッスン 3 件：L05・L07・L11）。URL は 4-2（コースのトップだけ）と同じ。基準コース |
| c3-15 | [効果的な人間とエージェントのチームを構築する（ベータ）](courses/c3_ai-fluency/15_building-effective-human-agent-teams/00_course-overview/README.md) | 45 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 7014 字）。解説メモ・スライドは未作成 |
| c3-16 | [ビルダーのためのAI活用力](courses/c3_ai-fluency/16_ai-fluency-for-builders/00_course-overview/README.md) | 180 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 11839 字）。解説メモ・スライドは未作成 |
| c3-17 | [クリエイティブワークのためのAI活用力](courses/c3_ai-fluency/17_ai-fluency-for-creative-work/00_course-overview/README.md) | 300 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 6800 字）。解説メモ・スライドは未作成 |
| c3-18 | [教育者のためのAI活用力](courses/c3_ai-fluency/18_ai-fluency-for-educators/00_course-overview/README.md) | 90 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 7494 字）。解説メモ・スライドは未作成 |
| c3-19 | [pK–12教育者のためのAI活用力](courses/c3_ai-fluency/19_ai-fluency-for-k-12-educators/00_course-overview/README.md) | 180 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 3599 字）。解説メモ・スライドは未作成 |
| c3-20 | [pK-12向けAI活用力トレーナー養成](courses/c3_ai-fluency/20_ai-fluency-for-pk-12-train-the-trainer/00_course-overview/README.md) | 45 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 2443 字）。解説メモ・スライドは未作成 |
| c3-21 | [AI活用力を教える](courses/c3_ai-fluency/21_teaching-ai-fluency/00_course-overview/README.md) | 270 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 10452 字）。解説メモ・スライドは未作成 |
| c3-22 | [非営利団体向けAI活用力](courses/c3_ai-fluency/22_ai-fluency-for-nonprofits/00_course-overview/README.md) | 240 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 15689 字）。解説メモ・スライドは未作成 |
| c3-23 | [中小企業のためのAI活用力](courses/c3_ai-fluency/23_ai-fluency-for-small-businesses/00_course-overview/README.md) | 210 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 13029 字）。解説メモ・スライドは未作成 |
| c3-24 | [学生向けAI活用力](courses/c3_ai-fluency/24_ai-fluency-for-students/00_course-overview/README.md) | 180 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 7237 字）。解説メモ・スライドは未作成 |

-----
<a id="c4"></a>[toTop](#totoppage)
## コース c4_api：API で構築する（`courses/c4_api/`）

| ID | ページ | 分 | 種類 | 状態 | 学習済みの日 | 備考 |
|---|---|---|---|---|---|---|
| c4-25 | [Claude APIで構築する](courses/c4_api/25_building-with-the-claude-api/00_course-overview/README.md) | 540 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 122835 字）。解説メモ・スライドは未作成 |
| c4-26 | [Messages API を使ったツール使用](courses/c4_api/26_tool-use-with-the-messages-api/00_course-overview/README.md) | 90 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 27251 字）。解説メモ・スライドは未作成 |
| c4-27 | [評価（Evals）入門](courses/c4_api/27_introduction-to-evals/00_course-overview/README.md) | 60 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 19949 字）。解説メモ・スライドは未作成 |
| c4-28 | [Amazon BedrockでのClaude](courses/c4_api/28_claude-with-amazon-bedrock/00_course-overview/README.md) | 480 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 117577 字）。解説メモ・スライドは未作成 |
| c4-29 | [Google Cloud上のClaude](courses/c4_api/29_claude-with-google-cloud-s-vertex-ai/00_course-overview/README.md) | 510 | 学習・ビジネス | 完了 |  | レッスン原本を取得・連結（本文 118450 字）。解説メモ・スライドは未作成 |

-----
<a id="note"></a>[toTop](#totoppage)
## note

> このファイルは `tools/build_index.py` が `ledger.csv` から作る。手で直さない（直すなら `ledger.csv`）。

