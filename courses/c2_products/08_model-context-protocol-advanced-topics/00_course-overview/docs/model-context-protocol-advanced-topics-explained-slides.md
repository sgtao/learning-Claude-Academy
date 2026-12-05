---
title: MCP 上級トピック（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# MCP 上級トピック
subtitle: サンプリング・通知・Roots・トランスポート（取得日 2026-12-02）
badges: [コース, 製品を学ぶ]
---
<!-- slide: points -->
## このコースの地図：コア機能とトランスポート
lead: 全 11 レッスン。前半は機能、後半は「それを運ぶ道」
- **コア機能**：サンプリング・ログと進捗通知・Roots。どれもサーバーからクライアントへ向かう通信に頼る
- **トランスポート**：stdio は双方向が自然にできる。HTTP は、サーバーがクライアントの宛先を知らないので難しい
- **StreamableHTTP**：SSE と `mcp-session-id` で回避する。ただし、横に増やすための設定は機能を失わせる
point: 機能とスケーリングの要件から、トランスポートとフラグを選ぶ
note: L02・L04・L06 のウォークスルー 3 件は、本文に解説が無い（ナビゲーションとフッターだけ）。この 3 件の内容は確かめられていない。
---
<!-- slide: steps, layout: grid -->
badge: L01
## サンプリング：生成の役目をクライアントへ
lead: サーバーは Claude を直接呼ばず、接続中のクライアントに頼む
```steps
style: cards
items:
  - icon: "🔧"
    title: ① 作業
    desc: サーバーが記事の取得などを終える
  - icon: "✍️"
    title: ② 文面
    desc: テキスト生成を求める内容を作る
  - icon: "📨"
    title: ③ 依頼
    desc: サンプリングリクエストをクライアントへ送る
  - icon: "🤖"
    title: ④ 生成
    desc: クライアントが Claude を呼ぶ
  - icon: "↩️"
    title: ⑤ 返す
    desc: 生成テキストをサーバーに返す
  - icon: "✅"
    title: ⑥ 応答
    desc: サーバーが応答の中で使う
    tone: outline
```
point: コストと認証はクライアントの側。API キーはサーバーに要らない
note: 注意点：コールバックはすべてのリクエストを受け入れ、利用者の API キーに課金される。管理下にないサーバーにつなぐ前に、確認・拒否の手段と頻度の制限を入れる。
---
<!-- slide: points -->
badge: L03
## ログと進捗通知：止まったのか、動いているのか
lead: 実装は簡単で、ユーザー体験への効果が大きい
- **サーバー**：ツール関数に渡される Context で、`context.info()` がログ、`context.report_progress()` が進捗（現在値と合計値）を送る
- **クライアント**：ログ用のコールバックは `ClientSession` の作成時に、進捗用は `call_tool` の呼び出しごとに渡す
- **表示**：CLI はターミナル、Web は WebSocket・SSE・ポーリング、デスクトップは進捗バー。実装は任意
point: 渡す場所が違う。ログは作成時、進捗は呼び出し時
---
<!-- slide: points -->
badge: L05
## Roots：触ってよい範囲を伝える
lead: 権限であると同時に、ファイルを探す手がかり
- **Roots が無いと**：「biking.mp4 を mov に変換して」と頼まれても、場所を探せない。毎回フルパスが要る
- **Roots があると**：`list_roots` → `read_dir` → フルパスで変換ツール、の順に自動で進む
- **範囲を守るのは、サーバー**：SDK は自動では強制しない。`is_path_allowed()` のような確認を、ファイル操作の前に必ず呼ぶ
point: 確認関数は、ファイルやディレクトリに触るすべてのツールに入れる
---
<!-- slide: points -->
badge: L07・L08
## JSON メッセージと stdio：基準になる形
lead: MCP は双方向。どちらからも通信を始められる
- **2 種類のメッセージ**：リクエストと結果の組（Call Tool・List Prompts・Read Resource・Initialize）と、応答の要らない通知（Progress・Logging Message・Tool List Changed・Resource Updated）
- **stdio**：クライアントがサーバーをサブプロセスとして起動し、stdin／stdout でやり取りする。同じマシンでだけ動く
- **接続の始まり**：Initialize Request → Initialize Result → Initialized Notification の 3 つのハンドシェイク
- **4 つの通信パターン**がどれも自然にできる。他のトランスポートを考える基準になる
point: 開発とテストに最適。別マシンの本番では、他の方式を検討する
---
<!-- slide: table -->
badge: L09・L10
## StreamableHTTP：SSE とセッション ID で双方向を作る
| メッセージ | 通る接続 |
|---|---|
| サーバー起点のリクエスト | プライマリ SSE 接続（初期化後の GET で作り、無期限に開く） |
| 進捗通知 | プライマリ SSE 接続 |
| ロギングメッセージ・ツールの結果 | ツール固有の SSE 接続（呼び出しごとに作り、結果で閉じる） |
point: サーバーは mcp-session-id を返し、以降のすべてのリクエストに含める
note: 素の HTTP で難しいのは、サーバー起点のリクエスト（Create Message・List Roots）と、通知（進捗・ロギング・Initialized・Cancelled）。stateless_http と json_response の既定は、どちらも false。true にすると、この回避の仕組みが破られることがある。
---
<!-- slide: table -->
badge: L11
## 横に増やすための 2 つのフラグ
| フラグ | 失うもの | 得るもの |
|---|---|---|
| `stateless_http=True` | セッション ID、サーバーからのリクエスト、サンプリング、進捗報告、サブスクリプション | サーバー間の連携の問題が消える。初期化が要らない |
| `json_response=True` | POST のレスポンスのストリーミング（中間の進捗・実行中のログ） | 最終結果だけをプレーンな JSON で受け取れる |
point: 有効にするかは、サンプリングや進捗に頼るかで決める
note: stateless_http を使う条件（本文の列挙）：ロードバランサーによる水平スケーリングが必要／サーバーからクライアントへの通信が不要／ツールがサンプリングを必要としない／接続のオーバーヘッドを最小にしたい。
---
<!-- slide: summary -->
## まとめ：作る前に確かめる 3 つ
1. **機能を棚卸しする**：サンプリング・進捗・ログは、サーバーからクライアントへの通信に頼る。どのツールが頼っているかを先に洗い出す
2. **境界は自分で書く**：Roots の範囲も、サンプリングの確認・頻度の制限も、SDK は自動では強制しない
3. **本番と同じ道で試す**：stdio で動いても、HTTP で進捗・ログ・サンプリングが壊れることがある。開発中から本番と同じトランスポートでテストする
---
<!-- slide: sources -->
## 出典と解説メモ
- [コースのページ（取得元）](https://academy.claude.com/ja/courses/model-context-protocol-advanced-topics) — 取得日 2026-12-02
- [解説メモ（README）](../README.md) — 11 レッスンの要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 各レッスンの根拠の引用
- [Q&A](../11_question_and_answer.md) — 内容の確認のための質問と回答
