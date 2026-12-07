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
## レッスン一覧
Claude Academy の該当レッスンです。

- 1 : [L01 ビルダーのためのAI活用力へようこそ（ai-fluency-for-builders）](https://academy.claude.com/ja/courses/ai-fluency-for-builders/ai-fluency-for-builders)
- 2 : [L02 4Dフレームワーク（the-4d-framework）](https://academy.claude.com/ja/courses/ai-fluency-for-builders/the-4d-framework)
- 3 : [L03 AIの能力と限界（ai-capabilities-and-limitations）](https://academy.claude.com/ja/courses/ai-fluency-for-builders/ai-capabilities-and-limitations)
- 4 : [L04 委任力とビルダーのツールキット（delegation-the-builder-s-toolkit）](https://academy.claude.com/ja/courses/ai-fluency-for-builders/delegation-the-builder-s-toolkit)
- 5 : [L05 記述力と優れたものづくり（description-building-great-things）](https://academy.claude.com/ja/courses/ai-fluency-for-builders/description-building-great-things)
- 6 : [L06 コードのための評価力（discernment-for-code）](https://academy.claude.com/ja/courses/ai-fluency-for-builders/discernment-for-code)
- 7 : [L07 ユーザー体験のための評価力（discernment-for-user-experience）](https://academy.claude.com/ja/courses/ai-fluency-for-builders/discernment-for-user-experience)
- 8 : [L08 自分が作ったものに責任を持つ（stand-behind-what-you-build）](https://academy.claude.com/ja/courses/ai-fluency-for-builders/stand-behind-what-you-build)
- 9 : [L09 まとめと今後の展望（closure-looking-forward）](https://academy.claude.com/ja/courses/ai-fluency-for-builders/closure-looking-forward)

-----
[toTop](#totoppage)
## 概要
ビルダー（プロダクト担当者・デザイナー・メーカー）のための AI 活用力のコースです。9 レッスンで、4D（委任力・記述力・評価力・倫理的責任）を、「クリニック待ち時間チェッカー」という 1 つのプロジェクトに当てはめて学びます。問題ブリーフ・委任計画・受け入れテスト、Description Chain、ユーザーテストとアクセシビリティ監査、リリース前の 5 つの確認項目（本文に名前は無く、便宜上の呼び名）などの成果物を作ります。原本は 9 レッスンの連結で、コードは含まれていません。レッスンの末尾に、ページの読み込み表示などの残りがあります。

## 共通／差分
基準：AI 活用力：フレームワーク&基礎（c3-13）。基準の解説メモは、リポジトリの `courses/c3_ai-fluency/13_ai-fluency-framework-foundations/00_course-overview/02_explanation_memo.md`（L01〜L14 のレッスンごとの解説）。対応は、c3-13 の原本（L01〜L14）の見出しと本文の主題で照らした（リンクは検査の規則で付けていない）

| レッスン | 区分 | 基準 c3-13 との対応 | 判断の根拠と、このコースの差分 |
|---|---|---|---|
| L01 ようこそ | 共通（主題が同じ。slug は別） | 基準 L01（introduction-to-ai-fluency） | 根拠：AI 活用力の定義と 4D の紹介が中心で、基準 L01 と主題が同じ／差分：ビルダーの定義、ビルダーブリーフの作成 |
| L02 4D フレームワーク | 共通（slug が一致） | 基準 L03（the-4d-framework）。内側のループは基準 L11（the-description-discernment-loop）にも対応 | 根拠：同じ slug で、4D の紹介／差分：内側と外側の 2 つのループの説明、ビルダーブリーフの 4D へのマッピング |
| L03 AI の能力と限界 | 共通（主題が同じ。slug は別） | 基準 L04（generative-ai-fundamentals）・L05（capabilities-limitations） | 根拠：生成 AI の 3 つの進展、2 段階の訓練、強みと限界が中心で、基準 L04・L05 の主題を 1 レッスンにまとめている／差分：限界を 3 つのチャットでテストする演習 |
| L04 委任力 | 共通（主題が同じ。slug は別） | 基準 L06（a-closer-look-at-delegation）・L07（project-planning-and-delegation） | 根拠：問題を分解して AI に任せる範囲を決める委任力が中心で、基準 L06・L07 と主題が同じ／差分：問題ブリーフ、委任計画、受け入れテストの 3 つの成果物（クリニック待ち時間プロジェクト）。委任計画の 3 つのモードは基準 L02 の 3 つの関わり方にあたるが、3 つ目の呼び名が違う（このコースは「エージェンシー」、基準は「自律 (Agency)」） |
| L05 記述力 | 共通（主題が同じ。slug は別） | 基準 L08（a-closer-look-at-description）・L09（effective-prompting-techniques） | 根拠：AI に何を求めるかを伝える記述力が中心で、基準 L08・L09 と主題が同じ／差分：Description Chain（ユーザーの声から要件、仕様、AI 指示まで） |
| L06 コードの評価力 | 共通（主題が同じ。slug は別） | 基準 L10（a-closer-look-at-discernment） | 根拠：AI の出力を使う前に評価する評価力が中心で、基準 L10 と主題が同じ／差分：コード特有の盲点（並行処理、セキュリティ、規模）と、説明も手伝いもしないユーザーテストの演習 |
| L07 UX の評価力 | 共通（主題が同じ。slug は別） | 基準 L10（a-closer-look-at-discernment） | 根拠：AI の出力を体験の面から評価する評価力で、基準 L10 と主題が同じ。ただし UX の原則が中身の大半なので、境界に近い判断／差分：デザイン仕様とアクセシビリティ監査 |
| L08 責任 | 共通（主題が同じ。slug は別） | 基準 L12（a-closer-look-at-diligence） | 根拠：成果物に責任を持つ倫理的責任が中心で、基準 L12 の「展開における倫理的責任」と主題が同じ／差分：リリースの確認項目、廃止 |
| L09 まとめ | 共通（主題が同じ。slug は別） | 基準 L13（conclusion） | 根拠：コース全体のまとめと、実際の仕事への適用の促しで、基準 L13 と主題が同じ／差分：実際のタスクを 1 つ選ぶ |

区分の決め方：基準（c3-13 の 14 レッスン）のレッスンと主題が同じなら「共通」、対応する主題が無ければ「差分」。slug が一致するものは「共通（slug が一致）」、slug は違うが主題が同じものは「共通（主題が同じ。slug は別）」とした。主題は、見出しと本文の中心で判断した。導入、4D、各能力、能力と限界、まとめのように、能力そのものを扱うレッスンは「共通」とし、リサーチや文章作成のように、業務や題材が中心で能力を使う側のレッスンは「差分」とした（使う考え方の基準のレッスンは、対応の列に書いた）。「共通」の行でも、本文は対象読者に合わせて書き直されているため、違いは右の列に書いた。このコースは、共通 9 件、差分 0 件。

-----
[toTop](#totoppage)
## 生成AIの総括
### 4D で、動くものを責任ある成果にするコース
- 横断分析：
  - 1 つのプロジェクトを貫く：クリニック待ち時間チェッカーに、L04 の成果物、L05 の連鎖、L06・L07 の評価、L08 のリリースが積み重なる。
  - 前と後ろの連鎖：問題ブリーフ・委任計画・受け入れテストが、L05 で要件・仕様・テストに変わり、L08 のリリース前の 5 つの確認項目で使われる。
  - 人が手元に残すもの：実装は AI に委任しやすいが、共感・判断・出荷は自分の手に残る（L09）。
  - 動作を超える評価：動くことは基準にならず、盲点・体験・アクセス・責任まで見る（L06〜L08）。
- 一言まとめ：AI は実装を速くするが、問題の枠組み化・基準・責任はビルダーが持つ。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/ai-fluency-for-builders)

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
