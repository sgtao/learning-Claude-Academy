---
title: Claude Platform 101（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# Claude Platform 101
subtitle: messages.create から Managed Agents まで、Claudeを自分の製品の一部にする（取得日 2026-12-02）
badges: [コース, Claude Platform]
---
<!-- slide: points -->
## このコースの地図：1回の呼び出しからエージェントへ
lead: L02 の messages.create のパターンの上に、ここから先のすべてが構築されていきます
- **L01〜L03**：Claude Platformとは？、はじめてのAPI呼び出し、適切なモデルを選ぶ
- **L04〜L06**：エージェントループ、ツール使用、思考
- **L07〜L10**：組み込みツール、Skills、MCP、コンテキスト管理
- **L11・L12**：Managed Agents と、最初の Managed Agent
- **L13**：Claude Codeで構築する
point: ループとツールはあなたが所有します。推論はClaudeが所有します（L04）
note: モジュールの区切りは Academy のカタログによる。コースの本文には無い。クイズと修了バッジは本文なし。
---
<!-- slide: table -->
badge: L01
## Claude Platform の3つの層
| 層 | 中身 | 役割 |
|---|---|---|
| プリミティブ | Messages API、ツール使用、ファイル、ウェブ検索、コード実行、MCPサーバー、Skills | 実際にコードから呼び出す要素 |
| インフラストラクチャ | managed agent、リトライ、キュー、可観測性 | エージェント型システムを構築・スケールする |
| コントロール | ダッシュボード、評価 | 本番環境で運用する |
point: プリミティブで構築し、インフラストラクチャでスケールし、コントロールで運用する
note: 例は、ヘルプデスクアプリの「Claudeで返信を下書き」ボタン。クライアントを定義する、チケットを取得する、messages.create を呼び出す、レスポンスをボタンに返してレンダリングする、の4段。
---
<!-- slide: points -->
badge: L02・L03
## はじめてのAPI呼び出しと、適切なモデル
lead: messages.create に model、max tokensの上限、messages を指定する
- **APIキー**：`.env.local` に `ANTHROPIC_API_KEY=` を書き、`.gitignore` に追加する
- **レスポンス**：`content` はブロックの配列。ループして各ブロックの `type` を確認する
- **4つのモデルティア**：Fable、Opus、Sonnet、Haiku
- **評価**：実際のワークロードから抽出した代表的な例を20〜30個用意し、Haiku から順に試す
point: 適切なモデルとは、実際に出荷してもよいと思える出力を返す、最も安いモデルのことです
note: `response.usage` は入力トークン数と出力トークン数を報告し、請求額の根拠になる。最近のモデルはデフォルトで思考を行い、思考トークンは max_tokens にカウントされる。
---
<!-- slide: steps -->
badge: L04
## エージェントループの仕組み
lead: エージェントとは、ループの中にいるClaudeのことです
```steps
style: cards
items:
  - title: 送信
    desc: ツールを利用可能にした状態でClaudeにメッセージを送信する
  - title: 応答
    desc: 最終的な回答か、ツールの使用リクエスト
  - title: 実行
    desc: あなたのコードがそのツールを実行する
  - title: 送り返す
    desc: 結果をClaudeに送り返す
  - title: 繰り返す
    desc: stop reason が tool_use である限り繰り返す
    tone: outline
```
point: end_turn はClaudeが完了したことを意味し、それ以外の停止理由でもループは終了します
note: それ以外の停止理由の分岐を省略すると、max_tokens で打ち切られた応答のたびに同じリクエストを再送し、そのたびに料金が発生する。
---
<!-- slide: points -->
badge: L05・L06
## ツール使用と思考
lead: Claudeはツールを実行するのではなく、あなたのコードが実行する
- **ツール**：name、description、input schema を持つJSONスキーマ。`tools` 配列で渡す
- **description**：あいまいな説明は、エージェントが誤動作する最大の原因
- **ツールランナー**：ツール使用/ツール結果のループ全体を内部で処理する（ベータ版）
- **思考**：Opus 5 ではアダプティブ思考がデフォルトで有効。深さは `output_config` の effort で調整する
point: トレードオフの多い難しい問題には思考を使い、単純な問題には使用を控える
note: effort のレベルは low、medium、high（デフォルト）、xhigh、max。推論の要約を確認するには "display": "summarized" を追加する。
---
<!-- slide: table -->
badge: L07・L08・L09
## 組み込みツール、Skills、MCP
| 機能 | 何をするか | 誰のものか |
|---|---|---|
| サーバーツール | ウェブ検索、コード実行、ウェブフェッチ | Anthropicが実行する |
| ツール | Claudeをあなたの内部システムに接続する | 自分のもの（メンテナンスもあなたの責任） |
| Skills | Claudeに手順を教える（SKILL.md） | 自分のプロセス |
| MCP | Claudeをサードパーティのサービスに接続する | 他の誰かのもの（サービス提供者が保守） |
point: ツールは自分のもの、Skillsは自分のプロセス、そしてMCPは他の誰かのもの
note: サーバーツールはエージェントループが不要で、結果は同じレスポンスの中に返る。Skills は起動時には名前と説明だけが読み込まれる。MCP は default_config と configs で使うツールを絞り込める。
---
<!-- slide: points -->
badge: L10
## コンテキスト管理の4つのパターン
lead: 目標はすべてを詰め込むことではなく、適切なものを詰め込むこと
- **ジャストインタイムコンテキスト**：今必要なものを読み込み、残りはツールに取得させる
- **サーバーサイド圧縮**：`context_management` キーを追加すると、APIが古いターンを自動的に要約する
- **プロンプトキャッシング**：リクエストの安定した部分をマークし、呼び出し間で再利用する
- **メモリツール**：Claudeはツール呼び出しを介してメモリディレクトリの読み書きを行う
point: 各パターンは異なる障害モードに対応します：コスト、ウィンドウサイズ、ステートレス性
---
<!-- slide: steps -->
badge: L11・L12
## Managed Agents：ループを Anthropic に委任する
lead: while ループを実行しているのではありません。イベントを送信し、イベントを読み取っているのです
```steps
style: cards
items:
  - title: Agent
    desc: モデル、システムプロンプト、ツールセット。多くの実行にわたって再利用可能
  - title: Environment
    desc: エージェントが実行される場所。クラウドかセルフホストか、ネットワーク設定
  - title: Session
    desc: 特定の Environment 内でのエージェントの単一の実行
  - title: Events
    desc: 出入りするメッセージ。キックオフの前に Event ストリームを開く
    tone: outline
```
point: 完全な制御が必要な場合は、手動のループを選んでください
note: L11 の例は、Kanbanボード（ルーブリックとグレーダー）、SaaSツールの価格の追跡（メモリストア）、監視スタックのアラート（マルチエージェント連携と権限ポリシー）。
---
<!-- slide: summary -->
## 学んだあとに確かめる 5 つ
1. **呼び出し**：`messages.create` の model、max_tokens、system、messages を指定できるか
2. **ループ**：停止理由で分岐し、それ以外の停止理由でもループを抜けるか
3. **拡張**：自分のデータにはツール、自分のプロセスにはSkills、サードパーティのサービスにはMCP を選べるか
4. **Managed Agents**：Agent、Environment、Session を作り、キックオフの前に Event ストリームを開けるか
5. **Claude Code**：ファイルをスタブ化し、Claude Codeに渡して、差分をレビューできるか（L13）
---
<!-- slide: sources -->
## 出典と解説メモ
- [コースのページ（取得元）](https://academy.claude.com/ja/courses/claude-platform-101) — 取得日 2026-12-02
- [表紙（README）](../README.md) — 13 レッスンの要点
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 各レッスンの根拠の引用
- [Q&A](../11_question_and_answer.md) — 内容の確認のための質問と回答
