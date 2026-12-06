###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 解説メモ：Claude Platform 101（レッスン原本の連結）
- `title`: Claude Platform 101（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/claude-platform-101

-----
[toTop](#totoppage)
## 解説
### 1. 要約
Claude Platform は、Claudeを用いてプログラムから構築するためのAnthropicのインフラストラクチャです。コースは、プラットフォームを「プリミティブで構築し、インフラストラクチャでスケールし、コントロールで運用する」3つの層で捉え、`messages.create` の1回の呼び出しから始めます。次に、モデルティアの選び方、エージェントループ（停止理由が `tool_use` の間は繰り返す）、ツール使用とツールランナー、拡張思考と effort パラメータを学びます。さらに、組み込みツール、Skills、MCP と、コンテキスト管理（4つのパターン）でエージェントを拡張します。最後に、同じループを Anthropic のインフラ上で実行する Managed Agents と、Claude Code にAPI統合を書かせる方法を扱います。

### 2. 例え話
【補足】この例え話は本文にありません。役割の対応は、本文の「ループとツールはあなたが所有します。推論はClaudeが所有します。」に合わせています。

部屋から出られない相談役（Claude）と、使い走りをするあなた（あなたのコード）を考えます。相談役は、手元にある道具の一覧（`tools` 配列。名前・説明・入力の形）を読み、「この都市の天気を調べてきて」という依頼票（`tool_use`）を書きます。調べに行くのはあなたで、結果（`tool_result`）を持ち帰ると、相談役は続きを考えます。相談役が「これで答えられる」と言う（`end_turn`）まで、この往復を続けます。依頼票を書くのは相談役、実際に動くのはあなた、という分担が、本文の「Claudeはツールを実行するのではなく、あなたのコードが実行する」に当たります。

この先の拡張も、同じ例えで整理できます。ウェブ検索のようなサーバーツールは、相談役の事務所（Anthropic）が自分で調べてくれるので、あなたは走りません。Skills は、あなたの仕事のやり方を書いた手順書を相談役に渡すことです。MCP は、他社が自分で保守している窓口に相談役をつなぐことです。Managed Agents は、使い走りの役目そのもの（ループ・サンドボックス・再開）を Anthropic に任せ、あなたは届く報告（Events）を読むだけになる形です。

### 3. セクション別の解説
#### モジュールの一覧と、各モジュールで学ぶこと
【補足】モジュールの区切りと名前は、本文ではなく、Academy のカタログの情報です。レッスンの番号は、本文の見出し `## Lnn` の番号です。クイズと修了バッジのレッスンは、本文なしです。モジュール 1 とL01、モジュール 5 とL13は、モジュール名とレッスン名が同じです。本文の表記は L01 で managed agent、L07 でマネージドエージェント、L11・L12 で Managed Agents です。この解説では、原本の見出しの表記 Managed Agents にそろえます。

- モジュール 1：Claude Platformとは？
  - L01 Claude Platformとは？
  - L02 はじめてのAPI呼び出し
  - L03 適切なモデルを選ぶ
  - 学ぶこと：プラットフォームの構成要素と3つの層、`messages.create` の基本形とシステムプロンプト、レスポンスのブロックの読み方、APIキーの保管、4つのモデルティアと評価による選び方。
- モジュール 2：エージェントに教える
  - L04 エージェントループの仕組み
  - L05 ツール使用とは?
  - L06 思考とは何か？
  - 学ぶこと：停止理由で分岐するエージェントループ、ツールの定義（name・description・input schema）と複数ツールの振り分け、ツールランナー、アダプティブ思考と effort パラメータ。
- モジュール 3：エージェントを拡張する
  - L07 組み込みツール
  - L08 Skills
  - L09 MCP
  - L10 コンテキスト管理
  - 学ぶこと：サーバーツールとクライアントツール、Skills のアップロードとアタッチ、MCP サーバーへの接続とツールの絞り込み、コンテキスト管理の4つのパターン。
- モジュール 4：Managed Agents
  - L11 Managed Agentsとは?
  - L12 最初の Managed Agent を構築する
  - 学ぶこと：Managed Agents で何ができるか（3つの例）、4つのプリミティブ（Agent・Environment・Session・Events）と、最小構成のエージェントを作る手順。
- モジュール 5：Claude Codeで構築する
  - L13 Claude Codeで構築する
  - Claude Platform 101 クイズ、修了バッジ：本文なし。
  - 学ぶこと：組み込みの Claude API スキルと、ファイル・パターン・最終状態を指定するプロンプトで、スタブからAPI統合を埋める方法。

#### 1. L01 Claude Platformとは？（what-is-the-claude-platform）（見出しの節）
- 構成要素は、REST API、SDK、コマンドラインインターフェース、コンソール（APIキーの管理、使用状況の監視、Managed Agents のデプロイ、プロンプトのテスト）です。
- 3つの層：プリミティブ（Messages API、ツール使用、ファイル、ウェブ検索、コード実行、MCPサーバー、Skills）、インフラストラクチャ（managed agent（Managed Agents）、リトライ、キュー、可観測性）、コントロール（ダッシュボード、評価）。
- 例は、ヘルプデスクアプリの「Claudeで返信を下書き」ボタンです。流れは、クライアントを定義する、チケットを取得する、`messages.create` を呼び出す、レスポンスをボタンに返してレンダリングする、の4段です。単純なタスクなので Haiku を使います。
- 核心は、ゼロからチャットボットを作るのではなく、既存の製品にClaudeを組み込むことです。
- **根拠**：「L01 Claude Platformとは？（what-is-the-claude-platform）」の節「プリミティブで構築し、インフラストラクチャでスケールし、コントロールで運用する。」

#### 2. L02 はじめてのAPI呼び出し（your-first-api-call）（見出しの節）
- APIキーは platform.claude.com で取得し、Billingページでクレジットを確認します。キーは `.env.local` に `ANTHROPIC_API_KEY=` の形で書き、そのファイルを `.gitignore` に追加します。
- `npm install @anthropic-ai/sdk` でSDKを入れ、`messages.create` に model、max tokens の上限、messages の3つを渡します。
- コードレビューの例では、`system` でぶっきらぼうなシニアレビュアーのペルソナを作ります。レスポンスの content は文字列ではなくブロックの配列なので、常にループしてタイプを確認します。
- 実行は `node --env-file=.env.local review.mts`（Node.js 24以降）です。
- **根拠**：「L02 はじめてのAPI呼び出し（your-first-api-call）」の節「レスポンスの`content`はブロックの配列です。ループして各ブロックの`type`を確認してください。」

#### 3. L03 適切なモデルを選ぶ（choosing-the-right-model）（見出しの節）
- 4つのモデルティア：Fable（Opusより上位、最も難しい課題）、Opus（深い推論、複雑な分析）、Sonnet（ほとんどの本番作業）、Haiku（分類、抽出、ルーティングなど大量・低複雑度）。
- 本番用コードの前に、実際のワークロードから抽出した代表的な例を20〜30個用意して評価をセットアップし、Haiku → Sonnet → Opus の順に試します。
- `response.usage` は入力トークン数と出力トークン数を返し、請求額の計算根拠になります。最近のモデルはデフォルトで思考を行い、思考トークンは `max_tokens` にカウントされます。
- 本番では、同じエンドポイント内でタスクごとにモデルを振り分けます（分類は Haiku、クライアントへの更新連絡は Sonnet、RFP への回答だけ Opus）。
- **根拠**：「L03 適切なモデルを選ぶ（choosing-the-right-model）」の節「適切なモデルとは、実際に出荷してもよいと思える出力を返す、最も安いモデルのことです。」

#### 4. L04 エージェントループの仕組み（the-agent-loop-explained）（見出しの節）
- エージェントは、人間が間に入ることなく、メッセージのやり取りの両サイドを実行する、自律的なバージョンのClaudeです。
- ループの5手順：ツールを添えて送信 → Claude が最終回答かツール使用リクエストで応答 → あなたのコードがツールを実行 → 結果を送り返す → 停止理由が `tool_use` の間は繰り返す。
- 架空の `get_weather` ツールでオースティンの服装を尋ねる例では、1ターン目が `tool_use`、2ターン目が `end_turn` です。
- `end_turn`・`tool_use` 以外の停止理由で抜ける分岐を省略すると、`max_tokens` で打ち切られた応答のたびに同じリクエストを再送し、そのたびに料金が発生します。
- **根拠**：「L04 エージェントループの仕組み（the-agent-loop-explained）」の節「ループとツールはあなたが所有します。推論はClaudeが所有します。」

#### 5. L05 ツール使用とは?（what-is-tool-use）（見出しの節）
- ツールは、あなたが定義してClaudeに公開する関数で、name、description、input schema の3つの部分を持つJSONスキーマです。`tools` 配列で渡します。
- description は、Claude が呼び出すかどうかを判断するために読む部分で、あいまいな記述はエージェントが誤動作する最大の原因です。
- 複数ツール（`get_weather` と `get_forecast`）では、switch 文でツール名に応じて振り分けます。ツールを足すときは、配列への追加と case の追加です。
- ツールランナー（ベータ版。TypeScript、Python、Ruby、C#、Go、Java、PHP の SDK）は、ループ全体を内部で処理します。TypeScript では `betaZodTool()` と Zod 3.25.0以降を使います。
- **根拠**：「L05 ツール使用とは?（what-is-tool-use）」の節「Claudeはツールを実行するのではなく、あなたのコードが実行する」

#### 6. L06 思考とは何か？（what-is-thinking）（見出しの節）
- 拡張思考は、Claude が最終的な応答の前に段階的に推論する機能です。
- Opus 5 では、思考はアダプティブでデフォルトで有効、トークン予算は不要です。推論の要約は、`thinking` に `"display": "summarized"` を含めたときだけ応答に返ります。
- effort パラメータは `output_config` の中に置き、`low`・`medium`・`high`（デフォルト）・`xhigh`・`max` から選びます。
- 数学や複数ステップの論理、コードのデバッグ、規制分析、トレードオフの検討に向き、単純な分類・抽出・定型的な処理には控えます。
- **根拠**：「L06 思考とは何か？（what-is-thinking）」の節「Claudeがどの程度思考するかを制御するには、**effort**パラメータを使用します。」

#### 7. L07 組み込みツール（built-in-tools）（見出しの節）
- サーバーツール（ウェブ検索、コード実行、ウェブフェッチ）は Anthropic のインフラで動き、Anthropic が実行します。エージェントループは不要で、結果は同じレスポンスに入ります。
- レスポンスには、`server_tool_use` ブロック、コード実行ツール結果ブロック、通常の `text` ブロックが並びます。
- クライアントツール（メモリ、Bash）は、あなたのコードが動作する場所で実行されます。スキーマはClaudeに組み込まれています。
- インターネット上で検証されたからといって真実とは限らず、常にClaudeの作業内容を再確認します。
- **根拠**：「L07 組み込みツール（built-in-tools）」の節「これらはあなたが実行するのではなく、Anthropicが実行します。」

#### 8. L08 Skills（skills）（見出しの節）
- Skills は、Claude が動的に読み込む、指示・スクリプト・リソースのフォルダで、中核は `SKILL.md` です。
- ツールは Claude が何をできるか、Skills はそれをどのように実行してほしいか、の違いです。
- 起動時には名前と説明だけが読み込まれ、関連すると判断した時点で全体が読み込まれます。
- `client.skills.create` で一度アップロードし、`container.skills`（リスト）でアタッチします。API 上ではコード実行ツールのコンテナ内で実行されるため、コード実行が必須です。ベータヘッダー `skills-2025-10-02` はもはや不要です。
- **根拠**：「L08 Skills（skills）」の節「ツールは Claude が**何を**できるかについてのものであり、Skills はそれを**どのように**実行してほしいかについてのものです。」

#### 9. L09 MCP（mcp）（見出しの節）
- MCP は、統合コードの保守の負担をサービス提供者側に移します。相手のAPIが変わっても、提供者が自分のサーバーを更新します。
- 使い分けは、自分のデータにはツール、自分のプロセスには Skills、サードパーティのサービスには MCP です。
- `mcp_servers` で接続（タイプ、URL、名前、オプションの認証トークン）を宣言し、`tools` 内の `mcp_toolset` でアクセスを許可します。Claude はサーバーを内省し、ツールを自分で発見します。
- `default_config: {"enabled": False}` と `configs` で、使うツールだけを有効にできます（Slack の例では検索とチャンネル一覧だけ）。MCPコネクタはベータ版で、ベータヘッダーを含めます。
- **根拠**：「L09 MCP（mcp）」の節「ツールは自分のもの、Skillsは自分のプロセス、そしてMCPは他の誰かのもの」

#### 10. L10 コンテキスト管理（context-management）（見出しの節）
- コンテキストは、Claude が特定のターンで見るすべてのもの（システムプロンプト、メッセージ履歴、ツール定義とツール結果、添付ファイルとスキル、思考ブロック）です。ウィンドウが満杯になると、リクエストは失敗します。
- 4つのパターン：ジャストインタイムコンテキスト（設計パターン）、サーバーサイド圧縮（`context_management` キー）、プロンプトキャッシング、メモリツール。3つはAPIのファーストクラス機能です。
- 各パターンは、コスト、ウィンドウサイズ、ステートレス性という異なる障害モードに対応し、本番では通常4つすべてを重ねて使います。
- **根拠**：「L10 コンテキスト管理（context-management）」の節「目標は**適切なものを詰め込むこと**です。」

#### 11. L11 Managed Agentsとは?（what-are-managed-agents）（見出しの節）
- Claude Managed Agents は、大規模にエージェントを構築・デプロイするための一連のAPIで、同じエージェントループを Anthropic のインフラ上でホスティングします。
- 3つの例：Kanbanボード（ルーブリックとグレーダーで Lighthouse スコアを上げる。セッションは並行して動く）、SaaS の価格を追跡するエージェント（メモリストアで先週との差を伝える）、監視アラートへの対応（マルチエージェント連携と権限ポリシー）。
- 基盤は、エージェント、セッション、環境、ツール、MCP、メモリ、成果、マルチエージェント連携の8つです。
- **根拠**：「L11 Managed Agentsとは?（what-are-managed-agents）」の節「完了の定義はあなたが決めます。Claudeはそこに到達するまで作業を続けます。」

#### 12. L12 最初の Managed Agent を構築する（building-your-first-managed-agent）（見出しの節）
- 4つのプリミティブには順序があります：Agent（モデル、システムプロンプト、ツールセット。再利用可能）、Environment（クラウドかセルフホストか、ネットワーク設定）、Session（単一の実行。作業の単位）、Events（出入りするメッセージ）。
- 例は、一時ドライブにファイルを作成して行数を数えるエージェントです。ツールは agent toolset（ファイル、bash、web）、ネットワークは `limited` です。
- Event ストリームは、キックオフメッセージを送信する前に開きます。注目するイベントは `agent.message`、`agent.tool_use`、`session.status_idle` の3つです。
- 長時間・多数の処理・不具合からの再開が要るときは Managed Agents、完全な制御が要るときは手動のループを選びます。
- **根拠**：「L12 最初の Managed Agent を構築する（building-your-first-managed-agent）」の節「while ループを実行しているのではありません。イベントを送信し、イベントを読み取っているのです。」

#### 13. L13 Claude Codeで構築する（building-with-claude-code）（見出しの節）
- 2つのスタブ（`getWeather` と `run`）を持つTypeScriptファイルを、Claude Code に埋めさせます。
- 組み込みの Claude API スキルは、`/claude-api` で呼び出すか、TypeScript SDK の使用を検知すると自動で呼び出されます。
- 良いプロンプトは、変更するファイル、使うパターン、期待する最終状態の3つを指定します。
- Claude APIのコードの多くは、ツールを定義する、ランナーに渡す、結果を返す、という見慣れた形をしています。
- **根拠**：「L13 Claude Codeで構築する（building-with-claude-code）」の節「ファイルをスタブ化し、それをClaude Codeに渡して、差分をレビューするだけです。」

### 4. ユースケース
- 既存の業務アプリに、ボタン1つで動く下書き・要約の機能を足したいエンジニア（L01・L02 の `messages.create` の形）。
- コストと品質の釣り合いでモデルを選びたいチーム（L03 の評価と段階的な切り替え、`response.usage`）。
- 外部のデータを調べながら答えるエージェントを、自分のループで作りたい開発者（L04・L05 のループとツール、ツールランナー）。
- 手順の標準化や、サードパーティのサービスとの連携を、統合コードを書かずに進めたい場合（L08 の Skills、L09 の MCP）。
- 数分〜数時間かかる、ファイルを扱う長時間のタスクを、自分のサーバーで動かしたくない場合（L11・L12 の Managed Agents）。

### 5. 理解を深める質問
#### 質問1：エージェントループで、`end_turn` と `tool_use` 以外の停止理由の分岐を省くと、何が起きるのか。
- **要点**：それ以外の停止理由の分岐を省いたときに起きること
- 回答：`max_tokens` で打ち切られた応答は `messages` に何も追加しないため、ループは同じリクエストを再送し続け、そのたびに料金が発生します。L04 は、この最後の分岐を省略しないよう求めます。
- 解説：L04 のスクリプトは、`end_turn` なら最終テキストを表示して抜け、`tool_use` ならツールを実行して結果を `messages` に戻してから再度ループし、それ以外（コメントでは `max_tokens` や拒否など）は停止理由を表示して抜けます。すべての停止理由とその対処法は、ドキュメントに一覧があると本文は書きます。Managed Agents（L12）でも、実際のアプリでは `event.stop_reason.type` を確かめ、`end_turn` と `requires_action` を見分けます。

#### 質問2：自分でループを書く方法、ツールランナー、サーバーツール、Managed Agents は、誰が何を実行する点で、どう違うのか。
- **要点**：誰が何を実行するかの違い
- 回答：自分で書くループでは、ループもツールの実行もあなたのコードが行います。ツールランナーは、ツール使用／ツール結果のループを SDK が内部で処理します。サーバーツールは Anthropic がサーバー側で実行し、ループは不要です。Managed Agents は、エージェントループ全体を Anthropic のインフラ上で実行し、あなたは Events を受け取ります。
- 解説：L05 は「委任のスペクトラム」の最も遠い端に Managed Agents を置きます。L07 は「Anthropicがホストする」考え方を、Managed Agents（L07 の表記ではマネージドエージェント）がエージェント全体に適用すると書きます。どの段階でも、どのツールを呼ぶかを判断するのは Claude です。なお、クライアントツール（メモリ、Bash）はスキーマが Claude に組み込まれていますが、コードは依然としてあなたが実行します。

#### 質問3：ツール、Skills、MCP は、それぞれ何をClaudeに与え、統合の保守は誰が担うのか。
- **要点**：ツール・Skills・MCP の役割と保守の担い手
- 回答：ツールは Claude をあなたの内部システムに接続し、コードの保守はあなたの責任です。Skills は Claude に手順を教える指示です。MCP は Claude をサードパーティのサービスに接続し、その統合はサービス提供者が保守します。
- 解説：L09 は「ツールは自分のもの、Skillsは自分のプロセス、そしてMCPは他の誰かのもの」とまとめます。L08 は、ツールは Claude が何をできるか、Skills はどのように実行してほしいか、と区別します。MCP の例では、Asana・Slack・Google が MCP サーバーを公開し、相手のAPIが変わっても、あなたは何も変更する必要がありません。

#### 質問4：モデルの選び方で、評価はどう作り、どの順にティアを試すのか。
- **要点**：評価の作り方とティアを試す順番
- 回答：実際のワークロードから抽出した代表的な例を20〜30個用意し、各モデルに実行させ、ユースケースにとっての「良い出力」を基準にスコアを付けます。試す順は Haiku → Sonnet → Opus で、Opus はタスクが本当に必要とする場合にだけ使います。
- 解説：L03 は、実際に出荷してもよいと思える出力を返す、最も安いモデルで止めるよう述べます。比較のコードは、同じプロンプトと同じ最大トークン数で `model` だけを入れ替え、`response.usage` で入力・出力トークン数を見ます。サンプルのモデルIDは2026年11月時点のものなので、モデル概要から今日時点のIDをコピーするよう本文は注意します。

#### 質問5：Managed Agent を作るとき、Event ストリームを開く順番と、作業の完了を確かめる方法はどうなっているのか。
- **要点**：Event ストリームを開く順番と完了の確かめ方
- 回答：Event ストリームは、キックオフメッセージを送信する前に開きます。ストリームは開いた後に発生したイベントしか配信しないためです。完了は、`session.status_idle` を受けたうえで、実際のアプリでは `event.stop_reason.type` を確認します。
- 解説：L12 のデモは最初の idle イベントで止まります。`end_turn` はエージェントがターンを終えたか、あなたが中断したこと、`requires_action` はツール呼び出しにあなたからの回答が必要なことを意味します。接続が切れたときは、新しいストリームを開き、サーバー側に保存された過去の Events を一覧表示して見逃したものを確認し、一覧にすでに含まれるライブイベントはスキップします。

-----
[toTop](#totoppage)
## テーマ：Claude Platformとは？
### 背景
ブラウザでClaudeとチャットする代わりに、コードから構造化されたリクエストを送り、構造化されたレスポンスを受け取る。それが Claude Platform の出発点です。モジュール 1 は、プラットフォームの全体像（L01）、最初のAPI呼び出し（L02）、モデルの選び方（L03）を扱い、以降のレッスンはすべて `messages.create` のパターンの上に積み上がります。

### キー概念
- **3つの層**：プリミティブ（コードから呼び出す要素）、インフラストラクチャ（managed agent、リトライ、キュー、可観測性）、コントロール（ダッシュボード、評価）。
- **`messages.create`**：model、max_tokens、messages を指定する関数。system でClaudeの役割やペルソナを定義する。
- **ブロックの配列**：レスポンスの content。テキスト、ツール呼び出し、思考など複数のブロックが返ることがある。
- **4つのモデルティア**：Fable、Opus、Sonnet、Haiku。`model` パラメーターで選ぶ。
- **評価**：各モデルに実行させてスコアを付ける、サンプル入力のセット。

### 詳細解説
L01 のヘルプデスクの例は、チケットの内容をユーザー入力に、チームのトーンとガイドラインをシステムプロンプトに入れ、返信の下書きを作ります。

```
import anthropic
client = anthropic.Anthropic()
response = client.messages.create(
    model="claude-haiku-4-5",   # Haiku: a good fit for a simple drafting task
    max_tokens=1024,
    system=TONE_AND_GUIDELINES,
    messages=[
        {"role": "user", "content": ticket_content}
    ],
)
draft = "".join(block.text for block in response.content if block.type == "text")
```

L02 は、Node.js 向けの SDK（`@anthropic-ai/sdk`）で同じ形を書きます。APIキーは `.env.local` に置き、`.gitignore` に追加します。ソースファイルにハードコードすると、GitHubに流出する原因になるためです。バグのあるコード（`add` が減算をしている）をレビューさせる約20行の例では、`system` にぶっきらぼうなシニアレビュアーを指定し、レスポンスのブロックをループして `text` 型だけを表示します。

L03 は、最も賢いモデルを選べば請求額に驚き、最も安いモデルを選べば出力が期待に応えないかもしれない、という釣り合いから始めます。評価を作り、Haiku から順に試し、出荷してよい出力を返す最も安いモデルで止めます。比較のコードは `models` のリストをループし、`print(model, response.usage)` で入力・出力トークン数を表示します。定義文なら Haiku で十分で、規制対応の文書なら同じ比較の結果おそらく Opus に落ち着く、と本文は書きます。

### 注意点・限界
- L03 のサンプルのモデルIDは2026年11月時点のもので、本文は実行前にモデル概要から今日時点のIDをコピーするよう求めます。L01 の例は `claude-haiku-4-5`、L02 は `claude-sonnet-5` を使っており、レッスンによってIDが違います。
- 最近のモデルはデフォルトで思考を行い、思考トークンは `max_tokens` にカウントされるので、十分大きな値を設定します。
- 初回の呼び出しの前に、Billingページでクレジットがあることを確認します。

### ポイントまとめ
既存の製品に messages.create で組み込み、評価で最も安い十分なモデルを選ぶ。

### 確認の質問
- `messages.create` に渡す3つの要素は何ですか。システムプロンプトは何に使いますか。
- レスポンスの content を、なぜループしてタイプを確認するのですか。
- 評価を作ったあと、どの順にモデルを試し、どこで止めますか。

-----
[toTop](#totoppage)
## テーマ：エージェントに教える
### 背景
1回のAPI呼び出しでは1つの応答しか返りません。ワークフローを自動化するには、Claudeが行動し、結果を確認し、次に何をすべきかを判断し、それを続ける必要があります。モジュール 2 は、そのエージェントループ（L04）、ループで使うツール（L05）、難しい問題での思考（L06）を扱います。

### キー概念
- **エージェント**：ループの中にいるClaude。観察し、判断し、行動し、繰り返す。
- **stop reason（停止理由）**：`tool_use` の間は繰り返し、`end_turn` は完了。それ以外でもループは終わる。
- **ツール**：あなたが定義してClaudeに公開する関数。name、description、input schema を持つJSONスキーマ。
- **ツールランナー**：SDK のベータ機能。ツール使用／ツール結果のループ全体を内部で処理する。
- **アダプティブ思考と effort**：Opus 5 ではデフォルトで有効。深さは `output_config` の effort で調整する。

### 詳細解説
L04 のスクリプトの中心は、停止理由で3つに分かれる `while` ループです。

```
while True:
    response = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=1024,
        tools=tools,
        messages=messages,
    )
    print(f"Stop reason: {response.stop_reason}")
    if response.stop_reason == "end_turn":
        # Claudeの処理は完了です。最終的なテキストを出力してbreakします。
        for block in response.content:
            if block.type == "text":
                print(block.text)
        break
    elif response.stop_reason == "tool_use":
        # レスポンス内のツール使用ブロックを探し、それぞれを実行します。
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                result = run_tool(block.name, block.input)
                print(f"Tool call: {block.name} {block.input} -> {result}")
                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    }
                )
        # アシスタントのレスポンスとこちらのツール実行結果を
        # messagesに戻してから再度ループし、Claudeが回答できるようにします。
        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_results})
    else:
        # max_tokensや拒否など、それ以外のstop reasonです。
        # messagesに変化がないため、ここで停止します。再度ループすると
        # 同じリクエストに何度も料金を払うことになります。
        print(f"Stopped early: {response.stop_reason}")
        break
```

スクリプトを `agent.py` として保存し、Python 3.10以降で、仮想環境を作成し、パッケージをインストールしてから実行します。

```
python3 -m venv .venv && source .venv/bin/activate
pip install anthropic python-dotenv
python agent.py
```

Windows PowerShellでは、最初の行を `py -m venv .venv` と `.venv\Scripts\Activate.ps1` の2つのコマンドに置き換えます。

`tool_use` のときは、アシスタントの応答とツール結果（`tool_use_id` で呼び出しに紐づく `tool_result`）を `messages` に戻してから、もう一度呼び出します。オースティンの例は、APIコールが2回、ツール実行が1回、最終的な回答が1回です。本番のコンプライアンスエージェントも同じ形で、違いは、実際のツールを使うこと、結果がサーバー送信イベントとしてUIにストリーミングされること、所見がリスク所見テーブルに永続化されることです。

L05 は、ツールの description の大切さを強調します。デンバーの旅行の例では、Claude が説明を読み、プロンプトを「今日の天気」と「この先数日」に対応させ、`get_weather` と `get_forecast` を選びます（同じターンで呼ぶことも、順番に呼ぶこともある）。手書きのループには、コードの量と、JSONスキーマの手書きという2つの危険信号があり、ツールランナーが解決します。TypeScript では `betaZodTool()` で各ツールを短いZodスキーマで書き、`client.beta.messages.toolRunner` を await すると最終的なアシスタントメッセージが返ります。Zodスキーマは、Claudeから送られる入力の検証も行います。

L06 は、思考ブロック、ツール呼び出し、推奨を含むテキストブロックの順に出力される例を示します。

```
response = client.messages.create(
    model="claude-opus-5",
    max_tokens=16000,
    thinking={"type": "adaptive", "display": "summarized"},  # summarized = return the reasoning text
    output_config={"effort": "high"},  # low | medium | high | xhigh | max
    tools=[weather_tool],
    messages=[
        {
            "role": "user",
            "content": "Plan a road trip out of San Francisco with two stops, "
                       "weighing weather and drive time.",
        }
    ],
)
```

### 注意点・限界
- `run_tool` の天気データはハードコードされたルックアップで、実際のアプリではデータベースやAPIにアクセスします。
- L04 のスクリプトは `dotenv` の2行で `.env.local` からキーを読み込みます（Python はそのファイルを自動では読み込まないため）。
- 拡張思考は、単純な分類、抽出、定型的な処理には控えます。結果を改善せず、レイテンシとコストが増えるだけだからです。
- effort は `thinking` ブロックの隣ではなく、`output_config` の中に置きます。

### ポイントまとめ
推論はClaude、ループとツールはあなた。停止理由で分岐し、思考は難問に使う。

### 確認の質問
- エージェントループの5つの手順を、停止理由とあわせて説明できますか。
- ツールの description があいまいだと、何が起きますか。
- ツールランナーを使うと、手書きのループから何がなくなりますか。

-----
[toTop](#totoppage)
## テーマ：エージェントを拡張する
### 背景
自分で定義するツールのほかに、Claude には、Anthropic があらかじめ組み込んだ形で提供する組み込みツール（L07。サーバーツールとクライアントツール）、手順を教える Skills（L08）、他社のサービスにつなぐ MCP（L09）があります。エージェントが長く動くと、コンテキストウィンドウの管理（L10）も必要になります。

### キー概念
- **サーバーツール**：ウェブ検索、コード実行、ウェブフェッチ。Anthropic が実行し、結果は同じレスポンスに入る。
- **クライアントツール**：メモリ、Bash。スキーマは Claude に組み込まれ、コードはあなたが実行する。
- **Skills**：`SKILL.md` を中核とする、指示・スクリプト・リソースのフォルダ。段階的に読み込まれる。
- **MCP**：サービス提供者が公開・保守する MCP サーバーに、標準プロトコルで接続する。
- **コンテキスト管理の4つのパターン**：ジャストインタイムコンテキスト、サーバーサイド圧縮、プロンプトキャッシング、メモリツール。

### 詳細解説
L07 では、`tools` 配列に `{"type": "web_search_20260209", "name": "web_search"}` や `{"type": "code_execution_20260120", "name": "code_execution"}` を宣言するだけで、検索クローラーもPythonサンドボックスも用意せずに使えます。`stop_reason` での分岐も、ツール結果の送り返しもありません。

L08 の Skills は、ワークスペースに一度アップロードして ID で参照します。ステータスレポート生成ツールの例では、セクション、トーン、要約の仕方、ブロッカーの扱い方が Skill の中にあり、アクティビティログはリクエスト時の文字列にすぎません。

```
response = client.messages.create(
    model="claude-opus-5",
    max_tokens=4096,
    container={
        "skills": [
            {
                "type": "custom",
                "skill_id": skill.id,
                "version": "latest",
            }
        ]
    },
    tools=[
        {
            "type": "code_execution_20250825",
            "name": "code_execution",
        }
    ],
    messages=[
        {
            "role": "user",
            "content": f"Generate the daily status report from this activity log:\n\n{activity_log}",
        }
    ],
)
```

L09 の MCP は、Asana・Googleカレンダー・Slack のような統合を自分で保守しなくて済むようにするためにあります。Linear MCP サーバーの例では、認証トークンを `.env.local` の新しい行に `LINEAR_MCP_TOKEN=` の形で追加し、次のように接続します。

```
import os
import anthropic
from dotenv import load_dotenv
load_dotenv(".env.local")  # loads ANTHROPIC_API_KEY and LINEAR_MCP_TOKEN
client = anthropic.Anthropic()
response = client.beta.messages.create(
    model="claude-opus-5",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "What tools do you have available?"}
    ],
    mcp_servers=[
        {
            "type": "url",
            "url": "https://mcp.linear.app/mcp",
            "name": "linear",
            "authorization_token": os.environ["LINEAR_MCP_TOKEN"],
        }
    ],
    tools=[
        {
            "type": "mcp_toolset",
            "mcp_server_name": "linear",
        }
    ],
    betas=["mcp-client-2025-11-20"],
)
print(response)
```

ツールスキーマを1つも書かずに、Claude がサーバーを内省してツールを列挙します。書き込みを避けたいときは、次のように使うツールだけを有効にします。

```
tools=[
    {
        "type": "mcp_toolset",
        "mcp_server_name": "slack",
        "default_config": {
            "enabled": False,
        },
        "configs": {
            "search_messages": {"enabled": True},
            "list_channels": {"enabled": True},
        },
    }
]
```

L10 のコンテキストは、入力時にも出力時にもコストが発生し、満杯になるとリクエストが失敗します。サーバーサイド圧縮は、`client.beta.messages.create` に `betas=["compact-2026-01-12"]` を付け、`context_management` に `{"type": "compact_20260112"}` の edit を入れてオプトインします。入力がトリガーしきい値を超えると、API が古いターンを自動で要約します。

```
response = client.beta.messages.create(
    betas=["compact-2026-01-12"],
    model="claude-opus-5",
    max_tokens=1024,
    context_management={
        "edits": [
            {"type": "compact_20260112"}
        ]
    },
    messages=messages,
)
```
プロンプトキャッシングは、システムプロンプトやツール定義のような安定した部分を呼び出し間で再利用します。メモリツールは、Claude がツール呼び出しでメモリディレクトリを読み書きし、ストレージバックエンドはクライアント側で実装します。

### 注意点・限界
- ウェブ検索で検証されたからといって真実とは限りません。常にClaudeの作業内容を再確認します。
- Skills を API で使うときは、コード実行を必ず有効にします。Skills はコード実行ツールのコンテナ内で実行されるためです。
- MCPコネクタは、このレッスンの時点ではベータ版で、リクエストにベータヘッダー（例では `mcp-client-2025-11-20`）を含めます。
- ジャストインタイムコンテキストは API の機能ではなく、何をいつ読み込むかの設計パターンです。

### ポイントまとめ
組み込みツール・Skills・MCPで拡張し、4つのパターンでコンテキストを管理する。

### 確認の質問
- サーバーツールの呼び出しに、エージェントループが要らないのはなぜですか。
- ツールと Skills と MCP を、それぞれどんなときに使いますか。
- コンテキスト管理の4つのパターンは、それぞれどの障害モードに対応しますか。

-----
[toTop](#totoppage)
## テーマ：Managed Agents
### 背景
手動のループは多くの機能にとって正しい形ですが、ループが数分〜数時間、多数のツールをまたいで動き続け、状態の保持やネットワークの不具合後の再開が要るとき、そのループを自分のサーバーで動かしたくなくなります。モジュール 4 は、そのループを Anthropic に委任する Managed Agents を、例（L11）と最小構成の実装（L12）で扱います。

### キー概念
- **Claude Managed Agents**：大規模にエージェントを構築・デプロイするための一連のAPI。すべての API アカウントでデフォルトで有効。
- **4つのプリミティブ**：Agent、Environment、Session、Events（この順序）。
- **ルーブリックとグレーダー**：完了の定義と、独自のコンテキストウィンドウで出力を評価する別のグレーダー。
- **メモリストア**：開始前に読み、終了後に書く。
- **マルチエージェント連携と権限ポリシー**：コーディネーターが専門エージェントに委任し、機密性の高いアクションは人間の判断を待つ。

### 詳細解説
L11 の Kanban ボードの例では、チケットを「進行中」の列に移すとセッションが起動し、Lighthouse と Puppeteer が入った環境とマウントされた GitHub リポジトリで作業します。ルーブリック（Lighthouseスコアが90以上、レンダリングをブロックするリソースがない、すべての画像が遅延読み込みされている）をグレーダーが評価し、デモではスコアが96まで上がります。2つ目のチケットを重ねると、2つのセッションが並行して動きます。価格追跡のエージェントは、メモリストアで先週の内容を確かめ、「コンピューティングコストは先週から15%低下しています」と伝えられます。監視アラートの例では、コーディネーターエージェントが3人の専門エージェントに委任し、結果を1つのインシデントサマリーにまとめ、Slack に送る前に権限ポリシーで人が承認します。

L12 は、Agent、Environment、Session を順に作り、Event ストリームを開いてからキックオフを送ります。

```
import anthropic
client = anthropic.Anthropic()
agent = client.beta.agents.create(
    name="Line Counter",
    model="claude-opus-5",
    system="You are a helpful agent that completes small file tasks.",
    tools=[
        {"type": "agent_toolset_20260401", "default_config": {"enabled": True}}
    ],
)
```

```
environment = client.beta.environments.create(
    name="line-counter-env",
    config={
        "type": "cloud",
        "networking": {"type": "limited"},
    },
)
```

```
session = client.beta.sessions.create(
    agent=agent.id,
    environment_id=environment.id,
    title="Count lines demo",
)
```

```
with client.beta.sessions.events.stream(session_id=session.id) as stream:
    # ストリームが開いている状態 — 次にキックオフを送信
    client.beta.sessions.events.send(
        session_id=session.id,
        events=[
            {
                "type": "user.message",
                "content": [
                    {
                        "type": "text",
                        "text": "Create a file in the temp directory, "
                                "count its lines, and report back.",
                    }
                ],
            }
        ],
    )
```

ストリームの消費では、`agent.message`（Claude のテキスト）、`agent.tool_use`（選んだツール）、`session.status_idle`（停止して入力を待つ）の3つを見ます。

### 注意点・限界
- Event ストリームは開いた後のイベントしか配信しないので、必ずキックオフの前に開きます。
- ネットワークは `limited` なら `allowed_hosts` のホストだけにアクセスでき、`unrestricted` は事前にリストアップできないサイトにアクセスしなければならない場合にだけ使います。
- デモは最初の idle イベントで止まりますが、実際のアプリでは `event.stop_reason.type`（`end_turn`・`requires_action`）を確かめます。
- 完全な制御が要るときは、手動のループを選びます。

### ポイントまとめ
Agent・Environment・Sessionを作り、Eventsを送って読む。ループはAnthropicが動かす。

### 確認の質問
- 4つのプリミティブは、それぞれ何を表しますか。
- Event ストリームを、なぜキックオフの前に開くのですか。
- 接続が切れたとき、見逃したイベントをどう確認しますか。

-----
[toTop](#totoppage)
## テーマ：Claude Codeで構築する
### 背景
Claude APIを呼び出すコードを手で書くのも問題ありませんが、本文は、さらに速い方法として Claude に書かせることを示します。L13 は、コース全体を通して学んできたのと同じプリミティブを使い、ツールランナーと Claude TypeScript SDK で、スタブ化されたファイルからAPI統合を Claude Code に埋めさせます。クイズと修了バッジには本文がありません。

### キー概念
- **Claude Code**：ターミナル内でファイルを編集し、コマンドを実行するエージェント。
- **Claude API スキル**：Claude Code に付属する組み込みスキル。`/claude-api` で呼び出すか、TypeScript SDK の使用を検知すると自動で呼び出される。
- **良いプロンプトの3つの指定**：ファイル、パターン、最終状態。

### 詳細解説
プロジェクトは天気を取得するTypeScriptファイルで、`getWeather`（都市を受け取り、気温と天候を返す）と `run`（ツールランナーと Claude TypeScript SDK を使うはずの関数）の2つのスタブがあります。ターミナルでプロジェクトフォルダを開いて Claude Code を起動し、1つのプロンプトを渡すと、Claude Code は型に沿って `getWeather` と `run` を埋め、ファイルの末尾に呼び出しを足し、スクリプトを実行して出力を報告します。エラーが出れば、エラーメッセージを読んでその場で直します。この実行では、都市の型に基づいて出力を返す Zodツールと、ツールランナー、`run` 関数が作られました。

### 注意点・限界
- 本文は、渡したプロンプトの全文を示していません（3つの指定だけを示します）。
- Claude Code が作ったコードは、差分をレビューします。

### ポイントまとめ
ツールを定義しランナーに渡す形は、スタブ化してClaude Codeに任せ差分を見る。

### 確認の質問
- 良いプロンプトが指定する3つのことは何ですか。
- 組み込みの Claude API スキルは、どんなときに呼び出されますか。
- Claude APIのコードの見慣れた形の3つの手順は何ですか。

-----
[toTop](#totoppage)
## 活用案
### 案1：既存アプリに1つの機能を足す
L01・L02 の形をなぞり、自分の業務アプリのボタン1つに `messages.create` を組み込みます。まずAPIキーを `.env.local` に置いて `.gitignore` に入れ、システムプロンプトにチームのトーンやルールを書き、ユーザー入力に対象の文書を入れます。レスポンスはブロックの配列なので、`text` 型だけを取り出して画面に返します。次に L03 の手順で、実際の入力から20〜30個の例を集めて評価を作り、Haiku から試して、出荷してよい出力を返す最も安いモデルを選びます。`response.usage` を記録しておけば、請求額の計算根拠を手元に残せます。【補足】最初は下書きの生成のように、人が確認してから使う機能を選ぶと、出力の確認がしやすくなります。（329字）

### 案2：自分のループでツールを使うエージェントを作る
L04 の天気のスクリプトを写して動かし、停止理由が `tool_use`、`end_turn` と2回のターンで終わることを確かめます。次に `run_tool` のハードコードを、自分のデータベースや社内APIを呼ぶ関数に置き換え、ツールの description を具体的に書きます。停止理由が `end_turn`・`tool_use` 以外のときに抜ける分岐は、同じリクエストの再送を防ぐために必ず残します。ツールが増えたら、L05 のツールランナーに移り、各ツールを短いスキーマの定義にします。難しい比較を伴う問いだけ、L06 の effort を上げて思考の要約を表示させ、推論が問題同士を結び付けているかを読みます。（288字）

### 案3：長い仕事を Managed Agents に任せる
数分以上かかり、ファイルを扱う仕事（L12 のファイル共有のクリーンアップのようなもの）を1つ選びます。Agent にはモデル、システムプロンプト、agent toolset を、Environment には `limited` のネットワークと必要なホストだけを設定し、Session を作ります。Event ストリームを先に開いてからキックオフを送り、`agent.message`、`agent.tool_use`、`session.status_idle` を画面に流します。完了は `event.stop_reason.type` で確かめます。慣れてきたら L11 のように、完了の定義をルーブリックで書き、Slack への投稿のような機密性の高いアクションには権限ポリシーで人の承認を挟みます。（326字）

-----
[toTop](#totoppage)
