###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：Model Context Protocol入門（レッスン原本の連結）
- `title`: Model Context Protocol入門（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/introduction-to-model-context-protocol
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 技術・ハウツー

-----
[toTop](#totoppage)
## レッスン一覧
Claude Academy の該当レッスンです。

- 1 : [L01 MCPの紹介（introducing-mcp）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol/introducing-mcp)
- 2 : [L02 MCPクライアント（mcp-clients）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol/mcp-clients)
- 3 : [L03 MCPでツールを定義する（defining-tools-with-mcp）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol/defining-tools-with-mcp)
- 4 : [L04 サーバーインスペクター（the-server-inspector）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol/the-server-inspector)
- 5 : [L05 クライアントの実装（implementing-a-client）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol/implementing-a-client)
- 6 : [L06 リソースの定義（defining-resources）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol/defining-resources)
- 7 : [L07 リソースへのアクセス（accessing-resources）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol/accessing-resources)
- 8 : [L08 プロンプトを定義する（defining-prompts）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol/defining-prompts)
- 9 : [L09 クライアントでのプロンプト（prompts-in-the-client）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol/prompts-in-the-client)
- 10 : [L10 MCPの振り返り（mcp-review）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol/mcp-review)

-----
[toTop](#totoppage)
## 概要
Claude Academy のコース「Model Context Protocol入門」の10レッスン（L01〜L10）を連結した資料。MCPが、ツール定義と実行の負担を専門のMCPサーバーへ移し、クライアントが通信を橋渡しする仕組みであることから始め、Python SDKによるドキュメント管理サーバーの構築を通して、ツール・リソース・プロンプトの定義、MCP Inspectorでのテスト、クライアント側の実装を順に扱う。最後に3つのプリミティブを、Claude・アプリ・ユーザーのどれが制御するかで使い分ける考え方を整理する。画像はURLのリンクのみで、図の中身は読んでいない（代替テキストの範囲で扱う）。

-----
[toTop](#totoppage)
## 生成AIの総括
### MCPは「実装の分担」と「誰が制御するか」を決める通信レイヤー
- 横断分析：
  - 実装の移し替え：L01〜L02で、ツールの定義と実行はMCPサーバーへ移り、MCPクライアントが通信を橋渡しする。自分のサーバーはその流れの設計に集中できる。
  - 3つの部品と制御者：L03・L06・L08で定義した、ツール・リソース・プロンプトは、L10で見るとClaude・アプリ・ユーザーという別々の制御者に対応し、機能の割り当て先を決める軸になる。
  - 定義、検査、接続の反復：ツール、リソース、プロンプトのどれも、サーバーでデコレータ定義、Inspectorで確認、クライアントで取得、という同じ順序で進む（L03〜L05、L06〜L07、L08〜L09）。
  - 環境の版差という落とし穴：SDKのバージョン1と2、Inspectorのバージョン1と2、起動コマンドの違い、CLIで選ぶ前にEnterを押すとクラッシュすることなど、動かす段階の注意が各所にある。
- 一言まとめ：MCPは、ツール・リソース・プロンプトの3つを、Claude・アプリ・ユーザーのどれが制御するかで分けて、実装の負担をMCPサーバーに任せる仕組みである。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/introduction-to-model-context-protocol)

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
- [解説スライド](./docs/introduction-to-model-context-protocol-explained-slides.html)
- [スライド原稿](./docs/introduction-to-model-context-protocol-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
