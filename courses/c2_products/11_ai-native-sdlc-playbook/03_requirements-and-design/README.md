###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：要件と設計（AIネイティブSDLCプレイブック レッスン 3）
- `title`: 要件と設計（AIネイティブSDLCプレイブック レッスン 3）
- `url`: https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/requirements-and-design
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:38+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、AI ネイティブな開発の設計のステージとして、承認された intent.md から要件と設計の仕様書を作る流れを説明します。従来型は要件と設計が別々のチームの別々のフェーズでしたが、ここでは単一のプロンプトセッションで、Claude がブランド、セキュリティ、コンプライアンス、UX の組織のスキルに導かれて spec.md を作り、懸念事項をフラグ付けします。プロダクトオーナーは書かずにレビューし、懸念事項をポリシー所有者と解決して、構築に進めるかを決めます。プロンプトと spec.md の例、先行・遅行指標も出ます。本文はテキストだけで、取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### 要件と設計は、AI が 1 回で仕様書にし、人間は懸念事項を解決して承認する

- 横断分析：
  - 進め方：別々だった要件と設計を、単一のプロンプトセッションで、組織のスキルに導かれた spec.md にする。
  - 役割：プロダクトオーナーは書かずにレビューし、懸念事項をポリシー所有者と解決し、構築に進めるかを決める。
  - 自動化：最初は手動、のちにスラッシュコマンドと非対話型のジョブにし、最初の関与をレビューにする。
  - 記録と測定：spec.md を intent.md と一緒にコミットし、経過時間と再作業の件数を Git から測る。
- 一言まとめ：ポリシーの衝突を、仕様書の作成中に見つけ、人間が解決してから、エンジニアリングに渡す。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/requirements-and-design)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/requirements-and-design-explained-slides.html)
- [スライド原稿](./docs/requirements-and-design-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
