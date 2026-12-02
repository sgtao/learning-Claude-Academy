###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# FAQ：Agent Skills入門（レッスン原本の連結）
- `title`: Agent Skills入門（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/introduction-to-agent-skills

-----
[toTop](#totoppage)
## FAQ｜グループ1：Skillsの基本
### 1. Skill はいつ読み込まれますか
- **質問**：Skill は、どのタイミングで読み込まれますか。
- **回答**：依頼が Skill の説明と重なったときに読み込まれます。すべての会話に読み込まれる CLAUDE.md とは違います。
- **具体例**：「この関数が何をするか説明して」という依頼は、図解を使ってコードを説明する Skill と重なるため、その Skill が使われる、と本文は例を挙げています。
- **該当箇所**：L01 Skillsとは？（what-are-skills）の本文：「Skillはオンデマンドで読み込まれます」。

### 2. 同じ名前の Skill は、どれが使われますか
- **質問**：個人用と会社の Skill が同じ名前のとき、どちらが使われますか。
- **回答**：Enterprise、Personal、Project の順で優先されます。
- **具体例**：会社の code-review と個人用の code-review があれば、会社のものが優先されると本文は説明しています。
- **該当箇所**：L02 最初のスキルを作成する（creating-your-first-skill）の本文：「確認を求めることなくそのまま読み込まれます」。

### 3. SKILL.md はどのくらいの長さにすべきですか
- **質問**：SKILL.md の長さの目安はありますか。
- **回答**：500 行未満に保つことを勧めています。詳しい内容は、参照ファイルに分けます。
- **具体例**：アーキテクチャの詳細は architecture-guide.md に分け、必要なときだけ読み込ませる、と本文は例を挙げています。
- **該当箇所**：L03 設定と複数ファイルスキル（configuration-and-multi-file-skills）の本文：「SKILL.mdは500行未満に保ちます」。

-----
[toTop](#totoppage)
## FAQ｜グループ2：他の機能との比較
### 4. CLAUDE.md と Skills は、どう使い分けますか
- **質問**：常に適用する標準と、必要なときの知識は、どう分けますか。
- **回答**：常に適用する標準は CLAUDE.md、必要なときの知識は Skills に置きます。
- **具体例**：TypeScript の strict モードのような標準は CLAUDE.md に書く、と本文は例を挙げています。
- **該当箇所**：L04 Skillsとその他のClaude Code機能の比較（skills-vs-other-claude-code-features）の本文：「CLAUDE.mdは常にすべての会話に読み込まれます」。

### 5. フックと Skills の違いは何ですか
- **質問**：フックと Skills は、何が違いますか。
- **回答**：フックはイベントに応じて発火し、Skills は依頼に応じて有効になります。
- **具体例**：ファイル保存のたびに、リンターを走らせるのはフックの役割だと本文は例を挙げています。
- **該当箇所**：L04 Skillsとその他のClaude Code機能の比較（skills-vs-other-claude-code-features）の本文：「イベント駆動型です（ファイル保存やツール呼び出し時に発火します）」。

-----
[toTop](#totoppage)
## FAQ｜グループ3：共有と問題の直し方
### 6. Skill をチームで共有するには、どうしますか
- **質問**：チームに Skill を共有する、一番簡単な方法は何ですか。
- **回答**：.claude/skills に置いてリポジトリにコミットすると、クローンした人が自動的に使えます。
- **具体例**：チームのコーディング標準は、この方法に向くと本文は挙げています。
- **該当箇所**：L05 スキルを共有する（sharing-skills）の本文：「リポジトリをクローンすれば誰でもそれらを利用できます」。

### 7. トラブルの最初に、何を確かめますか
- **質問**：Skill がうまく動かないとき、最初に何をしますか。
- **回答**：claude plugin validate で、SKILL.md の構造を確かめます。Claude Code v2.1.233 以降が必要です。
- **具体例**：フロントマターが正しく解析できないファイルを、validate が見つけると本文は説明しています。
- **該当箇所**：L06 スキルのトラブルシューティング（troubleshooting-skills）の本文：「Claude Code v2.1.233 以降が必要です」。

### 8. 説明（description）が効かないときは、どうしますか
- **質問**：スキルが呼ばれないとき、何を直しますか。
- **回答**：説明に、ユーザーが実際に使う言い回しを足します。
- **具体例**：「なぜこれは遅いの？」のような言い回しを説明に含めて、いくつかの言い方で試す、と本文は例を挙げています。
- **該当箇所**：L06 スキルのトラブルシューティング（troubleshooting-skills）の本文：「Claudeはセマンティックマッチングを使用するため」。

-----
[toTop](#totoppage)
