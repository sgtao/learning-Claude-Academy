###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Model Context Protocol: 高度なトピック（レッスン原本の連結）
- `title`: Model Context Protocol: 高度なトピック（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 技術・ハウツー

-----
[toTop](#totoppage)
## レッスン一覧
Claude Academy の該当レッスンです。

- 1 : [L01 サンプリング（sampling）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics/sampling)
- 2 : [L02 サンプリングウォークスルー（sampling-walkthrough）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics/sampling-walkthrough)
- 3 : [L03 ログと進捗通知（log-and-progress-notifications）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics/log-and-progress-notifications)
- 4 : [L04 通知のウォークスルー（notifications-walkthrough）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics/notifications-walkthrough)
- 5 : [L05 Roots（roots）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics/roots)
- 6 : [L06 Rootsウォークスルー（roots-walkthrough）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics/roots-walkthrough)
- 7 : [L07 JSONメッセージタイプ（json-message-types）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics/json-message-types)
- 8 : [L08 STDIOトランスポート（the-stdio-transport）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics/the-stdio-transport)
- 9 : [L09 StreamableHTTPトランスポート（the-streamablehttp-transport）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics/the-streamablehttp-transport)
- 10 : [L10 StreamableHTTPを徹底解説（streamablehttp-in-depth）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics/streamablehttp-in-depth)
- 11 : [L11 状態とStreamableHTTPトランスポート（state-and-the-streamablehttp-transport）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics/state-and-the-streamablehttp-transport)

-----
[toTop](#totoppage)
## 概要
コース「Model Context Protocol: 高度なトピック」の11レッスンの連結。前半はサンプリング（サーバーのプロンプトでクライアントがClaudeを呼び、コストと認証をクライアントへ移す）、ログと進捗通知（Contextのinfo・report_progressとクライアントのコールバック）、Roots（アクセスを許すフォルダの範囲。SDKは自動で強制しない）。後半はJSONメッセージ（リクエストと結果の組・応答の無い通知）、stdio（双方向の基準）、StreamableHTTP（SSEとmcp-session-idによる回避策、stateless_http・json_responseで失う機能、水平スケーリング）。注意：L02・L04・L06のウォークスルーは本文が無く、ナビゲーションとフッターの残りだけ。図は画像のリンクだけで中身は再現されていない。

-----
[toTop](#totoppage)
## 生成AIの総括
### 上級機能は「サーバーからクライアントへの道」に乗っている
- 横断分析：
  - 通信の向き：サンプリング（Create Message）、Roots の確認（List Roots）、進捗とログは、どれもサーバーからクライアントへ向かう通信で、トランスポートがこの向きを運べるかで使えるかが決まる。
  - 責任の置き場所：サンプリングは生成のコストをクライアントへ、Roots の強制はサーバーへ、通知の見せ方はクライアントへと、機能ごとに「だれが負うか」が明確に分けられている。
  - 基準と制約：stdio を双方向が自然にできる基準として学び、HTTP で何が欠けるか、StreamableHTTP が SSE とセッション ID で何を取り戻すかを差分として理解する構成になっている。
  - スケーリングとの交換：stateless_http・json_response は、横に増やしやすさや単純さと引き換えに、サーバーからの通信に頼る機能を手放す選択で、開発中に本番と同じトランスポートで確かめることが勧められている。
- 一言まとめ：使いたい上級機能がサーバーからの通信に頼るかを先に見極め、それを運べるトランスポートとフラグを選ぶことが、MCP 実装の要になる。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics)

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
