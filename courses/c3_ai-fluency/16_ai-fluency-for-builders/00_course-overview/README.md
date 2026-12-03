###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：ビルダーのためのAI活用力（レッスン原本の連結）
- `title`: ビルダーのためのAI活用力（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/ai-fluency-for-builders
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
- 1 : L01 ビルダーのためのAI活用力へようこそ（ai-fluency-for-builders）
- 2 : L02 4Dフレームワーク（the-4d-framework）
- 3 : L03 AIの能力と限界（ai-capabilities-and-limitations）
- 4 : L04 委任力とビルダーのツールキット（delegation-the-builder-s-toolkit）
- 5 : L05 記述力と優れたものづくり（description-building-great-things）
- 6 : L06 コードのための評価力（discernment-for-code）
- 7 : L07 ユーザー体験のための評価力（discernment-for-user-experience）
- 8 : L08 自分が作ったものに責任を持つ（stand-behind-what-you-build）
- 9 : L09 まとめと今後の展望（closure-looking-forward）

-----
[toTop](#totoppage)
## 概要
ビルダー（プロダクト担当・デザイナー・メーカー）向けの AI 活用力のコースです。9 レッスンで、4D フレームワーク（委任力・記述力・評価力・倫理的責任）を、「クリニック待ち時間チェッカー」という 1 つのプロジェクトに当てはめて学びます。

-----
[toTop](#totoppage)
## 共通／差分
基準：AI 活用力：フレームワーク&基礎（c3-13）。レッスンを連結した原本（リポジトリの `courses/c3_ai-fluency/13_ai-fluency-framework-foundations/00_course-overview/00_originals/ai-fluency-framework-foundations.md`、L01〜L14）の見出しと本文の主題で照らした（リンクは検査の規則で付けていない）

| レッスン | 区分 | 基準 c3-13 との対応 | 判断の根拠と、このコースの差分 |
|---|---|---|---|
| L01 ようこそ | 共通（主題が同じ。slug は別） | 基準 L01（introduction-to-ai-fluency） | 根拠：AI 活用力の定義と 4D の紹介が中心で、基準 L01 と主題が同じ／差分：ビルダーの定義、ビルダーブリーフの作成 |
| L02 4D フレームワーク | 共通（slug が一致） | 基準 L03（the-4d-framework） | 根拠：同じ slug で、4D の紹介／差分：内側と外側の 2 つのループの説明、ビルダーブリーフの 4D へのマッピング |
| L03 AI の能力と限界 | 共通（主題が同じ。slug は別） | 基準 L04（generative-ai-fundamentals）・L05（capabilities-limitations） | 根拠：生成 AI の 3 つの進展、2 段階の訓練、強みと限界が中心で、基準 L04・L05 の主題を 1 レッスンにまとめている／差分：限界を 3 つのチャットでテストする演習 |
| L04 委任力 | 共通（主題が同じ。slug は別） | 基準 L06（a-closer-look-at-delegation）・L07（project-planning-and-delegation） | 根拠：問題を分解して AI に任せる範囲を決める委任力が中心で、基準 L06・L07 と主題が同じ／差分：問題ブリーフ、委任計画、受け入れテストの 3 つの成果物（クリニック待ち時間プロジェクト） |
| L05 記述力 | 共通（主題が同じ。slug は別） | 基準 L08（a-closer-look-at-description）・L09（effective-prompting-techniques） | 根拠：AI に何を求めるかを伝える記述力が中心で、基準 L08・L09 と主題が同じ／差分：Description Chain（ユーザーの声から要件、仕様、AI 指示まで） |
| L06 コードの評価力 | 共通（主題が同じ。slug は別） | 基準 L10（a-closer-look-at-discernment） | 根拠：AI の出力を使う前に評価する評価力が中心で、基準 L10 と主題が同じ／差分：コード特有の盲点（並行処理、セキュリティ、規模）とテスト |
| L07 UX の評価力 | 共通（主題が同じ。slug は別） | 基準 L10（a-closer-look-at-discernment） | 根拠：AI の出力を体験の面から評価する評価力で、基準 L10 と主題が同じ。ただし UX の原則が中身の大半なので、境界に近い判断／差分：デザイン仕様とアクセシビリティ監査 |
| L08 責任 | 共通（主題が同じ。slug は別） | 基準 L12（a-closer-look-at-diligence） | 根拠：成果物に責任を持つ倫理的責任が中心で、基準 L12 の「展開における倫理的責任」と主題が同じ／差分：リリースの確認項目、廃止 |
| L09 まとめ | 共通（主題が同じ。slug は別） | 基準 L13（conclusion） | 根拠：コース全体のまとめと、実際の仕事への適用の促しで、基準 L13 と主題が同じ／差分：実際のタスクを 1 つ選ぶ |

区分の決め方：基準（c3-13 の 14 レッスン）のレッスンと主題が同じなら「共通」、対応する主題が無ければ「差分」。slug が一致するものは「共通（slug が一致）」、slug は違うが主題が同じものは「共通（主題が同じ。slug は別）」とした。主題は、見出しと本文の中心で判断した。導入、4D、各能力、能力と限界、まとめのように、能力そのものを扱うレッスンは「共通」とし、リサーチや文章作成のように、業務や題材が中心で能力を使う側のレッスンは「差分」とした（使う考え方の基準のレッスンは、対応の列に書いた）。「共通」の行でも、本文は対象読者に合わせて書き直されているため、違いは右の列に書いた。このコースは、共通 9 件、差分 0 件。
-----
[toTop](#totoppage)
## 生成AIの総括
### 4D で、動くものを責任ある成果にする
- 横断分析：
  - 考え方：4D（委任・記述・評価・倫理的責任）を土台にする。
  - 能力と仕事：AI の限界を確かめ、委任の範囲と受け入れテストを決める。
  - 評価と責任：動くことで満足せず、体験とリリースまで自分の責任として見る。
- 一言まとめ：AI は実装を速くするが、判断と責任は人が持つ。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/ai-fluency-for-builders)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/ai-fluency-for-builders-explained-slides.html)
- [スライド原稿](./docs/ai-fluency-for-builders-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
