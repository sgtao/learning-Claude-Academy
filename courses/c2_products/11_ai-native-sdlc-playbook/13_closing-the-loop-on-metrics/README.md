###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：メトリクスのループを閉じる（AIネイティブSDLCプレイブック レッスン 13）
- `title`: メトリクスのループを閉じる（AIネイティブSDLCプレイブック レッスン 13）
- `url`: https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/closing-the-loop-on-metrics
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:55+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、AIネイティブSDLCの最後のステージ「ステージ6：維持（Maintain）」を扱います。人が作業を始める代わりに、決定的な検出スクリプトがメトリクスの逸脱（コントロールバンド、1σ・2σ・3σのティア、ウェスタン・エレクトリック・ルール）を見つけて Claude を起動し、Claude は診断結果を intent.md に書き出します。保険会社のクレームステータスの 5xx 率を例に、bands.yaml、ロールバック、eval の追加、先行指標と遅行指標を示し、最後に Claude Tag（パブリックベータ）にも触れます。本文に図はありません。取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### 検出は機械、行動は段階、判断は人。逸脱から再発防止までを 1 本につなぐ

- 横断分析：
  - 分担：検出は決定的なスクリプトが行い、Claude は逸脱のあとにティアに応じて動き、最終の判断は人が持つ。
  - 段階：1σはログ、2σは読み取り専用の診断、3σはPRか承認済みのランブックと、権限が段階的に広がる。
  - 接続：診断は intent.md として書かれ、通常のパイプラインに乗る。修正のあとは eval が再発を防ぐ。
  - 計測：逸脱から intent.md までの時間（先行）と、マージされた修正の割合・再発率（遅行）で効果を測る。
- 一言まとめ：検出を決定的にし、Claude の行動をティアで絞り、発見を次のステージと eval へ流してループを閉じる。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/closing-the-loop-on-metrics)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/closing-the-loop-on-metrics-explained-slides.html)
- [スライド原稿](./docs/closing-the-loop-on-metrics-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
