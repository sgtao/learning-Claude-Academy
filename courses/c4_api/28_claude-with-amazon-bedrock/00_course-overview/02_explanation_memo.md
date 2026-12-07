###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 解説メモ：Amazon BedrockでのClaude（レッスン原本の連結）
- `title`: Amazon BedrockでのClaude（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/claude-with-amazon-bedrock

-----
[toTop](#totoppage)
## 解説
### 1. 要約
Amazon Bedrock経由でClaudeを使う65レッスン。boto3の `bedrock-runtime` クライアントに、AWSの認証情報、リージョン、推論プロファイルIDを用意して `client.converse` を呼ぶ。メッセージは保存されないため毎回全履歴を送る。システムプロンプトは `system`、temperatureと停止シーケンスは `inferenceConfig` に入れる。プロンプトは評価で測って改善する。ツール使用は `toolSpec`・`toolUse`・`toolResult`・`stopReason`・`toolChoice` で組み、RAGはTitanの埋め込み、BM25、RRF、リランキングで作る。拡張思考は `additionalModelRequestFields`、キャッシュは `cachePoint`。後半はMCP、Claude Code、コンピューター操作、エージェント。

### 2. 例え話
【補足】原本に無い例え。卸売市場から料理を取り寄せる店の窓口に例える。
- お客さん（ブラウザのユーザー）は、注文を店の窓口（あなたのサーバー）に出す。窓口は、取引先の市場（AWS Bedrock）に、入館証（AWSの認証情報）を見せて注文を送る。入館証が無いと最初の注文で止まる（L03 の `NoCredentialsError`）。
- 市場には何人かの料理人（Claude のモデル：Opus・Sonnet・Haiku）がいるが、すべての支店（リージョン）にすべての料理人がいるわけではない。注文票に料理人の名簿の名前（カタログのモデルID）を書くと、その料理人がいない支店では断られる。代わりに案内所の受付番号（「Cross-region inference」の推論プロファイルID）を書くと、その料理人がいる支店へ回してくれる（L03）。
- 料理人は前の注文を覚えていない。窓口は毎回、これまでのやり取りを全部書いた伝票（`messages` の全履歴）を送る（L04）。
- 料理人は、手元に無い情報が要るとき「これを調べて」と頼む（`toolUse`）だけで、自分では調べに行かない。調べる（関数を実行する）のは窓口で、結果をツール結果部分（`toolResult`）として返す。Claudeがツールを要求し、あなたのサーバーが実行するという L21〜L27 の流れに当たる。

### 3. セクション別の解説
#### モジュールの一覧と、各モジュールで学ぶこと
カタログのモジュール名と、原本のレッスン番号（`## Lnn`）の対応。カタログのレッスン番号はクイズを数えるため、L10 以降で原本の番号とずれる。この解説の番号は原本の番号。クイズと修了バッジは原本に本文が無い。

| モジュール | 原本のレッスン | 学ぶこと |
|---|---|---|
| コース紹介 | L01 | Opus・Sonnet・Haikuの違いと選び方、アプリの部分ごとの使い分け |
| APIの操作 | L02〜L09（ほかにクイズ：本文なし） | Bedrockを経由するデータの流れ、boto3の `converse`、認証・リージョン・推論プロファイル、マルチターン会話、システムプロンプト、Temperature、ストリーミング、プリフィルと停止シーケンス、構造化データ |
| プロンプト評価 | L10〜L15（ほかにクイズ：本文なし） | 評価の必要性、評価ワークフロー、テストデータセットの生成、評価パイプライン、モデルベースとコードベースの採点 |
| プロンプトエンジニアリング | L16〜L20（ほかにクイズ：本文なし） | `PromptEvaluator` での改善サイクル、明確で直接的、具体的、XMLタグ、例（one-shot／multi-shot） |
| ツール使用 | L21〜L32（ほかにクイズ：本文なし） | ツール関数、`toolSpec` のJSONスキーマ、`toolChoice`、`toolUse`・`toolResult`、`stopReason` での会話ループ、複数ツール、バッチツール、ツールでの構造化データ、柔軟なツール抽出、テキストエディタツール |
| 検索拡張生成 | L33〜L41（ほかにクイズ：本文なし） | チャンキング、Amazon Titanの埋め込み、コサイン類似度、ベクトルデータベース、BM25、RRF、リランキング、コンテキスト取得 |
| Claudeの機能 | L42〜L47（ほかにクイズ：本文なし） | 拡張思考と適応的思考、画像、PDF、引用、プロンプトキャッシュと `cachePoint` |
| Model Context Protocol | L48〜L58（ほかにクイズ：本文なし） | MCPクライアントとサーバー、ツール・リソース・プロンプトの定義、サーバーインスペクター、`to_bedrock_tools`、3つのプリミティブの制御者 |
| エージェント | L59〜L65 | Claude Code の実践、MCPサーバーの追加、並列化（Git worktree）、自動デバッグ、コンピューター操作とその仕組み、エージェントの特性 |
| 最終評価 | 本文なし | 本文なし（最終確認クイズと修了バッジ） |

#### 呼び方の対応
原本の中で、同じものが複数の表記で書かれている。

| 指すもの | 原本の表記 |
|---|---|
| アシスタントメッセージを先に書いておく手法 | プリフィル（L08 など）／事前入力アシスタントメッセージ（L12）／事前入力（pre-fill）（L30） |
| 応答を止める文字列 | 停止シーケンス（L08 など）／ストップシーケンス（L09・L12）／`stopSequences`（コード） |
| Claudeがツールを要求する部分 | ToolUse パート（L24）／ツール使用部分（L25）／`toolUse`（コード） |
| ツールの結果を返す部分 | ToolResult（L21・L24）／ツール結果部分・ツール結果パーツ（L25・L26）／`toolResult`（コード） |
| （このメモの表記） | 文中は「停止シーケンス」「ToolUse パート」「ツール結果部分」、コードのキーは原本のまま |
| 応答の終了理由 | `stopReason`（L24、Bedrockの応答のフィールド）／`stop_reason`（L27 の `chat` が返す辞書のキー） |
| 応答の前に考えさせる機能 | 拡張思考／思考モード（L42 の図の説明） |
| デスクトップを操作する機能 | コンピューター操作（L63）／Computer Use（L64 の見出し、L65） |
| キャッシュを区切る位置 | キャッシュポイント（L47 の本文）／`cachePoint`（コード） |

#### 1. L01 Claudeモデルの概要（overview-of-claude-models）（見出しの節）
- 3つのモデルファミリー（Opus・Sonnet・Haiku）はコア機能（テキスト生成、コーディング、画像分析など）を共有し、違いはインテリジェンス・速度・コストのバランス。このコースの例は Claude Haiku 4.5。
- Opusは最高水準のインテリジェンスで、トレードオフは中程度のレイテンシと高いコスト。Sonnetはバランスで「ほとんどの実用的なアプリケーション」向け。Haikuは最速。Haikuも拡張思考で推論できるが、どの程度の推論が必要かを自分で判断しない。
- 選び方：インテリジェンスが最優先ならOpus、速度ならHaiku、バランスならSonnet。「多くのチーム」は同じアプリの部分ごとに使い分ける。
- **根拠**：「L01 Claudeモデルの概要（overview-of-claude-models）」の節「Claudeには3つの異なるモデルファミリーがあり、それぞれ異なる優先事項に合わせて最適化されています」

#### 2. L02 APIへのアクセス（accessing-the-api）（見出しの節）
- ユーザーの入力からAIの応答までのデータの流れを、AWS Bedrockを使って7段階で示す。
- ユーザーが送信 → サーバーが受信 → サーバーはBedrockクライアントでAWS Bedrockへ送る → リクエストにユーザーメッセージとモデルID（Claude HaikuやClaude Sonnetなど）→ モデルが生成 → AWS Bedrockがアシスタントメッセージを返す → サーバーがブラウザへ転送。
- **根拠**：「L02 APIへのアクセス（accessing-the-api）」の節「AWS Bedrockを使ってこれがどのように機能するかを順を追って見ていき」

#### 3. L03 リクエストを送信する（making-a-request）（見出しの節）
- 必須は Bedrock Runtime Client・Model ID・User Message の3つ。`pip install boto3` のあと `boto3.client("bedrock-runtime", region_name="us-west-2")` でクライアントを作る。
- 認証：クライアントはすべてのリクエストにAWSの認証情報で署名する。AWS CLI を入れ `aws configure` などでセットアップ。無いと最初のリクエストが `NoCredentialsError` で止まる。
- リージョン：すべてのモデルがすべてのAWSリージョンにあるわけではなく、無いリージョンから送ると分かりにくいエラーになる。推論プロファイルが、モデルのあるリージョンへ自動でルーティングする。IDはBedrockコンソールの「Cross-region inference」で確認する。Haiku 4.5 は `us.anthropic.claude-haiku-4-5-20251001-v1:0`。このモデルをコース全体で使い続ける。
- メッセージの `content` はリスト（要素は `{"text": ...}`）で、テキストや画像を混ぜられる。`client.converse(modelId=..., messages=[...])` を呼び、テキストは `response["output"]["message"]["content"][0]["text"]`。
- **根拠**：「L03 リクエストを送信する（making-a-request）」の節「推論プロファイルは、選択したモデルが実際にホストされているリージョンへリクエストを自動的にルーティングすることで、リージョンごとの利用可否の問題を解決します」

#### 4. L04 マルチターン会話（multi-turn-conversations）（見出しの節）
- BedrockとClaudeはメッセージを保存しない。コード内でメッセージのリストを維持し、毎回全体を渡す。
- ヘルパー関数 `add_user_message`・`add_assistant_message`・`chat` を作る。ロールは ユーザー → アシスタント の交互で、同じロールの連続は許されない（APIが要求する）。
- **根拠**：「L04 マルチターン会話（multi-turn-conversations）」の節「BedrockとClaudeは、いかなるメッセージも保存しません」

#### 5. L05 システムプロンプト（system-prompts）（見出しの節）
- 要件をユーザーメッセージに書く方法の限界（4つ）を挙げ、特定の専門家として振る舞うよう伝えるシステムプロンプトに置き換える。例はAWSクラウドサポートスペシャリスト。
- `converse` に `system=[{"text": system_prompt}]` を渡す。要件：空の文字列は不可／「text」キーを持つ辞書のリスト／どのユーザーメッセージよりも先に処理／リクエストごとに変更できるが1つの `messages` の途中では変更できない。
- Claude APIの一部モデルにある、`messages` に `system` ロールを入れる方法はAmazon Bedrockでは利用できない。
- **根拠**：「L05 システムプロンプト（system-prompts）」の節「システムプロンプトを空の文字列にすることはできません」

#### 6. L06 Temperature（temperature）（見出しの節）
- テキスト生成はトークン化・予測・サンプリングの3フェーズ。Temperatureは0から1の小数で、0は常に最も確率の高いトークンを選ぶ。
- デフォルトは1.0。`chat` で `"inferenceConfig": {"temperature": temperature}` を渡して上書きする。低い（事実・コーディング・データ抽出など）から高い（ブレインストーミング・ジョークなど）へのタスク例。
- **根拠**：「L06 Temperature（temperature）」の節「デフォルトでは、Claudeのtemperatureは1.0に設定されており、これは最大限の創造性を意味します」

#### 7. L07 ストリーミング（streaming）（見出しの節）
- `converse_stream` はすぐに `stream` を含む応答を返し、ストリームはイベントを生成するジェネレーター。
- テキストは `contentBlockDelta` の `["delta"]["text"]`。順序は `messageStart` → 複数の `contentBlockDelta` → `contentBlockStop` → `messageStop` → `metadata`。実際のアプリでは「通常」WebSocketsやServer-Sent Eventsでフロントエンドへ送る。
- **根拠**：「L07 ストリーミング（streaming）」の節「基本的なテキスト生成では、」…（中略）…「イベントだけに注目すれば十分です」

#### 8. L08 モデルの出力を制御する（controlling-model-output）（見出しの節）
- プリフィル：メッセージリストの末尾に、応答の書き出しを入れたアシスタントメッセージを足す。Claudeは続きから書き、プリフィル部分を繰り返さない（両方をつなげて完全な応答）。
- 停止シーケンス：`"inferenceConfig"` の `"stopSequences"` に文字列のリストを入れる。生成した瞬間に止まり、停止シーケンス自体は含まれない。`stop_sequences=["5"]` で「1, 2, 3, 4,」。
- **根拠**：「L08 モデルの出力を制御する（controlling-model-output）」の節「停止シーケンス自体は応答には含まれません」

#### 9. L09 構造化データ（structured-data）（見出しの節）
- 構造化データを頼むと、Claudeは説明文やmarkdownを付け足す。例はAWS EventBridgeルールを生成するWebアプリ。
- 開始デリミタ（「```json」）をプリフィルし、終了デリミタ（「```」）で停止させ、間だけを取る。`json.loads(text.strip())` でパースする。
- **根拠**：「L09 構造化データ（structured-data）」の節「開始デリミタをプリフィルして、終了デリミタで停止させることです」

#### 10. L10 プロンプト評価（prompt-evaluation）（見出しの節）
- プロンプトエンジニアリングはプロンプトを良くする手法、プロンプト評価はどれだけうまく機能するかを測る自動テスト。
- 草稿の後の通常3つの選択肢：一度だけテスト／数回テストしてコーナーケースを1つか2つ直す／評価パイプラインでスコアを付けて反復。前の2つは罠で、解決策は選択肢3。
- **根拠**：「L10 プロンプト評価（prompt-evaluation）」の節「解決策は、選択肢3、つまり体系的な評価を受け入れることです」

#### 11. L11 典型的な評価ワークフロー（a-typical-eval-workflow）（見出しの節）
- 5つのステップ：プロンプトを書く → データセット（例は3つの質問）→ プロンプトテンプレートと統合してClaudeに送る → グレーダーで採点（通常1〜10）→ 変更して繰り返す。
- 例：10・4・9で平均7.66。「Answer the question with ample detail」を足したv2は8.7。
- **根拠**：「L11 典型的な評価ワークフロー（a-typical-eval-workflow）」の節「プロンプトを客観的に測定・改善するための体系的なアプローチに従います」

#### 12. L12 テストデータセットの生成（generating-test-datasets）（見出しの節）
- 目標はAWS特有のコード（Python関数、JSON設定、正規表現）を、説明なしでコードだけ書かせるプロンプト。
- テストケースは手動でも自動生成でもよい。自動生成は高速なHaikuが理にかなう。`generate_dataset()` は「```json」のプリフィルと停止シーケンスでJSONを取り、`dataset.json` に保存する。
- **根拠**：「L12 テストデータセットの生成（generating-test-datasets）」の節「Haikuのような高速なモデルを使うのが理にかなっています」

#### 13. L13 評価の実行（running-the-eval）（見出しの節）
- 3つの関数：`run_prompt`（テストケースとテンプレートを結合）・`run_test_case`（実行と採点）・`run_eval`（データセット全体）。
- スコアは仮に10を固定で返す。Claude Haikuでも全体の処理に30秒以上かかることがある。
- **根拠**：「L13 評価の実行（running-the-eval）」の節「これはほとんどのAI評価システムが基盤としている構造そのものです」

#### 14. L14 モデルベースの採点（model-based-grading）（見出しの節）
- グレーダーはコード・モデル・人間の3種類。評価基準のうちフォーマットと有効な構文はコードグレーダー、タスクへの追従はモデルグレーダー。
- `grade_by_model` は strengths・weaknesses・reasoning・score をJSONで返させる。理由を求めないとスコアは6前後に寄りがち。
- **根拠**：「L14 モデルベースの採点（model-based-grading）」の節「この文脈がないと、モデルはスコアを6前後の中間的な値にしがちです」

#### 15. L15 コードベースの採点（code-based-grading）（見出しの節）
- フォーマット準拠と有効な構文を `json.loads()`・`ast.parse()`・`re.compile()` で確かめ、成功で10点、失敗で0点。テストケースの format は「json」「python」「regex」。
- `score = (model_score + syntax_score) / 2` で平均を取る。重みは調整できる。
- **根拠**：「L15 コードベースの採点（code-based-grading）」の節「コードが正常にパースされた場合は満点の10点を獲得します」

#### 16. L16 プロンプトエンジニアリング（prompt-engineering）（見出しの節）
- 目標 → 初期プロンプト → 評価 → 手法の適用 → 再評価、を繰り返す。例はアスリートの1日分の食事プラン。
- `PromptEvaluator(max_concurrent_tasks=5)`。レート制限を避けるため並行数は低い値（3など）から。`generate_dataset` に task_description・prompt_inputs_spec・num_cases、`run_evaluation` に extra_criteria。初期スコアは10点中2.3点。
- **根拠**：「L16 プロンプトエンジニアリング（prompt-engineering）」の節「レート制限エラーを避けるため、低い並行数の値（3など）から始めてください」

#### 17. L17 明確で直接的であること（being-clear-and-direct）（見出しの節）
- 最初の一行が最も重要。明確（シンプルな言葉、欲しいものを正確に）と直接的（質問でなく指示、動作動詞から）。
- 冒頭の一行を変えただけで評価スコアが2.32から3.92へ。
- **根拠**：「L17 明確で直接的であること（being-clear-and-direct）」の節「評価スコアが2.32から3.92へと跳ね上がりました」

#### 18. L18 具体的であること（being-specific）（見出しの節）
- 2種類：出力が持つべき特質（品質に関するガイドライン）と、従うべき手順（プロセスのステップ）。
- ガイドライン6項目の食事プランで3.92から7.86。プロセスのステップの方式は7.3。手順は難しい問題のトラブルシューティング・意思決定・クリティカルシンキング・より広い視点で足す。
- **根拠**：「L18 具体的であること（being-specific）」の節「品質に関するガイドラインは出力がどのようなものになるかを制御し、プロセスのステップはClaudeがその出力にどのように到達するかを制御します」

#### 19. L19 XMLタグで構造化する（structure-with-xml-tags）（見出しの節）
- XMLタグは指示とデータの区切り文字。タグ名は公式のXML仕様に従わなくてよく、具体的な名前のほうがよく機能する。
- 例：`<sales_records>`、`<my_code>` と `<docs>`、`<athlete_information>`。大量のデータ、複数の種類のコンテンツ、指示と混同されうるコンテンツで特に役立つ。
- **根拠**：「L19 XMLタグで構造化する（structure-with-xml-tags）」の節「タグ名は公式のXML仕様に従う必要はありません」

#### 20. L20 例を提供する（providing-examples）（見出しの節）
- one-shot／multi-shot。導入文、`<sample_input>` と `<ideal_output>`、具体的な例。皮肉のツイートには複数の例と注意のコンテキスト。
- 評価レポートで最も高いスコアの出力を例に使い、なぜ良いかの説明を足す。
- **根拠**：「L20 例を提供する（providing-examples）」の節「例がなぜ優れているのかを説明することで、例をさらに効果的にできます」

#### 21. L21 ツール使用の紹介（introducing-tool-use）（見出しの節）
- Claudeはデフォルトでは訓練の情報しか使えない。ツールが外部データとの橋渡しになる。
- 流れは 初期リクエスト → ツールリクエスト → データ取得（サーバーがコードを実行）→ 最終回答。実装はこの順でなく、ツール関数 → JSONスキーマ → ToolUseとToolResultの処理 → リクエストにスキーマ、の順。
- **根拠**：「L21 ツール使用の紹介（introducing-tool-use）」の節「実装は、概念上の手順と同じ順序には従いません」

#### 22. L22 ツール関数（tool-functions）（見出しの節）
- 例はリマインダー：Claudeは正確な時刻・日付の加算・リマインダーの設定が苦手。ツールは現在の日時取得・期間の加算・リマインダー設定の3つ。
- ツール関数はただのPython関数。分かりやすい引数、入力の検証、意味のあるエラー。`get_current_datetime(date_format="%Y-%m-%d %H:%M:%S")`。
- **根拠**：「L22 ツール関数（tool-functions）」の節「適切な名前が付けられた、わかりやすい引数を使用する」

#### 23. L23 ツール用のJSONスキーマ（json-schema-for-tools）（見出しの節）
- スキーマは `toolSpec`（name・description・`inputSchema`）。作り方：引数をサンプル値の辞書にする → JSONに（`True` を `true`）→ 「JSON to JSON Schema converter」に貼る（`$schema` は削除）→ 各プロパティに詳細な説明。
- ツールの説明は3〜4文。スキーマは「コードとClaudeの間の契約」。
- **根拠**：「L23 ツール用のJSONスキーマ（json-schema-for-tools）」の節「このスキーマは、あなたのコードとClaudeの間の契約として機能し」

#### 24. L24 ツール使用レスポンスの処理（handling-tool-use-responses）（見出しの節）
- `toolChoice`：auto（デフォルト）／any／特定のツール（テストに便利）。
- ツールを使いたいとき、応答はTextパートとToolUseパート（`toolUseId`・`name`・`input`）を含む。ヘルパーを、文字列でもパートのリストでも受けられる形に直し、`chat` は `text, parts` を返す。
- トップレベルの `stopReason` が `"tool_use"` ならツールを呼びたい。今の `chat` はまだ返さないので、`toolUse` キーの有無で検出する。
- **根拠**：「L24 ツール使用レスポンスの処理（handling-tool-use-responses）」の節「Claudeがツールを使用したい場合、単なるテキストではなく、複数のコンテンツパートを含むアシスタントメッセージを返します」

#### 25. L25 ツール関数を実行する（running-tool-functions）（見出しの節）
- 1回の応答に複数のツール使用部分がありうる。`run_tools` で `toolUse` を含むパートを集め、`run_tool(tool_name, tool_input)` で実行する。
- ツール結果部分は `toolUseId`・`content`（文字列）・`status`（"success" または "error"）。try-catchで囲み、失敗は `status` を "error" にして返す。
- **根拠**：「L25 ツール関数を実行する（running-tool-functions）」の節「ツールの実行はtry-catchブロックで囲んでください」

#### 26. L26 ツール結果の送信（sending-tool-results）（見出しの節）
- 最初の応答を `add_assistant_message()` で履歴に足し、`add_user_message(messages, run_tools(parts))` で結果をユーザーメッセージにする。
- 完全なメッセージ履歴と元のツールスキーマを送り返す。スキーマが無いとClaudeはツール参照で混乱する。
- **根拠**：「L26 ツール結果の送信（sending-tool-results）」の節「ツールスキーマを含めることは非常に重要です」

#### 27. L27 ツールを使ったマルチターン会話（multi-turn-conversations-with-tools）（見出しの節）
- ツールが要らない質問でも常に結果を処理すると、空のメッセージが入る。停止理由は `"tool_use"`・`"end_turn"`・`"max_tokens"`・`"stop_sequence"`。
- `chat` は `parts`・`stop_reason`（`response["stopReason"]`）・`text` の辞書を返す。`run_conversation` は `stop_reason` が `"tool_use"` でなくなるまでループする。
- **根拠**：「L27 ツールを使ったマルチターン会話（multi-turn-conversations-with-tools）」の節「すべての会話にツールの結果を追加するだけでは、問題が発生します」

#### 28. L28 複数のツールの追加（adding-multiple-tools）（見出しの節）
- 新しいツールは2ステップ：tools配列にスキーマを入れる／ルーティング関数（`run_tool`）にケースを足す。
- 「100日後の病院のリマインダー」で、`get_current_datetime` → `add_duration_to_datetime` → `set_reminder` の順に呼ばれる。
- **根拠**：「L28 複数のツールの追加（adding-multiple-tools）」の節「新しいツールの追加に必要なのはたった2つのシンプルなステップだけです」

#### 29. L29 バッチツール使用（batch-tool-use）（見出しの節）
- Claudeは並列にツールを呼べるが、バージョンによっては活用しない。複数のツールをまとめて呼ぶ `batch_tool` を作る。
- `invocations` の各要素は `name` と `arguments`（JSON文字列）。`run_batch` で順に `run_tool` を呼ぶ。`tool_input` はスプラット演算子を使わずにそのまま渡す。
- **根拠**：「L29 バッチツール使用（batch-tool-use）」の節「スプラット演算子（」…（中略）…「を使わずに」

#### 30. L30 ツールを使った構造化データ（structured-data-with-tools）（見出しの節）
- プリフィルと停止シーケンスより信頼性が高いが、実装はより複雑。抽出したい構造と一致する入力のツールを作り、Claudeに「呼び出させる」。
- `toolChoice` でそのツールを強制する（構造化出力では「ほとんどの場合」3番目）。`chat(messages, tools=[article_details_schema], tool_choice="article_details")`。フォローアップは不要。
- **根拠**：「L30 ツールを使った構造化データ（structured-data-with-tools）」の節「ほとんどの場合3番目の選択肢を使いたいはずです」

#### 31. L31 柔軟なツール抽出（flexible-tool-extraction）（見出しの節）
- 任意のオブジェクトを受ける汎用ツール `to_json`（追加のプロパティを許可）を1つ作り、構造はプロンプトで指定する。結果は専用スキーマほど良くない。
- セットアップ作業の10%で約90%の品質。プロトタイピング向き、重要な本番や複雑な入れ子には専用スキーマ。
- **根拠**：「L31 柔軟なツール抽出（flexible-tool-extraction）」の節「セットアップ作業の10%で約90%の品質を得られる」

#### 32. L32 テキストエディタツール（the-text-editor-tool）（見出しの節）
- JSONスキーマだけがClaudeに組み込まれ、実装は自分で用意する。Claude 4以降は `"text_editor_20250728"`、それより前は `"text_editor_20250124"`（ツール名 `str_replace_editor`、`undo_edit` あり）。
- view・str_replace・create・insert の4コマンドを処理する。`run_tool` では `"str_replace_based_edit_tool"` の `command` で分岐する。
- **根拠**：「L32 テキストエディタツール（the-text-editor-tool）」の節「実際の実装は自分で用意する必要があります」

#### 33. L33 Retrieval Augmented Generation(検索拡張生成)の紹介（introducing-retrieval-augmented-generation）（見出しの節）
- 800ページの財務報告書を全部プロンプトに入れると、トークン制限・効果の低下・コストと時間・情報過多でのパフォーマンス低下の問題がある。
- RAGはチャンクに分け、質問に最も関連するチャンクだけを入れる。前処理・検索の仕組みなどの複雑さが増す。
- **根拠**：「L33 Retrieval Augmented Generation(検索拡張生成)の紹介（introducing-retrieval-augmented-generation）」の節「質問ごとに最も関連性の高いチャンクだけをClaudeに渡す」

#### 34. L34 テキストチャンキング戦略（text-chunking-strategies）（見出しの節）
- サイズベース（オーバーラップ）・構造ベース・意味ベースの3つ。`chunk_by_char`・`chunk_by_sentence`・`chunk_by_section` のコード。
- 選び方：文字ベースは最も信頼性の高いフォールバック、文単位は散文、セクション単位は構造化されたドキュメント。ユーザーアップロードには文字ベースが最も安全なことが「多い」。
- **根拠**：「L34 テキストチャンキング戦略（text-chunking-strategies）」の節「文字ベースのチャンキングが最も安全な選択肢となることが多いです」

#### 35. L35 テキスト埋め込み（text-embeddings）（見出しの節）
- 埋め込みは意味の数値表現で、通常1024個の数字（範囲は-1から+1）。各数字の意味は人間には解釈できない。
- `client.invoke_model` で `"amazon.titan-embed-text-v2:0"` を呼ぶ（`inputText`・`dimensions`=1024・`normalize`=True）。Titanへのアクセスをコンソールでリクエストする必要がある場合があり、v2が無ければv1でも学習には同様に機能する。
- **根拠**：「L35 テキスト埋め込み（text-embeddings）」の節「AWS Bedrockコンソールで、Titan埋め込みモデルへのアクセスをリクエストする必要がある場合がある点に注意してください」

#### 36. L36 RAGの全体フロー（the-full-rag-flow）（見出しの節）
- 2つの数値を返す架空のモデルで、医学 `[0.97, 0.34]` とソフトウェア `[0.30, 0.97]` を正規化し、ベクトルデータベースに保存する。クエリ `[0.1, 0.89]` との類似度はソフトウェア0.983、医学0.398。【補足】0.398 は原本の値で、正規化後の値から計算すると約0.434になる。
- コサイン類似度は-1〜1で1に近いほど類似。コサイン距離は `1 - コサイン類似度` で0に近いほど類似。全体は7手順。
- **根拠**：「L36 RAGの全体フロー（the-full-rag-flow）」の節「これは単に」…（中略）…「であり、次のように解釈しやすい数値を得ることができます」

#### 37. L37 RAGフローを実装する（implementing-the-rag-flow）（見出しの節）
- `report.md` を `chunk_by_section` で分け、`[generate_embedding(chunk) for chunk in chunks]` で1つずつ埋め込む（複数のAPI呼び出しで時間がかかる）。
- `VectorIndex` に埋め込みと元のテキストの両方を保存し、`store.search(user_embedding, 2)` で上位2件。距離はソフトウェアエンジニアリング0.71、手法のセクション0.72。
- **根拠**：「L37 RAGフローを実装する（implementing-the-rag-flow）」の節「埋め込みと元のテキストの両方を保存するということです」

#### 38. L38 BM25 レキシカル検索（bm25-lexical-search）（見出しの節）
- セマンティック検索は「INC-2023-Q4-011」のような正確な一致を見逃すことがある。セマンティック検索とレキシカル検索を並行させ、結果をマージする。
- BM25：トークン化 → 頻度を数える → 希少性で重み付け → スコアリング。`BM25Index` は `add_document()` と `search()` を持つ。
- **根拠**：「L38 BM25 レキシカル検索（bm25-lexical-search）」の節「検索の関連性においてはるかに重要であるということです」

#### 39. L39 マルチサーチRAGパイプライン（a-multi-search-rag-pipeline）（見出しの節）
- `Retriever` クラスが VectorIndex と BM25Index に質問を渡し、結果をマージする。スコアの仕組みが違うので Reciprocal Rank Fusion（RRF）を使う。
- `RRF_score(d) = Σ(1 / (k + rank_i(d)))`。k は通常60（1もうまく機能）。k=1の例で Section 2 が0.833、Section 6 が0.75、Section 7 が0.583。
- **根拠**：「L39 マルチサーチRAGパイプライン（a-multi-search-rag-pipeline）」の節「通常は60ですが、より明確な結果を得るには1もうまく機能します」

#### 40. L40 結果のリランキング（reranking-results）（見出しの節）
- マージ後の後処理として、関連性で並べ替えるようClaudeに頼む。
- チャンク全体でなく一意のID（例 `["1p5g", "51n3", "ab83"]`）を返させる。`reranker_fn(docs, query_text, k)`。レイテンシは増えるが精度が大きく上がる。
- **根拠**：「L40 結果のリランキング（reranking-results）」の節「Claudeにテキストチャンク全体を返すよう依頼すると非効率です」

#### 41. L41 コンテキスト取得（contextual-retrieval）（見出しの節）
- チャンクは元の文書の文脈を失う。保存前にClaudeに各チャンクのコンテキストを書かせ、元のチャンクと合わせた「コンテキスト化されたチャンク」をベクトルとBM25の両方に保存する。
- 文書が大きすぎるときは、冒頭のいくつかのチャンクと対象の直前のチャンクだけを渡す（`num_start_chunks`・`num_prev_chunks`）。
- **根拠**：「L41 コンテキスト取得（contextual-retrieval）」の節「Claudeに各チャンクへのコンテキストの追加を依頼します」

#### 42. L42 拡張思考（extended-thinking）（見出しの節）
- 応答は推論コンテンツ部分とテキスト部分。署名で改ざんを防ぎ、秘匿化されたものは `redactedContent`。精度は上がるがコスト（思考トークンに料金）とレイテンシが増える。
- Bedrockは `additionalModelRequestFields` から思考設定を読む。Haiku 4.5 は適応的思考に非対応で、`"type": "enabled"` と `"budget_tokens"`（最小1024）を使う。
- Claude Opus 5やClaude Sonnet 5などは適応的思考（`"type": "adaptive"`、`display` を `summarized`、`effort`）。`budget_tokens` 付きの `"enabled"` は Opus 4.7以降で400エラー。
- **根拠**：「L42 拡張思考（extended-thinking）」の節「Bedrockは」…（中略）…「から思考設定を読み取ります」

#### 43. L43 画像サポート（image-support）（見出しの節）
- 制限：1回のリクエストで最大20枚、最大3.75MB、最大8000px、トークンは `⌈width / 28⌉ × ⌈height / 28⌉`。
- パーツは `"image"` に `"format": "png"` と `"source"` の `"bytes"`（生のバイト列）。同じプロンプトエンジニアリング（手順・例）が効く。ビー玉の数え方、火災リスク評価の例。
- **根拠**：「L43 画像サポート（image-support）」の節「最大20枚の画像」

#### 44. L44 PDFサポート（pdf-support）（見出しの節）
- パーツは `"document"` に `"format": "pdf"`、拡張子を除いた `"name"`、`"source"` のバイト列。
- 抽出・要約、質問への回答、構造の分析、複数ページ、テキストと画像の混在を扱える。
- **根拠**：「L44 PDFサポート（pdf-support）」の節「拡張子を除いたファイル名を持つ」

#### 45. L45 引用（citations）（見出しの節）
- document に `"citations"` を足して `enabled` を True にするだけで有効になる。
- 応答はテキストパートと引用コンテンツパート（文書・ページ番号・正確なテキスト）。検証・信頼性・透明性・正確性。
- **根拠**：「L45 引用（citations）」の節「透明なリサーチアシスタント」

#### 46. L46 プロンプトキャッシュ（prompt-caching）（見出しの節）
- 前のリクエストの計算結果を再利用して、速く安くする。最初のリクエストが書き込み、フォローアップが読み取る。
- キャッシュの有効期間は5分間。システムプロンプト・会話履歴・大きなドキュメントが繰り返し現れる例。
- **根拠**：「L46 プロンプトキャッシュ（prompt-caching）」の節「フォローアップリクエストはキャッシュから読み取ることができます」

#### 47. L47 プロンプトキャッシュのルール（rules-of-prompt-caching）（見出しの節）
- 自動では有効にならず、`cachePoint`（type は default）のパートを手で足す。それより前が保存され、前の内容が完全に同一のときだけ使われる。
- Haiku 4.5 は最小4,096トークン（キャッシュポイントより前の合計）。足りないとキャッシュされないが、リクエストは成功する。ツール定義（`toolSpec` の並びの最後）とシステムプロンプト（テキストの後）が最も価値のある場所。
- **根拠**：「L47 プロンプトキャッシュのルール（rules-of-prompt-caching）」の節「キャッシュには最小の長さがあり、それはモデルによって異なります」

#### 48. L48 MCPの紹介（introducing-mcp）（見出しの節）
- MCPは統合コードを書かずにClaudeにコンテキストとツールを渡す通信レイヤー。MCPクライアントがMCPサーバー（ツール・プロンプト・リソース）に接続する。
- MCPとツール使用は補完的だが別の概念で、MCPは誰が関数を提供するかの話。
- **根拠**：「L48 MCPの紹介（introducing-mcp）」の節「MCPサーバーはツールスキーマと関数をすでに定義済みの状態で提供するのに対し」

#### 49. L49 MCPクライアント（mcp-clients）（見出しの節）
- トランスポートに依存せず、最も一般的なのは同じマシン上の標準入出力。
- ListToolsRequest/ListToolsResult と CallToolRequest/CallToolResult で、ツール一覧の取得と実行を行う流れ。
- **根拠**：「L49 MCPクライアント（mcp-clients）」の節「MCPの主要な強みの一つは、トランスポートに依存しないことです」

#### 50. L50 プロジェクトのセットアップ（project-setup）（見出しの節）
- CLIのチャットボット（`@doc_name` のメンション、`/command_name` のコマンド、メモリ内の架空のドキュメント）を作り、MCPの両側を経験する。
- 主要コンポーネントはMCPクライアント・MCPサーバー・ドキュメントストレージ。実際は「通常」どちらか一方だけを実装する。ファイルはここでは利用できない。
- **根拠**：「L50 プロジェクトのセットアップ（project-setup）」の節「このビデオで言及されているファイルはここでは利用できません」

#### 51. L51 MCPでツールを定義する（defining-tools-with-mcp）（見出しの節）
- MCP Python SDKのデコレーターで、関数のシグネチャからスキーマを作る。`FastMCP("DocumentMCP", log_level="ERROR")`、`@mcp.tool` で `read_doc_contents` と `edit_document`。
- SDKはバージョン1を使い、`uv add "mcp[cli]<2"`（pipなら `pip install "mcp[cli]<2"`）で固定する。Claude Agent SDKの `@tool` は別物で `input_schema` を期待する。
- **根拠**：「L51 MCPでツールを定義する（defining-tools-with-mcp）」の節「このコースでは、MCP Python SDKのバージョン1を使用しています」

#### 52. L52 サーバーインスペクター（the-server-inspector）（見出しの節）
- `mcp dev mcp_server.py`（pipなら `npx @modelcontextprotocol/inspector mcp run mcp_server.py`）、ポートは通常6277。Connect → Tools → List Tools → Run Tool でテストする。
- `mcp dev` は現在バージョン2を起動し Node.js 22.19以降が必要。画面は Connect がスイッチに、「Run Tool」が「Execute Tool」に変わっている。
- **根拠**：「L52 サーバーインスペクター（the-server-inspector）」の節「これにはNode.js 22.19以降が必要です」

#### 53. L53 クライアントの実装（implementing-a-client）（見出しの節）
- MCPクライアント（カスタムクラス）がクライアントセッション（SDKの接続）を包み、`list_tools` と `call_tool` を実装する。`uv run mcp_client.py` で確かめる。
- MCPのツール定義はBedrockの要求と少し違い、`core/bedrock.py` の `to_bedrock_tools` が変換する。
- **根拠**：「L53 クライアントの実装（implementing-a-client）」の節「この変換を自動的に処理するコードはすでにプロジェクト内にあります」

#### 54. L54 リソースを定義する（defining-resources）（見出しの節）
- リソースは読み取り専用のエンドポイント。直接リソース（`docs://documents`）とテンプレート化リソース（`docs://documents/{doc_id}`）。
- `mime_type` はクライアントへのヒント。Inspector では Resources と Resource Templates に分かれる。
- **根拠**：「L54 リソースを定義する（defining-resources）」の節「読み取り専用のエンドポイントだと考えてください」

#### 55. L55 リソースへのアクセス（accessing-resources）（見出しの節）
- `read_resource(uri)` で `AnyUrl(uri)` を渡して最初の `contents` を取り、`mimeType` が `application/json` なら `json.loads`、それ以外はテキストを返す。
- @ メンションでドキュメントを選ぶと、ツール呼び出しなしで内容がプロンプトに入る。比較的静的な情報に最適。
- **根拠**：「L55 リソースへのアクセス（accessing-resources）」の節「比較的静的な情報に最適です」

#### 56. L56 プロンプトを定義する（defining-prompts）（見出しの節）
- `@mcp.prompt` で、事前に作り込んだ指示（`format_document`）を定義する。返すのはメッセージのリスト（`base.UserMessage`）。
- 利点：品質管理・一貫性・専門特化・再利用性。
- **根拠**：「L56 プロンプトを定義する（defining-prompts）」の節「この関数は、Claudeに直接送信できるメッセージのリストを返します」

#### 57. L57 クライアント内のプロンプト（prompts-in-the-client）（見出しの節）
- `list_prompts` と `get_prompt(prompt_name, args)` を実装する。スラッシュ → format → スペースバーで一覧 → Enter で、補間されたプロンプトがユーザーメッセージになる。
- プロンプトは高品質でテスト済み、サーバーの目的に関連していること。
- **根拠**：「L57 クライアント内のプロンプト（prompts-in-the-client）」の節「これらのプロンプトは高品質で、十分にテストされ」

#### 58. L58 MCPレビュー（mcp-review）（見出しの節）
- ツールはClaude（モデル）、リソースはアプリケーションのコード、プロンプトはユーザーが制御する。
- 能力の拡張ならツール、データをアプリのUIへならリソース、事前定義されたワークフローならプロンプト（高レベルなガイドライン）。
- **根拠**：「L58 MCPレビュー（mcp-review）」の節「特定のユースケースに基づいて適切なプリミティブを選ぶための高レベルなガイドラインです」

#### 59. L59 実践 Claude Code（claude-code-in-action）（見出しの節）
- `/init` で CLAUDE.md を作る。スコープはプロジェクト（Project）・ローカル（Local）・ユーザー（User）。
- 複雑な機能は コンテキスト → 計画（まだコードを書かせない）→ 実装。テスト駆動は コンテキスト → テストケースを考える → 実装 → 合格まで反復。`/clear` でコンテキストをリセット。
- **根拠**：「L59 実践 Claude Code（claude-code-in-action）」の節「Claude CodeはCLAUDE.mdファイルを自動的に読み込むため」

#### 60. L60 Claude CodeへのMCPサーバーの追加（enhancements-with-mcp-servers）（見出しの節）
- Claude Codeにはクライアントが組み込み。セッションを止め、`claude mcp add documents uv run main.py` で登録し、再起動すると自動で接続する。
- 既存サーバーの例：sentry-mcp・playwright-mcp・figma-context-mcp・mcp-atlassian・firecrawl-mcp-server・slack-mcp。複数を組み合わせる。
- **根拠**：「L60 Claude CodeへのMCPサーバーの追加（enhancements-with-mcp-servers）」の節「claude mcp add documents uv run main.py」

#### 61. L61 Claude Codeの並列化（parallelizing-claude-code）（見出しの節）
- 複数のインスタンスが同じファイルを触ると競合する。Git worktreeで独立したワークスペースを作り、最後にメインへマージする。
- `.claude/commands` の `.md` でカスタムスラッシュコマンド（`$ARGUMENTS`）。`/project:create_worktree feature_a` などで作り、マージ用のコマンドで競合も自動で処理する。
- **根拠**：「L61 Claude Codeの並列化（parallelizing-claude-code）」の節「このワークフローにはGit worktreeが最適です」

#### 62. L62 自動デバッグ（automated-debugging）（見出しの節）
- AWS Amplifyでの本番だけの失敗を、毎日動くGitHub Actionで直す：セットアップ → AWS CLIで過去24時間のCloudWatchログ → 重複を除いたエラー → 修正 → プルリクエスト。
- 例の原因は本番設定だけのモデルIDのタイプミス。注意：AWS権限、エラー数の上限、重複排除、書き込み権限、オフピークの実行。
- **根拠**：「L62 自動デバッグ（automated-debugging）」の節「毎日自動的に実行されて本番環境を監視するGitHub Actionを作成できます」

#### 63. L63 コンピューター操作（computer-use）（見出しの節）
- スクリーンショット・クリック・入力・移動などで、デスクトップを人のように操作する。品質保証テストで特に価値がある。
- `@` メンションのReactコンポーネントの3つのテストで、3つ目が失敗。Dockerコンテナの分離環境で実行し、重要な結果は手動で検証する。
- **根拠**：「L63 コンピューター操作（computer-use）」の節「Claudeに何をテストまたは達成してほしいかを具体的に伝える」

#### 64. L64 Computer Useの仕組み（how-computer-use-works）（見出しの節）
- 通常のツール使用と同じ仕組み。`computer_20250124` の最小のスキーマが裏側で拡張される。Claudeが直接操作するのでなく、あなたのインフラがツールリクエストを実際の操作に変える。
- 前提：Dockerランタイム、ローカルのAWSプロファイル（通常は「default」）、Anthropic quickstartsのリファレンス実装。
- **根拠**：「L64 Computer Useの仕組み（how-computer-use-works）」の節「Claudeが直接コンピューターを制御しているわけではないということです」

#### 65. L65 エージェントの特性（qualities-of-agents）（見出しの節）
- Claude Codeの4回のツール呼び出しのうち3回は情報収集。「まず観察し、それから行動する」。Computer Useは各呼び出しがスクリーンショットを返す。
- 共通の特徴：ツールベースの実行・環境的コンテキスト・焦点を絞ったツールセット・高価値かつ低リスクのタスク・低いエラーコスト。成功の4つの特性（少数の明確なツール、環境を読むツール、ミスの損害が小さい作業、厳密なテスト）。
- **根拠**：「L65 エージェントの特性（qualities-of-agents）」の節「これらの呼び出しのうち3回は、純粋に環境から情報を収集することを目的としていました」

### 4. ユースケース
| 場面 | 前提の環境 | 再現する手順（レッスン） | つまずく所 |
|---|---|---|---|
| AWS上の自社アプリにチャット機能を足す | AWS CLIの認証情報、boto3 | クライアント作成と `converse`（L03）→ 履歴の管理（L04）→ `system`（L05）→ `converse_stream`（L07） | 認証情報が無いと `NoCredentialsError`。モデルの無いリージョンからは失敗するので推論プロファイルIDを使う（L03） |
| JSONや設定ファイルを説明なしで出させる | L08 の `chat` | プリフィルと停止シーケンス（L08・L09）→ 確実さが要るならツールと `toolChoice`（L30） | 柔軟な `to_json` は専用スキーマほど良くない（L31） |
| プロンプトを数値で改善する | `PromptEvaluator` | データセット生成 → 評価 → 手法の適用 → 再評価（L16〜L20） | 並行数は低い値から（L16）。理由を求めないとモデルの採点が6前後に寄る（L14） |
| 社内文書の検索つき回答 | Titan埋め込みへのアクセス | チャンキング（L34）→ 埋め込み（L35）→ VectorIndexとBM25（L37・L38）→ RRF（L39）→ リランキング（L40） | Titanへのアクセスのリクエストが要る場合がある（L35） |
| 長いシステムプロンプトやツール定義の費用を下げる | Haiku 4.5 | `cachePoint` をツール定義の最後、システムプロンプトの後に置く（L47） | 4,096トークン未満はキャッシュされない。前の内容が1字でも違うと使われない（L47） |
| MCPサーバーを作りClaude Codeから使う | MCP Python SDK v1、uv | `@mcp.tool` → Inspector → クライアント → `claude mcp add`（L51〜L53・L60） | v2では `FastMCP` のインポートが失敗。`mcp dev` は Node.js 22.19以降（L51・L52） |

### 5. 理解を深める質問
#### 質問1：Bedrockで最初のリクエストを通すには、認証・リージョン・モデルIDのそれぞれで何を用意し、失敗したら何を疑えばよいか。
- **要点**：最初のリクエストを通すための準備と、失敗時の見当
- 回答：認証は AWS CLI を入れて `aws configure` などで認証情報を用意する（無いと `NoCredentialsError`）。クライアントは `boto3.client("bedrock-runtime", region_name="us-west-2")`。モデルIDは、メインのモデルカタログのIDでなく、Bedrockコンソールの「Cross-region inference」にある推論プロファイルID（Haiku 4.5 は `us.anthropic.claude-haiku-4-5-20251001-v1:0`）を使う（L03）。
- 解説：すべてのモデルがすべてのリージョンにあるわけではなく、モデルの無いリージョンから送ると分かりにくいエラーになる。推論プロファイルは、モデルがホストされているリージョンへ自動でルーティングする。分かりにくいエラーが出たら、リージョンとモデルIDの組み合わせを疑うのが原本の筋道。L62 の本番の失敗例も、モデルIDのタイプミス（「The provided model identifier is invalid」）だった。

#### 質問2：Anthropic SDKで書いたコードをBedrockに移すとき、メッセージ・システムプロンプト・推論の設定・ツールの形は、このコースではどう書かれているか。
- **要点**：Anthropic SDK の書き方との違いが出る場所
- 回答：このコースでは、メッセージの `content` は `{"text": ...}` のリスト（L03）、システムプロンプトは `system=[{"text": ...}]`（L05）、temperatureと停止シーケンスは `inferenceConfig` の `temperature`・`stopSequences`（L06・L08）、ツールは `toolSpec`（name・description・`inputSchema`）と `toolUse`・`toolResult`（`status`）（L23〜L25）、終了理由は `response["stopReason"]`（L27）、思考は `additionalModelRequestFields`（L42）、キャッシュは `cachePoint`（L47）で書く。
- 解説：原本は、Claude APIの一部モデルで使える `messages` の中の `system` ロールが「Amazon Bedrockでは利用できません」と書く（L05）。MCPのツール定義もBedrockの要求と少し違い、`to_bedrock_tools` で変換する（L53）。【補足】Anthropic SDK 側の書き方そのものは、このコースの原本には書かれていない。

#### 質問3：ツールを使う会話で、Claudeとあなたのコードはそれぞれ何を担い、ループはいつ止まるのか。
- **要点**：ツール使用での役割分担とループの止まり方
- 回答：Claudeはツールを使うと決め、`toolUse`（`toolUseId`・`name`・`input`）を返すだけ。あなたのコードが `run_tool` で関数を実行し、`toolResult`（同じ `toolUseId`、`content`、`status`）をユーザーメッセージとして、全履歴とツールスキーマとともに送り返す（L24〜L26）。ループは `stop_reason` が `"tool_use"` でなくなったら止まる（L27）。
- 解説：失敗は try-catch で捕まえ、`status` を "error" にして返す。Claudeは適切なエラー情報を返せばアプローチを調整することがある（L25）。L64 はコンピューター操作も同じ仕組みで、Claudeが直接操作するのでなく、インフラがツールリクエストを実際の操作に変えると説明する。

#### 質問4：RAGの検索精度を上げる手段（BM25の併用、RRF、リランキング、コンテキスト取得）は、それぞれ何を補い、何が代償か。
- **要点**：検索精度を上げる4つの手段の役割と代償
- 回答：BM25 はセマンティック検索が見逃す正確なキーワード（「INC-2023-Q4-011」）を拾う（L38）。RRF はスコアの仕組みが違う2つの結果を、順位から1つにまとめる（L39）。リランキングはマージ後の順序をClaudeに並べ替えさせ、精度を大きく上げるがレイテンシが増える（L40）。コンテキスト取得は、チャンクが失った文書の文脈を保存前に足す（L41）。
- 解説：原本はコンテキスト取得について、単純なドキュメントでは劇的な改善が見られないかもしれず、複雑な相互参照があるほど価値が高まると限定する（L41）。文書が大きすぎるときは、冒頭のチャンクと直前のチャンクだけを文脈として渡す。

#### 質問5：拡張思考とプロンプトキャッシュを、Haiku 4.5 のBedrock上で使うときの設定と条件は何か。
- **要点**：Haiku 4.5 で拡張思考とキャッシュを使う条件
- 回答：Haiku 4.5 は適応的思考に非対応なので、`additionalModelRequestFields` の `thinking` に `"type": "enabled"` と `"budget_tokens"`（最小1024）を入れる（L42）。キャッシュは `cachePoint` のパートを手で置き、キャッシュポイントより前の合計が4,096トークン以上のときだけキャッシュされる（L47）。有効期間は5分間（L46）。
- 解説：拡張思考は精度が上がる代わりにコスト（思考トークンに料金）とレイテンシが増えるので、プロンプトを最適化しても精度が足りないときに評価を使って判断する（L42）。キャッシュは前の内容が完全に同一のときだけ使われ、最小未満でもリクエストは成功する（L47）。

-----
[toTop](#totoppage)
## テーマ：APIの操作とプロンプト評価
### 背景
- L01〜L09 は、boto3 の `bedrock-runtime` クライアントから `converse` を呼ぶ基本を、Bedrock の形で積み上げる。L10〜L15 は、プロンプトを数値で測る評価の仕組みを作る。
- このコースに固有なのは、AWSの認証情報・リージョン・推論プロファイル（L03）、`system` と `inferenceConfig` の書き方（L05・L06・L08）、`converse_stream` のイベント（L07）。評価（L10〜L15）は基準 c4-25 と要点が同じ。

### キー概念
- 推論プロファイル：モデルが実際にホストされているリージョンへ、リクエストを自動でルーティングする（L03）。IDはBedrockコンソールの「Cross-region inference」で確かめる。
- メッセージの形：`role` と `content` のリスト。要素は `{"text": ...}`。リストなので画像なども混ぜられる（L03）。
- 履歴の手動管理：BedrockとClaudeはメッセージを保存しない。ユーザー → アシスタントの交互を守る（L04）。
- `system`：「text」キーを持つ辞書のリスト。1つの `messages` の途中では変えられない（L05）。
- `inferenceConfig`：`temperature`（デフォルト1.0）と `stopSequences` を入れる（L06・L08）。
- グレーダー：コード・モデル・人間。モデルグレーダーには理由も求める（L14）。

### 詳細解説
`chat` 関数は、レッスンごとに引数が増える（コードは原本どおり）。L08 の版が、このコースの以後の土台になる。

```
def chat(messages, system=None, temperature=1.0, stop_sequences=[]):
    params = {
        "modelId": model_id,
        "messages": messages,
        "inferenceConfig": {
            "temperature": temperature,
            "stopSequences": stop_sequences
        },
    }
    if system:
        params["system"] = [{"text": system}]
    response = client.converse(**params)
    return response["output"]["message"]["content"][0]["text"]
```

| レッスン | 手順・事実 | 実務での使い方 |
|---|---|---|
| L01 | 速度ならHaiku、バランスならSonnet、インテリジェンスならOpus。部分ごとに使い分ける | ユーザー向けの即答はHaiku、主要なロジックはSonnet |
| L02 | ユーザー → サーバー → Bedrockクライアント → AWS Bedrock → モデル、と戻る7段階 | キーと認証はサーバー側に置く流れを図にする |
| L03 | `pip install boto3`、`aws configure`、`region_name`、推論プロファイルID、`client.converse` | `NoCredentialsError` は認証、分かりにくいエラーはリージョンを疑う |
| L04 | `add_user_message`・`add_assistant_message`・`chat` | 続きの質問でも全履歴を送る |
| L05 | `system=[{"text": system_prompt}]`、空文字は不可、途中で変えない | 専門家の役割を与え、話題の逸脱を防ぐ |
| L06 | 0は決定論的、デフォルト1.0 | 抽出や事実の回答では1.0を下げる |
| L07 | `converse_stream`、`contentBlockDelta` の `["delta"]["text"]` | WebSocketsやServer-Sent Eventsで画面へ |
| L08・L09 | プリフィル「```json」と停止シーケンス「```」 | 説明なしのJSONを `json.loads` する |
| L10・L11 | 3つの選択肢、5つのステップ、7.66 → 8.7 | 一度試して終わりにしない |
| L12・L13 | `generate_dataset`、`run_prompt`・`run_test_case`・`run_eval` | データセットを `dataset.json` に保存して再利用 |
| L14・L15 | `grade_by_model`、`json.loads()`・`ast.parse()`・`re.compile()`、平均 | 内容と構文を別々に採点してまとめる |

ストリーミングでテキストだけを取り出すコード（L07、原本どおり）：

```
text = ""
for event in response["stream"]:
    if "contentBlockDelta" in event:
        chunk = event["contentBlockDelta"]["delta"]["text"]
        print(chunk, end="")
        text += chunk
print("\n\nTotal Message:\n" + text)
```

### 注意点・限界
- L03 は「このモデルはコース全体を通じて使い続けてください」とし、新しいモデルの中には `temperature` やプリフィルを受け付けないものがあると書く。どのモデルが受け付けないかは書かれていない。
- L02 は流れの説明だけで、APIキーの保護やトークン化、Usageなどの説明は無い（基準 c4-25 の L01 にはある）。
- L06 の低・中・高のタスクの区分は、見出しの無い箇条書き3群で、図の説明「創造性が低いものから高いものへ」と並び順からの読み取り。
- L11 の平均7.66は原本の表記（10・4・9の平均は7.666…）。
- L12・L15 のノートブックは「ここでは利用できません」。

### ポイントまとめ
認証・リージョン・推論プロファイルを整えてconverseを呼び、履歴とsystemとinferenceConfigを組み、評価で測る。

### 確認の質問
us-east-1 のクライアントから、us-west-2 にしか無いモデルを呼ぶと何が起き、原本はどう解決するか。

-----
[toTop](#totoppage)
## テーマ：プロンプトエンジニアリングとツール使用
### 背景
- L16〜L20 は、`PromptEvaluator` で測りながら、明確さ・具体性・XMLタグ・例でプロンプトを改善する。スコアは 2.3（2.32）→ 3.92 → 7.86。
- L21〜L32 は、ツール使用を Bedrock の形（`toolSpec`・`toolUse`・`toolResult`・`stopReason`・`toolChoice`）で組み、バッチツール・構造化データ・柔軟な抽出・テキストエディタツールへ広げる。L29〜L31 は基準 c4-25 に無いレッスン。

### キー概念
- 明確で直接的：最初の一行が最重要。質問でなく指示で、動作動詞から始める（L17）。
- 品質に関するガイドラインとプロセスのステップ：前者は出力がどうなるか、後者はどう到達するかを制御する（L18）。
- `toolSpec`：name・description・`inputSchema`。説明は3〜4文（L23）。
- `toolChoice`：auto（デフォルト）・any・特定のツール（L24・L30）。
- ToolUse パート：`toolUseId`・`name`・`input`（L24）。ツール結果部分：`toolUseId`・`content`・`status`（"success"／"error"）（L25）。
- `stopReason`：`"tool_use"`・`"end_turn"`・`"max_tokens"`・`"stop_sequence"`（L24・L27）。

### 詳細解説
| レッスン | 手順・事実 | 実務での使い方 |
|---|---|---|
| L16 | `PromptEvaluator(max_concurrent_tasks=5)`、並行数は3などの低い値から、`generate_dataset` と `run_evaluation`（extra_criteria）、初期2.3点 | 低いスコアは想定内。基準を足して採点させる |
| L17 | 冒頭の一行を直して2.32 → 3.92 | 「書いて」「作って」「生成して」から始める |
| L18 | ガイドライン6項目で3.92 → 7.86、手順の方式は7.3 | 難しい分析や意思決定では手順を足す |
| L19 | `<sales_records>`・`<my_code>`・`<docs>`・`<athlete_information>` | 指示と外部入力の境界を示す |
| L20 | `<sample_input>`・`<ideal_output>`、最高スコアの出力を例に、理由を添える | 皮肉などのエッジケースに複数の例 |
| L21・L22 | 実装の順はツール関数 → スキーマ → ToolUse パートとツール結果部分 → リクエスト。関数は検証して意味のあるエラーを返す | 3つのリマインダー用ツール |
| L23 | サンプル辞書 → JSON → 「JSON to JSON Schema converter」→ `$schema` を削除 → 説明を書く | 行き詰まったら関数をClaudeに貼って説明を書いてもらう |
| L24〜L26 | `chat` が `text, parts` を返す → `run_tools` → `add_user_message(messages, run_tools(parts))`、スキーマも送り返す | 結果は一致する `toolUseId` で返す |
| L27 | `chat` が `parts`・`stop_reason`・`text` を返し、`run_conversation` でループ | ツールが不要な質問でも空のメッセージを入れない |
| L28 | スキーマを tools に入れ、`run_tool` に elif を足す | 100日後のリマインダーを3つのツールで |
| L29 | `batch_tool` と `run_batch`、`tool_input` はそのまま渡す | 独立した計算を1回の呼び出しにまとめる |
| L30 | 抽出したい構造のツールを作り `tool_choice` で強制 | プリフィルより信頼性の高い抽出 |
| L31 | 汎用の `to_json`、セットアップ10%で約90%の品質 | プロトタイプや頻繁に変わる要件 |
| L32 | `text_editor_20250728`（Claude 4以降）、view・str_replace・create・insert | ファイルを読み書きする開発ツール |

ツール結果部分を作る `run_tools`（L25、原本どおり）：

```
def run_tools(parts):
    tool_requests = [part for part in parts if "toolUse" in part]
    tool_result_parts = []
    
    for tool_request in tool_requests:
        tool_use_id = tool_request["toolUse"]["toolUseId"]
        tool_name = tool_request["toolUse"]["name"]
        tool_input = tool_request["toolUse"]["input"]
        
        try:
            tool_output = run_tool(tool_name, tool_input)
            tool_result_part = {
                "toolResult": {
                    "toolUseId": tool_use_id,
                    "content": [{"text": json.dumps(tool_output)}],
                    "status": "success"
                }
            }
        except Exception as e:
            tool_result_part = {
                "toolResult": {
                    "toolUseId": tool_use_id,
                    "content": [{"text": f"Error: {e}"}],
                    "status": "error"
                }
            }
        
        tool_result_parts.append(tool_result_part)
    
    return tool_result_parts
```

会話のループ（L27、原本どおり）：

```
def run_conversation(messages):
    while True:
        result = chat(messages, tools=[get_current_datetime_schema])
        
        add_assistant_message(messages, result["parts"])
        print(result["text"])
        
        if result["stop_reason"] != "tool_use":
            break
            
        tool_result_parts = run_tools(result["parts"])
        add_user_message(messages, tool_result_parts)
    
    return messages
```

### 注意点・限界
- L16 はコード例で `max_concurrent_tasks=5` を使い、本文では「3など」の低い値から始めるよう勧める。数字が食い違うが原本どおり。図のレポートは50件、本文の `num_cases` は3。
- L29 の `batch_tool` のスキーマは `name`・`description`・`input_schema` の形で、L23・L30 の `toolSpec`／`inputSchema` の形と違う。原本のまま。
- L24・L27 の `chat` のコードは「既存のセットアップコード」「既存のコード」のコメントで省略されている。`tools` や `tool_choice` を `params` に入れる行は原本に無い。
- L19・L20 には評価スコアの数字が無い。
- L23 の `get_weather` のスキーマは図の説明だけで、コードは無い。

### ポイントまとめ
評価で測りながら明確・具体・XML・例で改善し、toolSpecとtoolResultとstopReasonでツールのループを組む。

### 確認の質問
Claudeが1回の応答で2つのツールを要求し、片方が例外を出したとき、`run_tools` は何を返すか。

-----
[toTop](#totoppage)
## テーマ：RAGとClaudeの機能
### 背景
- L33〜L41 は、大きな文書から関連するチャンクだけを取り出すRAGを、チャンキング、Amazon Titanの埋め込み、ベクトル検索、BM25、RRF、リランキング、コンテキスト取得の順に組む。L40・L41 は基準 c4-25 に無いレッスン。
- L42〜L47 は、拡張思考・画像・PDF・引用・プロンプトキャッシュを、Bedrock のパーツの形（`additionalModelRequestFields`、`"image"`・`"document"` のバイト列、`cachePoint`）で使う。

### キー概念
- チャンキングの3分類：サイズベース・構造ベース・意味ベース。選び方は文字ベース・文単位・セクション単位（L34）。
- テキスト埋め込み：意味を数値で表したもの。Titanは `dimensions` 1024・`normalize` True（L35）。
- コサイン類似度とコサイン距離：類似度は1に近いほど、距離（`1 - コサイン類似度`）は0に近いほど似ている（L36・L37）。
- BM25：希少な語を重く数えるレキシカル検索（L38）。RRF：順位から結果を融合する（L39）。
- 推論コンテンツ部分とテキスト部分、署名、`redactedContent`（L42）。
- キャッシュポイント：これより前を保存する。5分間、Haiku 4.5 は4,096トークン以上（L46・L47）。

### 詳細解説
| レッスン | 手順・事実 | 実務での使い方 |
|---|---|---|
| L33 | 全文を入れる方法の限界（トークン制限・効果の低下・コストと時間・情報過多） | 文書が大きく、質問が一部を問うときにRAG |
| L34 | `chunk_by_char`（150・20）・`chunk_by_sentence`（5・1）・`chunk_by_section` | 形式の保証が無いアップロードには文字ベース |
| L35 | `client.invoke_model` で `amazon.titan-embed-text-v2:0` | アクセスのリクエストが要る場合あり、v2が無ければv1 |
| L36 | 7手順：チャンク化 → 埋め込み → 保存 → クエリの埋め込み → 類似度 → プロンプトに追加 → 送信 | 数学を知るとデバッグしやすい |
| L37 | 1つずつ埋め込み、`VectorIndex` に埋め込みと元のテキストを保存、`search(user_embedding, 2)` | 数値だけ保存しても役に立たない |
| L38 | `BM25Index` の `add_document()` と `search()` | 「INC-2023-Q4-011」のような型番 |
| L39 | `Retriever` と `RRF_score(d) = Σ(1 / (k + rank_i(d)))` | 同じインターフェースで検索手法を追加できる |
| L40 | `reranker_fn` がIDだけを返させる | レイテンシと引き換えに精度 |
| L41 | `add_context` で文脈を足し、冒頭と直前のチャンクだけを渡す | 相互参照の多い文書で効く |
| L42 | `additionalModelRequestFields` に `thinking`。Haiku 4.5 は `"enabled"` と `budget_tokens`（最小1024） | 最適化しても精度が足りないときに評価で判断 |
| L43 | 最大20枚・3.75MB・8000px、生のバイト列 | 手順や例のプロンプトで精度を上げる |
| L44・L45 | `"document"`（`format`・`name`・`source`）、`citations` の `enabled` | 出典を示すリサーチアシスタント |
| L46・L47 | `cachePoint` をツール定義の最後とシステムプロンプトの後に | めったに変わらない部分をキャッシュ |

Titanで埋め込みを作る関数（L35、原本どおり）：

```
def generate_embedding(
    text,
    embedding_model_id="amazon.titan-embed-text-v2:0",
    dimensions=1024,
    normalize=True,
):
    request_body = {
        "inputText": text,
        "dimensions": dimensions,
        "normalize": normalize,
    }
    
    request_json = json.dumps(request_body)
    response = client.invoke_model(
        modelId=embedding_model_id,
        body=request_json,
        accept="application/json",
        contentType="application/json",
    )
    
    response_body = json.loads(response.get("body").read())
    return response_body["embedding"]
```

拡張思考の設定（L42、原本どおり）：

```
if thinking:
    additional_model_fields = params.setdefault("additionalModelRequestFields", {})
    additional_model_fields["thinking"] = {
        "type": "enabled",
        "budget_tokens": thinking_budget
    }
```

キャッシュポイントの置き方（L47、原本どおり）：

```
tools = [
  {"toolSpec": add_duration_to_datetime_schema},
  {"toolSpec": get_current_datetime_schema},
  {"cachePoint": {"type": "default"}}
]
```

### 注意点・限界
- L36 の医学のチャンクとの類似度0.398は原本の値。【補足】原本の正規化後の値（クエリ `[0.112, 0.993]`、医学 `[0.944, 0.331]`）から計算すると約0.434、ソフトウェアは約0.982になる（計算はこのメモの作成時に行った）。
- L39 の `Retriever` のコードは骨組みで、`all_results = []` の直後に `enumerate(all_results)` でループしており、そのままでは結果を集めない。エラーの条件も図の説明だけ。
- L40 の `reranker_fn` は `stop_sequences=["```"]` で呼ぶが、プリフィルの行は原本のコードに無い。
- L41 の生成例だけIDが「INC-2023-04-011」で、他の箇所の「INC-2023-Q4-011」と違う。原本のまま。
- L42 の適応的思考は Claude Opus 5やClaude Sonnet 5などの現行モデル向けで、このコースのHaiku 4.5は非対応。秘匿化を起こす「特別なテスト文字列」は、文字列そのものが原本に無い。
- L47 には、キャッシュポイントの最大数や、キャッシュの読み書きを確かめる方法は書かれていない。

### ポイントまとめ
Titan埋め込みとBM25をRRFで融合し、思考・画像・PDF・引用・cachePointをBedrockのパーツの形で使う。

### 確認の質問
Haiku 4.5 で、キャッシュポイントより前が2,000トークンしかないリクエストを送ると、どうなるか。

-----
[toTop](#totoppage)
## テーマ：Model Context Protocol
### 背景
- L48〜L57 は、MCPのサーバーとクライアントの両側を、CLIのドキュメント用チャットボットで作る。要点は基準 c4-25 とほぼ同じ。
- このコースに固有なのは、MCPのツール定義をBedrockの形に変える `to_bedrock_tools`（L53）、Claude Agent SDKの `@tool` との違い（L51）、3つのプリミティブの制御者を整理する L58。

### キー概念
- MCP：統合コードを書かずに、Claudeにコンテキストとツールを渡す通信レイヤー。誰が関数を提供するかの話（L48）。
- MCPクライアント：あなたのサーバーとMCPサーバーの橋渡し。トランスポートに依存せず、最も一般的なのは標準入出力（L49）。
- メッセージ：ListToolsRequest/ListToolsResult、CallToolRequest/CallToolResult（L49）、ReadResourceRequest（L54・L55）。
- ツール・リソース・プロンプト：ツールはモデル、リソースはアプリ、プロンプトはユーザーが制御する（L58）。
- 直接リソース（Direct Resources）とテンプレート化リソース（Templated Resources）（L54）。

### 詳細解説
| レッスン | 手順・事実 | 実務での使い方 |
|---|---|---|
| L48・L49 | ユーザー → サーバー → MCPクライアント（ListTools）→ Claude → CallTool → MCPサーバー → 外部サービス | GitHubなどの公式サーバーを使い、ツールを自作しない |
| L50 | `@doc_name` のメンション、`/command_name` のコマンド、メモリ内のドキュメント | 実際は「通常」クライアントかサーバーの一方だけ |
| L51 | `FastMCP("DocumentMCP", log_level="ERROR")`、`@mcp.tool`、Pydanticの `Field`、`uv add "mcp[cli]<2"` | SDKのバージョン2ではインポートが失敗 |
| L52 | `mcp dev mcp_server.py`、ポート通常6277、Connect → Tools → List Tools → Run Tool | v2の画面ではスイッチと「Execute Tool」 |
| L53 | MCPクライアントがクライアントセッションを包み `list_tools`・`call_tool`。`to_bedrock_tools` で変換 | `uv run mcp_client.py` で確かめ、`uv run main.py` で使う |
| L54・L55 | `@mcp.resource("docs://documents", ...)`、`read_resource` で `application/json` なら `json.loads` | @ メンションの候補と文書の中身 |
| L56・L57 | `@mcp.prompt(name="format", ...)`、`base.UserMessage`、`list_prompts`・`get_prompt` | スラッシュコマンドで作り込んだ指示を使う |
| L58 | 能力の拡張 → ツール、UIへのデータ → リソース、ワークフロー → プロンプト | どのプリミティブで作るかを決める |

ツールの定義（L51、原本どおり）：

```
@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string."
)
def read_document(
    doc_id: str = Field(description="Id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    
    return docs[doc_id]
```

リソースの定義（L54、原本どおり）：

```
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs() -> list[str]:
    return list(docs.keys())
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]
```

### 注意点・限界
- L50 は「このビデオで言及されているファイルはここでは利用できません」とし、プロジェクトの入手や起動の手順は書かれていない。
- L51 は、バージョン2で `FastMCP` の名前が変わるとだけ書き、変更後の名前は書いていない。
- L53 の `to_bedrock_tools` は、プロジェクトにすでにあるとされ、中身のコードは原本に無い。
- L55 の断片では `return resource.text` が `if` の外側に字下げされている。原本のまま。
- L58 は「高レベルなガイドライン」と限定している。

### ポイントまとめ
MCPサーバーがツール・リソース・プロンプトを提供し、クライアントが取り次ぎ、to_bedrock_toolsでBedrockの形に直す。

### 確認の質問
ユーザーが @ でドキュメントを選んで質問したとき、その内容はツール呼び出しとリソースのどちらで Claude に届くか。

-----
[toTop](#totoppage)
## テーマ：Claude Codeとエージェント
### 背景
- L59・L60 は、Claude Code を開発のパートナーとして使い、MCPサーバーで拡張する。L61〜L65 は基準 c4-25 に無いレッスンで、Claude Code の並列化、本番の自動デバッグ（AWS Amplify・CloudWatch）、コンピューター操作とその仕組み（Docker・AWSプロファイル）、エージェントの特性を扱う。
- 基準の、ワークフロー（連鎖・ルーティング・並列化）とエージェントの比較は、このコースに無い。

### キー概念
- CLAUDE.md：`/init` で作り、自動で読み込まれる。スコープはプロジェクト（Project）・ローカル（Local）・ユーザー（User）（L59）。
- `claude mcp add`：MCPサーバーを Claude Code に登録する（L60）。
- Git worktree：インスタンスごとに独立したディレクトリとブランチを作り、最後にマージする（L61）。
- カスタムスラッシュコマンド：`.claude/commands` の `.md`、`$ARGUMENTS`（L61）。
- コンピューター操作（Computer Use）：通常のツール使用と同じ仕組みで、インフラがツールリクエストを実際の操作に変える（L63・L64）。
- 「まず観察し、それから行動する」（L65）。

### 詳細解説
| レッスン | 手順・事実 | 実務での使い方 |
|---|---|---|
| L59 | コンテキスト → 計画（まだコードを書かせない）→ 実装。テスト駆動は テストケース → 実装 → 合格まで反復 | 規約やメモは CLAUDE.md に書かせる |
| L60 | セッションを止め `claude mcp add documents uv run main.py`、再起動で接続 | Sentry・Jira・Slackなどを組み合わせる |
| L61 | 新しいworktreeを作る → 追跡外の依存をシンボリックリンク → VS Code を起動。`/project:create_worktree feature_a` | 複数の機能を並行して進め、マージの競合もClaudeに処理させる |
| L62 | GitHub Actionで毎日：セットアップ → 過去24時間のCloudWatchログ → 固有のエラー → 修正 → プルリクエスト | 本番だけの失敗（例：モデルIDのタイプミス）を見つける |
| L63 | ブラウザを開く → テスト → スクリーンショット → 更新 → 記録 → サマリー | QAテスト。Dockerの分離環境で実行し、重要な結果は手動で検証 |
| L64 | `computer_20250124` の最小のスキーマ、Firefoxを動かすDockerコンテナ | Dockerランタイム・AWSプロファイル（通常「default」）・Anthropic quickstarts |
| L65 | ツールベースの実行・環境的コンテキスト・焦点を絞ったツールセット・高価値かつ低リスク・低いエラーコスト | ミスの損害が小さい作業に使い、評価基準で継続的にテスト |

L62 の注意点（原本の5つ）：CloudWatchへのアクセスに適切なAWS権限／コンテキストウィンドウに収まるようエラー数に上限／類似エラーの重複排除／プルリクエストを作れるリポジトリの書き込み権限／オフピーク時間帯の実行。

### 注意点・限界
- L59 の例は文章だけで、プロンプトの例のコードや `/memory` は原本に無い。
- L61 の worktree を作るコマンドやマージ用のコマンドの中身は、図の説明（`.trees`、`git status` など）だけ。
- L63 の失敗は「ドロップダウンが誤った位置」で、修正の手順は書かれていない。
- L64 の完全な設定ガイドは GitHub の Anthropic quickstarts リポジトリにあるとされ、起動コマンドの全文は原本に無い。
- L65 の「4つの重要な特性」は、原本では見出しの無い段落4つ。名前は本文に無い。

### ポイントまとめ
Claude CodeをCLAUDE.mdとMCPとworktreeで強め、観察してから行動するエージェントを低リスクの作業に使う。

### 確認の質問
コンピューター操作で、Claude が computer ツールの action を要求したとき、実際の操作を行うのは誰か。

-----
[toTop](#totoppage)
## 活用案
### 案1：AWS上で社内ツールを作る開発者の視点
社内の問い合わせ対応ツールをAWS上に作るなら、最初に `aws configure` と boto3 で `bedrock-runtime` のクライアントを作り、Bedrockコンソールの「Cross-region inference」から推論プロファイルIDを写して、`client.converse` で1往復を通す。会話はメッセージのリストを自分で保持し、毎回全部を送る。役割は `system` にAWSクラウドサポートスペシャリストのような専門家として書き、回答の揺れを抑えたい箇所は `inferenceConfig` のtemperatureを下げる。画面には `converse_stream` の `contentBlockDelta` を流す。【補足】社内の規程集を扱うなら、規程集の部分を `cachePoint` の前に置くと、4,096トークン以上のときにキャッシュが効く。（366字）

### 案2：プロンプトの品質を担当する人の視点
プロンプトを直すたびに「良くなった気がする」で済ませず、`PromptEvaluator` でテストケースを生成し、評価を回してから変更を一つずつ足す。原本の例では、冒頭の一行を指示の形に直すだけで2.32から3.92、品質のガイドラインを足して7.86になった。モデルの採点には強み・弱み・理由も書かせ、6前後に寄るのを防ぐ。JSONを返すプロンプトなら構文の採点（`json.loads()` で成功10点、失敗0点）と平均する。並行数は3などの低い値から始め、レート制限を避ける。（237字）

### 案3：エージェントを任せる範囲を決める立場の視点
Claude Codeやコンピューター操作をチームに広げるとき、L65 の共通の特徴を判断の基準にする。少数の明確なツール、環境を読むツール、ミスの損害が小さい作業、評価基準での継続的なテストがそろうかを確かめる。並行作業はGit worktreeでインスタンスごとに分け、本番の監視はGitHub ActionでCloudWatchのログを読ませ、修正はプルリクエストとして人がレビューする。コンピューター操作は必ずDockerの分離環境で動かし、重要な結果は手動で検証する。（235字）

-----
[toTop](#totoppage)
