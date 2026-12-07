###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Messages API を使ったツール使用（レッスン原本の連結）
- `title`: Messages API を使ったツール使用（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/tool-use-with-the-messages-api
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 技術・ハウツー

-----
[toTop](#totoppage)
## レッスン一覧
Claude Academy の該当レッスンです。

- 1 : [L01 Claudeが選ぶツールを作成する（creating-tools-that-claude-picks）](https://academy.claude.com/ja/courses/tool-use-with-the-messages-api/creating-tools-that-claude-picks)
- 2 : [L02 厳格なツール使用：自分自身の呼び出しを拒否するのをやめる（strict-tool-use）](https://academy.claude.com/ja/courses/tool-use-with-the-messages-api/strict-tool-use)
- 3 : [L03 並列ツール呼び出し：レイテンシを削減する（parallel-tool-calling）](https://academy.claude.com/ja/courses/tool-use-with-the-messages-api/parallel-tool-calling)
- 4 : [L04 ツール呼び出しのストリーミング: 固まったスピナーとはもうお別れ（streaming-tool-calls）](https://academy.claude.com/ja/courses/tool-use-with-the-messages-api/streaming-tool-calls)
- 5 : [L05 コード実行：Claudeが自ら書いたコードを実行する（code-execution）](https://academy.claude.com/ja/courses/tool-use-with-the-messages-api/code-execution)
- 6 : [L06 ウェブ検索: 信頼できるサイトからの回答（web-search）](https://academy.claude.com/ja/courses/tool-use-with-the-messages-api/web-search)
- 7 : [L07 コンピューター操作: APIなしでデスクトップソフトウェアを自動化する（computer-use）](https://academy.claude.com/ja/courses/tool-use-with-the-messages-api/computer-use)
- 8 : [L08 ツール多用型ワークフローのコストを削減する（cut-the-cost-of-tool-heavy-workflows）](https://academy.claude.com/ja/courses/tool-use-with-the-messages-api/cut-the-cost-of-tool-heavy-workflows)
- 9 : [L09 自分のツールの修正を始めましょう（next-steps）](https://academy.claude.com/ja/courses/tool-use-with-the-messages-api/next-steps)

-----
[toTop](#totoppage)
## 概要
Claude Academy のコース「Messages API を使ったツール使用」の全 9 レッスン（クイズとバッジを除く）を連結した資料です。架空のエンジニアリングコンサルティング会社 Meridian を例に、Claude が正しいツールを選ぶためのツール定義と eval（L01）、入力をスキーマに一致させる strict: true（L02）、並列ツール呼び出し（L03）、ツール呼び出しのストリーミング（L04）を扱います。続いて、Anthropic 側で動くコード実行（L05）とウェブ検索（L06）、API のないソフト向けのコンピューター操作（L07）を学びます。最後に、入力トークンの計測、プログラムによるツール呼び出し、プロンプトキャッシュでコストを下げる方法（L08）と、自分の問題から直す進め方（L09）で締めます。コードと JSON が多く、図（画像）は URL のリンクのままで内容は読めていません。

-----
[toTop](#totoppage)
## 生成AIの総括
### Claude に見えるのは定義と結果だけ：直す場所は、そこから逆算する
- 横断分析：
  - 見えるものが決める：Claude は送った定義と返した結果だけを見る（L01）。そのため、誤ったツール選択は説明文、誤った入力の形はスキーマと strict、画面表示は受け取り方（stream）、コストは再送する中身、と原因の場所が分かれる。
  - 渡す単位をそろえる：並列では、すべての `tool_use` に対して 1 つの `tool_result` を、1 つのユーザーメッセージで返す（L03）。コード実行ではファイルを `container_upload` ブロックで（L05）、プログラムによるツール呼び出しではコンテナの ID を（L08）、決まった形で渡す。
  - 実行する主体を見分ける：コード実行・ウェブ検索は Anthropic 側で動き、ハンドラーが要らない（L05・L06）。コンピューター操作は、Claude が要求し、自分のプログラムが実行する（L07）。主体によって、書く部分と、守る部分（専用コンテナ、`confirm`）が変わる。
  - 測って 1 か所ずつ直す：eval で 14/30 から 26/30（L01）、`usage.input_tokens` で 606 から 47,905（L08）と、数字で効果を確かめる。直すのは、問題のある部分だけで、まず最も悩ませている問題から（L09）。
- 一言まとめ：Claude が見る定義と結果、そして送り返す形を整え、数字で測りながら、困っている問題から 1 か所ずつ直す。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/tool-use-with-the-messages-api)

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
- [解説スライド](./docs/tool-use-explained-slides.html)
- [スライド原稿](./docs/tool-use-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
