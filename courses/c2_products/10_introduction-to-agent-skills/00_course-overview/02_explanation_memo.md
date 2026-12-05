###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 解説メモ：Agent Skills入門（レッスン原本の連結）
- `title`: Agent Skills入門（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/introduction-to-agent-skills

-----
[toTop](#totoppage)
## 解説
### 1. 要約
Skills は、Claude Code に特定のタスクの処理方法を教える、SKILL.md を含む指示のフォルダです。Claude は起動時に名前と説明だけを読み、依頼が説明に一致したときに SKILL.md の全体を読み込みます。置き場所は個人用が ~/.claude/skills、プロジェクト用が .claude/skills で、名前が競合すると Enterprise、Personal、Project の順に優先されます。フロントマターで推奨されるのは description のみで、allowed-tools はツールを事前承認し、SKILL.md は 500 行未満に保ちます。CLAUDE.md・サブエージェント・フック・MCP サーバーとは役割が違い、組み合わせて使います。共有はリポジトリ、プラグイン、管理対象設定の 3 つです。動かないときは claude plugin validate から確かめます。

### 2. 例え話
【補足】 Skill は、職場の「手順書の棚」に近いものです。棚の手順書には、背表紙に名前と説明だけが書かれています。Claude は、依頼が来るたびに背表紙の説明と依頼を照らし合わせ、合う手順書だけを棚から取り出して、中身の指示に従います。取り出す判断をするのは Claude です（本文は、自分で `/name` と入力して呼び出すこともできると書いています）。一方、CLAUDE.md は、棚に入れず壁に貼ってある掲示にあたり、すべての会話で常に目に入ります。

#### モジュールの一覧と、各モジュールで学ぶこと
このコースは、カタログ上は 1 つのモジュール「レッスン」からなります。

- モジュール「レッスン」
  - L01 Skillsとは？：Skills とは何か、置き場所、説明による照合、CLAUDE.md とスラッシュコマンドとの違い
  - L02 最初のスキルを作成する：pr-description スキルの作成、名前と説明だけを読む起動時の動き、名前の優先順位、変更の反映
  - L03 設定と複数ファイルスキル：フロントマターのフィールド、良い説明、allowed-tools、プログレッシブディスクロージャー
  - L04 Skillsとその他のClaude Code機能の比較：CLAUDE.md・サブエージェント・フック・MCP サーバーとの使い分け
  - L05 スキルを共有する：リポジトリ、プラグイン、管理対象設定の 3 つの共有方法と、サブエージェントへのスキルの渡し方
  - L06 スキルのトラブルシューティング：検証コマンド、トリガーされない・読み込まれない・競合・実行時エラーの確かめ方
  - （badge）：本文なし

### 3. セクション別の解説
#### 1. L01 Skillsとは？（what-are-skills）（見出しの節）
- Skills は、Claude Code に特定のタスクの処理方法を自動的に教える再利用可能な Markdown ファイルです。各 Skill は、フロントマターに名前と説明を持つ SKILL.md に存在します。
- Claude は、依頼を利用可能な Skill の説明と比較し、一致するものを有効化します。説明が、使うかどうかの判断の手がかりです。
- 個人用 Skill は ~/.claude/skills（Windows では `C:/Users/<your-user>/.claude/skills`）に置かれ、すべてのプロジェクトで使えます。プロジェクト Skill はリポジトリ内の .claude/skills に置かれ、クローンした人と共有されます。
- CLAUDE.md はすべての会話に読み込まれ、Skills は一致したときにオンデマンドで読み込まれます。カスタムコマンドは Skills に統合され、`disable-model-invocation: true` をフロントマターに足すと、Claude が自分で Skill を実行しなくなります。
- 目安は、同じことを繰り返し Claude に説明していたら、それが Skill の候補ということです。
- **根拠**：「L01 Skillsとは？（what-are-skills）」の節「説明は、ClaudeがそのSkillを使用するかどうかを判断する方法です。」「リポジトリをクローンした人は誰でも、これらのSkillを自動的に取得します。」

#### 2. L02 最初のスキルを作成する（creating-your-first-skill）（見出しの節）
- 個人用の PR 説明文スキル pr-description を、ゼロから作ります。ディレクトリを作り（`mkdir -p ~/.claude/skills/pr-description`）、その中に SKILL.md を置きます。ディレクトリ名はスキル名と一致させます。
- SKILL.md は、フロントマターの name と description、その下の指示から成ります。description がマッチングの基準で、2 つ目のダッシュの組以降が、有効化されたときに Claude が従う指示です。
- Claude Code は起動時に複数の場所をスキャンし、名前と説明だけを読み込みます。依頼が説明に一致すると、完全な SKILL.md を読み込みます。
- 名前・説明・指示しか持たないスキルは、確認なしで読み込まれます。ツールを事前承認したりフックを追加したりするスキルでは、権限モードによっては先に承認を求めることがあります。
- 名前が競合したときの優先順位は Enterprise、Personal、Project の順です。プラグインのスキルは `/plugin-name:skill-name` と名前空間化されるため、この順序の外にあります。
- 更新は SKILL.md の編集、削除はディレクトリの削除で、再起動は要りません。`~/.claude/skills` がこのセッションで新しく作られた場合は、変更のたびに `/reload-skills` を実行します。
- **根拠**：「L02 最初のスキルを作成する（creating-your-first-skill）」の節「ディレクトリ名はスキル名と一致させる必要があります。」「これにより、組織はEnterpriseスキルを通じて標準を徹底させつつ、個人によるカスタマイズも引き続き可能にできます。」

#### 3. L03 設定と複数ファイルスキル（configuration-and-multi-file-skills）（見出しの節）
- Claude Code では、すべてのフロントマターフィールドは任意で、推奨されるのは description のみです。最初の 4 つは name、description、allowed-tools、model です。
- name の既定値はディレクトリ名です。Claude.ai または Claude API にスキルをアップロードするときは、name（小文字・数字・ハイフンのみ、最大 64 文字）と description（最大 1,024 文字）が必須です。
- 良い説明は「スキルは何をするのか？」と「Claude はいつそれを使うべきか？」に答えます。トリガーされないときは、実際の依頼の言い回しに合うキーワードを足します。
- allowed-tools は、リストしたツールを事前承認します。許可は、スキルを呼び出したターンの残りの間だけ有効で、次のメッセージで消去されます。他のツールへのアクセスは失われません。省略すると何も事前承認されません。
- プログレッシブディスクロージャーは、必須の指示を SKILL.md に残し、詳細を別ファイル（scripts/・references/・assets/）に分けます。SKILL.md は 500 行未満が目安です。スクリプトは内容をコンテキストに読み込まずに実行でき、消費されるトークンは出力のみです。
- **根拠**：「L03 設定と複数ファイルスキル（configuration-and-multi-file-skills）」の節「この許可は、次のメッセージを送信すると消去されます。」「必須の指示はSKILL.mdに保ち、詳細な参照資料はClaudeが必要なときだけ読む別ファイルに分けて配置します。」

#### 4. L04 Skillsとその他のClaude Code機能の比較（skills-vs-other-claude-code-features）（見出しの節）
- CLAUDE.md は常にすべての会話に読み込まれ、常時適用されるプロジェクト標準向きです。Skills は必要に応じて読み込まれ、タスク固有の専門知識向きです。
- サブエージェントは別のコンテキストで動き、タスクを受け取り、独立して作業し、結果を返します。Skills は現在の会話に知識を追加します。
- フックはイベント駆動（ファイル保存やツール呼び出しで発火）で、Skills はリクエスト駆動です。
- MCP サーバーは外部ツールと連携機能を提供し、Skills とはまったく異なるカテゴリです。
- 各機能は組み合わせて使い、すべてを Skills に押し込まないことが勧められています。
- **根拠**：「L04 Skillsとその他のClaude Code機能の比較（skills-vs-other-claude-code-features）」の節「Skillsは現在の会話に知識を追加します。スキルが有効化されると、その指示が既存のコンテキストに追加されます。」「フックはイベントに応じて発火します。」

#### 5. L05 スキルを共有する（sharing-skills）（見出しの節）
- 共有方法は 3 つです。リポジトリへのコミット（.claude/skills）、プラグイン（マーケットプレイスで配布）、エンタープライズの管理対象設定（最も高い優先度）です。
- 管理対象設定の例では、Linux の `/etc/claude-code/.claude/skills/` にスキルを置きます。strictKnownMarketplaces は、ユーザーがプラグインを追加・インストールできるマーケットプレイスを制限します。
- サブエージェントは、すでに呼び出されているスキルを見られません。フォークでなければ、まっさらな新しいコンテキストから始まります。Skill ツールがあれば、自分でスキルを見つけて呼び出せます。
- 組み込みエージェント（Explore や Plan など）はスキルを事前読み込みしません。カスタムサブエージェントは、`skills` フィールドに列挙したスキルを起動時に全文で事前読み込みします。`tools` リストを指定するときは `Skill` を含めます。
- **根拠**：「L05 スキルを共有する（sharing-skills）」の節「最もシンプルな共有方法は、スキルをリポジトリに直接コミットすることです。」「エンタープライズスキルは最も高い優先度を持ち、同名の個人スキルやプロジェクトスキルを上書きします。」

#### 6. L06 スキルのトラブルシューティング（troubleshooting-skills）（見出しの節）
- 問題は、トリガーされない・読み込まれない・競合がある・実行時に失敗する、のいずれかに分類されます。
- 最初に試すのは `claude plugin validate` です。個人用は `claude plugin validate ~/.claude/skills`、プロジェクト用は `claude plugin validate .claude/skills` で、Claude Code v2.1.233 以降が必要です。フロントマターが解析できない SKILL.md を検出します。
- トリガーされない原因はほぼ常に description です。ユーザーが実際に言いそうなトリガーフレーズを足し、言い回しを変えてテストします。
- 読み込まれないときは、SKILL.md が名前付きディレクトリの中にあり、ファイル名が正確に SKILL.md かを確かめます。`claude --debug` で読み込みエラーも確かめます。
- 誤ったスキルが使われるときは、description が似すぎています。個人用スキルが無視されるときは、Enterprise など優先度の高い同名スキルが原因かもしれません。
- プラグインのスキルが見えないときは `/plugin` で Installed と Errors を見て、`/reload-plugins` を実行します。実行時エラーは、依存関係、`chmod +x`、パス区切り文字（スラッシュ）を確かめます。
- **根拠**：「L06 スキルのトラブルシューティング（troubleshooting-skills）」の節「スキルは存在し、検証にも通っているのに、期待したときにClaudeがそれを使ってくれない。原因はほぼ常に記述（description）にあります。」「Windowsであっても、どこでもスラッシュを使用してください。」

### 4. ユースケース
- **場面 1：同じ依頼を毎回説明している（個人の作業）**。いつ：PR 説明文の形式を、毎回 Claude に説明しているとき。どう再現するか：`mkdir -p ~/.claude/skills/pr-description` でディレクトリを作り、SKILL.md に name、description、指示を書く。前提の環境：変更をコミットしたブランチ（スキルの `git diff` はコミット済みの作業だけを表示する）。デフォルトブランチが main でなければ、スキル内のコマンドを更新する。目標：「自分の変更についてPR説明文を書いて」と頼むだけで、毎回同じ形式の説明文が出ること。
- **場面 2：チームの標準を全員に届ける**。いつ：コードレビューの標準やブランドガイドラインを揃えたいとき。どう：.claude/skills にコミットする（クローンした人が自動で取得）。広く配るならプラグイン、必須の標準なら管理対象設定。目標：組織全体で一貫した体験。
- **場面 3：スキルが期待どおりに動かない**。つまずく所：ディレクトリ名とスキル名の不一致、ファイル名が SKILL.md でない、description に言い回しが足りない、同名の高優先度スキル、スクリプトの実行権限。どう：`claude plugin validate`、`claude --debug`、description のテストの順に確かめる。

### 5. 理解を深める質問
#### 質問1：自分が Claude Code に繰り返し説明している指示は何か。それを description の 2 つの質問（何をするか、いつ使うか）に答える形で書くと、どうなるか。
- **要点**：繰り返している指示を、説明文の形にする
- 回答：本文の目安は、同じことを繰り返し Claude に説明していたら、それが書かれるのを待っている Skill、というものです。説明文は「スキルは何をするのか？」と「Claude はいつそれを使うべきか？」の 2 つに答えます。例として本文の pr-description は「Writes pull request descriptions. Use when creating a PR, writing a PR, or when the user asks to summarize changes for a pull request.」と書いています。
- 解説：何をするかだけでなく、いつ使うかを入れるのは、Claude が説明を依頼と照らして使うかを決めるからです。自分の繰り返しの指示がレビューの形式なら、同じ型（何をする。いつ使う）で書けます。トリガーされないときは、実際の言い回しに合うキーワードを足します。

#### 質問2：今の CLAUDE.md の中に、関連するときだけ読み込まれる形の Skill にした方がよい内容はあるか。
- **要点**：CLAUDE.md の内容を、Skill にした方がよいか見直す
- 回答：本文の分け方では、すべての会話に常に必要なもの（TypeScript の strict モード、「データベーススキーマを変更しない」のような制約）は CLAUDE.md に残します。常には関連しない知識や、すべての会話に入れると煩雑になる詳細な手順は、Skill に向きます。
- 解説：Skill は最初に名前と説明だけを読み込むため、コンテキストウィンドウを占有しません。本文の例では、デバッグ中に PR レビューのチェックリストは要らず、レビューを依頼したときに読み込まれます。この基準で CLAUDE.md を見直し、特定のタスクにしか関係しない手順を Skill に移せるかを考えます。

#### 質問3：個人用とプロジェクト用で同じ名前のスキルがあるとき、組織の Enterprise スキルとの関係で、どの名前の付け方が安全か。
- **要点**：同じ名前のスキルが重なったときの名前の付け方
- 回答：優先順位は Enterprise、Personal、Project の順です。Enterprise に同名の「code-review」があれば、個人用の「code-review」より Enterprise が優先されます。本文は、競合を避けるために、単なる「review」ではなく「frontend-review」「backend-review」のような分かりやすい名前を使うよう勧めています。
- 解説：優先順位の外にあるのはプラグインのスキルで、`/plugin-name:skill-name` と名前空間化されるため、同名のスキルと並行して読み込まれます。個人用スキルが無視されるときの対処は、名前の変更（通常はこちらが簡単）か、管理者への相談です。

#### 質問4：作りたいスキルには、リポジトリ・プラグイン・管理対象設定のどの共有方法が合うか。サブエージェントに使わせる必要はあるか。
- **要点**：共有方法の選び方と、サブエージェントへのスキルの渡し方
- 回答：リポジトリへのコミット（.claude/skills）は、チームの標準やプロジェクト固有のワークフローに向きます。プラグインは、スキルがあまりプロジェクト固有でなく、チームを超えて役立つ場合に向きます。管理対象設定は、必須の標準やコンプライアンスに向きます。サブエージェントに使わせるには、カスタムサブエージェントの `skills` フィールドにスキルを列挙します。
- 解説：サブエージェントは、すでに呼び出されているスキルを見られず、組み込みエージェント（Explore や Plan）はスキルを事前読み込みしません。事前読み込みされたスキルは起動時に全文が読み込まれます。`tools` リストを指定する場合は `Skill` を含めておくと、一覧にないスキルも呼び出せます。

#### 質問5：スキルが動かないとき、どの順で何を確かめるか。
- **要点**：動かないスキルを確かめる順序
- 回答：本文は、最初に `claude plugin validate` を試すよう書いています。次に、症状から確かめます。トリガーされないなら description、読み込まれないなら SKILL.md の場所とファイル名と YAML 構文、誤ったスキルが使われるなら description の区別、隠れているなら優先順位、プラグインのスキルが見えないなら `/plugin` と `/reload-plugins`、実行時の失敗なら依存関係と権限とパスです。
- 解説：バリデーターは、フロントマターが解析できない SKILL.md を他の問題のデバッグより前に見つけます。読み込みエラーは `claude --debug` で、スキル名に言及するメッセージを探します。

-----
[toTop](#totoppage)
## テーマ：Skillsの基本と最初の作成
### 背景
L01 は、Skills が何で、どこに置かれ、どう選ばれるかを説明します。L02 は、個人用の PR 説明文スキルをゼロから作り、起動時の動きと名前の優先順位を示します。

### キー概念
- Skill：SKILL.md を含むディレクトリ。フロントマターに名前と説明を持ち、その下に指示を書く（L01・L02）。
- 説明（description）：Claude が Skill を依頼に一致させる手がかり（L01・L02）。
- 個人用 Skill と プロジェクト Skill：置き場所が違い、共有の範囲が違う（L01）。
- 優先順位：Enterprise、Personal、Project の順。プラグインのスキルは名前空間で別扱い（L02）。

### 詳細解説
| 項目 | 内容 | 出どころ |
|---|---|---|
| 個人用 Skill | ~/.claude/skills。すべてのプロジェクトで使える。Windows では `C:/Users/<your-user>/.claude/skills` | L01 |
| プロジェクト Skill | リポジトリのルートの .claude/skills。クローンした人が自動で取得し、バージョン管理で共有される | L01 |
| CLAUDE.md との違い | CLAUDE.md はすべての会話に読み込まれ、Skill はオンデマンドで読み込まれる | L01 |
| 起動時 | 複数の場所をスキャンし、名前と説明だけを読み込む | L02 |
| 一致したとき | 完全な SKILL.md を読み込み、その指示に従う | L02 |
| 更新・削除 | SKILL.md を編集／ディレクトリを削除。再起動は不要 | L02 |

フロントマターの形（L01）:

```
---
name: pr-review
description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes.
---
```

最初のスキルの作り方（L02）。ディレクトリ名はスキル名と一致させます。

```
mkdir -p ~/.claude/skills/pr-description
```

```
---
name: pr-description
description: Writes pull request descriptions. Use when creating a PR, writing a PR, or when the user asks to summarize changes for a pull request.
---
When writing a PR description:
1. Run `git diff main...HEAD` to see all changes on this branch
2. Write a description following this format:
## What
One sentence explaining what this PR does.
## Why
Brief context on why this change is needed
## Changes
- Bullet points of specific changes made
- Group related changes together
- Mention any files deleted or renamed
```

テストは、ブランチで変更をコミットしてから「自分の変更についてPR説明文を書いて」のように依頼します。デフォルトブランチが main でなければ、スキル内のコマンドを更新します。

### 注意点・限界
- 本文は L01 で、カスタムコマンドが Skills に統合されたと書いています。同じ段落の「この動画では、入力したときにのみ実行されると説明していますが」という記述は、動画の説明と現在の仕様がずれていることを示しています。
- 承認の動きは、名前・説明・指示だけのスキルでは確認なしで読み込まれますが、ツールの事前承認やフックを持つスキルでは、権限モードによって先に承認を求めることがあります。
- `~/.claude/skills` がこのセッションで新しく作られた場合は、変更のたびに `/reload-skills` が必要です。
- 画像（pr-review SKILL.md のエディタ画面など）の中身は、根拠にしていません。

### ポイントまとめ
Skill は SKILL.md の入ったフォルダで、説明で選ばれ、必要なときだけ読み込まれる。

### 確認の質問
自分が繰り返し説明している指示を 1 つ選び、description に「何をするか」と「いつ使うか」を書くと、どうなりますか。

-----
[toTop](#totoppage)
## テーマ：設定の仕方と他機能との使い分け
### 背景
L03 は、フロントマターのフィールド、良い説明、ツールの事前承認、大きなスキルの分け方を扱います。L04 は、Skills を CLAUDE.md・サブエージェント・フック・MCP サーバーと比べ、使い分けを示します。

### キー概念
- フロントマターのフィールドは任意で、推奨は description のみ（L03）。
- allowed-tools：リストしたツールを事前承認する。他のツールへのアクセスは失われない（L03）。
- プログレッシブディスクロージャー：必須の指示は SKILL.md に、詳細は別ファイルに（L03）。
- 各機能の役割分担：常時（CLAUDE.md）、必要時（Skills）、委任（サブエージェント）、イベント（フック）、外部ツール（MCP）（L04）。

### 詳細解説
| フィールド | 位置づけ | 備考（L03） |
|---|---|---|
| name | 任意 | 既定はディレクトリ名。アップロードでは必須（小文字・数字・ハイフン、最大 64 文字） |
| description | 推奨 | アップロードでは必須（最大 1,024 文字）。マッチングに使うので最も重要 |
| allowed-tools | 任意 | スキルを呼び出したターンの残りの間、許可なしで使える。次のメッセージで消去される |
| model | 任意 | スキルに使う Claude モデルを指定する |

allowed-tools の例（L03）:

```
---
name: codebase-onboarding
description: Helps new developers understand how the system works.
allowed-tools: Read, Grep, Glob, Bash
model: sonnet
---
```

- `Bash` だけを単独で記載するとシェルコマンド全般を事前承認するため、信頼できるスキルに限るか、`Bash(git status *)` のようなパターンに絞ります。
- allowed-tools を省略すると何も事前承認されません。ツールを取り除きたいときは、別のフィールド `disallowed-tools` を使います。
- ディレクトリは scripts/（実行可能なコード）、references/（追加のドキュメント）、assets/（画像、テンプレートなど）に分けることが提案されています。SKILL.md は 500 行未満が目安です。スクリプトは内容を読み込まずに実行でき、消費されるトークンは出力のみです。

| 機能 | 使う場面（L04） | 動き方 |
|---|---|---|
| CLAUDE.md | 常に適用されるプロジェクト標準、制約、フレームワークの好み | すべての会話に読み込まれる |
| Skills | タスク固有の専門知識、常には関連しない知識 | 必要に応じて読み込まれ、現在の会話に知識を追加する |
| サブエージェント | 別の実行コンテキストへの委任、異なるツールアクセス | 別のコンテキストで独立して作業し、結果を返す |
| フック | ファイル保存のたびの処理、ツール呼び出し前の検証 | イベント駆動 |
| MCP サーバー | 外部ツールと連携機能 | Skills とはまったく異なるカテゴリ |

### 注意点・限界
- 本文は、フロントマターの残りのフィールドは別のリファレンスに一覧があるとして、ここでは 4 つだけを挙げています。
- 本文は、MCP サーバーの詳しい設定や、フックの書き方には触れていません。
- 画像（allowed-tools の行を示すエディタ画面など）の中身は、根拠にしていません。

### ポイントまとめ
フィールドは任意で description が要。常時は CLAUDE.md、必要時は Skills と使い分ける。

### 確認の質問
共有するスキルで、allowed-tools に入れるツールと、確認し続けてほしいツールを、どう分けますか。

-----
[toTop](#totoppage)
## テーマ：共有とトラブルシューティング
### 背景
L05 は、スキルを配る 3 つの方法と、サブエージェントでスキルを使うときの落とし穴を扱います。L06 は、動かないスキルを、症状別に確かめるチェックリストを示します。

### キー概念
- 3 つの共有方法：リポジトリ、プラグイン、エンタープライズの管理対象設定（L05）。
- サブエージェントは、すでに呼び出されているスキルを見られない。カスタムサブエージェントは `skills` フィールドで事前読み込みできる（L05）。
- トラブルは 4 種類：トリガーされない、読み込まれない、競合、実行時の失敗（L06）。
- 最初に `claude plugin validate`（L06）。

### 詳細解説
| 共有方法 | 内容（L05） | 向く場面 |
|---|---|---|
| リポジトリ | .claude/skills にコミット。プッシュすると全員が次回のプルで受け取る | チームの標準、プロジェクト固有のワークフロー |
| プラグイン | プロジェクトに skills ディレクトリを作り、マーケットプレイスで配布する | プロジェクト固有でなく、チームを超えて有用なとき |
| 管理対象設定 | 各マシンの管理対象設定ディレクトリの .claude/skills/（Linux では /etc/claude-code/.claude/skills/）。最も高い優先度 | 必須の標準、セキュリティ、コンプライアンス |

strictKnownMarketplaces の例（L05）:

```
"strictKnownMarketplaces": [
  {
    "source": "github",
    "repo": "acme-corp/approved-plugins"
  },
  {
    "source": "url",
    "url": "https://plugins.example.com/marketplace.json"
  }
]
```

スキルを持つカスタムサブエージェントのフロントマター（L05）:

```
---
name: frontend-security-accessibility-reviewer
description: "Use this agent when you need to review frontend code for accessibility..."
tools: Bash, Glob, Grep, Read, WebFetch, WebSearch, Skill
model: sonnet
color: blue
skills: accessibility-audit, performance-check
---
```

| 症状（L06） | 確かめること |
|---|---|
| トリガーされない | description に、実際の言い回しに合うトリガーフレーズを足す。言い回しを変えてテストする |
| 読み込まれない | SKILL.md が名前付きディレクトリの中にあるか。ファイル名が正確に SKILL.md か。`claude --debug` を実行する |
| 誤ったスキルが使われる | description が似すぎていないか。具体的に区別する |
| 隠れてしまっている | 優先順位を確認し、必要なら名前を変更するか、管理者に相談する |
| プラグインのスキルが見えない | `/plugin` で Installed と Errors を確認し、`/reload-plugins` を実行する。skills/ はプラグインのルートに置く |
| 実行時に失敗する | 依存関係、`chmod +x`、パス区切り（スラッシュ）を確認する |

### 注意点・限界
- `/agents` ウィザードのスクリーンショットは、本文によると Claude Code v2.1.198 で削除されたものです。
- 本文は、`claude plugin validate` に Claude Code v2.1.233 以降が必要と書いています。
- 本文は、`uv` でインストールする別の検証ツールが動画で紹介されていると書いていますが、その手順は本文にありません。
- 画像（Discover プラグイン画面、managed-settings.json など）の中身は、根拠にしていません。

### ポイントまとめ
共有はリポジトリ、プラグイン、管理対象設定。動かないときは validate と症状別の確認から。

### 確認の質問
構築したいスキルは、どの共有方法が最も合い、動かないときに最初に何を確かめますか。

-----
[toTop](#totoppage)
## 活用案
### 案1：個人の作業者の視点
直近の Claude Code とのやり取りを振り返り、同じことを繰り返し説明している指示を 1 つ選びます。たとえば PR 説明文の形式なら、~/.claude/skills に pr-description のようなディレクトリを作り、SKILL.md に name と description、指示を書きます。description には、何をするかと、いつ使うかを入れます。デフォルトブランチが main でなければ、スキル内の git diff のコマンドを直します。変更をコミットしたブランチで「自分の変更についてPR説明文を書いて」と頼み、毎回同じ形式で出るか確かめます。（272字）

### 案2：チームで標準を揃える視点
チームのコードレビューの標準やブランドガイドラインを、.claude/skills に置いてリポジトリにコミットします。クローンした人は追加のインストールなしで使え、更新は次のプルで全員に届きます。SKILL.md は 500 行未満に保ち、詳細は references/ などの別ファイルに分けます。サブエージェントにも使わせたいときは、カスタムサブエージェントの skills フィールドにスキルを列挙し、tools を指定するなら Skill も含めます。組織で必須にしたい標準だけを、管理対象設定に回します。（247字）

### 案3：動かないスキルを直す視点
スキルが期待どおりに働かないときは、まず claude plugin validate を実行し、フロントマターの構造の問題を先に除きます。次に、症状を見ます。トリガーされないなら description に実際の言い回しを足し、いくつかの言い方で試します。読み込まれないなら SKILL.md の場所とファイル名、claude --debug の出力を見ます。個人用スキルが無視されるなら、同名の Enterprise スキルを疑い、名前を変えます。共有の前にこの確認を手順として決めておくと、問題を早く見つけられます。（249字）

-----
[toTop](#totoppage)
