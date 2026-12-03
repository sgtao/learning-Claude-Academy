###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Model Context Protocol: 高度なトピック（レッスン原本の連結）
- `title`: Model Context Protocol: 高度なトピック（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 学習・ビジネス

-----
[toTop](#totoppage)
## セクション
入力の見出しによる区切りです。

- 1 : [L01 サンプリング（sampling）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics)
- 2 : [L02 サンプリングウォークスルー（sampling-walkthrough）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics)
- 3 : [L03 ログと進捗通知（log-and-progress-notifications）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics)
- 4 : [L04 通知のウォークスルー（notifications-walkthrough）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics)
- 5 : [L05 Roots（roots）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics)
- 6 : [L06 Rootsウォークスルー（roots-walkthrough）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics)
- 7 : [L07 JSONメッセージタイプ（json-message-types）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics)
- 8 : [L08 STDIOトランスポート（the-stdio-transport）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics)
- 9 : [L09 StreamableHTTPトランスポート（the-streamablehttp-transport）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics)
- 10 : [L10 StreamableHTTPを徹底解説（streamablehttp-in-depth）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics)
- 11 : [L11 状態とStreamableHTTPトランスポート（state-and-the-streamablehttp-transport）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics)

-----
[toTop](#totoppage)
## 概要
このコースは、MCP の上級トピックを 11 のレッスンで説明します。サンプリングで、サーバーがクライアント経由で Claude を使う仕組み、ログと進捗通知、Roots によるファイルへのアクセス範囲、JSON メッセージの種類、STDIO と StreamableHTTP のトランスポート、そしてスケーリングのための stateless_http と json_response の選び方を扱います。ウォークスルーの 3 レッスン（第 2・4・6）は本文が短く、ナビゲーションの文字が中心のため、内容は確かめていません。本文は取得日（2026-12-02）時点の記載です。SDK やクライアントの版で動作が変わることがあります。

-----
[toTop](#totoppage)
## 生成AIの総括
### MCP の上級トピックは、クライアントとの役割分担と、HTTP の制限を理解すること

- 横断分析：
  - 役割：サンプリングはクライアントに Claude を頼み、Roots は見てよい範囲を決める。
  - 通信：メッセージは双方向で、STDIO は同じマシン、StreamableHTTP はリモートで使う。
  - 代償：HTTP の制限を回避する設定は、進捗やサンプリングなどの機能を失わせる。
  - 確認：ウォークスルーの 3 件は本文が短く、動画で確かめる必要がある。
- 一言まとめ：機能と代償を比べてトランスポートを選び、本番と同じ条件でテストする。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics)：入力 Markdown の複製（本文は変更していません）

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
- [解説スライド](./docs/model-context-protocol-advanced-topics-explained-slides.html)
- [スライド原稿](./docs/model-context-protocol-advanced-topics-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
