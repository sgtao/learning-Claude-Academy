###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 模擬テスト

認定試験の非公式の予想問題を置きます。

| 試験 | 問題数 | 開く |
|---|---|---|
| CCAR-F（Claude Certified Architect – Foundations） | 30 | [ブラウザで解く](./quiz.html?set=ccar-f)　／　[ccar-f](./ccar-f/README.md) |
| CCAO-F（Claude Certified Associate – Foundations） | 70 | [ブラウザで解く](./quiz.html?set=ccao-f)　／　[ccao-f](./ccao-f/README.md) |

講義メモを探すときは、テーマの一覧（[講義メモの索引](../topics.md)）か、試験ガイドの項目から引く一覧（[CCAO-F の索引](./ccao-f/guide_index.md)）を使います。

## 問題を直す・足す・消す

問題の正本は、各フォルダの `questions.md` です。画面（`quiz.html`）は、開くたびに `questions.md` を読みます。

1. `questions.md` をエディタで直します。1 問は、問題編の `### Q1（場面）` と、解答・解説編の `### Q1 正解 A（1.1 テーマ名）` の 2 か所です。
2. 画面の「手元の MD を開く」で、直したファイルを選ぶと、その場で解いて確かめられます。書き方の誤りは、行番号と問題番号つきで出ます。
3. 次の `table` で、正解一覧の表を作り直して貼り替え、`check` で「誤り 0、注意 0」を確かめます（表は解説の見出しから作るので、正解を変えたときも、見出しを直してから作り直します）。

```bash
node tools/exam_parser.cjs table exams/ccar-f/questions.md
node tools/exam_parser.cjs check exams/ccar-f/questions.md
```

4. 画面に同梱する写しを作り直し、検査します。

```bash
python3 tools/build_exam.py
python3 tools/test_exam.py
```

- 足すとき：番号は、最後の次を使います。
- 消すとき：2 か所とも消します。残りの番号は、詰めなくてかまいません（詰めると、番号が変わった問題の、解いた記録が消えます）。
- 問題の数が変わったとき：`questions.md` の題と「配分」の表（問題数・合計・問題番号）、そのフォルダの `README.md` の題、このページの表の問題数を直します。直し忘れは、検査が知らせます。
- 使えない書き方：コードの枠（```）、字下げした箇条書き、問題や解説の途中の `---`。
- `main` に push すると、公開サイトの問題もそのまま変わります。push の前に、3 と 4 を済ませます。
- 解説から、このリポジトリの解説へリンクするときは、解説メモのテーマ見出しを指します（例：`../../courses/…/02_explanation_memo.md#テーマ-…`）。行き先は `topics.md` から写します。内容の合うテーマがない問題には、リンクを付けません。
- 「参照」の節の各行には、講義メモを併記します。合う講義がない行は、`tools/test_exam.py` の一覧に名前を書きます。
- リンクを直した後は、`python3 tools/build_topics.py` で索引を作り直します。
