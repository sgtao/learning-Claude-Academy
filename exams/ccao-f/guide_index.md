###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# CCAO-F 試験ガイドから引く講義メモの索引

[公式の試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) v1.1（2026-12-07 発効、確認日 2026-12-23）の項目から、関係する講義メモと問題を引きます。
項目の説明は、このリポジトリの言葉で短くまとめたものです。正確な内容は、公式のガイドを読んでください。
どの講義が関係するかは、このリポジトリでの判断です。公式の指定ではありません。
このページは `python3 tools/build_topics.py` が `guide_map.json` から作ります。直接は直しません。

-----
## 分野1：タスク定義とプロンプト（15%）

### 1.1 プロンプトの組み立て

役割・背景・依頼・出力の形をそろえ、Claude が知らない事情を渡して、最初の回答から使える形にする。

- [より良い結果を得る（Claude 101 レッスン 3） › 課題への対処・改善の姿勢・Claudeの評価](../../steps/s1_basics/01_academy-courses-claude-101/03_getting-better-results/02_explanation_memo.md#テーマ-課題への対処・改善の姿勢・claudeの評価)
- [Claudeとの最初の会話（Claude 101 レッスン 2） › 最初の会話の進め方](../../steps/s1_basics/01_academy-courses-claude-101/02_your-first-conversation-with-claude/02_explanation_memo.md#テーマ-最初の会話の進め方)
- [AI活用力：フレームワーク&基礎（レッスン原本の連結） › 委任力と記述力](../../courses/c3_ai-fluency/13_ai-fluency-framework-foundations/00_course-overview/02_explanation_memo.md#テーマ-委任力と記述力)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 1.1

問題：Q1・Q2・Q3・Q4

### 1.2 タスクの分解と順序

大きな成果物を段階に分け、順番と途中の確認点を決める。

- [AI活用力：フレームワーク&基礎（レッスン原本の連結） › 委任力と記述力](../../courses/c3_ai-fluency/13_ai-fluency-framework-foundations/00_course-overview/02_explanation_memo.md#テーマ-委任力と記述力)
- [AIの能力と限界（レッスン原本の連結） › ワーキングメモリとステアラビリティ](../../courses/c3_ai-fluency/14_ai-capabilities-and-limitations/00_course-overview/02_explanation_memo.md#テーマ-ワーキングメモリとステアラビリティ)
- [ビルダーのためのAI活用力（レッスン原本の連結） › 委任力と記述力（クリニック待ち時間プロジェクト）](../../courses/c3_ai-fluency/16_ai-fluency-for-builders/00_course-overview/02_explanation_memo.md#テーマ-委任力と記述力-クリニック待ち時間プロジェクト)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 1.2

問題：Q5・Q6・Q7

### 1.3 プロンプトの診断と改善

うまくいかない出力の原因が指示のどこにあるかを見分け、直すか、やり直すか、方法を変えるかを決める。

- [AI活用力：フレームワーク&基礎（レッスン原本の連結） › 評価力と記述・評価のループ](../../courses/c3_ai-fluency/13_ai-fluency-framework-foundations/00_course-overview/02_explanation_memo.md#テーマ-評価力と記述・評価のループ)
- [より良い結果を得る（Claude 101 レッスン 3） › 課題への対処・改善の姿勢・Claudeの評価](../../steps/s1_basics/01_academy-courses-claude-101/03_getting-better-results/02_explanation_memo.md#テーマ-課題への対処・改善の姿勢・claudeの評価)
- [評価（Evals）入門（レッスン原本の連結） › プロンプトを直してから上げる](../../courses/c4_api/27_introduction-to-evals/00_course-overview/02_explanation_memo.md#テーマ-プロンプトを直してから上げる)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 1.3

問題：Q8・Q9・Q10・Q11

-----
## 分野2：出力の評価と品質管理（20%）

### 2.1 出力の評価と目的への適合

出力を要件や原資料と比べて、そのまま使える、直して使う、人が直す、を見分ける。

- [AI活用力：フレームワーク&基礎（レッスン原本の連結） › 評価力と記述・評価のループ](../../courses/c3_ai-fluency/13_ai-fluency-framework-foundations/00_course-overview/02_explanation_memo.md#テーマ-評価力と記述・評価のループ)
- [より良い結果を得る（Claude 101 レッスン 3） › 課題への対処・改善の姿勢・Claudeの評価](../../steps/s1_basics/01_academy-courses-claude-101/03_getting-better-results/02_explanation_memo.md#テーマ-課題への対処・改善の姿勢・claudeの評価)
- [AIの能力と限界（レッスン原本の連結） › 特性の衝突と調整された信頼](../../courses/c3_ai-fluency/14_ai-capabilities-and-limitations/00_course-overview/02_explanation_memo.md#テーマ-特性の衝突と調整された信頼)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 2.1

問題：Q12・Q13・Q14・Q15

### 2.2 ハルシネーションの発見と検証

作られた引用や細部、矛盾、偏りを見つけ、使う前に出所を確かめる。

- [AIの能力と限界（レッスン原本の連結） › 次トークン予測と知識](../../courses/c3_ai-fluency/14_ai-capabilities-and-limitations/00_course-overview/02_explanation_memo.md#テーマ-次トークン予測と知識)
- [AI活用力：フレームワーク&基礎（レッスン原本の連結） › 生成AIの基礎と限界](../../courses/c3_ai-fluency/13_ai-fluency-framework-foundations/00_course-overview/02_explanation_memo.md#テーマ-生成aiの基礎と限界)
- [深掘り調査のためのリサーチ機能（Claude 101 レッスン 10） › リサーチ機能の使いどころと進め方](../../steps/s1_basics/01_academy-courses-claude-101/10_research-mode-for-deep-dives/02_explanation_memo.md#テーマ-リサーチ機能の使いどころと進め方)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 2.2

問題：Q16・Q17・Q18・Q19

### 2.3 確認の深さと引き継ぎ

誤ったときの影響と使い道から、どこまで確かめ、いつ人に引き継ぐかを決める。

- [Claude Tag入門（レッスン原本の連結） › 依頼の書き方と任せる範囲の広げ方](../../courses/c1_getting-started/04_introduction-to-claude-tag/00_course-overview/02_explanation_memo.md#テーマ-依頼の書き方と任せる範囲の広げ方)
- [AIの能力と限界（レッスン原本の連結） › 特性の衝突と調整された信頼](../../courses/c3_ai-fluency/14_ai-capabilities-and-limitations/00_course-overview/02_explanation_memo.md#テーマ-特性の衝突と調整された信頼)

補足：どこで人（専門家）に引き継ぐかを中心に扱う解説メモは見当たりません。上の講義は、リスクに応じた確認と、調整して信頼することを扱います。

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 2.3

問題：Q20・Q21・Q22

### 2.4 出力の調整と形式の選択

読み手と渡し方に合わせて出力を直し、形式を選ぶ（本文、アーティファクト、表、計算結果、文書）。

- [アーティファクトで作成する（Claude 101 レッスン 6） › アーティファクトの作り方・直し方・共有の仕方](../../steps/s1_basics/01_academy-courses-claude-101/06_creating-with-artifacts/02_explanation_memo.md#テーマ-アーティファクトの作り方・直し方・共有の仕方)
- [AIの能力と限界（レッスン原本の連結） › 特性の衝突と調整された信頼](../../courses/c3_ai-fluency/14_ai-capabilities-and-limitations/00_course-overview/02_explanation_memo.md#テーマ-特性の衝突と調整された信頼)
- [学ぶ（Claude Academy のコース、チュートリアル、活用事例） › 会話で作る スライド・文書・ビジュアル](../../steps/s0_intro/01_claude-ai-learning/01_learning/02_explanation_memo.md#テーマ-会話で作る-スライド・文書・ビジュアル)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 2.4

問題：Q23・Q24・Q25

-----
## 分野3：機能・モデル・コンテキストの選択（15%）

### 3.1 機能の選択

仕事に合わせて、チャット、プロジェクト、アーティファクト、リサーチ、スキル、コネクタ、メモリを選び、組み合わせる。

- [デスクトップでClaudeとどのように仕事をするか（Claude 101 レッスン 4） › Chat・Cowork・Codeの3つの形の使い分け](../../steps/s1_basics/01_academy-courses-claude-101/04_claude-desktop-app-chat-cowork-code/02_explanation_memo.md#テーマ-chat・cowork・codeの3つの形の使い分け)
- [プロジェクト入門（Claude 101 レッスン 5） › プロジェクト入門（全体）](../../steps/s1_basics/01_academy-courses-claude-101/05_introduction-to-projects/02_explanation_memo.md#テーマ-プロジェクト入門-全体)
- [スキルを活用する（Claude 101 レッスン 7） › スキルの基本と使い方](../../steps/s1_basics/01_academy-courses-claude-101/07_working-with-skills/02_explanation_memo.md#テーマ-スキルの基本と使い方)
- [ツールを接続する（Claude 101 レッスン 8） › コネクタの仕組み・接続手順・使い方と安全面](../../steps/s1_basics/01_academy-courses-claude-101/08_connecting-your-tools/02_explanation_memo.md#テーマ-コネクタの仕組み・接続手順・使い方と安全面)
- [深掘り調査のためのリサーチ機能（Claude 101 レッスン 10） › リサーチ機能の使いどころと進め方](../../steps/s1_basics/01_academy-courses-claude-101/10_research-mode-for-deep-dives/02_explanation_memo.md#テーマ-リサーチ機能の使いどころと進め方)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 3.1

問題：Q26・Q27・Q28・Q29

### 3.2 モデルとエフォートの選択

品質、速さ、費用の条件から、モデルとエフォート（考える深さ）の水準を選ぶ。

- [評価（Evals）入門（レッスン原本の連結） › 測ってモデルを選ぶ](../../courses/c4_api/27_introduction-to-evals/00_course-overview/02_explanation_memo.md#テーマ-測ってモデルを選ぶ)
- [Claudeとの最初の会話（Claude 101 レッスン 2） › 最初の会話の進め方](../../steps/s1_basics/01_academy-courses-claude-101/02_your-first-conversation-with-claude/02_explanation_memo.md#テーマ-最初の会話の進め方)
- [評価（Evals）入門（レッスン原本の連結） › プロンプトを直してから上げる](../../courses/c4_api/27_introduction-to-evals/00_course-overview/02_explanation_memo.md#テーマ-プロンプトを直してから上げる)

補足：モデルとエフォートの選び方を、claude.ai の利用者向けにまとめて扱う解説メモは見当たりません。最初の会話の講義はモデルの選び方を、評価の講義は API で比べて決める方法を扱います。公式の [エフォートの選び方](https://academy.claude.com/tutorials/how-to-select-the-right-effort-setting-for-claude-cowork-and-chat) もあわせて読んでください。

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 3.2

問題：Q30・Q31・Q32

### 3.3 コンテキストとメモリの管理

長い作業で、やり直す、要約する、プロジェクトに残す、メモリに任せる、を選び、メモリを手入れする。

- [AIの能力と限界（レッスン原本の連結） › ワーキングメモリとステアラビリティ](../../courses/c3_ai-fluency/14_ai-capabilities-and-limitations/00_course-overview/02_explanation_memo.md#テーマ-ワーキングメモリとステアラビリティ)
- [プロジェクト入門（Claude 101 レッスン 5） › プロジェクト入門（全体）](../../steps/s1_basics/01_academy-courses-claude-101/05_introduction-to-projects/02_explanation_memo.md#テーマ-プロジェクト入門-全体)
- [Claude Tag入門（レッスン原本の連結） › メモリ・指示・自発的な動きによる働き方の形づくり](../../courses/c1_getting-started/04_introduction-to-claude-tag/00_course-overview/02_explanation_memo.md#テーマ-メモリ・指示・自発的な動きによる働き方の形づくり)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 3.3

問題：Q33・Q34・Q35

-----
## 分野4：ワークフローの設計と統合（18%）

### 4.1 成果物を仕上げる流れ

調査・分析・計画の成果物を、要件の整理から出所つきの調査、まとめまで通す。

- [深掘り調査のためのリサーチ機能（Claude 101 レッスン 10） › リサーチ機能の使いどころと進め方](../../steps/s1_basics/01_academy-courses-claude-101/10_research-mode-for-deep-dives/02_explanation_memo.md#テーマ-リサーチ機能の使いどころと進め方)
- [研究：文献レビュー計画（★1） › 文献レビューの計画から検証までの流れ](../../steps/s3_roles/09_research/02_plan-your-literature-review/02_explanation_memo.md#テーマ-文献レビューの計画から検証までの流れ)
- [プロダクト：フィードバック統合（★2） › フィードバックを 1 枚の VoC ブリーフにする手順](../../steps/s3_roles/05_product/03_feedback-synthesis/02_explanation_memo.md#テーマ-フィードバックを-1-枚の-voc-ブリーフにする手順)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 4.1

問題：Q36・Q37・Q38

### 4.2 任せ方と業務の再設計

業務の各段階を、Claude に任せる、人が持つ、人が確かめる、に分け、任せすぎに気づく。

- [AI活用力：フレームワーク&基礎（レッスン原本の連結） › 委任力と記述力](../../courses/c3_ai-fluency/13_ai-fluency-framework-foundations/00_course-overview/02_explanation_memo.md#テーマ-委任力と記述力)
- [非営利団体向けAI活用力（レッスン原本の連結） › 自動化・統合・次のステップ](../../courses/c3_ai-fluency/22_ai-fluency-for-nonprofits/00_course-overview/02_explanation_memo.md#テーマ-自動化・統合・次のステップ)
- [中小企業のためのAI活用力（レッスン原本の連結） › データの共有と業務の自動化](../../courses/c3_ai-fluency/23_ai-fluency-for-small-businesses/00_course-overview/02_explanation_memo.md#テーマ-データの共有と業務の自動化)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 4.2

問題：Q39・Q40・Q41・Q42

### 4.3 くり返せるワークフロー

くり返す仕事を、ほかの人にも渡せて、結果がそろう形にする（プロジェクト、スキル、コネクタ）。

- [プロジェクト入門（Claude 101 レッスン 5） › プロジェクト入門（全体）](../../steps/s1_basics/01_academy-courses-claude-101/05_introduction-to-projects/02_explanation_memo.md#テーマ-プロジェクト入門-全体)
- [スキルを活用する（Claude 101 レッスン 7） › スキルの基本と使い方](../../steps/s1_basics/01_academy-courses-claude-101/07_working-with-skills/02_explanation_memo.md#テーマ-スキルの基本と使い方)
- [Skillsを使ってClaudeにあなたの仕事の進め方を教える › Skill で仕事の進め方を渡す](../../steps/s2_tools/01_academy-tutorials/03_teach-claude-your-way-of-working-using-skills/02_explanation_memo.md#テーマ-skill-で仕事の進め方を渡す)
- [ツールを接続する（Claude 101 レッスン 8） › コネクタの仕組み・接続手順・使い方と安全面](../../steps/s1_basics/01_academy-courses-claude-101/08_connecting-your-tools/02_explanation_memo.md#テーマ-コネクタの仕組み・接続手順・使い方と安全面)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 4.3

問題：Q43・Q44・Q45

### 4.4 能力の伝え方

AI に詳しくない関係者に、できることとできないこと、人が見る点を、大げさにも控えめにもせず伝える。

- [AIの能力と限界（レッスン原本の連結） › 導入と生成AIの前提](../../courses/c3_ai-fluency/14_ai-capabilities-and-limitations/00_course-overview/02_explanation_memo.md#テーマ-導入と生成aiの前提)
- [AIの能力と限界（レッスン原本の連結） › 特性の衝突と調整された信頼](../../courses/c3_ai-fluency/14_ai-capabilities-and-limitations/00_course-overview/02_explanation_memo.md#テーマ-特性の衝突と調整された信頼)
- [AIの能力と限界（レッスン原本の連結） › 次トークン予測と知識](../../courses/c3_ai-fluency/14_ai-capabilities-and-limitations/00_course-overview/02_explanation_memo.md#テーマ-次トークン予測と知識)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 4.4

問題：Q46・Q47・Q48

-----
## 分野5：設定とナレッジ管理（15%）

### 5.1 プロジェクトの設定

くり返す用途に合わせて、指示、知識の資料、スキル、メモリを使い分けてプロジェクトを作る。

- [プロジェクト入門（Claude 101 レッスン 5） › プロジェクト入門（全体）](../../steps/s1_basics/01_academy-courses-claude-101/05_introduction-to-projects/02_explanation_memo.md#テーマ-プロジェクト入門-全体)
- [法務：Projects で法務ワークフロー整理（★3） › プロジェクトで法務レビューの基準を一元化する](../../steps/s3_roles/08_legal/04_organize-your-legal-workflows-using-projects/02_explanation_memo.md#テーマ-プロジェクトで法務レビューの基準を一元化する)
- [スキルを活用する（Claude 101 レッスン 7） › スキルの基本と使い方](../../steps/s1_basics/01_academy-courses-claude-101/07_working-with-skills/02_explanation_memo.md#テーマ-スキルの基本と使い方)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 5.1

問題：Q49・Q50・Q51

### 5.2 コネクタとナレッジの管理

必要な情報源をつなぎ、アップロードとコネクタを選び、知識を新しく保って雑音を除く。

- [ツールを接続する（Claude 101 レッスン 8） › コネクタの仕組み・接続手順・使い方と安全面](../../steps/s1_basics/01_academy-courses-claude-101/08_connecting-your-tools/02_explanation_memo.md#テーマ-コネクタの仕組み・接続手順・使い方と安全面)
- [Enterprise Search（Claude 101 レッスン 9） › 組織の知識を横断検索する機能と使い始め方](../../steps/s1_basics/01_academy-courses-claude-101/09_enterprise-search/02_explanation_memo.md#テーマ-組織の知識を横断検索する機能と使い始め方)
- [プロジェクト入門（Claude 101 レッスン 5） › プロジェクト入門（全体）](../../steps/s1_basics/01_academy-courses-claude-101/05_introduction-to-projects/02_explanation_memo.md#テーマ-プロジェクト入門-全体)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 5.2

問題：Q52・Q53

### 5.3 常設の指示の設計

毎回守らせたいことを常設の指示に置き、その都度の依頼と分ける。

- [プロジェクト入門（Claude 101 レッスン 5） › プロジェクト入門（全体）](../../steps/s1_basics/01_academy-courses-claude-101/05_introduction-to-projects/02_explanation_memo.md#テーマ-プロジェクト入門-全体)
- [Claudeをカスタマイズする › Claudeを自分仕様にする道具立て](../../steps/s0_intro/03_academy-tutorials/04_customize-claude-cowork/02_explanation_memo.md#テーマ-claudeを自分仕様にする道具立て)
- [Claude Tag入門（レッスン原本の連結） › メモリ・指示・自発的な動きによる働き方の形づくり](../../courses/c1_getting-started/04_introduction-to-claude-tag/00_course-overview/02_explanation_memo.md#テーマ-メモリ・指示・自発的な動きによる働き方の形づくり)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 5.3

問題：Q54・Q55

### 5.4 設定の保守と劣化

出力の質が落ちた設定を、指示、知識の鮮度、スキル、たまったメモリのどこが原因かで直す。

- [プロジェクト入門（Claude 101 レッスン 5） › プロジェクト入門（全体）](../../steps/s1_basics/01_academy-courses-claude-101/05_introduction-to-projects/02_explanation_memo.md#テーマ-プロジェクト入門-全体)
- [評価（Evals）入門（レッスン原本の連結） › 本番で回し続ける](../../courses/c4_api/27_introduction-to-evals/00_course-overview/02_explanation_memo.md#テーマ-本番で回し続ける)
- [Claude Tag入門（レッスン原本の連結） › メモリ・指示・自発的な動きによる働き方の形づくり](../../courses/c1_getting-started/04_introduction-to-claude-tag/00_course-overview/02_explanation_memo.md#テーマ-メモリ・指示・自発的な動きによる働き方の形づくり)
- [スキルのトラブルシューティング（Agent Skills入門 レッスン 6） › スキルの不調を、原因の種類ごとに切り分ける](../../courses/c2_products/10_introduction-to-agent-skills/06_troubleshooting-skills/02_explanation_memo.md#テーマ-スキルの不調を、原因の種類ごとに切り分ける)

補足：設定の劣化を全体としてまとめて扱う解説メモは見当たりません。上の講義は、指示、メモリ、スキルなど、それぞれの不調の直し方を扱います。

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 5.4

問題：Q56・Q57・Q58

-----
## 分野6：責任ある利用・データ保護・ガバナンス（17%）

### 6.1 用途の適切さの判断

その使い方が適切か、安全策があればよいか、向かないかを、利用ポリシーや任せる範囲から判断する。

- [中小企業のためのAI活用力（レッスン原本の連結） › データの共有と業務の自動化](../../courses/c3_ai-fluency/23_ai-fluency-for-small-businesses/00_course-overview/02_explanation_memo.md#テーマ-データの共有と業務の自動化)
- [スキルを活用する（Claude 101 レッスン 7） › スキルの基本と使い方](../../steps/s1_basics/01_academy-courses-claude-101/07_working-with-skills/02_explanation_memo.md#テーマ-スキルの基本と使い方)
- [中小企業のためのAI活用力（レッスン原本の連結） › AI利用ポリシーと実践](../../courses/c3_ai-fluency/23_ai-fluency-for-small-businesses/00_course-overview/02_explanation_memo.md#テーマ-ai利用ポリシーと実践)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 6.1

問題：Q59・Q60・Q61・Q62

### 6.2 データ保護の実践

機密や個人の情報を分類し、伏せるか匿名にし、アップロードやメモリの扱いを組織の方針に合わせる。

- [非営利団体向けAI活用力（レッスン原本の連結） › プライバシーとデータ分析](../../courses/c3_ai-fluency/22_ai-fluency-for-nonprofits/00_course-overview/02_explanation_memo.md#テーマ-プライバシーとデータ分析)
- [中小企業のためのAI活用力（レッスン原本の連結） › データの共有と業務の自動化](../../courses/c3_ai-fluency/23_ai-fluency-for-small-businesses/00_course-overview/02_explanation_memo.md#テーマ-データの共有と業務の自動化)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 6.2

問題：Q63・Q64・Q65・Q66

### 6.3 規程・倫理・説明責任

使われ方を組織の方針と照らし、偏りや透明性の問題、注意の抜けを見つけて直す。

- [AI活用力：フレームワーク&基礎（レッスン原本の連結） › 倫理的責任とまとめ](../../courses/c3_ai-fluency/13_ai-fluency-framework-foundations/00_course-overview/02_explanation_memo.md#テーマ-倫理的責任とまとめ)
- [中小企業のためのAI活用力（レッスン原本の連結） › AI利用ポリシーと実践](../../courses/c3_ai-fluency/23_ai-fluency-for-small-businesses/00_course-overview/02_explanation_memo.md#テーマ-ai利用ポリシーと実践)
- [ビルダーのためのAI活用力（レッスン原本の連結） › 責任とまとめ](../../courses/c3_ai-fluency/16_ai-fluency-for-builders/00_course-overview/02_explanation_memo.md#テーマ-責任とまとめ)

原本：[試験ガイド](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) の 6.3

問題：Q67・Q68・Q69・Q70
