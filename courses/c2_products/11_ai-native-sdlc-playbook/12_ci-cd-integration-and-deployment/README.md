###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：CI/CD統合とデプロイ（AIネイティブSDLCプレイブック レッスン 12）
- `title`: CI/CD統合とデプロイ（AIネイティブSDLCプレイブック レッスン 12）
- `url`: https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/ci-cd-integration-and-deployment
- `source_format`: html
- `retrieved_at`: 2026-12-02T10:35:53+09:00
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
分割なし

-----
[toTop](#totoppage)
## 概要
このレッスンは、CI/CD パイプラインに Claude を組み込む方法を扱います。判断が必要なステップ（不安定なテストのトリアージ、変更履歴、壊れたビルドの原因究明）を、スコープ付きの認証情報を持つサンドボックスで、非対話的に実行します。デプロイ、ステータス、ロールバックは MCP のツールとして環境ごとのサーバーに公開し、許可リストと PreToolUse フックで、開発は自由、ステージングは中間、本番はリリースマネージャーの承認という段階に分けます。例は保険会社の顧客ポータルで、パイプラインのステップ、.mcp.json、dontAsk モード、管理対象設定、先行指標と遅行指標（DORA）を示します。本文に図はありません。取得日（2026-12-02）時点の記載です。

-----
[toTop](#totoppage)
## 生成AIの総括
### 本番ゲートまでは任せ、通過は人が決める。入口と鍵を環境ごとに分ける

- 横断分析：
  - 段階：読み取りから書き込み、開発からステージング、本番へと、任せる範囲を少しずつ広げる。
  - 分離：環境ごとにサーバーとトークンを分け、許可リストが環境を区別できるようにする。
  - 強制：ブランチ保護、本番デプロイフック、環境ごとの権限が、エージェントの行動を本番ゲートの手前に留める。
  - 備え：ロールバックを単一のコマンドにして、ステージングで定期的に練習し、逸脱時に呼べるようにする。
- 一言まとめ：Claude の自律性は環境ごとに段階分けし、本番の release だけはフックと承認の手前に置く。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/ci-cd-integration-and-deployment)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/ci-cd-integration-and-deployment-explained-slides.html)
- [スライド原稿](./docs/ci-cd-integration-and-deployment-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
