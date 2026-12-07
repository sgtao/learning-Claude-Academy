###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 解説メモ：Google Cloud上のClaude（レッスン原本の連結）
- `title`: Google Cloud上のClaude（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/claude-with-google-cloud-s-vertex-ai

-----
[toTop](#totoppage)
## 解説
### 1. 要約
Google CloudのVertex AI経由でClaudeを使う66レッスン。Model GardenでAnthropicのモデルを有効にし、gcloud CLIでデフォルトの認証情報を設定する。`anthropic[vertex]` の `AnthropicVertex(region="global", project_id=...)` でモデル `claude-haiku-4-5@20251001` を呼ぶ。会話履歴は毎回送り、システムプロンプト、Temperature、ストリーミング、プリフィルとストップシーケンスで出力を形作る。プロンプトはデータセットとグレーダーで評価して改善する。ツール使用では、Claudeが要求し、あなたのコードが実行して結果を返す。RAGの埋め込みはVertex AIの `text-embedding-005`。後半は拡張思考・画像・引用・キャッシュ、MCP、ワークフローとエージェント。

### 2. 例え話
【補足】原本に無い例え。会員制の卸売市場から料理を取り寄せる店に例える。
- お客さん（Webアプリやモバイルアプリ）は、注文を店の窓口（あなたのサーバー）に出す。窓口は、市場（Vertex）の入館証（Google Cloud Credentials）を見せて注文を送る。入館証はお客さんに渡さない。クライアント側のコードから直接APIリクエストを行わないという L01 の指示に当たる。
- 入館証は、事前に市場の事務所で作っておく（gcloud CLIでログインし、プロジェクトIDとデフォルトの認証情報を設定する）。市場の売り場案内（Model Garden）で使いたい料理人（Claudeのモデル）を探し、必要なら「Enable」で取引を始める（L02）。
- 料理人は前の注文を覚えていない。窓口は毎回、これまでのやり取りを全部書いた伝票（メッセージの全履歴）を送る（L04）。
- 料理人は、手元に無い情報が要るとき「これを調べて」と頼む（ツール使用ブロック）だけで、自分では調べに行かない。調べる（関数を実行する）のは窓口で、結果をツール結果ブロックとして返す（L21〜L28）。
- 材料の目録づくり（埋め込み）は、料理人ではなく別の専門業者（Vertex AIの `text-embedding-005`）に頼む。原本は「Claudeは直接埋め込みを生成することはできません」と書く（L36）。

### 3. セクション別の解説
#### モジュールの一覧と、各モジュールで学ぶこと
カタログのモジュール名と、原本のレッスン番号（`## Lnn`）の対応。カタログのレッスン番号はクイズを数えるため、L10 以降で原本の番号とずれる。この解説の番号は原本の番号。クイズと修了バッジは原本に本文が無い。

| モジュール | 原本のレッスン | 学ぶこと |
|---|---|---|
| APIでClaudeにアクセスする | L01〜L09（ほかにクイズ：本文なし） | Vertexを経由するリクエストのライフサイクル、Model Garden と gcloud CLI のセットアップ、`AnthropicVertex` でのリクエスト、マルチターン会話、システムプロンプト、Temperature、ストリーミング、プリフィルとストップシーケンス、構造化データ |
| プロンプト評価 | L10〜L15（ほかにクイズ：本文なし） | 評価の必要性、典型的な評価ワークフロー、テストデータセットの生成、評価の実行、モデルベースとコードベースの採点 |
| プロンプトエンジニアリングの手法 | L16〜L20（ほかにクイズ：本文なし） | 改善の5つのステップ、明確かつ直接的、具体的、XMLタグ、例の提示（ワンショット／マルチショット） |
| Claudeでのツール使用 | L21〜L33（ほかにクイズ：本文なし） | ツール関数とスキーマ、メッセージブロック、ツール結果、会話ループ、複数のツール、バッチツール、`tool_choice` による構造化データ、テキスト編集ツール、ウェブ検索ツール |
| 検索拡張生成 | L34〜L42（ほかにクイズ：本文なし） | チャンク分割、Vertex AIの `text-embedding-005` による埋め込み、コサイン類似度、ベクトルデータベース、BM25、Reciprocal Rank Fusion（RRF）、リランキング、コンテキストリトリーバル |
| Claudeの機能 | L43〜L48（ほかにクイズ：本文なし） | 拡張思考、画像サポート、引用、プロンプトキャッシュとそのルール・実践 |
| Model Context Protocol | L49〜L59（ほかにクイズ：本文なし） | MCPクライアントとサーバー、ツール・リソース・プロンプトの定義、サーバーインスペクター、クライアントの実装、3つのプリミティブを誰が制御するか |
| エージェントとワークフロー | L60〜L66（ほかにクイズ：本文なし） | 評価者・最適化者、並列化、チェーン化、ルーティング、エージェントとツール、環境検査、ワークフロー対エージェント |
| 最終評価 | 本文なし | 本文なし（最終評価クイズと修了バッジ） |

#### 呼び方の対応
原本の中で、同じものが複数の表記で書かれている。このメモの文中では、左の列の先頭の表記を使う。

| 指すもの | 原本の表記 |
|---|---|
| アシスタントメッセージを先に書いておく手法 | プリフィル（L08 など）／プリフィル済みのアシスタントメッセージ（L03）／事前入力（pre-filling）（L12）／事前入力済みのアシスタントメッセージ（L15） |
| Claudeがツールを要求するブロック | ツール使用ブロック（L25 など）／ToolUseブロック（L25）／タイプ「tool_use」 |
| ツールの結果を返すブロック | ツール結果ブロック（L26・L28 など）／`tool_result`（コード） |
| 応答の終了理由 | Stop Reason（L01）／`stop_reason`（L28 のコード） |
| サーバーをテストする道具 | サーバーインスペクター（L53 の見出し）／Inspector・MCP Inspector |
| クライアント側の部品 | MCPクライアント（L49・L50 の説明）／MCP Client（L54 で作るカスタムクラス） |
| 検索結果の順位の統合 | Reciprocal Rank Fusion（RRF）（L40） |

#### 1. L01 APIへのアクセス（accessing-the-api）（見出しの節）
- 流れは Request to Server、Request to Vertex、Model Processing、Response to Server、Response to Client の5つのステップ。クライアント側のコードから直接APIリクエストを行わず、サーバーをアプリとVertexの間の安全な仲介役にする。サーバーは AnthropicのSDK またはGoogleの公式Vertex SDK で Vertex と通信する。Anthropicの公式SDKは Python、TypeScript、Go、Ruby。
- 主要なフィールドは Google Cloud Credentials（Google Cloud上でリクエストを認可）・Model・Messages・Max Tokens。Claudeの処理はトークン化・埋め込み・文脈化・生成の4段階。停止は最大トークン数・自然な終了（終端トークン）・ストップシーケンス。Vertexのレスポンスは Message・Usage・Stop Reason。
- **根拠**：「L01 APIへのアクセス（accessing-the-api）」の節「リクエストは必ず、自分が管理・保護している自前のサーバーを経由させてください」

#### 2. L02 Vertex AI セットアップ（vertex-ai-setup）（見出しの節）
- このコースだけのレッスン。ステップ1：https://console.cloud.google.com/vertex-ai/dashboard の左側のナビゲーションで「Model Garden」→「Search models」に「Anthropic」→使用したいモデルをクリック。ステップ2：有効化が必要な場合は「Enable」。「Enable」ボタンが表示されない場合は、すでにアクセス権がある。
- ステップ3：gcloud CLI をインストール。ステップ4：`gcloud init`・`gcloud auth login` でログインし、`gcloud config set project YOUR_PROJECT_ID`・`gcloud auth application-default login` でプロジェクトIDとデフォルトの認証情報を設定する。Anthropic SDK はこの認証情報を自動的に使う。
- **根拠**：「L02 Vertex AI セットアップ（vertex-ai-setup）」の節「これで完了です！Anthropic SDKは、Vertexへのアクセスを試みる際に、これらの認証情報を自動的に使用します」

#### 3. L03 リクエストを送る（making-a-request）（見出しの節）
- `%pip install "anthropic[vertex]<1"`。`[vertex]` で Vertex AI への接続に必要なコンポーネントが確実に入る。`AnthropicVertex(region="global", project_id="your-project-id")`、モデルは `"claude-haiku-4-5@20251001"`。`"your-project-id"` は実際のプロジェクトIDに置き換え、Google Cloud Console のプロジェクトセレクターで確かめる。
- このモデルとパッケージのバージョンをコース全体で使う。新しいバージョンでは `temperature` やプリフィル済みのアシスタントメッセージなどが拒否される。`max_tokens` は目標値ではなく予算のような安全上の上限。生成テキストは `message.content[0].text`。
- **根拠**：「L03 リクエストを送る（making-a-request）」の節「次に、Vertex AI専用に設計されたクライアントインスタンスをインポートして作成します」

#### 4. L04 マルチターン会話（multi-turn-conversations）（見出しの節）
- Claudeは会話履歴を一切保存せず、各リクエストは完全に独立している。メッセージのリストを手動で維持し、毎回完全な履歴を送る。
- ヘルパー関数 `add_user_message`・`add_assistant_message`・`chat` を作る。メッセージは「user」と「assistant」のロールでフォーマットする。
- **根拠**：「L04 マルチターン会話（multi-turn-conversations）」の節「Anthropic APIとClaudeを使用する際、理解しておくべき重要な概念があります」

#### 5. L05 システムプロンプト（system-prompts）（見出しの節）
- システムプロンプトでClaudeの口調・スタイル・アプローチを形作る。例は数学チューター（「5x + 2 = 3 を x について解く」の質問に、すぐ答えを出さず導く）。
- `system=system_prompt` で渡す。ClaudeのAPIは `system=None` を受け付けないため、chat 関数では指定されたときだけ `params["system"]` に入れる。
- **根拠**：「L05 システムプロンプト（system-prompts）」の節「このアプローチは重要な詳細を処理しています」

#### 6. L06 Temperature（temperature）（見出しの節）
- 生成はトークン化・予測・サンプリングの3ステップ。Temperatureは0から1の小数値で「創造性のダイヤル」。0に近いと決定論的、1に近いと確率がより均等に分配される。
- 用途（図の説明の低・中・高による整理）：低＝事実に基づく応答・コーディング支援・データ抽出・コンテンツモデレーション、中＝要約・教育向けコンテンツ・問題解決・制約のある創作文章、高＝ブレインストーミング・創作文章・マーケティングコンテンツ・ジョークの生成。異なる出力を保証するものではなく確率を変えるだけ。
- **根拠**：「L06 Temperature（temperature）」の節「temperatureは異なる出力を保証するものではなく、それらが得られる確率を変えるだけであることを覚えておいてください」

#### 7. L07 レスポンスストリーミング（response-streaming）（見出しの節）
- 生成に10〜30秒かかることがあるため、`stream=True` でイベントを順に受け取る。イベントは MessageStart・ContentBlockStart・ContentBlockDelta・ContentBlockStop・MessageDelta・MessageStop。表示するテキストは ContentBlockDelta。
- `client.messages.stream` の `stream.text_stream` でテキストだけを取り出し、`stream.get_final_message()` で完全なメッセージを得る。1つのチャンクに複数の単語や完全な文が入ることがある。本番では通常 WebSockets や Server-Sent Events でクライアントに転送する。
- **根拠**：「L07 レスポンスストリーミング（response-streaming）」の節「Claudeを使ってチャットアプリケーションを構築する際には、大きなユーザー体験上の課題があります」

#### 8. L08 モデル出力の制御（controlling-model-output）（見出しの節）
- このコースだけのレッスン。出力を制御する2つのテクニック＝プリフィルされたアシスタントメッセージとストップシーケンス。
- プリフィル：メッセージの最後にアシスタントメッセージを足すと、Claudeはその続きから書き、そのテキストを繰り返さない。例「Coffee is better because」。
- ストップシーケンス：指定した文字列を生成した時点で終了する。`chat(messages, system=None, temperature=1.0, stop_sequences=[])`。「Count from 1 to 10」に `["5"]` なら「1, 2, 3, 4, 」、`[", 5"]` なら「1, 2, 3, 4」。
- **根拠**：「L08 モデル出力の制御（controlling-model-output）」の節「より良いプロンプトを作成することに加えて、Claudeの出力を制御する2つの強力なテクニックがあります」

#### 9. L09 構造化データ（structured-data）（見出しの節）
- JSONなどの生データだけが欲しいとき、L08 の2つのテクニックを組み合わせる。例はAWS EventBridgeルールを生成するWebアプリ。
- `add_assistant_message(messages, "```json")` と `stop_sequences=["```"]`。結果はプリフィルとストップシーケンスの間のすべてで、`json.loads(text.strip())` で読む。Pythonコードや箇条書きリストにも使える。
- **根拠**：「L09 構造化データ（structured-data）」の節「結果として、プリフィルされた開始部分とストップシーケンスの間にあるすべて、つまりあなたが求めていたコンテンツそのものが得られます」

#### 10. L10 プロンプト評価（prompt-evaluation）（見出しの節）
- 信頼性の高いAIアプリには、プロンプトエンジニアリング（より良いプロンプトを書く技法）とプロンプト評価（どれだけうまく機能するかを測る）が要る。
- 作成後の通常は3つの選択肢：一度テストして十分とする／数回テストしてコーナーケースに対応／評価パイプラインでスコアを出して反復改善。1と2は「すべてのエンジニアが陥る罠」。
- **根拠**：「L10 プロンプト評価（prompt-evaluation）」の節「Claudeを使用する際、良いプロンプトを書くことはほんの始まりにすぎません」

#### 11. L11 典型的な評価ワークフロー（a-typical-eval-workflow）（見出しの節）
- 5つのステップ（番号付きの一覧は本文に無く、図の説明と本文からの整理）：プロンプトの起草 → 評価データセットを作成 → 各質問をテンプレートとマージしてClaudeに送信 → グレーダーで採点 → プロンプトを変更して繰り返す。
- グレーダーは通常1〜10。例の採点 10・4・9 で平均 7.66。「Answer the question with ample detail」を足した v2 は 8.7。
- **根拠**：「L11 典型的な評価ワークフロー（a-typical-eval-workflow）」の節「典型的なプロンプト評価ワークフローは、客観的な測定を通じてプロンプトを体系的に改善するのに役立つ5つの重要なステップに従います」

#### 12. L12 テストデータセットの生成（generating-test-datasets）（見出しの節）
- AWS固有のコード（Pythonコード・JSON設定ファイル・正規表現）を書くのを支援するプロンプトを評価する。要件は余計な説明やヘッダー、フッターの無いクリーンな出力。
- データセットは「task」プロパティを持つJSONオブジェクトの配列。手動か、Haikuのような高速なモデルで自動生成する。`generate_dataset()` は事前入力とストップシーケンスを使い、`dataset.json` に保存する。ノートブックはここでは提供されていない。
- **根拠**：「L12 テストデータセットの生成（generating-test-datasets）」の節「自動生成では、プロダクション用の出力ではなくテストデータを生成しているだけなので、Haikuのような高速なモデルを使うのが理にかなっています」

#### 13. L13 評価の実行（running-the-eval）（見出しの節）
- `run_prompt`（テストケースとプロンプトをマージ）・`run_test_case`（実行と採点。いまはハードコードされたスコア10）・`run_eval`（全体）の3つの関数。
- Claude Haikuでもデータセット全体に約30秒かかることがある。結果は output・test_case・score。このパイプラインは「ほとんどのAI評価システムの基盤」。
- **根拠**：「L13 評価の実行（running-the-eval）」の節「このパイプラインは、ほとんどのAI評価システムの基盤を表すものです」

#### 14. L14 モデルベースの採点（model-based-grading）（見出しの節）
- グレーダーはコード・モデル・人間の3つ。コード生成の評価基準は 形式・有効な構文・タスクへの追従 で、最初の2つはコード、タスクへの追従はモデルが採点する。
- `grade_by_model` は strengths・weaknesses・reasoning・score を JSON で返させる。理由を求めると、6のような中間的なスコアにとどまるのを防げる。`statistics.mean` で平均を出す。
- **根拠**：「L14 モデルベースの採点（model-based-grading）」の節「スコアだけでなく、それ以上のものを求めてください」

#### 15. L15 コードベースの採点（code-based-grading）（見出しの節）
- 基準は 形式（Format）・有効な構文（Valid Syntax）・タスクの遵守（Task Following）。`validate_json`・`validate_python`（`ast.parse`）・`validate_regex`（`re.compile`）で、パースできれば10、失敗で0。
- テストケースに `"format"` を持たせ、`grade_syntax` で選ぶ。`score = (model_score + syntax_score) / 2`。重みはユースケースに応じて調整できる。
- **根拠**：「L15 コードベースの採点（code-based-grading）」の節「各関数は、テキストをそれぞれの形式としてパースしようとします」

#### 16. L16 プロンプトエンジニアリング（prompt-engineering）（見出しの節）
- 5つのステップ：目標を設定する → 初期プロンプトを書く → 評価する → 手法を適用する → 再評価する（最後の2つを繰り返す）。例はアスリート向けの1日分の食事プラン。
- 評価は データセットの生成・自動スコアリング・パフォーマンスの追跡。並行数は1〜3件の低い同時実行数から始め、レート制限エラーが出ない場合だけ増やす。最初のスコアは10点中2.3点。一度に1つずつ変更する。
- **根拠**：「L16 プロンプトエンジニアリング（prompt-engineering）」の節「評価器を構築する際は、APIのレート制限に注意してください」

#### 17. L17 明確かつ直接的に伝える（being-clear-and-direct）（見出しの節）
- プロンプトの最初の1行が最も重要。質問ではなく指示を使い、「書いてください」「作成してください」「生成してください」のような行動動詞から始める。
- 冒頭を「アスリート向けに、食事制限に配慮した1日分の食事プランを生成してください。」にしただけで、スコアは2.32から3.92。
- **根拠**：「L17 明確かつ直接的に伝える（being-clear-and-direct）」の節「このシンプルな変更は、出力の質に大きな違いをもたらすことがあります」

#### 18. L18 具体的に伝える（being-specific）（見出しの節）
- 2つのアプローチ：アウトプットが持つべき品質のリスト（長さの制約・構造上の要件・内容の指定）と、モデルが従うべき具体的なステップ。プロフェッショナルな用途では一緒に使うことがよくある。
- ガイドライン6項目を足してスコアは3.92から7.86。品質ガイドラインはほぼすべてのプロンプトに有効で、プロセスステップはトラブルシューティングや意思決定などで特に価値がある。
- **根拠**：「L18 具体的に伝える（being-specific）」の節「具体的に伝えることの効果は劇的なものになり得ます」

#### 19. L19 XMLタグで構造化する（structure-with-xml-tags）（見出しの節）
- XMLタグで、指示とデータなど、プロンプトの部分の境界を示す。タグ名自体がデータの種類の文脈を伝える（例 `<sales_records>`）。
- 例：`<my_code>` と `<docs>` でコードとドキュメントを分ける。`<athlete_information>` で外部入力を囲む。大量のコンテンツでなくても明確さが向上することがある。
- **根拠**：「L19 XMLタグで構造化する（structure-with-xml-tags）」の節「多くのコンテンツを含むプロンプトを作成する際、Claudeはどのテキスト部分がひとまとまりであるべきか」

#### 20. L20 例の提示（providing-examples）（見出しの節）
- 入力と出力のサンプルペアで導くワンショット／マルチショットプロンプティング。例はツイートの感情分類で、皮肉への対処。
- 要素は導入文「Here is a example input with an ideal response」、`<sample_input>` と `<ideal_output>`、具体的な例。評価のHTMLレポートで最高スコアの出力を例に使い、なぜ理想的かをサンプル出力の後に書く。まずワンショットから始める。
- **根拠**：「L20 例の提示（providing-examples）」の節「プロンプトに例を含めることは、最も効果的なプロンプトエンジニアリング技術の一つです」

#### 21. L21 ツール使用の紹介（introducing-tool-use）（見出しの節）
- デフォルトのClaudeは訓練データの情報しか知らない。ツール使用は「Claudeが新しい情報を要求して受け取るための構造化された方法」。
- 流れ：最初のリクエスト → ツールリクエスト → データ取得（あなたのサーバーがコードを実行）→ 最終レスポンス。利点はリアルタイム情報・外部システム連携・動的な応答・構造化されたやり取り。
- **根拠**：「L21 ツール使用の紹介（introducing-tool-use）」の節「ツールを使うことで、Claudeは外部の情報にアクセスできるようになり、訓練中に学習した内容を超えて能力を拡張できます」

#### 22. L22 プロジェクト概要（project-overview）（見出しの節）
- 目標は「通院予約のリマインダーを設定して。木曜日から1週間後だよ」のような依頼。Claudeは正確な時刻がわからず、時間の加算をうまく扱えないことがあり、リマインダーの設定方法を知らない。
- 3つのカスタムツール：現在の日時を取得／日時に期間を加算／リマインダーを設定。1つずつ実装する。
- **根拠**：「L22 プロジェクト概要（project-overview）」の節「これらのツールを1つずつ実装していきます」

#### 23. L23 ツール関数（tool-functions）（見出しの節）
- ツール関数は、Claudeが追加のデータが必要だと判断したときに呼び出せるPython関数。わかりやすい名前・入力の検証・意味のあるエラーメッセージ。
- 例 `get_current_datetime`。空のフォーマットには ValueError。Claudeはエラーメッセージを見て、修正したパラメータで再試行できる。
- **根拠**：「L23 ツール関数（tool-functions）」の節「Claudeを使ってAIアプリケーションを構築する際には、リアルタイムの情報へのアクセスや」

#### 24. L24 ツールスキーマ（tool-schemas）（見出しの節）
- スキーマは name・description・input_schema の3つ。description は何をするか・いつ使うか・何を返すかを3〜4文を目安に書き、各引数も詳しく説明する。
- 関数とAnthropicのドキュメントを渡してClaudeにスキーマを書かせてよい。命名は `function_name_schema`。`ToolParam` で包むのは機能面で厳密には不要。
- **根拠**：「L24 ツールスキーマ（tool-schemas）」の節「JSON SchemaはAIやツール呼び出しに特化したものではありません」

#### 25. L25 メッセージブロックの処理（handling-message-blocks）（見出しの節）
- `tools` パラメータにスキーマのリストを渡す。応答は通常 Textブロック と ToolUseブロック のマルチブロック。ToolUseブロックは ID・関数名・入力・タイプ「tool_use」を持つ。
- 会話履歴にはすべてのブロックを含むコンテンツ構造全体を入れる。ヘルパー関数はマルチブロックに対応させる。
- **根拠**：「L25 メッセージブロックの処理（handling-message-blocks）」の節「テキストだけを抽出するのではなく、完全なレスポンスコンテンツを追加する必要があります」

#### 26. L26 ツール結果の送信（sending-tool-results）（見出しの節）
- ツール使用ブロックは位置ではなくタイプで探す（`response.content[1]` だと `IndexError` の可能性）。入力は `**input_params` で関数に渡す。
- ツール結果ブロックは tool_use_id（元のIDと一致）・content・is_error を持ち、ユーザーメッセージに入れる。フォローアップにもツールスキーマを含める。
- **根拠**：「L26 ツール結果の送信（sending-tool-results）」の節「ブロックはその位置ではなく、タイプで見つけるようにしてください」

#### 27. L27 ツールを使ったマルチターン会話（multi-turn-conversations-with-tools）（見出しの節）
- 「今日から103日後は何日ですか？」のように、ツールを続けて使う。Claudeがツールの要求をやめるまで続く会話ループが要る。
- `add_user_message` を文字列・ブロックのリスト・完全なメッセージオブジェクトに対応させ、`chat` が `tools=None` を受け取って完全なメッセージを返すように直し、`text_from_message` でテキストブロックを連結する。
- **根拠**：「L27 ツールを使ったマルチターン会話（multi-turn-conversations-with-tools）」の節「このパターンを処理するには、Claudeがツールの要求をやめるまで継続する会話ループが必要です」

#### 28. L28 複数ターンの実装（implementing-multiple-turns）（見出しの節）
- `stop_reason` が `"tool_use"` のあいだ `run_conversation` のループを続ける。`run_tools` がツール使用ブロックを取り出して処理し、ツール結果ブロックの `content` は `json.dumps(tool_output)`。
- 失敗しても `"is_error": True` と `f"Error: {e}"` のツール結果ブロックを返す。`run_tool` がツール名で関数へ振り分け、会話ロジックを変えずにツールを足せる。
- **根拠**：「L28 複数ターンの実装（implementing-multiple-turns）」の節「このアプローチにより、コアとなる会話ロジックを変更することなく新しいツールを簡単に追加できます」

#### 29. L29 複数のツールを使用する（using-multiple-tools）（見出しの節）
- `add_duration_to_datetime`（秒、分、時間、日、週、月）と `set_reminder`（確認内容を出力するだけのプレースホルダー）を加え、tools に3つのスキーマ、`run_tool` に elif を足す。
- 演習「2050年1月1日の177日後」で、2050年6月27日のリマインダーを設定する。追加の手順はスキーマの追加 → `run_tool` にケース → 関数の実装。
- **根拠**：「L29 複数のツールを使用する（using-multiple-tools）」の節「ツールの結果を受け取った後、Claudeはテキストとリマインダー設定用の別のツール使用ブロックの両方を含む別のメッセージで続けます」

#### 30. L30 バッチツール（the-batch-tool）（見出しの節）
- このコースだけのレッスン。Claudeは1つのメッセージに複数のツール使用ブロックを含められるが、一貫して行わせるのは難しい場合がある。
- 回避策として、他のツール呼び出しのリスト（`invocations`：各要素は `name` と `arguments`）を受け取る `batch_tool` を定義し、`run_batch` で各呼び出しを `run_tool` に通して結果をまとめて返す。レイテンシが削減される。
- **根拠**：「L30 バッチツール（the-batch-tool）」の節「解決策は、「バッチツール」を実装することです」

#### 31. L31 構造化データのためのツール（tools-for-structured-data）（見出しの節）
- このコースだけのレッスン。プリフィルとストップシーケンスより堅牢な、ツールを使う構造化データの方法。追加の複雑さと引き換えに、より信頼性の高い出力。
- `tool_choice` は `{"type": "auto"}`（デフォルト）・`{"type": "any"}`・`{"type": "tool", "name": "TOOL_NAME"}`。構造化データの抽出では通常3番目。データは `response.content[0].input` で取り出し、フォローアップは不要。
- **根拠**：「L31 構造化データのためのツール（tools-for-structured-data）」の節「Claudeから構造化データが必要な場合、主に2つのアプローチがあります」

#### 32. L32 テキスト編集ツール（the-text-edit-tool）（見出しの節）
- 組み込みのツールで、表示・行範囲の表示・置換・新規作成・挿入ができる。スキーマはClaudeに組み込まれているが、実装はあなたが用意する。
- `get_text_edit_schema(model)` は `claude-haiku-4-5` で始まるとき `"type": "text_editor_20250728"`・`"name": "str_replace_based_edit_tool"` を返す。ツールバージョン文字列はドキュメントで確認する。
- **根拠**：「L32 テキスト編集ツール（the-text-edit-tool）」の節「ここで少しわかりにくい点があります」

#### 33. L33 ウェブ検索ツール（the-web-search-tool）（見出しの節）
- 組み込みのウェブ検索ツール。`"type": "web_search_20250305"` と `name` が必須、`max_uses` は任意で1ターンの検索回数を制限する。
- 応答は TextBlock・ServerToolUseBlock・WebSearchToolResultBlock・WebSearchResultBlock・CitationsWebSearchResultLocation。`allowed_domains`（例 `["nih.gov"]`）で検索先を絞れる。
- **根拠**：「L33 ウェブ検索ツール（the-web-search-tool）」の節「Claudeには、ユーザーの質問に答えるために最新情報や専門的な情報をインターネットで検索できる、組み込みのウェブ検索ツールが含まれています」

#### 34. L34 Retrieval Augmented Generationの紹介（introducing-retrieval-augmented-generation）（見出しの節）
- 800ページの財務報告書を1つのプロンプトに詰め込む代わりに、各質問に最も関連性の高いセクションだけを含める。全文を入れる方法は長すぎる・効果が低下する・費用と時間がかかる。
- 課題は前処理・検索メカニズム・必要なコンテキストが入らない可能性・チャンク分割の選び方。全文を含めるより多くの事前のエンジニアリング作業が要る。
- **根拠**：「L34 Retrieval Augmented Generationの紹介（introducing-retrieval-augmented-generation）」の節「Retrieval Augmented Generation（RAG）は」

#### 35. L35 テキストのチャンク分割戦略（text-chunking-strategies）（見出しの節）
- サイズベース（オーバーラップで欠点を補う）・構造ベース・セマンティックベースの3つと、折衷案の文ベース（`chunk_by_sentence`）。
- 選び方：一貫した構造なら構造ベース、混在するドキュメントタイプなら文ベース、コードや技術的なコンテンツ・不明な形式なら文字ベース。チャンク分割はしばしば反復的なプロセス。
- **根拠**：「L35 テキストのチャンク分割戦略（text-chunking-strategies）」の節「テキストチャンク分割は、RAG（Retrieval Augmented Generation）パイプラインを構築する上で最も重要なステップの1つです」

#### 36. L36 テキスト埋め込み（text-embeddings）（見出しの節）
- テキスト埋め込みは、テキストの意味を数値で表したもの。各数字は-1から+1で、何を表すかは実際にはわからない。
- 「Claudeは直接埋め込みを生成することはできません」。Vertex AIではモデル `text-embedding-005` を使い、`pip install google-genai` で Google GenAI SDK を入れる。`genai.Client(project="YOUR_PROJECT_ID", location="global", vertexai=True)` の `client.models.embed_content(model="text-embedding-005", contents=text)` を呼び、`[e.values for e in response.embeddings]` を返す。
- 【補足】原本のコードは、この `genai.Client(...)` を L03 と同じ名前 `client` に入れるため、同じノートブックでは L03 の `AnthropicVertex` の `client` が上書きされる。
- **根拠**：「L36 テキスト埋め込み（text-embeddings）」の節「関連するチャンクを見つけるための最も一般的なアプローチは、セマンティック検索です」

#### 37. L37 RAGの完全なフロー（the-full-rag-flow）（見出しの節）
- 埋め込みは正規化（大きさを1.0）してベクトルデータベースに保存する。ここまでは事前の前処理。質問も同じモデルで埋め込んで比べる。
- コサイン類似度は-1から1（1.0＝非常に類似）。コサイン距離は `1 - コサイン類似度` で、0.0が非常に類似。例：ソフトウェア 0.983、医学 0.398。
- **根拠**：「L37 RAGの完全なフロー（the-full-rag-flow）」の節「ベクトルデータベースのドキュメントでは、「コサイン距離」という表現をよく目にすることでしょう」

#### 38. L38 RAGフローの実装（implementing-the-rag-flow）（見出しの節）
- 5つのステージ：`chunk_by_section` → `generate_embedding` → `VectorIndex` に `add_vector` → 質問の埋め込み → `store.search(user_embedding, 2)`。
- 埋め込みと元のテキストの両方を保存する。結果はソフトウェアエンジニアリングのセクション（距離0.71）と方法論セクション（0.72）。距離が低いほど類似。
- **根拠**：「L38 RAGフローの実装（implementing-the-rag-flow）」の節「距離スコアが低いほど、コンテンツがクエリに類似していることを意味します」

#### 39. L39 BM25 レキシカル検索（bm25-lexical-search）（見出しの節）
- セマンティック検索は「INC-2023-Q4-011」のような正確な用語の一致を見逃すことがある。BM25（Best Match 25）は希少な用語ほど重要とする。
- セマンティック検索とレキシカル検索を並行して実行し、結果をマージする。`BM25Index` も `add_document()` と `search()` を持つ。
- **根拠**：「L39 BM25 レキシカル検索（bm25-lexical-search）」の節「RAGパイプラインを構築していると、セマンティック検索だけでは必ずしも最良の結果が得られないことにすぐ気づくでしょう」

#### 40. L40 マルチインデックスRAGパイプライン（a-multi-index-rag-pipeline）（見出しの節）
- `Retriever` が複数のインデックスにクエリを転送し、Reciprocal Rank Fusion（RRF）で生のスコアではなくランク位置からマージする。
- 式 `RRF_score(d) = Σ(1 / (k + rank_i(d)))`。k は通常60、例では1。例の結果：セクション2（0.833）、セクション6（0.75）、セクション7（0.583）。
- **根拠**：「L40 マルチインデックスRAGパイプライン（a-multi-index-rag-pipeline）」の節「代わりに、Reciprocal Rank Fusion(RRF)と呼ばれる手法を使用します」

#### 41. L41 結果のリランキング（reranking-results）（見出しの節）
- このコースだけのレッスン。ハイブリッド検索の結果をClaudeに渡して並べ替える後処理。「eng チームはINC-2023-Q4-011に対して何を行ったか？」で Software Engineering が最初に来るようになる。
- 完全なテキストではなくドキュメントIDを返させる。トレードオフはレイテンシの増加・精度の向上・各検索で新たなLLM API呼び出しのコスト。
- **根拠**：「L41 結果のリランキング（reranking-results）」の節「重要な最適化の一つは、完全なテキストチャンクを返すようClaudeに依頼する代わりに、ドキュメントIDを使用することです」

#### 42. L42 コンテキストリトリーバル（contextual-retrieval）（見出しの節）
- このコースだけのレッスン。チャンクと元のドキュメントをClaudeに送り、チャンクを位置づける短いスニペットを作らせ、元のチャンクと組み合わせた「コンテキスト化されたチャンク」をベクトルインデックスとBM25インデックスに入れる。
- 文書が大きすぎるときは、冒頭からの数チャンクと直前のチャンクを渡す（コードでは `num_start_chunks = 2`、`num_prev_chunks = 2`）。代償は追加のAPI呼び出しによる処理時間とコスト。
- **根拠**：「L42 コンテキストリトリーバル（contextual-retrieval）」の節「コンテキストリトリーバルは(追加のAPI呼び出しを行うため)処理時間とコストを増加させますが」

#### 43. L43 拡張思考（extended-thinking）（見出しの節）
- 応答の前に考える時間を与える機能。精度が上がる代わりに、思考フェーズ中のすべてのトークンに課金され、レイテンシが増す。まず拡張思考なしで評価し、最適化しても基準を満たさないときに有効化を検討する。
- 応答は `thinking` ブロックと `text` ブロック。思考ブロックには暗号署名がある。秘匿化された思考ブロックもある。予算の最小値は1024で、`max_tokens` は予算を上回る必要がある。コードでは `params["max_tokens"] = thinking_budget + 3000`。テスト用のトリガー文字列 `TRIGGER_REDACTED_THINKING_46C9A13E193C177646C7398A98432ECCCE4C1253D5E2D82641AC0E52CC2876CB`。
- **根拠**：「L43 拡張思考（extended-thinking）」の節「この機能は、複雑なタスクに対する Claude の処理精度を大幅に向上させますが、重要なトレードオフも伴います」

#### 44. L44 画像サポート（image-support）（見出しの節）
- 制限：1回のリクエストで最大100枚、1枚最大10MB（base64エンコード後）、1枚なら8000px・複数なら2000px、base64エンコードでのみ、トークン数は `⌈width / 28⌉ × ⌈height / 28⌉`。
- 画像ブロック（`"type": "base64"`、`"media_type": "image/png"`）とテキストブロックを1つのユーザーメッセージに入れる。精度はガイドライン・例・ステップ分解で上げる。応用例は衛星画像による住宅の火災リスク評価。
- **根拠**：「L44 画像サポート（image-support）」の節「Claudeのビジョン機能について理解すべき最も重要な点は、優れたプロンプティング手法が絶対的に重要であるということです」

#### 45. L45 引用（citations）（見出しの節）
- ドキュメントブロックに `"title"` と `"citations": { "enabled": True }` を加える。例は `earth.pdf`（`"media_type": "application/pdf"`）。
- 引用は cited_text・document_index・document_title・start_page_number・end_page_number を持つ。プレーンテキストでは `CitationCharLocation`（文字位置）になる。
- **根拠**：「L45 引用（citations）」の節「あなたが提供したドキュメントに基づいてClaudeが質問に回答する際」

#### 46. L46 プロンプトキャッシュ（prompt-caching）（見出しの節）
- 以前のリクエストの計算作業を再利用し、応答を高速化しコストを削減する。初期リクエストで書き込み、フォローアップで読み取る。
- 利点はより速い応答・低コスト・自動最適化。制限は短い有効期間（キャッシュは5分間しか存続しない）・完全一致が必要。
- **根拠**：「L46 プロンプトキャッシュ（prompt-caching）」の節「プロンプトキャッシュは、以前のリクエストからの計算作業を再利用することで、Claudeの応答を高速化し」

#### 47. L47 プロンプトキャッシュのルール（rules-of-prompt-caching）（見出しの節）
- 自動ではキャッシュされず、「キャッシュブレークポイント」を手動で置く。ブレークポイントを含むそれまでのコンテンツが同一のときだけ使われる。ブレークポイントには完全形のメッセージ（`"cache_control": {"type": "ephemeral"}`）が要る。
- 順序はツール → システムプロンプト → メッセージ。ブレークポイントは合計で最大4つ。Claude Haiku 4.5 の最小は4,096トークン（合計）。満たないとエラーなしでキャッシュされず、`cache_creation_input_tokens` と `cache_read_input_tokens` が0。
- **根拠**：「L47 プロンプトキャッシュのルール（rules-of-prompt-caching）」の節「このプロセスはシンプルなパターンに従います」

#### 48. L48 プロンプトキャッシュの実践（prompt-caching-in-action）（見出しの節）
- ツールリストと最後のツールスキーマのコピーを作って `cache_control` を付ける。システムプロンプトはキャッシュ制御フィールドを含むテキストブロックのリストにする。
- 最初は `cache_creation_input_tokens`、後続は `cache_read_input_tokens`。たった1文字の変更でもキャッシュは無効。デフォルトでチャット関数に組み込み、開発プロセスの早い段階で実装する。
- **根拠**：「L48 プロンプトキャッシュの実践（prompt-caching-in-action）」の節「プロンプトキャッシュは、同じコンテンツをClaudeに繰り返し送信する場合に、リクエストをより安価かつ高速にする強力な最適化機能です」

#### 49. L49 MCPの紹介（introducing-mcp）（見出しの節）
- MCPは、ツール定義と実行の負担をあなたのサーバーからMCPサーバーへ移す通信レイヤー。MCPサーバーは外部サービス（GitHubなど）を包むラッパーで、事前構築済みのツールを提供する。
- MCPとツール使用は補完的だが異なる。ツール使用はClaudeがツールをどう呼び出すか、MCPはツールの実装を誰が作成し保守するか。
- **根拠**：「L49 MCPの紹介（introducing-mcp）」の節「MCPサーバーとツール使用は、補完的ではあるものの異なる概念です」

#### 50. L50 MCPクライアント（mcp-clients）（見出しの節）
- MCPクライアントは、あなたのサーバーとMCPサーバーの通信の橋渡し役。トランスポート非依存で、最も一般的なのは同じマシン上の標準入出力。HTTP、WebSocketなども使える。
- ListToolsRequest／ListToolsResult でツール一覧、CallToolRequest／CallToolResult でツールを実行する。
- **根拠**：「L50 MCPクライアント（mcp-clients）」の節「MCPの主な強みの1つは、トランスポート非依存であることです」

#### 51. L51 プロジェクトのセットアップ（project-setup）（見出しの節）
- CLIベースのチャットボットで、MCPクライアントとドキュメントを扱うMCPサーバーの両方を作る（実際のプロジェクトでは通常どちらか一方。両方は教育目的）。
- `cli_project.zip` を展開し、`.env` にAnthropic APIキー（`ANTHROPIC_API_KEY="your-api-key-here"`）を書き、UV（推奨）またはpipで依存関係を入れて `uv run main.py` または `python main.py`。「what's 1+1?」で動作を確かめる。Vertex AIでの認証に書き換える手順は原本に無い。
- **根拠**：「L51 プロジェクトのセットアップ（project-setup）」の節「実際のプロジェクトでは、通常MCPクライアントかMCPサーバーのどちらか一方を実装し、両方を実装することはありません」

#### 52. L52 MCPでツールを定義する（defining-tools-with-mcp）（見出しの節）
- MCP Python SDK のバージョン1（`"mcp[cli]<2"`）の `FastMCP("DocumentMCP", log_level="ERROR")` と `@mcp.tool` デコレータで、JSONスキーマを手書きせずにツールを定義する。バージョン2では `FastMCP` が `MCPServer` に名称変更され、インポートが失敗する。
- ツールは `read_doc_contents` と `edit_document`。引数は Pydantic の `Field` で説明する。
- **根拠**：「L52 MCPでツールを定義する（defining-tools-with-mcp）」の節「このプロジェクトではMCP Python SDKのバージョン1を使用しており、セットアップ時にそのバージョンがインストールされます」

#### 53. L53 サーバーインスペクター（the-server-inspector）（見出しの節）
- `mcp dev mcp_server.py`（pipなら `npx @modelcontextprotocol/inspector mcp run mcp_server.py`）でブラウザのインスペクターを開き、アプリにつながずにツールをテストする。ローカルURLは通常ポート6277。
- 画像と動画はインスペクターのバージョン1。`mcp dev` は現在バージョン2を起動し、Node.js 22.19以降が必要。「Connect」の代わりにカードのスイッチ、「Run Tool」は「Execute Tool」。
- **根拠**：「L53 サーバーインスペクター（the-server-inspector）」の節「「Connect」をクリックしてMCPサーバーを起動すると、以下のセクションを含むナビゲーションバーが表示されます」

#### 54. L54 クライアントの実装（implementing-a-client）（見出しの節）
- MCP Client（自作のカスタムクラス）が Client Session（MCP Python SDK の接続）を包み、クリーンアップを担う。
- `list_tools` と `call_tool` を実装し、`uv run mcp_client.py` のテストハーネスで `read_doc_contents` と `edit_document` が出ることを確かめる。
- **根拠**：「L54 クライアントの実装（implementing-a-client）」の節「クライアントセッションは、使用を終えた後にリソースのクリーンアップが必要であり、そのためにカスタムクラスでラップしています」

#### 55. L55 リソースを定義する（defining-resources）（見出しの節）
- リソースはHTTPサーバーのGETリクエストハンドラーのようにデータを公開する。直接リソース `docs://documents` とテンプレートリソース `docs://documents/{doc_id}`。
- `@mcp.resource` と `mime_type`（`application/json`・`text/plain`）。URI内のパラメータ名は関数のパラメータ名と正確に一致させる。「@」でのドキュメントメンションに使う。
- **根拠**：「L55 リソースを定義する（defining-resources）」の節「MCPサーバーにおけるリソースは、一般的なHTTPサーバーのGETリクエストハンドラーと同様に、データをクライアントに公開できるようにします」

#### 56. L56 リソースへのアクセス（accessing-resources）（見出しの節）
- クライアントに `read_resource(uri)` を作り、`result.contents[0]` を `mimeType` が `"application/json"` なら `json.loads`、それ以外は `resource.text` で返す。
- 「@report.pdf」で内容をプロンプトに直接入れ、ツール呼び出しが要らない。動的な操作や、AIに判断させる場合はツールを使う。
- **根拠**：「L56 リソースへのアクセス（accessing-resources）」の節「MCPにおけるリソースを使うと、サーバーはツール呼び出しを介して情報にアクセスする必要なしに」

#### 57. L57 プロンプトを定義する（defining-prompts）（見出しの節）
- MCPサーバーのプロンプトは、あらかじめ用意された高品質な指示。サーバーはそのまま送れるメッセージのリストを返す。
- 例 `format`（ドキュメントをMarkdownに書き直す）。`format_document` は `base.UserMessage(prompt)` を返す。MCP Inspector の Prompts タブで確かめる。
- **根拠**：「L57 プロンプトを定義する（defining-prompts）」の節「MCPサーバーにおけるプロンプトを使うと、クライアントが自分でプロンプトをゼロから書く代わりに使える」

#### 58. L58 クライアントにおけるプロンプト（prompts-in-the-client）（見出しの節）
- クライアントに `list_prompts` と `get_prompt(prompt_name, args)` を作る。引数の辞書が補間変数に値を提供し、返すのはClaudeに直接渡せる会話。
- CLIではスラッシュ → 矢印キーで「format」→ Enterではなくスペースキーでドキュメントを一覧。ドキュメントを選ぶ前にEnterを押すとクラッシュする。
- **根拠**：「L58 クライアントにおけるプロンプト（prompts-in-the-client）」の節「実装が完了したら、CLIを通じてプロンプトをテストできます」

#### 59. L59 MCPのレビュー（mcp-review）（見出しの節）
- このコースだけのレッスン。3つのプリミティブを誰が制御するかで使い分ける：ツールはClaude、リソースはアプリケーションコード、プロンプトはユーザーの操作（ボタン、メニュー、スラッシュコマンド）。
- 目安：Claudeの能力を拡張 → ツール、アプリのUIやコンテキストのためのデータ → リソース、事前定義されたワークフロー → プロンプト。
- **根拠**：「L59 MCPのレビュー（mcp-review）」の節「MCPサーバーを構築し終えたので、ここで3つの中核となるプリミティブを振り返り、それぞれをいつ使うべきかを理解しましょう」

#### 60. L60 エージェントとワークフロー（agents-and-workflows）（見出しの節）
- 選び方はタスクをどれだけ理解しているかで決まる。流れを思い描ける、またはUXがユーザーを一連のタスクに制約しているならワークフロー、タスクやパラメーターが正確に分からないならエージェント。
- 例：金属部品の画像からSTEPファイルを作る「Image to CAD」。評価者・最適化者（プロデューサー・グレーダー・フィードバックループ・受理）。
- **根拠**：「L60 エージェントとワークフロー（agents-and-workflows）」の節「ワークフローとは、あらかじめ決められた一連のステップを通じて特定の問題を解決することを目的とした、Claudeへの一連の呼び出しです」

#### 61. L61 並列化ワークフロー（parallelization-workflows）（見出しの節）
- 同じ画像を、材料タイプごとに専門化した複数のプロンプトで並行して送り、最後のリクエストで集約する（分割・実行・集約）。サブタスクは同一でなくてよい。
- 利点は集中した注意・最適化のしやすさ・優れたスケーラビリティ・実行の高速化。
- **根拠**：「L61 並列化ワークフロー（parallelization-workflows）」の節「重要な洞察は、並列化されたサブタスクが同一である必要はないということです」

#### 62. L62 ワークフローのチェーン化（chaining-workflows）（見出しの節）
- 大きなタスクを小さく連続したサブタスクに分ける。各タスクの間でLLM以外の処理もできる。
- 長いプロンプトの制約が守られないときは、最初のリクエストの不完全な結果を受け入れ、2番目のリクエストで修正だけを指示する（修正プロンプトは英語の「Revise the article provided below. ...」）。
- **根拠**：「L62 ワークフローのチェーン化（chaining-workflows）」の節「ワークフローのチェーン化は一見当たり前に思えるかもしれませんが、実際にはClaudeを使う際に出会う最も有用なパターンの一つです」

#### 63. L63 ルーティングワークフロー（routing-workflows）（見出しの節）
- まずリクエストを分類し、正確に1つの専用パイプラインへ送る。ルーターは通常はClaude。例は動画の台本のカテゴリー（エンターテインメント／教育／コメディ／個人Vlog／レビュー／ストーリーテリング）。
- 利点は出力品質・専用ツール・拡張性・コスト効率。意味のある3〜10個のカテゴリーを明確に定義できるときなどに効果を発揮する。
- **根拠**：「L63 ルーティングワークフロー（routing-workflows）」の節「AIアプリケーションを構築する際は、ユーザーリクエストの種類ごとに異なるアプローチが必要になることがよくあります」

#### 64. L64 エージェントとツール（agents-and-tools）（見出しの節）
- エージェントの力は、シンプルなツールを予想外の方法で組み合わせること。過度に専門化されたツールではなく、適度に抽象的なツールを渡す。
- Claude Code のツールは bash・glob・grep・read・write・edit・webfetch の7つ。動画作成エージェントの例は `bash`・`generate_image`・`text_to_speech`・`post_media`。
- **根拠**：「L64 エージェントとツール（agents-and-tools）」の節「効果的なエージェントを構築するための重要な洞察は、過度に専門化されたツールではなく、適度に抽象的なツールを提供することです」

#### 65. L65 環境検査（environment-inspection）（見出しの節）
- Claudeは盲目的に動作するため、行動の結果を観察できる必要がある。コンピュータ操作ツールは各アクションの後に自動でスクリーンショットを返し、ファイル操作では変更前に読み取る。
- 動画エージェントでは whisper.cpp のタイムスタンプ付き字幕、FFmpeg のスクリーンショット、アップロード前のファイルサイズと形式の確認をシステムプロンプトで指示する。
- **根拠**：「L65 環境検査（environment-inspection）」の節「Claudeは盲目的に動作します」

#### 66. L66 ワークフロー対エージェント（workflows-vs-agents）（見出しの節）
- ワークフローは事前定義された一連の呼び出しで「レシピのようなもの」。精度・テストのしやすさ・予測可能性が利点で、柔軟性が低い。エージェントは柔軟だが、成功率が低く、テストと評価が難しい。
- 一般的な推奨は、可能な限りワークフローに重点を置き、本当に必要な場合にのみエージェントを使う。ユーザーが求めるのは「100%動作する製品」。
- **根拠**：「L66 ワークフロー対エージェント（workflows-vs-agents）」の節「一般的な推奨事項は、可能な限りワークフローの実装に常に重点を置き、本当に必要な場合にのみエージェントに頼ることです」

### 4. ユースケース
| 場面 | 前提の環境 | 再現する手順（レッスン） | つまずく所 |
|---|---|---|---|
| Google Cloud上の自社アプリにチャット機能を足す | Google Cloudのプロジェクト、gcloud CLI | Model Gardenで有効化 → gcloudで認証（L02）→ `AnthropicVertex` で呼ぶ（L03）→ 履歴の管理（L04）→ `system`（L05）→ ストリーミング（L07） | 「Enable」が要る場合がある。`"your-project-id"` を実際のIDに置き換える（L02・L03） |
| JSONや設定ファイルを説明なしで出させる | L08 の `chat` | プリフィルとストップシーケンス（L08・L09）→ 確実さが要るなら `tool_choice` でツールを強制（L31） | ツールの方法は設定の複雑さが増す（L31） |
| プロンプトを数値で改善する | 評価パイプライン | データセット生成 → 評価 → 手法の適用 → 再評価（L12〜L20） | 同時実行数は1〜3件から（L16）。理由を求めないとモデルの採点が6前後に寄る（L14） |
| 社内文書の検索つき回答 | Vertex AIの埋め込み、google-genai | チャンク分割（L35）→ `text-embedding-005`（L36）→ VectorIndexとBM25（L38・L39）→ RRF（L40）→ リランキング（L41）→ コンテキストリトリーバル（L42） | 埋め込みはClaudeでは作れない（L36）。リランキングとコンテキスト化はAPI呼び出しが増える（L41・L42） |
| 長いシステムプロンプトやツール定義の費用を下げる | Claude Haiku 4.5 | `cache_control` を最後のツールとシステムプロンプトに置く（L47・L48） | 4,096トークン未満はキャッシュされない。1文字でも違うと使われない。5分間で消える（L46〜L48） |
| ドキュメント用のMCPサーバーを作る | `"mcp[cli]<2"`、uv | `@mcp.tool` → インスペクター → クライアント → リソース → プロンプト（L52〜L58） | バージョン2では `FastMCP` のインポートが失敗。`mcp dev` は Node.js 22.19以降（L52・L53） |

### 5. 理解を深める質問
#### 質問1：Vertex AIで最初のリクエストを通すには、Google Cloud側とコード側でそれぞれ何を用意するのか。
- **要点**：最初のリクエストを通すために、Google Cloud側とコード側で用意するもの
- 回答：Google Cloud側では、Vertex AIの「Model Garden」で「Anthropic」を検索し、使いたいモデルを開いて、必要なら「Enable」を押す。gcloud CLI を入れ、`gcloud init`・`gcloud auth login` でログインし、`gcloud config set project YOUR_PROJECT_ID`・`gcloud auth application-default login` で設定する（L02）。コード側では `%pip install "anthropic[vertex]<1"` のあと、`AnthropicVertex(region="global", project_id="your-project-id")` でクライアントを作り、モデル `"claude-haiku-4-5@20251001"` を指定する（L03）。
- 解説：Anthropic SDK は、gcloud で設定した認証情報を、Vertex へのアクセスのときに自動的に使う（L02）。そのため、このコースのコードには認証情報そのものを書く行が無い。`"your-project-id"` は Google Cloud Console のプロジェクトセレクターで確かめた実際のIDに置き換える（L03）。「Enable」ボタンが表示されないときは、すでにアクセス権がある（L02）。

#### 質問2：Anthropic APIを直接使う場合と比べて、このコースのコードはどこが違い、どこが同じなのか。
- **要点**：Anthropic APIを直接使う場合と比べて、違う所と同じ所
- 回答：違うのは、接続の準備（Model Garden と gcloud、L02）、インストールするパッケージ（`anthropic[vertex]`）とクライアント（`AnthropicVertex`）、モデルIDの形（`claude-haiku-4-5@20251001`）（L03）、埋め込み（Vertex AIの `text-embedding-005` と `google-genai`、L36）。それ以外の `client.messages.create` の呼び方、ヘルパー関数、ツール使用のブロック、キャッシュのコードは、このコースでも同じ `anthropic` の書き方のまま。
- 解説：リクエストの主要なフィールドの1つ目は、API Key ではなく Google Cloud Credentials（L01）。【補足】Anthropic API を直接使う場合の書き方そのものは、このコースの原本には書かれていない（比べた基準は c4-25 の解説メモ）。MCPのプロジェクト（L51）だけは、`.env` に Anthropic APIキーを書く手順のままで、Vertex AI向けの書き換えは原本に無い。

#### 質問3：ツールを使う会話で、Claudeとあなたのコードはそれぞれ何を担い、ループはいつ止まるのか。
- **要点**：ツール使用での役割分担と、ループの止まり方
- 回答：Claudeはツール使用ブロック（ID・名前・入力、タイプ「tool_use」）で要求するだけ。あなたのコードが `run_tools` でブロックを取り出し、`run_tool` でツール名から関数を選んで実行し、ツール結果ブロック（同じ `tool_use_id`、`content`、`is_error`）をユーザーメッセージとして返す（L25・L26・L28）。ループは `response.stop_reason != "tool_use"` になったら止まる（L28）。
- 解説：失敗しても例外を捕まえ、`"is_error": True` のツール結果ブロックを返す（L28）。Claudeが1つの応答に複数のツール使用ブロックを入れないときは、他のツール呼び出しのリストを受け取るバッチツールで、関連する操作をまとめさせる（L30）。

#### 質問4：RAGの検索精度を上げる手段（BM25の併用、RRF、リランキング、コンテキストリトリーバル）は、それぞれ何を補い、何が代償か。
- **要点**：検索精度を上げる4つの手段の役割と代償
- 回答：BM25 は、セマンティック検索が見逃す正確な用語（「INC-2023-Q4-011」）を拾う（L39）。RRF は、スコアの仕組みが違う複数のインデックスの結果を、順位からまとめる（L40）。リランキングは、マージした結果をClaudeに並べ替えさせる（L41）。コンテキストリトリーバルは、チャンクが失ったドキュメントの文脈を、インデックスに入れる前に足す（L42）。
- 解説：リランキングの代償は、レイテンシの増加と各検索での新たなLLM API呼び出しのコスト。ドキュメントIDだけを返させて待ち時間を減らす（L41）。コンテキストリトリーバルは追加のAPI呼び出しで処理時間とコストが増えるが、文脈が重要な複雑なドキュメントでは検索精度を大幅に向上させる（L42）。

#### 質問5：拡張思考とプロンプトキャッシュを、このコースのモデルで使うときの数値の条件は何か。
- **要点**：拡張思考とプロンプトキャッシュの数値の条件
- 回答：思考の予算（`thinking_budget`）の最小値は1024トークンで、`max_tokens` は予算を上回る必要がある。コースのコードは `params["max_tokens"] = thinking_budget + 3000` とする（L43）。キャッシュは、ブレークポイントより前の合計が Claude Haiku 4.5 で少なくとも4,096トークン要り、ブレークポイントは合計で最大4つ、有効期間は5分間（L46・L47）。
- 解説：予算1024・`max_tokens` 4000なら、思考に最大1024、応答に最大2976トークン（L43）。キャッシュの最小に満たないとエラーなしでキャッシュされず、`cache_creation_input_tokens` と `cache_read_input_tokens` が両方0になる（L47）。

-----
[toTop](#totoppage)
## テーマ：APIへのアクセスとプロンプト評価
### 背景
- L01〜L09 は、Vertex経由でClaudeにリクエストを送る基本を積み上げる。L10〜L15 は、プロンプトを数値で測る評価の仕組みを作る。
- このコースに固有なのは、Vertexを通るリクエストの流れと Google Cloud Credentials（L01）、Model Garden と gcloud CLI のセットアップ（L02）、`anthropic[vertex]` と `AnthropicVertex` とモデルIDの形（L03）。プリフィルとストップシーケンスは独立のレッスン（L08）で扱う。

### キー概念
- 安全な仲介役：サーバーがアプリとVertexの間に立ち、秘密の認証情報をクライアントに出さない（L01）。
- Model Garden：Vertex AIでAnthropicのモデルを探し、必要なら「Enable」で有効にする場所（L02）。
- デフォルトの認証情報：`gcloud auth application-default login` で設定し、Anthropic SDK が自動的に使う（L02）。
- `AnthropicVertex`：Vertex AI専用に設計されたクライアント。`region` と `project_id` を渡す（L03）。
- 履歴の手動管理：Claudeは会話履歴を一切保存しない（L04）。
- グレーダー：コード・モデル・人間。モデルグレーダーには理由も求める（L14）。

### 詳細解説
Google Cloud側の準備（L02、原本どおり）。ログインの後、プロジェクトIDとデフォルトの認証情報を設定する。

```
gcloud init
gcloud auth login
```

```
gcloud config set project YOUR_PROJECT_ID
gcloud auth application-default login
```

クライアントの作成（L03、原本どおり）。インストールは `%pip install "anthropic[vertex]<1"`。

```
from anthropic import AnthropicVertex
client = AnthropicVertex(region="global", project_id="your-project-id")
model = "claude-haiku-4-5@20251001"
```

`chat` 関数は、レッスンごとに引数が増える。L08 の版（原本どおり）が、ツール使用の前までの土台になる。

```
def chat(messages, system=None, temperature=1.0, stop_sequences=[]):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature
    }
    if system:
        params["system"] = system
    if stop_sequences:
        params["stop_sequences"] = stop_sequences
    message = client.messages.create(**params)
    return message.content[0].text
```

| レッスン | 手順・事実 | 実務での使い方 |
|---|---|---|
| L01 | 5つのステップ、主要なフィールド4つ（Google Cloud Credentials・Model・Messages・Max Tokens）、Message・Usage・Stop Reason | 認証情報はサーバー側に置く |
| L02 | Model Garden →「Anthropic」を検索 →「Enable」→ gcloud CLI でログインと設定 | 「Enable」が無ければ、すでにアクセス権がある |
| L03 | `AnthropicVertex(region="global", project_id=...)`、`claude-haiku-4-5@20251001`、`max_tokens` は予算のような上限 | プロジェクトIDはプロジェクトセレクターで確かめる |
| L04 | `add_user_message`・`add_assistant_message`・`chat` | 続きの質問でも全履歴を送る |
| L05 | `system=None` は受け付けないので条件付きで入れる | 数学チューターのように役割と振る舞いを決める |
| L06 | 0〜1、低・中・高の用途 | 抽出や事実の回答では低くする |
| L07 | ContentBlockDelta、`stream.text_stream`、`stream.get_final_message()` | WebSockets や Server-Sent Events で画面へ |
| L08・L09 | プリフィル「```json」とストップシーケンス「```」 | 説明なしのJSONを `json.loads` する |
| L10・L11 | 3つの選択肢、5つのステップ、7.66 → 8.7 | 一度試して終わりにしない |
| L12・L13 | `generate_dataset`、`run_prompt`・`run_test_case`・`run_eval` | データセットを `dataset.json` に保存して再利用 |
| L14・L15 | `grade_by_model`、`validate_json`・`validate_python`・`validate_regex`、平均 | 内容と構文を別々に採点してまとめる |

構文の採点とモデルの採点をまとめる部分（L15、原本どおり）：

```
model_grade = grade_by_model(test_case, output)
model_score = model_grade["score"]
syntax_score = grade_syntax(output, test_case)
score = (model_score + syntax_score) / 2
```

### 注意点・限界
- このモデルとパッケージのバージョンは、コース全体を通してそのまま使う。新しいバージョンでは `temperature` やプリフィル済みのアシスタントメッセージなどの設定が拒否される（L03）。
- temperatureは異なる出力を保証するものではなく、確率を変えるだけ（L06）。
- モデルグレーダーは「やや気まぐれ」で、改善の余地がある場合もある（L14）。
- L12・L15 は「このコースのノートブックはここでは」提供・利用できないと原本に書かれている。

### ポイントまとめ
Model Gardenとgcloudで準備し、AnthropicVertexで呼ぶ。履歴は毎回送り、評価で測る。

### 確認の質問
1. Vertex AIでモデルの「Enable」ボタンが表示されないとき、何を意味するか。
2. `AnthropicVertex` に渡す2つの引数と、このコースのモデルIDは何か。
3. 構文の採点が10か0になるのは、どんなときか。

-----
[toTop](#totoppage)
## テーマ：プロンプトエンジニアリングとツール使用
### 背景
- L16〜L20 は、評価のスコアを見ながら、明確さ・具体性・XMLタグ・例でプロンプトを改善する。食事プランの例で 2.3 → 3.92 → 7.86 と上がる。
- L21〜L33 は、日時とリマインダーのツールを1つずつ作り、会話ループに組み込む。このコースだけのレッスンとして、バッチツール（L30）と `tool_choice` による構造化データ（L31）がある。ツール使用のコードに Vertex 固有の書き方は出てこない。

### キー概念
- 明確さと直接性：最初の1行で、行動動詞を使ってタスクを述べる（L17）。
- 品質ガイドラインとプロセスステップ：出力の性質のリストと、従う手順（L18）。
- ツール使用ブロックとツール結果ブロック：Claudeの要求と、あなたのコードの返答。`tool_use_id` で対応させる（L25・L26）。
- `stop_reason`：`"tool_use"` のあいだループを続ける（L28）。
- バッチツール：他のツール呼び出しのリストを受け取る特別なツール。本質的に回避策（L30）。
- `tool_choice`：ツールの使用を強制する。構造化データの抽出では通常 `{"type": "tool", "name": ...}`（L31）。

### 詳細解説
L27 で `chat` は `tools` を受け取り、完全なメッセージを返すように変わる（原本どおり）。

```
def chat(messages, system=None, temperature=1.0, stop_sequences=[], tools=None):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature,
        "stop_sequences": stop_sequences,
    }
    
    if tools:
        params["tools"] = tools
        
    if system:
        params["system"] = system
        
    message = client.messages.create(**params)
    return message
```

会話ループ（L28、原本どおり）。`run_tools` がツール使用ブロックごとにツール結果ブロックを作る。

```
def run_conversation(messages):
    while True:
        response = chat(messages, tools=[get_current_datetime_schema])
        add_assistant_message(messages, response)
        print(text_from_message(response))
        
        if response.stop_reason != "tool_use":
            break
            
        tool_results = run_tools(response)
        add_user_message(messages, tool_results)
    
    return messages
```

バッチツールの処理（L30、原本どおり）。`run_tool` に `batch_tool` の分岐を足し、`run_batch` が各呼び出しを `run_tool` に通す。

```
def run_batch(invocations=[]):
    batch_output = []
    
    for invocation in invocations:
        name = invocation["name"]
        args = invocation["arguments"]
        
        tool_output = run_tool(name, args)
        
        batch_output.append({
            "tool_name": name,
            "output": tool_output
        })
    
    return batch_output
```

| レッスン | 手順・事実 | 実務での使い方 |
|---|---|---|
| L16 | 5つのステップ、同時実行数は1〜3件から、最初は2.3点 | 一度に1つずつ変えて評価する |
| L17・L18 | 2.32 → 3.92 → 7.86、ガイドライン6項目 | 冒頭の1行と品質のリストから直す |
| L19・L20 | `<athlete_information>`、`<sample_input>`・`<ideal_output>` | 最高スコアの出力を例にして理由を添える |
| L23・L24 | わかりやすい名前・入力の検証・エラーメッセージ、name・description・input_schema | スキーマはClaudeに書かせてよい |
| L25・L26 | タイプで探す、`tool_use_id`・`content`・`is_error` | フォローアップにもツールスキーマを含める |
| L27・L28 | `text_from_message`、`run_conversation`・`run_tools`・`run_tool` | ツールの追加は `run_tool` に分岐を足すだけ |
| L29 | 3つのスキーマ、2050年6月27日 | 複数のツール呼び出しを連鎖させる |
| L30・L31 | `batch_tool`、`tool_choice`、`response.content[0].input` | 確実な構造化データにはツールを強制する |
| L32・L33 | `text_editor_20250728`、`web_search_20250305`・`max_uses`・`allowed_domains` | 組み込みツールの実装の要否を分けて考える |

### 注意点・限界
- ツール使用ブロックは位置ではなくタイプで探す。Claudeは必ずしもその前にテキストを書くわけではない（L26）。ただし L31 のコードは `response.content[0].input` で取り出している（原本どおり）。
- 原本の `run_tools` は、ツール使用ブロックを集め、`tool_result_blocks = []` を用意する所までと、各ブロックの処理（try/except）を別のコードで示す。結果をリストに足して返す行は書かれていない。
- バッチツールは「回避策のように見えるかもしれません（実際そうです）」と原本が書く（L30）。
- テキスト編集ツールのスキーマはモデルによって異なり、実装はあなたが用意する（L32）。

### ポイントまとめ
評価で測って1つずつ直し、ツールはClaudeが要求し、あなたのコードが実行して返す。

### 確認の質問
1. 冒頭の1行を書き直しただけで、スコアはいくつからいくつになったか。
2. 会話ループを止める条件と、ツールが失敗したときに返すものは何か。
3. 構造化データを確実に得るとき、`tool_choice` をどう指定するか。

-----
[toTop](#totoppage)
## テーマ：RAGとClaudeの機能
### 背景
- L34〜L42 は、大きな文書から質問に関係するチャンクだけを探してプロンプトに入れる RAG を、チャンク分割 → 埋め込み → ベクトル検索 → BM25 → RRF → リランキング → コンテキストリトリーバルの順に組み立てる。
- L43〜L48 は、拡張思考・画像・引用・プロンプトキャッシュ。
- このコースに固有なのは、埋め込みを Vertex AI の `text-embedding-005` と Google GenAI SDK で作る所（L36）。思考の `max_tokens` の足し分（+3000）、画像の枚数（最大100枚、base64のみ）、キャッシュの有効期間（5分間）も、原本の数字どおりに読む。

### キー概念
- テキスト埋め込み：テキストの意味を数値で表したもの。各数字は-1から+1（L36）。
- コサイン類似度とコサイン距離：類似度は1.0が非常に類似、距離は `1 - コサイン類似度` で0.0が非常に類似（L37）。
- BM25：希少な用語ほど重要とするレキシカル検索（L39）。
- Reciprocal Rank Fusion（RRF）：ランク位置から結果をマージする（L40）。
- 思考ブロックと署名：`thinking` ブロックには暗号署名があり、改変すると検証が失敗する（L43）。
- キャッシュブレークポイント：`"cache_control": {"type": "ephemeral"}` を置いた所までがキャッシュされる（L47）。

### 詳細解説
埋め込みの呼び出し（L36、原本どおり）。インストールは `pip install google-genai`。

```
from google import genai
client = genai.Client(
    project="YOUR_PROJECT_ID", 
    location="global", 
    vertexai=True
)
def generate_embedding(text):
    response = client.models.embed_content(
        model="text-embedding-005", 
        contents=text
    )
    
    if not response.embeddings:
        return []
    
    return [e.values for e in response.embeddings]
```

拡張思考の設定（L43、原本どおり）。`chat` に `thinking=False`、`thinking_budget=1024` の2つの引数を足し、有効のときに次を入れる。

```
if thinking:
    params["max_tokens"] = thinking_budget + 3000
    params["thinking"] = {
        "type": "enabled",
        "budget_tokens": thinking_budget
    }
```

| レッスン | 手順・事実 | 実務での使い方 |
|---|---|---|
| L34・L35 | サイズ・構造・セマンティックの3つと文ベース。選び方4項目 | 不明な形式なら文字ベースから |
| L36 | `text-embedding-005`、`genai.Client(..., vertexai=True)`、`embed_content` | 埋め込みはClaudeでなく専用モデルで作る |
| L37・L38 | 正規化、0.983と0.398、距離0.71と0.72 | 埋め込みと元のテキストの両方を保存する |
| L39・L40 | 「INC-2023-Q4-011」、`Retriever`、k は通常60（例では1） | 2つの検索をRRFでまとめる |
| L41・L42 | ドキュメントIDで返させる、`num_start_chunks = 2`・`num_prev_chunks = 2` | 精度が要るときだけ代償を払う |
| L43 | 最小1024、`thinking_budget + 3000`、トリガー文字列 | まず思考なしで評価する |
| L44 | 最大100枚、10MB、8000px・2000px、base64のみ | ガイドライン・例・ステップ分解で精度を上げる |
| L45 | `"citations": { "enabled": True }`、`CitationCharLocation` | 根拠を示せる回答にする |
| L46〜L48 | 5分間、最大4つ、4,096トークン、`cache_creation_input_tokens`・`cache_read_input_tokens` | 安定したツールとシステムプロンプトに置く |

### 注意点・限界
- Vertex AIの埋め込みの関数は、埋め込みが無ければ空のリストを返し、あれば `e.values` のリストを返す（L36）。
- RRFの式の k は「通常は60」だが、例の計算では1を使う（L40）。
- 思考の予算1024・`max_tokens` 4000なら、思考に最大1024、応答に最大2976トークン。原本は「もっと大きな余裕を持たせること」を勧める（L43）。
- 画像は単純なプロンプトでは精度が低いことがしばしばある（12個のビー玉に13個と返すことがある）（L44）。
- キャッシュの最小に満たないとエラーなしでキャッシュされない（L47）。1文字の変更でも無効（L48）。

### ポイントまとめ
埋め込みはVertex AIのtext-embedding-005で作り、検索を重ねて精度を上げる。

### 確認の質問
1. Vertex AIで埋め込みを作るとき、インストールするパッケージとモデル名は何か。
2. 思考の予算が1024のとき、コースのコードで `max_tokens` はいくつになるか。
3. プロンプトキャッシュの有効期間と、Claude Haiku 4.5 の最小トークン数は。

-----
[toTop](#totoppage)
## テーマ：Model Context Protocol
### 背景
- L49〜L58 は、ドキュメントを扱うCLIチャットボットで、MCPサーバー（ツール・リソース・プロンプト）とMCPクライアントの両方を作る。
- L59 はこのコースだけのレッスンで、3つのプリミティブを「誰が制御するか」で振り返る。
- このモジュールのプロジェクトは、`.env` に Anthropic APIキーを書く手順のまま（L51）。Vertex AIの認証に書き換える手順は原本に無い。

### キー概念
- MCPサーバー：外部サービスを包むラッパーで、ツールの定義と実行の負担をあなたのサーバーから移す（L49）。
- トランスポート非依存：最も一般的なのは同じマシン上の標準入出力（L50）。
- `FastMCP` と `@mcp.tool`：型ヒントと `Field` から、JSONスキーマを書かずにツールを定義する（L52）。
- 直接リソースとテンプレートリソース：`docs://documents` と `docs://documents/{doc_id}`（L55）。
- MCPのプロンプト：サーバーの作者が設計・テストした、そのまま送れるメッセージのリスト（L57）。

### 詳細解説
ツールの定義（L52、原本どおり）。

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

クライアントのツール一覧（L54、原本どおり）。

```
async def list_tools(self) -> list[types.Tool]:
    result = await self.session().list_tools()
    return result.tools
```

リソースの定義（L55、原本どおり）。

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

| レッスン | 手順・事実 | 実務での使い方 |
|---|---|---|
| L49・L50 | ListToolsRequest／ListToolsResult、CallToolRequest／CallToolResult | ツールを自作するかMCPサーバーを使うかを決める |
| L51 | `cli_project.zip`、`uv run main.py`／`python main.py`、「what's 1+1?」 | 実際は通常どちらか一方を作る |
| L52 | `"mcp[cli]<2"`、`read_doc_contents`・`edit_document` | バージョン2では `FastMCP` が `MCPServer` |
| L53 | `mcp dev mcp_server.py`、ポート6277、Node.js 22.19以降 | アプリにつながずにツールを試す |
| L54 | MCP Client と Client Session、`list_tools`・`call_tool` | `uv run mcp_client.py` で確かめる |
| L55・L56 | `@mcp.resource`、`read_resource`、「@report.pdf」 | ツール呼び出しなしで内容をプロンプトに入れる |
| L57・L58 | `format_document`、`get_prompt`、スペースキー | テスト済みのプロンプトをスラッシュで呼ぶ |
| L59 | ツール＝Claude、リソース＝アプリ、プロンプト＝ユーザー | どれで実装するかの判断の目安にする |

### 注意点・限界
- MCP Python SDK のバージョン2では `FastMCP` のインポートが失敗する（L52）。
- インスペクターの画像と動画はバージョン1。`mcp dev` は現在バージョン2を起動し、「Run Tool」は「Execute Tool」（L53）。
- CLIでドキュメントを選ぶ前にEnterを押すと、アプリがクラッシュする（L58）。
- URI内のパラメータ名は、関数のパラメータ名と正確に一致させる（L55）。

### ポイントまとめ
MCPはツールの作成と保守をサーバーへ移す。ツールはClaude、リソースはアプリ、プロンプトはユーザー。

### 確認の質問
1. MCPとツール使用はどう違うか。
2. 直接リソースとテンプレートリソースのURIの例は何か。
3. ツール・リソース・プロンプトは、それぞれ誰が制御するか。

-----
[toTop](#totoppage)
## テーマ：エージェントとワークフロー
### 背景
- 1回のリクエストでは完結できないタスクを、ワークフロー（あらかじめ決めた一連の呼び出し）かエージェント（目標とツールを与えて方法をClaudeに考えさせる）で処理する。
- このモジュールにはコードブロックが無く、パターンと判断の基準を学ぶ。Vertex 固有の記述も無い。

### キー概念
- 評価者・最適化者：プロデューサー・グレーダー・フィードバックループ・受理（L60）。
- 並列化：分割・実行・集約。サブタスクは同一でなくてよい（L61）。
- チェーン化：小さく連続したサブタスクに分け、制約違反は修正だけのリクエストで直す（L62）。
- ルーティング：分類してから、正確に1つの専用パイプラインへ（L63）。
- 適度に抽象的なツール：Claude Code の bash・glob・grep・read・write・edit・webfetch（L64）。
- 環境検査：行動の結果を観察し、成否を確かめる（L65）。

### 詳細解説
| レッスン | 手順・事実 | 実務での使い方 |
|---|---|---|
| L60 | 「Image to CAD」：画像の説明 → CadQuery でモデリング → レンダリング → 比較して採点 | 流れを思い描けるならワークフロー |
| L61 | 材料タイプ（金属、ポリマー、セラミック、複合材、エラストマー、木材）ごとの専門化されたプロンプト | 独立したサブ問題に分ける |
| L62 | トレンドトピック → 選定 → リサーチ → スクリプト → 動画 → 投稿 | すべての制約を守らないときは2段階に |
| L63 | 6つのカテゴリー、ルーターは通常Claude | 意味のある3〜10個のカテゴリーを定義できるとき |
| L64 | `get_current_datetime`・`add_duration_to_datetime`・`set_reminder` の組み合わせ | 汎用的で、組み合わせて意味のある作業ができるツール |
| L65 | スクリーンショット、変更前に読む、whisper.cpp・FFmpeg・ファイルサイズと形式の確認 | すべての行動に検証を伴わせる |
| L66 | ワークフローの利点3・欠点2、エージェントの利点3・欠点2 | 可能な限りワークフロー |

チェーン化の2番目のリクエストに使う修正プロンプト（L62）は、原本では英語のまま `Revise the article provided below.` で始まり、AIであることの記述の削除、絵文字の削除、痛々しい書き方の置き換えの3ステップを指示する。

### 注意点・限界
- ワークフローは自動的には実装されない。コードは自分で書く（L60）。
- エージェントはタスク完了の成功率がワークフローより低く、どんなステップを実行するかわからないことが多いため、計測・テスト・評価がより困難（L66）。
- L66 の利点・欠点の箇条には見出しが無く、図の説明と内容から読んだ整理。

### ポイントまとめ
手順が分かるならワークフロー、分からないならエージェント。可能な限りワークフローを選ぶ。

### 確認の質問
1. ワークフローとエージェントを選ぶ基準は何か。
2. 長いプロンプトの制約を守らないとき、チェーン化ではどうするか。
3. エージェントが行動の成否を知るために、何をさせるか。

-----
[toTop](#totoppage)
## 活用案
### 案1：Google Cloud上で社内ツールを作る開発者の視点
社内の問い合わせ対応ツールをGoogle Cloud上に作るなら、最初にVertex AIのModel Gardenで「Anthropic」を検索してモデルを開き、必要なら「Enable」を押す。次に `gcloud auth login` と `gcloud auth application-default login` で認証し、`anthropic[vertex]` の `AnthropicVertex` で1往復を通す。会話はメッセージのリストを自分で持ち、毎回全部を送る。役割はシステムプロンプトに書き、画面にはストリーミングの `stream.text_stream` を流す。【補足】社内の規程集をシステムプロンプトに入れるなら、`cache_control` を置くと、4,096トークン以上のときにキャッシュが効く。（337字）

### 案2：社内文書の検索つき回答を作る担当の視点
社内のレポートに質問させるなら、まず `chunk_by_section` などでチャンクに分け、Vertex AIの `text-embedding-005` で埋め込みを作る。埋め込みはClaudeでは作れないので、`google-genai` の `genai.Client(..., vertexai=True)` を使う。製品コードや案件番号のような語はセマンティック検索で取りこぼすことがあるため、BM25を並べてRRFで順位をまとめる。順序の誤りが目立てばリランキングを、チャンクが文脈を失っていればコンテキストリトリーバルを足す。どちらもAPI呼び出しが増えるので、評価で効果を確かめてから採る。（287字）

### 案3：エージェントを任せる範囲を決める立場の視点
新しい自動化を作るとき、まず手順を思い描けるかを問う。描けるならワークフロー（並列化、チェーン化、ルーティング）で組み、評価とテストをしやすくする。描けないときだけエージェントにし、渡すツールは過度に専門化せず、bash や read のような適度に抽象的なものにする。エージェントには、行動のたびに結果を確かめる環境検査をシステムプロンプトで指示する。原本の結論どおり、ユーザーが求めるのは「100%動作する製品」なので、可能な限りワークフローを選ぶ。（224字）

-----
[toTop](#totoppage)
