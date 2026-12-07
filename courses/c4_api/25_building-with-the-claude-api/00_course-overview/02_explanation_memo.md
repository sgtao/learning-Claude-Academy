###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 解説メモ：Claude APIで構築する（レッスン原本の連結）
- `title`: Claude APIで構築する（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/building-with-the-claude-api

-----
[toTop](#totoppage)
## 解説
### 1. 要約
Claude APIでアプリを作る67レッスン。APIキーは自分のサーバーに置き、クライアントから直接APIを呼ばない。リクエストには model・max_tokens・messages を渡し、会話履歴は保存されないため毎回全履歴を送る。システムプロンプト・Temperature・ストリーミング・プリフィルとストップシーケンスで出力を形作る。プロンプトはデータセットとグレーダーで評価し、明確さ・具体性・XMLタグ・例で改善する。ツール使用では、Claudeが tool_use で要求し、自分のコードが実行して tool_result を返す。大きな文書はRAGで扱い、拡張思考・画像・PDF・引用・キャッシュ・コード実行も使う。MCPはツールの作成と保守をMCPサーバーへ移す。手順が分かるならワークフロー、分からないならエージェントを選び、可能な限りワークフローを優先する。

### 2. 例え話
【補足】レストランに例える（原本に無い例え）。
- お客さん（Webアプリやモバイルアプリ）は、注文を店員（あなたのサーバー）に渡す。厨房（Anthropic API と Claude）への通用口の鍵（APIキー）は店員だけが持ち、お客さんには渡さない。クライアント側のコードから直接APIを呼ばないという、L01 の指示に当たる。
- 料理人（Claude）は、前の注文を覚えていない。店員は毎回、これまでのやり取りを全部書いた伝票（messages の全履歴）を渡す。
- 料理人は、手元に無い食材が要るとき「この食材を取ってきて」と頼むだけで、自分では倉庫に行かない。倉庫に行って取ってくる（関数を実行する）のは店員で、取ってきた物（tool_result）を料理人に渡す。Claudeがツールを要求し、あなたのサーバーがコードを実行するという、L20 の流れに当たる。
- 分厚いレシピ集を全部渡す代わりに、注文に関係するページだけを切り出して渡すのが RAG に当たる。
- 倉庫から食材を届ける業者が、自前でそろえた品ぞろえごと来てくれるのが MCP サーバーに当たる。店が品目ごとに仕入れ先と手順を作らなくてよい。

### 3. セクション別の解説
#### モジュールの一覧と、各モジュールで学ぶこと
カタログのモジュール名と、原本のレッスン番号（`## Lnn`）の対応。カタログのレッスン番号は、クイズを数えるため、原本の番号とずれる。クイズ・バッジは原本に本文が無い。

| モジュール | 原本のレッスン | 学ぶこと |
|---|---|---|
| APIでのClaudeへのアクセス | L01〜L08（ほかにクイズ：本文なし） | リクエストのライフサイクル、APIキー、リクエストの送信、マルチターン会話、システムプロンプト、Temperature、ストリーミング、構造化データ |
| プロンプト評価 | L09〜L14（ほかにクイズ：本文なし） | 評価の必要性、評価ワークフローの5つのステップ、データセットの生成、評価パイプライン、モデルベースとコードベースの採点 |
| プロンプトエンジニアリングの手法 | L15〜L19（ほかにクイズ：本文なし） | 改善の5つのステップ、明確かつ直接的、具体的な指示、XMLタグ、例（one-shot／multi-shot） |
| Claudeでのツール使用 | L20〜L31（ほかにクイズ：本文なし） | ツール関数とスキーマ、メッセージブロック、ツール結果、複数ターンと複数ツール、細粒度ツール呼び出し、テキスト編集ツール、ウェブ検索ツール |
| RAGとエージェント型検索 | L32〜L38 | RAGの考え方、チャンキング、テキスト埋め込み、コサイン類似度、BM25、相互順位融合（RRF） |
| Claudeの機能 | L39〜L46（ほかにクイズ：本文なし） | 拡張思考、画像、PDF、引用、プロンプトキャッシュ、コード実行とFiles API |
| Model Context Protocol | L47〜L56（ほかにクイズ：本文なし） | MCPクライアントとサーバー、ツール・リソース・プロンプトの定義、サーバーインスペクター、クライアントの実装 |
| Anthropicのアプリ - Claude Codeとコンピューター操作 | L57〜L60 | Claude Code とコンピューター操作の紹介、Claude Code のセットアップと実践、MCPサーバーの追加 |
| エージェントとワークフロー | L61〜L67（ほかにクイズ：本文なし） | 評価者・最適化者、並列化、連鎖、ルーティング、エージェントとツール、環境の検査、使い分け |
| 最終評価 | 本文なし | 本文なし |

- モジュール名「RAGとエージェント型検索」の「エージェント型検索」という語は、原本の本文には出てこない（中身はチャンク化・埋め込み・BM25・RRF）。
- 「コンピューター操作」は L57 の紹介と L66 の例だけで、使う手順のレッスンは無い。

#### 呼び方の対応
原本の中で、同じものが複数の表記で書かれている。

| 指すもの | 原本の表記 |
|---|---|
| アシスタントメッセージを先に書いておく手法 | プリフィル（L08 など）／アシスタントメッセージの事前入力（L03） |
| Claudeがツールを要求するブロック | ToolUse Block・ツール使用ブロック・タイプ「tool_use」 |
| ツールの結果を返すブロック | tool_result ブロック・ツール結果ブロック |
| 応答を止める文字列 | ストップシーケンス（L08）／停止シーケンス（L01） |
| 終了理由 | Stop Reason（L01）／`stop_reason`（L27） |
| 評価 | プロンプト評価・Eval（L12 の見出し） |
| 文ごとに分けるチャンキング | 文単位（L33 の本文）／文ベース（L33 の選び方） |
| 応答の前に考えさせる機能 | 拡張思考／思考モード（L39） |
| サーバーをテストする道具 | サーバーインスペクター・Inspector |
| クライアント側の部品 | MCPクライアント（L47・L48 の説明）／MCP Client（L52 で作るカスタムクラス） |

#### 1. L01 APIへのアクセス（accessing-the-api）（見出しの節）
- やり取りは「サーバーへのリクエスト → Anthropic APIへのリクエスト → モデルによる処理 → サーバーへのレスポンス → クライアントへのレスポンス」の5つのフェーズに従う。
- クライアント側のコードから直接APIを呼ぶと秘密のAPIキーが露出するため、自分のサーバーがキーを保管して通信する。公式SDKは Python、TypeScript、JavaScript、Go、Ruby。
- 必須の4項目は API Key・Model・Messages・Max Tokens。モデル内部はトークン化・埋め込み・文脈化・生成。停止は最大トークン数・自然な終了・停止シーケンスの3つ。レスポンスは Message・Usage・Stop Reason。
- **根拠**：「L01 APIへのアクセス（accessing-the-api）」の節「クライアント側のコードからAnthropic APIに直接リクエストを送ることは絶対に避けるべきです」

#### 2. L02 APIキーを取得する（getting-an-api-key）（見出しの節）
- APIの利用料金はClaudeプランとは別に請求される。Max、Ultra、Teamプランには月次APIクレジットが含まれる。
- 手順：Claude Console にサインイン → Billing でクレジットを追加 → APIキーページで **Create key**（実行場所は **Somewhere else**）→ Name「Anthropic Course」、Expires は例として30日、Scope は Default workspace。
- Consoleは完全なキーを一度しか表示しない。
- **根拠**：「L02 APIキーを取得する（getting-an-api-key）」の節「すべての項目が表示されるとは限りません」

#### 3. L03 リクエストを送信する（making-a-request）（見出しの節）
- `%pip install "anthropic<1" python-dotenv`、`.env` に `ANTHROPIC_API_KEY`、`.env` は `.gitignore` に入れる。モデルは `claude-haiku-4-5`。
- このモデルとパッケージのバージョンをコース全体で使い続ける。新しいバージョンでは `temperature` やアシスタントメッセージの事前入力が拒否される。
- `max_tokens` は応答の長さの安全上の上限で、目標値ではない。生成テキストは `message.content[0].text`。
- **根拠**：「L03 リクエストを送信する（making-a-request）」の節「このモデルとパッケージのバージョンは、コース全体を通して使い続けてください」

#### 4. L04 マルチターン会話（multi-turn-conversations）（見出しの節）
- Claudeは会話履歴を一切保存せず、各リクエストは独立している。
- メッセージのリストをコード内で管理し、毎回全履歴を送る。ヘルパー関数 `add_user_message`・`add_assistant_message`・`chat` を作る。
- **根拠**：「L04 マルチターン会話（multi-turn-conversations）」の節「Claudeは会話履歴を一切保存しない」

#### 5. L05 システムプロンプト（system-prompts）（見出しの節）
- システムプロンプトは、トーン・スタイル・アプローチを形作る。例は数学チューター（すぐに答えを出さず、ヒントから導く）。
- `system=system_prompt` で渡す。APIは `system=None` を受け付けないため、chat 関数では渡されたときだけ `params["system"]` に入れる。
- **根拠**：「L05 システムプロンプト（system-prompts）」の節「ClaudeのAPIは`system=None`を受け付けないため」

#### 6. L06 Temperature（temperature）（見出しの節）
- Temperatureは0から1の間の値で、応答の予測しやすさと創造性を制御する。0.0では最も確率の高いトークンが100%になる。
- タスクごとの範囲（本文の箇条書きに見出しは無く、低・中・高は図の説明と並び順による整理）：低＝事実に基づく応答・コーディング支援・データ抽出・コンテンツのモデレーション。中＝要約・教育コンテンツ・問題解決・制約付きの創作。高＝ブレインストーミング・創作・マーケティングコンテンツ・ジョークの生成。
- 異なる出力を保証するものではなく、確率を変えるだけ。
- **根拠**：「L06 Temperature（temperature）」の節「Temperatureは異なる出力を保証するものではなく」

#### 7. L07 レスポンスのストリーミング（response-streaming）（見出しの節）
- 生成に10〜30秒かかることがあるため、`stream=True` でイベントを順に受け取る。イベントは MessageStart・ContentBlockStart・ContentBlockDelta・ContentBlockStop・MessageDelta・MessageStop。表示するテキストは ContentBlockDelta。
- SDKの `client.messages.stream()` と `stream.text_stream` でテキストだけを取り出し、`stream.get_final_message()` で保存用の完全なメッセージを得る。
- **根拠**：「L07 レスポンスのストリーミング（response-streaming）」の節「レスポンスの生成には10〜30秒かかることがあり」

#### 8. L08 構造化データ（structured-data）（見出しの節）
- 説明文なしの生データ（JSONなど）だけが欲しいときは、アシスタントメッセージのプリフィルとストップシーケンスを組み合わせる。
- 例：プリフィル `` ```json ``、`stop_sequences` に `` ``` ``。結果は `json.loads(text.strip())` で読む。
- Claudeが自然に使う囲みの形を見極め、それをプリフィルとストップシーケンスに使う。
- **根拠**：「L08 構造化データ（structured-data）」の節「アシスタントメッセージのプリフィルとストップシーケンスを組み合わせることで、まさに求めているコンテンツだけを得ることができます」

#### 9. L09 プロンプト評価（prompt-evaluation）（見出しの節）
- 信頼性の高いAIアプリには、プロンプトエンジニアリング（より良く書く）とプロンプト評価（どれだけ機能するかを測る）の2つが要る。
- 下書きの後の3つの選択肢：一度テストして十分とする／数回テストしてコーナーケースを1〜2個調整する／評価パイプラインでスコアを出して反復する。1と2は一般的な罠。
- **根拠**：「L09 プロンプト評価（prompt-evaluation）」の節「すべてのエンジニアが陥りがちな一般的な罠です」

#### 10. L10 一般的な評価ワークフロー（a-typical-eval-workflow）（見出しの節）
- 5つのステップ：プロンプトの下書き → 評価データセットの作成 → 各質問をテンプレートと統合してClaudeに送る → グレーダーで採点 → プロンプトを変更して繰り返す。
- グレーダーは通常1から10で採点。例：10・4・9 で平均 7.66。改善版（Answer the question with ample detail）で平均 8.7 が得られ、追加の指示が役立ったことを示しているかもしれない。
- **根拠**：「L10 一般的な評価ワークフロー（a-typical-eval-workflow）」の節「5つの主要なステップに従います」

#### 11. L11 テストデータセットの生成（generating-test-datasets）（見出しの節）
- AWS向けに Python・JSON・正規表現を書かせるプロンプトを評価する。データセットは「task」プロパティを持つJSONオブジェクトの配列。
- テストデータの生成は Haiku のような高速なモデルを使う好機。`generate_dataset()` でプリフィルとストップシーケンスを使い、`dataset.json` に保存する。
- **根拠**：「L11 テストデータセットの生成（generating-test-datasets）」の節「Haikuのような高速なモデルを使う絶好の機会です」

#### 12. L12 Evalの実行（running-the-eval）（見出しの節）
- `run_prompt`（テストケースをテンプレートとマージ）・`run_test_case`（実行と採点）・`run_eval`（全体）の3関数。
- 当面のスコア10はプレースホルダー。結果は output・test_case・score。Haikuでも30秒ほどかかることがある。
- **根拠**：「L12 Evalの実行（running-the-eval）」の節「このパイプラインは、ほとんどのAI評価システムの基盤を表しています」

#### 13. L13 モデルベースの採点（model-based-grading）（見出しの節）
- グレーダーはコード・モデル・人間の3種類。コード生成の基準は「形式」「有効な構文」「タスクへの追従」で、前の2つはコード、タスクへの追従はモデルが向く。
- `grade_by_model` は strengths・weaknesses・reasoning・score をJSONで返させる。理由を求めないと6前後の中間的なスコアに寄る傾向がある。
- **根拠**：「L13 モデルベースの採点（model-based-grading）」の節「6前後の中間的なスコアをデフォルトで出す傾向があります」

#### 14. L14 コードベースの採点（code-based-grading）（見出しの節）
- `validate_json`・`validate_python`・`validate_regex` は、パースに成功すれば10、失敗なら0。テストケースに `"format"` を加え、プリフィル `` ```code `` で書かせる。
- 最終スコアは `(model_score + syntax_score) / 2`。重みはユースケースに応じて調整できる。
- **根拠**：「L14 コードベースの採点（code-based-grading）」の節「パースに成功すれば、満点の10を返します」

#### 15. L15 プロンプトエンジニアリング（prompt-engineering）（見出しの節）
- 5つのステップ：目標を設定する → 初期プロンプトを書く → 評価する → 手法を適用する → 再評価する（最後の2つを繰り返す）。
- 例はアスリートの1日分の食事プラン。`PromptEvaluator(max_concurrent_tasks=5)`、レート制限エラーを避けるため並行数は3などの低い値から始める。開発中のテストケースは2〜3個。
- 最初のスコア（10点中2.3点）は典型的。一度に1つの変更を行う。
- **根拠**：「L15 プロンプトエンジニアリング（prompt-engineering）」の節「10点中2.3点は、最初の試みとしては典型的なものです」

#### 16. L16 明確かつ直接的であること（being-clear-and-direct）（見出しの節）
- 最初の一行が最も重要。質問ではなく指示を使い、「書いてください」「作成してください」などの動作動詞から始める。
- 食事プランの冒頭を書き直しただけで、スコアは2.32から3.92になった。
- **根拠**：「L16 明確かつ直接的であること（being-clear-and-direct）」の節「プロンプトの最初の一行は、リクエスト全体の中で最も重要な部分です」

#### 17. L17 具体的に指示する（being-specific）（見出しの節）
- 2つのアプローチ：出力が持つべき性質のリスト（品質ガイドライン）と、従うべき具体的な手順。専門的な用途では組み合わせることがよくある。
- ガイドライン6項目を加え、スコアは3.92から7.86。ほぼすべてのプロンプトに品質ガイドラインを入れ、手順は複雑な問題などで足す。
- **根拠**：「L17 具体的に指示する（being-specific）」の節「ほぼすべてのプロンプトに品質ガイドラインを含めるべきです」

#### 18. L18 XMLタグで構造化する（structure-with-xml-tags）（見出しの節）
- 大量のコンテンツでは、XMLタグで指示とデータの境界を示す。正式なタグでなくてよく、`<sales_records>` は `<data>` より良い。
- 例：`<athlete_information>` で選手情報を囲む。シンプルなプロンプトでは劇的な改善が見られないかもしれない。
- **根拠**：「L18 XMLタグで構造化する（structure-with-xml-tags）」の節「正式なXMLタグを使う必要はありません」

#### 19. L19 例を示す（providing-examples）（見出しの節）
- one-shot（単一の例）と multi-shot（複数の例）。例は `<sample_input>`・`<ideal_output>` などのタグで囲む。
- 例は、評価で最も高得点（10点など）の入力と出力のペアから選び、なぜ理想的かを説明する。皮肉を含むツイートの感情分析が例。
- **根拠**：「L19 例を示す（providing-examples）」の節「プロンプトに例を含めることは、最も効果的なプロンプトエンジニアリング手法の1つです」

#### 20. L20 ツール使用の紹介（introducing-tool-use）（見出しの節）
- デフォルトのClaudeはトレーニングデータの情報しか知らない。ツール使用は新しい情報を要求して受け取る構造化された方法。
- 流れ：最初のリクエスト → Claudeのツールリクエスト → あなたのサーバーがコードを実行してデータ取得 → 結果を送り返して最終的な応答。
- **根拠**：「L20 ツール使用の紹介（introducing-tool-use）」の節「Claudeが新しい情報を要求して受け取るための構造化された方法」

#### 21. L21 プロジェクト概要（project-overview）（見出しの節）
- 目標は将来の日付のリマインダー。問題は時間認識の限界・日付計算・リマインダー機能の欠如。
- 3つのツール：現在の日時を取得／日時に期間を加算／リマインダーを設定。制約はプロンプトで回避せず、ツールで能力を拡張する。
- **根拠**：「L21 プロジェクト概要（project-overview）」の節「ツールを通じてその能力を拡張する」

#### 22. L22 ツール関数（tool-functions）（見出しの節）
- ツール関数は、Claudeが追加のデータを要るときに呼び出せるPython関数。わかりやすい名前・入力の検証・意味のあるエラーメッセージ。
- 例 `get_current_datetime(date_format="%Y-%m-%d %H:%M:%S")`。空のフォーマットには ValueError。
- **根拠**：「L22 ツール関数（tool-functions）」の節「意味のあるエラーメッセージを提供する」

#### 23. L23 ツールスキーマ（tool-schemas）（見出しの節）
- スキーマは name・description・input_schema の3つ。description は3〜4文を目安に、いつ使うか・何を返すか・各引数を書く。
- Claude自身にスキーマを作らせてよい。命名は `function_name` と `function_name_schema`。`ToolParam` の型付けは厳密には不要。
- **根拠**：「L23 ツールスキーマ（tool-schemas）」の節「長年にわたって広く使われてきたデータ検証の仕様です」

#### 24. L24 メッセージブロックの処理（handling-message-blocks）（見出しの節）
- `tools` パラメータにスキーマのリストを渡す。応答は通常 Text Block と ToolUse Block のマルチブロック。
- ToolUse ブロックは ID・関数名・入力（辞書）・タイプ「tool_use」を持つ。履歴には `response.content` を丸ごと入れる。
- **根拠**：「L24 メッセージブロックの処理（handling-message-blocks）」の節「すべてのブロックを含む、コンテンツ構造全体を保持しなければなりません」

#### 25. L25 ツール結果を送信する（sending-tool-results）（見出しの節）
- ToolUse ブロックは位置ではなくタイプで探す。入力は `**tool_use.input` で関数に渡す。
- tool_result ブロックはユーザーメッセージに入れ、tool_use_id・content・is_error を持つ。フォローアップにもツールスキーマを含める。
- **根拠**：「L25 ツール結果を送信する（sending-tool-results）」の節「ブロックはその位置ではなく、タイプで見つけてください」

#### 26. L26 Multi-turn conversations with tools（multi-turn-conversations-with-tools）（見出しの節）
- 「今日から103日後」のように、ツールを続けて使う必要がある。Claudeがツールのリクエストを止めるまで続く会話ループ。
- `add_user_message` を文字列・ブロックのリスト・Message に対応させ、`chat(messages, system=None, temperature=1.0, stop_sequences=[], tools=None)` が tools を受け取り完全な message を返すように直し、`text_from_message` でテキストブロックを結合する。L03〜L05 の chat（`message.content[0].text` を返す）からの変更で、コードは「プロンプトエンジニアリングとツール使用」のテーマにある。
- **根拠**：「L26 Multi-turn conversations with tools（multi-turn-conversations-with-tools）」の節「Claudeがツールのリクエストを停止するまで継続する会話ループが必要です」

#### 27. L27 複数ターンの実装（implementing-multiple-turns）（見出しの節）
- `stop_reason` が `"tool_use"` のあいだ `run_conversation` のループを続ける。
- `run_tools` が tool_use ブロックを実行し、失敗しても `is_error: True` の結果ブロックを返す。`run_tool` がツール名を実装へ振り分ける。
- **根拠**：「L27 複数ターンの実装（implementing-multiple-turns）」の節「コアの会話ロジックを変更することなく、新しいツールを簡単に追加できます」

#### 28. L28 複数のツールを使う（using-multiple-tools）（見出しの節）
- `add_duration_to_datetime` と `set_reminder` を加え、tools に3つのスキーマ、`run_tool` に elif を足す。
- 演習「2050年1月1日から177日後」で 2050-06-27 のリマインダーを設定する。追加の手順は 実装 → スキーマ → `run_conversation` のリスト → `run_tool`。
- **根拠**：「L28 複数のツールを使う（using-multiple-tools）」の節「2050年6月27日」

#### 29. L29 細粒度ツール呼び出し（fine-grained-tool-calling）（見出しの節）
- ストリーミング中のツール引数は `InputJsonEvent`（partial_json・snapshot）で届く。APIは完全なトップレベルのキーと値のペアを待って検証するため、まとめて表示される。
- `"eager_input_streaming": True` で細粒度にすると、APIサイドのJSON検証が無効になり、無効なJSON（`undefined` など）をコードで扱う必要がある。ほとんどのアプリはデフォルトで十分。
- **根拠**：「L29 細粒度ツール呼び出し（fine-grained-tool-calling）」の節「APIサイドでのJSON検証を無効にする」

#### 30. L30 テキスト編集ツール（the-text-edit-tool）（見出しの節）
- 組み込みツールで、表示・行範囲の表示・置換・新規作成・挿入ができる。スキーマはClaudeに組み込まれ、実装は自分で用意する。
- `claude-3` で始まるモデルは `text_editor_20250124`／`str_replace_editor`、それ以外は `text_editor_20250728`／`str_replace_based_edit_tool`。
- **根拠**：「L30 テキスト編集ツール（the-text-edit-tool）」の節「実際の実装はあなたが提供する必要があります」

#### 31. L31 ウェブ検索ツール（the-web-search-tool）（見出しの節）
- 管理者がClaude Consoleで無効にしていない限り有効。実装は不要で、`type`（`web_search_20250305`）と `name` が必須、`max_uses` は任意。
- 応答はテキスト・ServerToolUseBlock・WebSearchToolResultBlock・WebSearchResultBlock・Citation のブロック。`allowed_domains` で検索先を絞れる。
- **根拠**：「L31 ウェブ検索ツール（the-web-search-tool）」の節「Claudeは検索プロセス全体を自動的に処理します」

#### 32. L32 Retrieval Augmented Generationの紹介（introducing-retrieval-augmented-generation）（見出しの節）
- 全文をプロンプトに入れる方法には、長さの上限・効果の低下・コスト・時間の制限がある。RAGはチャンクに分け、関連する部分だけを入れる。
- 課題は前処理・検索の仕組み・必要な文脈が入らない可能性・チャンク化の判断。
- **根拠**：「L32 Retrieval Augmented Generationの紹介（introducing-retrieval-augmented-generation）」の節「RAGがシンプルさをスケーラビリティと効率性と引き換えにしている」

#### 33. L33 テキストチャンキング戦略（text-chunking-strategies）（見出しの節）
- サイズベース（オーバーラップで欠点を補う）・構造ベース・セマンティックベースの3つと、文単位の中間的アプローチ。
- 選び方：構造ベースはフォーマットを管理できるとき、文ベースはほとんどのテキスト、サイズベースは最も信頼できるフォールバック。唯一の最良の戦略は無い。
- **根拠**：「L33 テキストチャンキング戦略（text-chunking-strategies）」の節「多くの場合本番環境での定番の選択肢となっています」

#### 34. L34 テキスト埋め込み（text-embeddings）（見出しの節）
- テキスト埋め込みは、テキストの意味を数値で表したもの。各数字は-1から+1の範囲で、何を表すかは分からない。
- Anthropicは埋め込みの生成を提供していないため、推奨は VoyageAI（`voyage-3-large`）。
- **根拠**：「L34 テキスト埋め込み（text-embeddings）」の節「推奨されるプロバイダーはVoyageAIです」

#### 35. L35 RAGの全体的な流れ（the-full-rag-flow）（見出しの節）
- 埋め込みは正規化してベクトルデータベースに保存する。質問も同じモデルで埋め込み、コサイン類似度で比べる。
- コサイン類似度は1に近いほど似ている。コサイン距離は `1 - コサイン類似度` で、0に近いほど似ている。
- **根拠**：「L35 RAGの全体的な流れ（the-full-rag-flow）」の節「2つのベクトル間の角度の余弦を測定するものです」

#### 36. L36 RAGフローの実装（implementing-the-rag-flow）（見出しの節）
- 手順：セクションでチャンク化 → 各チャンクの埋め込み → ベクトルストアに追加 → 質問の埋め込み → 検索。
- `VectorIndex` に埋め込みと元のテキストの両方を入れる。`store.search(user_embedding, 2)` は距離を返し、小さいほど似ている。
- **根拠**：「L36 RAGフローの実装（implementing-the-rag-flow）」の節「距離の値が小さいほど類似度が高いことを示す」

#### 37. L37 BM25字句検索（bm25-lexical-search）（見出しの節）
- セマンティック検索は「INC-2023-Q4-011」のような完全一致の語を見逃すことがある。BM25（Best Match 25）は、頻度の低い語ほど重要として扱う。
- 両方を並行して実行し、結果をマージする。
- **根拠**：「L37 BM25字句検索（bm25-lexical-search）」の節「出現頻度の低い用語ほど、重要度スコアが高くなります」

#### 38. L38 マルチインデックスRAGパイプライン（a-multi-index-rag-pipeline）（見出しの節）
- VectorIndex と BM25Index を Retriever で包み、reciprocal rank fusion（相互順位融合）でマージする。
- 式 `RRF_score(d) = Σ(1 / (k + rank_i(d)))`。k は通常60、例では1。例の結果は Section 2（0.833）、Section 6（0.75）、Section 7（0.583）。
- **根拠**：「L38 マルチインデックスRAGパイプライン（a-multi-index-rag-pipeline）」の節「reciprocal rank fusion」

#### 39. L39 拡張思考（extended-thinking）（見出しの節）
- 最終的な応答の前に考える時間を与える機能。利点は推論・精度・透明性、トレードオフはコスト・レイテンシ・処理の複雑化。
- まず思考なしで評価し、プロンプトを最適化しても精度が足りないときに有効化を検討する。`budget_tokens` の最小値は1024、`max_tokens` はそれより大きくする。
- **根拠**：「L39 拡張思考（extended-thinking）」の節「`budget_tokens`の最小値は1024で、`max_tokens`パラメータは`budget_tokens`より大きく」

#### 40. L40 画像サポート（image-support）（見出しの節）
- 制限：最大600枚（200kトークンのモデルでは100枚）、1枚10MB、1枚なら8000px・複数なら2000px。トークン数は `⌈width / 28⌉ × ⌈height / 28⌉`。
- 画像ブロック（base64）とテキストブロックを1つのユーザーメッセージに入れる。精度はテキストと同じ技法（ガイドライン・例・ステップ分解）で上げる。
- **根拠**：「L40 画像サポート（image-support）」の節「テキストで有効なプロンプティングの技法は画像にも同様に当てはまります」

#### 41. L41 PDFサポート（pdf-support）（見出しの節）
- 画像のコードとほぼ同一で、`"type": "document"`、`"media_type": "application/pdf"` に変える。
- テキスト、埋め込まれた画像やグラフ、表、文書の構造を分析できる。
- **根拠**：「L41 PDFサポート（pdf-support）」の節「画像で使用するコードとほぼ同一のコードを使用します」

#### 42. L42 引用（citations）（見出しの節）
- ドキュメントブロックに `"title"` と `"citations": { "enabled": True }` を加える。
- 引用は cited_text・document_index・document_title・start_page_number・end_page_number を持つ。プレーンテキストでは文字位置になる。
- **根拠**：「L42 引用（citations）」の節「ソースドキュメントの特定の部分を参照」

#### 43. L43 プロンプトキャッシュ（prompt-caching）（見出しの節）
- 以前のリクエストの計算結果を再利用して、応答を速くしコストを下げる。
- キャッシュはデフォルトで5分間、再利用でタイマーがリセットされる。オプションで1時間（キャッシュ書き込み価格が高い）。
- **根拠**：「L43 プロンプトキャッシュ（prompt-caching）」の節「以前のリクエストの計算処理結果を再利用する」

#### 44. L44 プロンプトキャッシュのルール（rules-of-prompt-caching）（見出しの節）
- 自動ではキャッシュされず、`cache_control: {"type": "ephemeral"}` のブレークポイントを手動で置く。ブレークポイントまでが同一のときだけ使われる。
- 順序はツール → システムプロンプト → メッセージ。ブレークポイントは最大4つ。Claude Haiku 4.5 の最小は4,096トークン。満たないとエラーなしでキャッシュされない。
- **根拠**：「L44 プロンプトキャッシュのルール（rules-of-prompt-caching）」の節「コンテンツが少なくとも4,096トークン必要です」

#### 45. L45 プロンプトキャッシュの実践（prompt-caching-in-action）（見出しの節）
- ツールリストの最後のツールをコピーして `cache_control` を付ける。システムプロンプトは `cache_control` 付きのテキストブロックのリストにする。
- usage の `cache_creation_input_tokens`（書き込み）と `cache_read_input_tokens`（読み取り）で確かめる。1文字でも変えると、そのコンポーネントのキャッシュは無効。
- **根拠**：「L45 プロンプトキャッシュの実践（prompt-caching-in-action）」の節「ツールリストの最後のツールにキャッシュコントロールフィールドを追加する必要があります」

#### 46. L46 コード実行とFiles API（code-execution-and-the-files-api）（見出しの節）
- Files API はファイルを事前にアップロードしてファイルIDで参照する。コード実行は分離されたDockerコンテナでPythonを動かし、ネットワークアクセスが無い。
- `container_upload` ブロックでファイルを渡し、`code_execution_20250825` のツールで分析させる。生成ファイルは `bash_code_execution_output` のファイルIDからダウンロードする。
- **根拠**：「L46 コード実行とFiles API（code-execution-and-the-files-api）」の節「Dockerコンテナにはネットワークアクセスがないため、Files APIが実行環境にデータを出し入れする主要な手段になります」

#### 47. L47 MCPの紹介（introducing-mcp）（見出しの節）
- MCPは、ツール定義と実行の負担を自分のサーバーから専用のMCPサーバーへ移す通信レイヤー。MCPサーバーは外部サービス（例：GitHub）へのインターフェース。
- MCPとツール使用は補完的だが異なる。MCPはツールを作成・保守する作業を誰が行うかについてのもの。
- **根拠**：「L47 MCPの紹介（introducing-mcp）」の節「ツールを作成・保守する作業を誰が行うか」

#### 48. L48 MCPクライアント（mcp-clients）（見出しの節）
- MCPクライアントは自分のサーバーとMCPサーバーの橋渡し役。トランスポートに依存せず、最も一般的なのは同じマシン上の標準入出力。
- ListToolsRequest／ListToolsResult でツール一覧、CallToolRequest／CallToolResult でツールを実行する。
- **根拠**：「L48 MCPクライアント（mcp-clients）」の節「トランスポートに依存しない」

#### 49. L49 プロジェクトのセットアップ（project-setup）（見出しの節）
- CLIのチャットボットで、MCPクライアントとドキュメントを扱うMCPサーバーの両方を作る（実際は通常どちらか一方）。`cli_project.zip`、`uv run main.py` または `python main.py`。
- 新しいレイヤーを足すたびに、答えを知っている質問を1つ投げて確かめる。
- **根拠**：「L49 プロジェクトのセットアップ（project-setup）」の節「検証済みのベースラインだけが、デバッグの拠り所にできる唯一のベースラインです」

#### 50. L50 MCPでツールを定義する（defining-tools-with-mcp）（見出しの節）
- MCP Python SDK（バージョン1、`"mcp[cli]<2"`）の `FastMCP` と `@mcp.tool` デコレータで、型ヒントからJSONスキーマを自動生成する。
- ツールは `read_doc_contents` と `edit_document`。Pydantic の `Field` で引数を説明する。
- **根拠**：「L50 MCPでツールを定義する（defining-tools-with-mcp）」の節「バージョン2では`FastMCP`が`MCPServer`に名称変更された」

#### 51. L51 サーバーインスペクター（the-server-inspector）（見出しの節）
- `mcp dev mcp_server.py` でブラウザのインスペクター（ポート6277）を開き、アプリにつながずにツールをテストする。
- 画像はバージョン1。現在の `mcp dev` はバージョン2で、Node.js 22.19以降が必要、「Run Tool」は「Execute Tool」になる。
- **根拠**：「L51 サーバーインスペクター（the-server-inspector）」の節「Node.js 22.19以降が必要です」

#### 52. L52 クライアントの実装（implementing-a-client）（見出しの節）
- MCP Client（自作のクラス）が Client Session（SDKの接続）を包み、リソースのクリーンアップを担う。
- `list_tools()` と `call_tool()` を実装する。
- **根拠**：「L52 クライアントの実装（implementing-a-client）」の節「適切なリソースのクリーンアップが必要」

#### 53. L53 リソースを定義する（defining-resources）（見出しの節）
- リソースはGETのようにデータを公開する。ダイレクトリソース `docs://documents` とテンプレート化リソース `docs://documents/{doc_id}`。
- `@mcp.resource` と `mime_type`（`application/json`・`text/plain` など）。リソースはデータを公開し、ツールはアクションを実行する。
- **根拠**：「L53 リソースを定義する（defining-resources）」の節「アクションを実行するのではなく情報を取得する必要があるシナリオに最適です」

#### 54. L54 リソースへのアクセス（accessing-resources）（見出しの節）
- クライアントに `read_resource(uri)` を作り、`contents` の最初の要素を MIME タイプで解析する。
- 「@report.pdf」で内容をプロンプトに直接入れ、ツール呼び出しが要らない。
- **根拠**：「L54 リソースへのアクセス（accessing-resources）」の節「ツール呼び出しが不要」

#### 55. L55 プロンプトの定義（defining-prompts）（見出しの節）
- MCPサーバーのプロンプトは、事前に用意された高品質な指示。`@mcp.prompt()` でメッセージのリストを返す。
- 例 `format`（ドキュメントをMarkdownに書き直す）。`base.UserMessage(prompt)` を返す。
- **根拠**：「L55 プロンプトの定義（defining-prompts）」の節「事前に用意された高品質な指示を定義できます」

#### 56. L56 クライアント内のプロンプト（prompts-in-the-client）（見出しの節）
- クライアントに `list_prompts()` と `get_prompt(prompt_name, args)` を作る。引数はプロンプト関数にキーワード引数で渡る。
- CLIではスラッシュでプロンプトを出し、スペースバーでオプションを一覧する。オプションを選ぶ前に Enter を押すとクラッシュする。
- **根拠**：「L56 クライアント内のプロンプト（prompts-in-the-client）」の節「Enterではなくスペースバーを押して」

#### 57. L57 Anthropicのアプリ：Claude Codeとコンピューター操作（anthropic-apps）（見出しの節）
- Claude Code（ターミナルのエージェント型コーディングアシスタント）とコンピューター操作（デスクトップと対話するツール群）は、AIエージェントの動作を示す例。
- エージェントを効果的にする原則：ツールの統合と活用・複数ステップのタスク・環境との相互作用・自律的な問題解決。
- **根拠**：「L57 Anthropicのアプリ：Claude Codeとコンピューター操作（anthropic-apps）」の節「AIエージェントの動作を示す格好の例でもあります」

#### 58. L58 Claude Codeのセットアップ（claude-code-setup）（見出しの節）
- ツール群：ファイル操作・ターミナルアクセス・ウェブアクセス・MCPサーバーサポート。macOS、Windows（ネイティブまたはWSL内）、Linux。
- 手順は2つ：クイックスタートのステップ1でインストール → ターミナルで `claude` を実行してログイン。
- **根拠**：「L58 Claude Codeのセットアップ（claude-code-setup）」の節「わずか2つのステップで完了します」

#### 59. L59 Claude Codeの実践（claude-code-in-action）（見出しの節）
- まず `/init` でコードベースをスキャンし、`CLAUDE.md` に要約させる。CLAUDE.md はプロジェクト・ローカル・ユーザーの3種類。
- 最も効果的な流れ：コンテキストを与える → 計画させる（まだコードを書かせない）→ 実装を依頼する。テスト駆動の流れもある。`/clear`・`/init`・`/memory`。
- **根拠**：「L59 Claude Codeの実践（claude-code-in-action）」の節「まだコードを書かないよう明確に伝え」

#### 60. L60 Claude CodeへのMCPサーバーの追加（enhancements-with-mcp-servers）（見出しの節）
- Claude Code には MCP クライアントが組み込まれている。`claude mcp add [server-name] [command-to-start-server]`、例 `claude mcp add documents uv run main.py`。
- エコシステムの例：sentry-mcp、playwright-mcp、figma-context-mcp、mcp-atlassian、firecrawl-mcp-server、slack-mcp。
- **根拠**：「L60 Claude CodeへのMCPサーバーの追加（enhancements-with-mcp-servers）」の節「起動時に自動的にサーバーへ接続します」

#### 61. L61 エージェントとワークフロー（agents-and-workflows）（見出しの節）
- 選び方はタスクをどれだけ理解しているかで決まる。流れをイメージできるならワークフロー、タスクやパラメータが正確に分からないならエージェント。
- 例：金属部品の画像から STEP ファイル。評価者・最適化者パターン（Producer・Grader・フィードバックループ・反復）。
- **根拠**：「L61 エージェントとワークフロー（agents-and-workflows）」の節「タスクをどれだけ理解しているか」

#### 62. L62 並列化ワークフロー（parallelization-workflows）（見出しの節）
- 1つのタスクをサブタスクに分け、並列に実行し、結果を集約する。サブタスクは同一でなくてよい。
- 例：素材ごと（金属、ポリマー、セラミック、複合材料、エラストマー、木材）に特化した評価。利点は集中した注意力・最適化のしやすさ・スケーラビリティ・信頼性。
- **根拠**：「L62 並列化ワークフロー（parallelization-workflows）」の節「並列化されたサブタスクは同一である必要はない」

#### 63. L63 ワークフローの連鎖（chaining-workflows）（見出しの節）
- 大きなタスクを小さく順序立ったサブタスクに分ける。重要な利点は焦点。
- 長いプロンプトの制約が守られないときは、最初の結果が完璧でないことを受け入れ、修正だけに焦点を当てたフォローアップを送る。
- **根拠**：「L63 ワークフローの連鎖（chaining-workflows）」の節「最も役立つパターンの一つです」

#### 64. L64 ルーティングワークフロー（routing-workflows）（見出しの節）
- 最初の呼び出しでリクエストをカテゴリ分けし、1つの専門的なパイプラインへ送る。
- 例：動画スクリプトのジャンル（Educational、Entertainment、Comedy、Personal vlog、Reviews、Storytelling）。
- **根拠**：「L64 ルーティングワークフロー（routing-workflows）」の節「1つの専門的なパイプラインにのみ送られることです」

#### 65. L65 エージェントとツール（agents-and-tools）（見出しの節）
- エージェントの力は、単純なツールを予想外の方法で組み合わせること。極端に専門化されたツールではなく、ある程度抽象的なツールを渡す。
- Claude Code のツールは `bash`・`read`・`write`・`edit`・`glob`・`grep`。
- **根拠**：「L65 エージェントとツール（agents-and-tools）」の節「ある程度抽象的なツールを提供すること」

#### 66. L66 環境の検査（environment-inspection）（見出しの節）
- Claudeは行動の結果を観察できる必要がある。コンピューター操作では操作のたびにスクリーンショット、ファイル操作では変更前に読む。
- 動画エージェントでは whisper.cpp のキャプションや FFmpeg のスクリーンショットで確かめる。
- **根拠**：「L66 環境の検査（environment-inspection）」の節「この行動がうまくいったかどうかをClaudeはどうやって知るのか」

#### 67. L67 ワークフローとエージェントの比較（workflows-vs-agents）（見出しの節）
- ワークフローは精度・テストのしやすさ・予測可能性、エージェントは柔軟性・新しい状況への対応が強み。
- 一般的な推奨は、可能な限りワークフローに重点を置き、エージェントは本当に必要なときだけ使う。
- **根拠**：「L67 ワークフローとエージェントの比較（workflows-vs-agents）」の節「エージェントが本当に必要な場合にのみそれに頼る」

### 4. ユースケース
- **手順を再現する場面**：自分のWebアプリやCLIにClaudeを組み込むとき。L01〜L08 の chat 関数を土台に、評価（L09〜L14）でプロンプトを測り、ツール（L20〜L31）・RAG（L32〜L38）・機能（L39〜L46）・MCP（L47〜L56）を足していく。社内文書への質問応答なら、チャンク化 → 埋め込み → BM25 と RRF の順に組む。
- **前提の環境**：Jupyterノートブック、`"anthropic<1"` と python-dotenv、`.env` のAPIキー、モデル `claude-haiku-4-5`（コース全体で同じものを使う）。埋め込みには VoyageAI のキー、MCPでは `"mcp[cli]<2"` と uv、インスペクターのバージョン2には Node.js 22.19以降。Claude Console でクレジットを追加しておく。
- **つまずく所**：会話履歴を送らない／`system=None` を渡す／ToolUse ブロックをインデックスで取る／フォローアップでツールスキーマを外す／キャッシュの最小トークン数に届かず usage が0のまま／`FastMCP` をバージョン2で読み込む／CLIでオプションを選ぶ前に Enter を押す。
- **目標**：評価スコアで改善を確かめながら、手順の分かる処理はワークフロー、分からない処理はエージェントとして組めるようになる。

### 5. 理解を深める質問
#### 質問1：APIキーをクライアントに置かず、会話履歴を毎回送るという設計は、自分のアプリのどこに影響するか。
- **要点**：キーの置き場所と、会話履歴の持ち方が設計に与える影響
- 回答：APIキーは自分のサーバーだけに置き、Webアプリやモバイルアプリは自分のサーバーにリクエストを送る（L01）。Claudeは会話履歴を一切保存しないため、メッセージのリストをコード内で管理し、毎回全履歴を送る（L04）。ツールを使うときは `response.content` のブロックを丸ごと履歴に入れる（L24）。
- 解説：L01 は、クライアントのコードにキーがあると誰でも抽出して不正なリクエストができると理由を挙げる。L04 の例では、「もう一文書いてください」だけを送ると、無関係な事柄について一文を書いてしまう。つまり、自分のサーバーに「キーの保管」と「会話の状態の管理」の2つの役目が集まる。【補足】ユーザーごとの履歴をどこに保存するかは原本には書かれていない。

#### 質問2：プロンプトの改善を「当て推量」でなく数値で確かめるには、データセット・グレーダー・スコアをどう組み合わせればよいか。
- **要点**：改善を数値で確かめるための、データセット・グレーダー・スコアの組み合わせ
- 回答：L10 の5つのステップ（下書き → データセット → 送信 → 採点 → 変更して繰り返す）に沿う。データセットは「task」を持つJSONの配列で、Haiku のような高速なモデルで生成できる（L11）。採点は、形式と有効な構文をコードグレーダー（10か0）、タスクへの追従をモデルグレーダーで行い、`(model_score + syntax_score) / 2` にする（L13・L14）。
- 解説：L10 の例は 7.66 から 8.7、L15〜L17 の食事プランは 2.32 → 3.92 → 7.86 と、変更の効果をスコアで示す。モデルグレーダーには強み・弱み・理由を書かせないと、6前後の中間的なスコアに寄る傾向がある（L13）。L15 は「一度に1つの変更を行い、その影響を評価し」ことを勧める。

#### 質問3：ツール使用で、Claudeとあなたのコードはそれぞれ何を担い、ループはいつ止まるのか。
- **要点**：ツール使用の役割分担と、ループの止めどき
- 回答：Claudeはスキーマを見て tool_use ブロックで「どのツールを、どの入力で」使うかを要求する。関数を実行するのはあなたのコードで、結果を tool_result ブロック（tool_use_id・content・is_error）としてユーザーメッセージで返す（L20・L25）。`stop_reason` が `"tool_use"` でなくなったらループを止める（L27）。
- 解説：L27 の `run_conversation` は、毎回 chat → 履歴に追加 → `stop_reason` を確かめる → `run_tools` → 結果を追加、を繰り返す。ツールが失敗しても `is_error: True` の結果ブロックを返す。ブロックは位置ではなくタイプで探し、フォローアップにもツールスキーマを含める（L25）。

#### 質問4：RAG・プロンプトキャッシュ・拡張思考は、それぞれどんな条件のときに使う価値があるのか。
- **要点**：RAG・プロンプトキャッシュ・拡張思考を使う条件
- 回答：RAG は1つのプロンプトに収まりきらないほど大きな文書や複数の文書のとき（L32）。プロンプトキャッシュは、同じ大きな内容（システムプロンプト、ツール定義など）をキャッシュの有効期間（デフォルトで5分間）のうちに繰り返し送り、Claude Haiku 4.5 では4,096トークン以上あるとき（L43〜L45）。拡張思考は、プロンプトを最適化しても精度が要件を満たさないとき（L39）。
- 解説：どれも代償がある。RAG は前処理と検索の仕組みが要り、必要な文脈が入らないこともある（L32）。キャッシュは手動のブレークポイントが要り、1文字でも変えるとそのコンポーネントのキャッシュが無効になる（L44・L45）。拡張思考は思考トークンの分のコストとレイテンシが増える（L39）。原本は、まず評価で確かめる順番を勧めている。

#### 質問5：MCP、ワークフロー、エージェントは、「誰がツールを作るか」「誰が手順を決めるか」の観点でどう違うのか。
- **要点**：MCP・ワークフロー・エージェントの違い（誰がツールを作り、誰が手順を決めるか）
- 回答：MCP は「ツールを作成・保守する作業を誰が行うか」の話で、MCPサーバーの作者がツール・リソース・プロンプトを用意する（L47）。ワークフローは、開発者があらかじめ決めた一連のステップでClaudeを呼ぶ（L61）。エージェントは、Claudeにゴールとツールを与え、達成方法をClaude自身が考える（L61）。
- 解説：MCP は補完的な仕組みで、ワークフローにもエージェントにもツールを供給できる【補足】（MCPとワークフローの組み合わせは原本に明示は無い）。L67 は、ワークフローの方が精度・テスト・予測可能性で有利で、エージェントは柔軟だが成功率と予測可能性が低いと整理し、可能な限りワークフローを優先するよう勧める。

-----
[toTop](#totoppage)
## テーマ：APIの基本とプロンプト評価
### 背景
- モジュール「APIでのClaudeへのアクセス」（L01〜L08）と「プロンプト評価」（L09〜L14）。リクエストの送り方を覚えたあと、そのプロンプトがどれだけ機能するかを測る仕組みを作る。

### キー概念
- 5つのフェーズと、クライアントから直接APIを呼ばない設計（L01）
- 必須パラメータ model・max_tokens・messages。`max_tokens` は安全上の上限で目標値ではない（L03）
- 会話履歴はコードで管理し、毎回すべて送る（L04）
- `system`・`temperature`・`stream`・`stop_sequences` で出力を形作る（L05〜L08）
- 評価ワークフローの5つのステップと、グレーダー（コード・モデル・人間）（L10・L13）
- コードグレーダーのバリデーターは10か0、最終スコアはモデルの採点との平均（L14）

### 詳細解説
| 段階 | すること | 原本の名前・数字 |
|---|---|---|
| 準備 | Console でクレジット、キーを作成、`.env` に保存 | Create key、Somewhere else、30日、Default workspace（L02） |
| 送信 | `client.messages.create()` | `"anthropic<1"`、`claude-haiku-4-5`、`message.content[0].text`（L03） |
| 会話 | ヘルパー関数で履歴を管理 | `add_user_message`・`add_assistant_message`・`chat`（L04） |
| 形作る | システムプロンプト、Temperature、ストリーミング、プリフィル＋ストップシーケンス | `system=None` は不可（L05）、0〜1（L06）、ContentBlockDelta（L07）、`` ```json `` と `` ``` ``（L08） |
| 評価の準備 | データセットを作る | 「task」を持つJSONの配列、Haiku、`dataset.json`（L11） |
| 評価の実行 | `run_prompt` → `run_test_case` → `run_eval` | 結果は output・test_case・score（L12） |
| 採点 | モデルとコードで採点し平均 | strengths・weaknesses・reasoning・score（L13）、`(model_score + syntax_score) / 2`（L14） |

L04 のヘルパー関数（原本のまま）：
```
def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)
def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)
def chat(messages):
    message = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=messages,
    )
    return message.content[0].text
```

- 実務での適用：L05 以降、この chat 関数に `system`・`temperature`・`stop_sequences` の引数を足していき、L11 のデータセット生成や L13 のモデルグレーダーも同じ chat 関数で動かす。

### 注意点・限界
- L03 は、このモデルとパッケージのバージョンをコース全体で使い続けるよう求める。新しいバージョンでは `temperature` やアシスタントメッセージの事前入力が拒否される。
- Temperature は異なる出力を保証せず、確率を変えるだけ（L06）。
- モデルグレーダーは「やや気まぐれな面があります」が、一貫したベースラインになる（L13）。
- L10 の平均 7.66 は (10 + 4 + 9) ÷ 3 の原本の表記。【推測】正確な値は 7.666… で、原本は切り捨てて書いている。

### ポイントまとめ
キーはサーバーに置き、履歴は毎回送る。プロンプトはデータセットとグレーダーで点数にして改善する。

### 確認の質問
コード生成のプロンプトで、「形式」「有効な構文」「タスクへの追従」のうち、コードグレーダーに向くのはどれか。

-----
[toTop](#totoppage)
## テーマ：プロンプトエンジニアリングとツール使用
### 背景
- モジュール「プロンプトエンジニアリングの手法」（L15〜L19）と「Claudeでのツール使用」（L20〜L31）。評価のスコアを上げる書き方と、Claudeに外の情報を取りに行かせる仕組みを学ぶ。

### キー概念
- 改善の5つのステップ（目標 → 初期プロンプト → 評価 → 手法の適用 → 再評価）（L15）
- 明確かつ直接的（L16）、具体的（品質ガイドラインと手順）（L17）、XMLタグ（L18）、例（one-shot／multi-shot）（L19）
- ツール関数とスキーマ（name・description・input_schema）（L22・L23）
- ToolUse ブロックと tool_result ブロック、`stop_reason` によるループ（L24〜L27）
- 組み込みのテキスト編集ツールとウェブ検索ツール（L30・L31）

### 詳細解説
| 手法 | 食事プランの評価スコア | 要点 |
|---|---|---|
| 最初のプロンプト | 10点中2.3点（L15 の図） | 最初の試みとしては典型的 |
| 明確かつ直接的（L16） | 2.32 → 3.92 | 冒頭の一行を指示に書き直す |
| 具体的に指示する（L17） | 3.92 → 7.86 | ガイドライン6項目を加える |
| XMLタグ（L18）・例（L19） | 原本に数字なし | 大量・多様な内容、微妙な要件に効く |

| ツール使用の手順 | 原本の名前 |
|---|---|
| 関数を書く | `get_current_datetime`、入力の検証と ValueError（L22） |
| スキーマを書く | `get_current_datetime_schema`、`"required": []`（L23） |
| 送る | `tools=[...]`、応答は Text Block と ToolUse Block（L24） |
| 結果を返す | `tool_use_id`・`content`・`is_error`、フォローアップにもスキーマ（L25） |
| 繰り返す | `run_conversation`・`run_tools`・`run_tool`（L27） |
| 増やす | `add_duration_to_datetime`・`set_reminder`（L28） |

L26 で、ヘルパーを完全なメッセージに対応させる（原本のまま。本文は add_assistant_message も更新すると書くが、コードは add_user_message だけ）：
```
from anthropic.types import Message
def add_user_message(messages, message):
    user_message = {
        "role": "user",
        "content": message.content if isinstance(message, Message) else message
    }
    messages.append(user_message)
```

chat はツールのリストを受け取り、テキストではなく完全なメッセージを返す（原本のまま）：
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

テキストを取り出すヘルパー（原本のまま）：
```
def text_from_message(message):
    return "\n".join(
        [block.text for block in message.content if block.type == "text"]
    )
```

L27 のループ（原本のまま）：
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

- `run_tools(message)` は tool_use ブロックを取り出し、ブロックごとに `run_tool(tool_request.name, tool_request.input)` を実行して、tool_result ブロック（失敗時は `"is_error": True`）を `tool_result_blocks` に集める。本文の `run_tools` のコードは途中までで、`run_tool` はツール名を実装に振り分ける。
- 実務での適用：新しいツールは「関数の実装 → スキーマ定義 → `run_conversation` のリストに追加 → `run_tool` にケース追加」の4手順で足す（L28）。

### 注意点・限界
- L15 のコード例は `max_concurrent_tasks=5`、本文はレート制限エラーを避けるため3などの低い値から始めるよう勧める。
- 原本の記述が食い違う：L15 の図は50件のテストケースだが、コードは `num_cases=3`。
- 細粒度ツール呼び出し（`"eager_input_streaming": True`）はAPIサイドのJSON検証を無効にするため、無効なJSONをコードで扱う必要がある（L29）。
- テキスト編集ツールのバージョン文字列は、モデルによって異なる（L30）。

### ポイントまとめ
指示は明確・具体的にし、例とタグで支える。ツールはClaudeが要求し、自分のコードが実行して返す。

### 確認の質問
フォローアップのリクエストで、もう別のツールを呼ばせるつもりがないときも、ツールスキーマを含めるべきか。

-----
[toTop](#totoppage)
## テーマ：RAGとClaudeの機能
### 背景
- モジュール「RAGとエージェント型検索」（L32〜L38）と「Claudeの機能」（L39〜L46）。大きな文書から関係する部分を探す方法と、拡張思考・画像・PDF・引用・キャッシュ・コード実行の使い方を学ぶ。

### キー概念
- RAG：チャンクに分け、関連する部分だけをプロンプトに入れる（L32）
- チャンキング：サイズベース・構造ベース・セマンティックベース・文単位（L33）
- 埋め込み（VoyageAI）とコサイン類似度・コサイン距離（L34〜L36）
- BM25 と reciprocal rank fusion（L37・L38）
- 拡張思考の `budget_tokens`（L39）、画像とPDFのブロック（L40・L41）、引用（L42）
- プロンプトキャッシュのブレークポイント（L43〜L45）、Files API とコード実行（L46）

### 詳細解説
| 段階 | すること | 原本の名前・数字 |
|---|---|---|
| チャンク化 | セクションごとに分ける | `chunk_by_section`（`r"\n## "`）、`chunk_by_char(text, chunk_size=150, chunk_overlap=20)`（L33） |
| 埋め込み | テキストを数値のリストに | `voyage-3-large`、各数字は-1から+1（L34） |
| 保存と検索 | ベクトルストアに埋め込みと元のテキスト | `VectorIndex`、`store.search(user_embedding, 2)`、距離0.71と0.72（L36） |
| 字句検索 | 完全一致の語に強い | `BM25Index`、「INC-2023-Q4-011」（L37） |
| 統合 | 順位で融合 | `RRF_score(d) = Σ(1 / (k + rank_i(d)))`、k は通常60、例では1（L38） |

| 機能 | 使う場面 | 名前・数字 |
|---|---|---|
| 拡張思考（L39） | 最適化しても精度が足りないとき | `budget_tokens` 最小1024、`"type": "enabled"` |
| 画像（L40） | 内容の説明、比較、数える | 最大600枚（200kトークンのモデルでは100枚）、10MB、8000px／2000px |
| PDF（L41） | 文書の分析 | `"type": "document"`、`"application/pdf"` |
| 引用（L42） | 出どころを示す | `"citations": { "enabled": True }`、cited_text など5項目 |
| キャッシュ（L43〜L45） | 同じ大きな内容を繰り返し送る | `{"type": "ephemeral"}`、5分（オプション1時間）、最大4つ、Haiku 4.5 は4,096トークン |
| コード実行（L46） | データ分析、プロット | `code_execution_20250825`、`container_upload` |

L45 のツール定義へのキャッシュ（原本のまま）：
```
if tools:
    tools_clone = tools.copy()
    last_tool = tools_clone[-1].copy()
    last_tool["cache_control"] = {"type": "ephemeral"}
    tools_clone[-1] = last_tool
    params["tools"] = tools_clone
```

- 実務での適用：社内レポートへの質問なら、構造ベースでチャンク化 → 埋め込みと BM25 の両方で検索 → RRF でまとめる。大きなシステムプロンプトやツール定義は、キャッシュのブレークポイントを付けて送る。

### 注意点・限界
- 唯一の「最良の」チャンキング戦略は無い（L33）。
- 原本の記述が食い違う：L43 は利点に「自動最適化」（最初のリクエストが書き込み、後のリクエストが読み取る）を挙げ、L44 は処理が「自動的にはキャッシュされません」と書く。L44 によれば、ブレークポイントは手動で置く。
- 最小トークン数に満たないとキャッシュされず、エラーも返らない。usage の `cache_creation_input_tokens` と `cache_read_input_tokens` がどちらも0になる（L44）。
- コード実行のコンテナにはネットワークアクセスが無い（L46）。
- 原本の記述が食い違う：L36 は `store.add_vector(embedding, {"content": chunk})` を使い、L38 は VectorIndex も `add_document()` を持つと書く。
- 原本の記述が食い違う：L41 の画像の説明は「3ページ中1ページ目」、ダウンロードの説明は「four pages」。

### ポイントまとめ
RAGは関係する部分だけを渡す。拡張思考はプロンプトの最適化の後、キャッシュは同じ内容を繰り返し送るときに使う。

### 確認の質問
コサイン類似度とコサイン距離では、それぞれ値が大きいほど似ているのか、小さいほど似ているのか。

-----
[toTop](#totoppage)
## テーマ：MCPとClaude Code
### 背景
- モジュール「Model Context Protocol」（L47〜L56）と「Anthropicのアプリ - Claude Codeとコンピューター操作」（L57〜L60）。ツールの作成と保守をMCPサーバーへ移す仕組みを、サーバーとクライアントの両側から作り、Claude Code につなぐ。

### キー概念
- MCPクライアント（あなたのサーバー）とMCPサーバー（ツール・プロンプト・リソース）（L47）
- ListToolsRequest／ListToolsResult、CallToolRequest／CallToolResult（L48）
- `FastMCP` と `@mcp.tool`・`@mcp.resource`・`@mcp.prompt()`（L50・L53・L55）
- サーバーインスペクター（`mcp dev`、ポート6277）（L51）
- MCP Client と Client Session、`list_tools`・`call_tool`・`read_resource`・`list_prompts`・`get_prompt`（L52・L54・L56）
- Claude Code の `/init`・`CLAUDE.md`・`claude mcp add`（L59・L60）

### 詳細解説
| MCPの部品 | サーバー側 | クライアント側 | 使いどころ |
|---|---|---|---|
| ツール | `@mcp.tool`（`read_doc_contents`、`edit_document`）（L50） | `list_tools()`・`call_tool()`（L52） | アクションを実行する |
| リソース | `@mcp.resource`（`docs://documents`、`docs://documents/{doc_id}`）（L53） | `read_resource(uri)`（L54） | 情報を取得し、プロンプトに直接入れる |
| プロンプト | `@mcp.prompt()`（`format`）（L55） | `list_prompts()`・`get_prompt()`（L56） | 事前に用意された高品質な指示 |

L50 のツールの定義（原本のまま）：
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

| Claude Code | 原本の名前 |
|---|---|
| セットアップ（L58） | クイックスタートのステップ1でインストール → `claude` で起動とログイン |
| 最初にすること（L59） | `/init` → `CLAUDE.md`（プロジェクト・ローカル・ユーザー） |
| 頼み方（L59） | コンテキストを与える → 計画させる → 実装を依頼する |
| MCPの追加（L60） | `claude mcp add documents uv run main.py` |

- 実務での適用：自作のMCPサーバーはインスペクターでツールを1つずつ試し、L49 のように答えを知っている質問で確かめてから、`claude mcp add` で Claude Code に登録する。

### 注意点・限界
- MCP Python SDK はバージョン1（`"mcp[cli]<2"`）を使う。バージョン2では `FastMCP` が `MCPServer` に名称変更され、インポートが失敗する（L50）。
- インスペクターの画像はバージョン1。`mcp dev` は現在バージョン2を起動し、Node.js 22.19以降が要る（L51）。
- 実際のプロジェクトでは通常、クライアントかサーバーのどちらか一方を実装する。両方作るのは学習目的（L49）。
- CLIでオプションを選ぶ前に Enter を押すとアプリがクラッシュする（L56）。
- 「コンピューター操作」は L57 の紹介と L66 の例だけで、使う手順のレッスンは無い。

### ポイントまとめ
MCPはツール・リソース・プロンプトをサーバーにまとめ、クライアントやClaude Codeから使う仕組み。

### 確認の質問
「@report.pdf」のように文書の内容をプロンプトに入れたいとき、ツールとリソースのどちらを使うか。

-----
[toTop](#totoppage)
## テーマ：ワークフローとエージェント
### 背景
- モジュール「エージェントとワークフロー」（L61〜L67）。1回のリクエストでは終わらないタスクを、決めたステップで解くか、Claudeに方法を考えさせるかを選ぶ。

### キー概念
- 選び方はタスクをどれだけ理解しているかで決まる（L61）
- 評価者・最適化者パターン：Producer・Grader・フィードバックループ・反復（L61）
- 並列化・連鎖・ルーティングの3つのワークフロー（L62〜L64）
- ある程度抽象的なツール（Claude Code の `bash`・`read`・`write`・`edit`・`glob`・`grep`）（L65）
- 環境の検査（L66）

### 詳細解説
| パターン | 仕組み | 原本の例 | 向く場面 |
|---|---|---|---|
| 並列化（L62） | 分割 → 並列に実行 → 集約 | 素材（金属、ポリマー、セラミック、複合材料、エラストマー、木材）ごとの評価 | 独立した評価に分解できる複雑な意思決定 |
| 連鎖（L63） | 小さく順序立ったサブタスクに分け、間にLLMを使わない処理も挟める | 動画の投稿ツール、記事の修正の2段階 | 長いプロンプトの一部の制約が守られないとき |
| ルーティング（L64） | 最初の呼び出しでカテゴリ分け → 1つの専門的なパイプライン | 動画スクリプトの6ジャンル | 多様なリクエストを明確なカテゴリに分けられるとき |
| エージェント（L65） | ゴールとツールを与え、組み合わせ方を任せる | 日時ツール3つ、動画エージェント（`bash`・`generate_image`・`text_to_speech`・`post_media`） | 手順が正確に分からないとき |

L64 のカテゴリ分けのプロンプト（原本のまま）：
```
Categorize the topic of a video into one of the listed categories:
<topic>Python functions</topic>
<categories>
- Educational
- Entertainment  
- Comedy
- Personal vlog
- Reviews
- Storytelling
</categories>
```

| 比較（L67） | ワークフロー | エージェント |
|---|---|---|
| 利点 | 精度が一般的に高い、評価やテストが容易、予測可能 | 柔軟なユーザー体験、新しい状況に対応、ユーザーに追加の入力を求められる |
| 欠点 | 柔軟性が低い、事前の計画と設計が多い | 成功率が低い、計測・テスト・評価が困難、予測可能性が低い |

- 実務での適用：手順を書き出せる処理はまずワークフローで作る。環境の検査として、変更前にファイルを読む、UI操作の後にスクリーンショットを撮る、生成物を要件と照合する（L66）。

### 注意点・限界
- L67 の4つの箇条書きの群には見出しが無い。【推測】図の説明（概要、利点、欠点）と内容から、上の表のように読んだ。
- ワークフローを見極めても、何かを自動でやってくれるわけではなく、コードは自分で書く（L61）。
- エージェントは信頼性と経済性の高いタスク完了がより難しくなることが多い（L65）。

### ポイントまとめ
手順が分かるならワークフロー、分からないならエージェント。可能な限りワークフローを優先する。

### 確認の質問
ルーティングワークフローでは、ユーザーの入力はすべてのパイプラインに送られるか、1つだけに送られるか。

-----
[toTop](#totoppage)
## 活用案
### 案1：社内ツールを作る開発者の視点
社内の問い合わせに答えるチャットを作るなら、まずブラウザから直接APIを呼ばず、自分のサーバーにキーを置く構成から始める。L04 の chat 関数で会話履歴を毎回送り、社内規程のような大きな文書は、見出しでチャンク化して埋め込みと BM25 の両方で検索し、RRF でまとめて渡す。規程を毎回同じシステムプロンプトに入れるなら、キャッシュのブレークポイントを付け、usage の `cache_read_input_tokens` で効いているかを確かめる。【補足】社内規程という題材はコースの例ではなく、L32〜L38 と L44 の手順を当てはめた場面である。（266字）

### 案2：プロンプトを改善する担当者の視点
「もっと良くなった気がする」で終わらせず、L10 の5つのステップを小さく回す。まず数件のデータセットを Haiku で作り、形式と構文はコードグレーダー、タスクへの追従はモデルグレーダーで採点し、平均を記録する。そのうえで、冒頭の一行を指示に直す、品質ガイドラインを足す、XMLタグで入力を囲む、最高得点の出力を例として入れる、を一度に1つずつ試し、スコアの変化を見て残すかを決める。モデルグレーダーには必ず理由を書かせる。（210字）

### 案3：設計を判断する立場の視点
新しい自動化の相談を受けたら、最初に「手順を書き出せるか」を問う。書き出せるなら、並列化・連鎖・ルーティング、評価者・最適化者のどれに当たるかを考え、ワークフローとして作る。手順が読めない相談だけを、抽象的なツールを渡すエージェントにし、操作のたびに結果を確かめる環境の検査を組み込む。外部サービスとの連携は、自分でツールを書く前に、既存のMCPサーバーで足りるかを確かめる。（188字）

-----
[toTop](#totoppage)
