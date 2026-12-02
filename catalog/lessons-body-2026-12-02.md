# レッスンの本文の量（2026-12-02 取得。v0-0-2-M2）

- 数え方：tools/common.py の body_text_chars（ナビ・リンクだけの行・フッターを除く）。300 字未満を「薄い」
- 照合：一覧（catalog/courses-2026-12-02.json）の kind=lesson と、courses/lessons.csv の件数

| コース | ID | 一覧のレッスン | lessons.csv | 取得済 | 薄い | 失敗 | 一覧と差 |
|---|---|---:|---:|---:|---:|---:|---:|
| Claude Code 101 | c1-02 | 12 | 12 | 12 | 0 | 0 | 0 |
| Claude Tag入門 | c1-04 | 11 | 11 | 11 | 0 | 0 | 0 |
| Claude Platform 101 | c1-05 | 13 | 13 | 13 | 0 | 0 | 0 |
| 実践Claude Code | c2-06 | 9 | 9 | 9 | 0 | 0 | 0 |
| Model Context Protocol入門 | c2-07 | 10 | 10 | 10 | 0 | 0 | 0 |
| Model Context Protocol: 高度なトピック | c2-08 | 11 | 11 | 8 | 3 | 0 | 0 |
| サブエージェント入門 | c2-09 | 4 | 4 | 4 | 0 | 0 | 0 |
| Agent Skills入門 | c2-10 | 6 | 6 | 6 | 0 | 0 | 0 |
| AIネイティブSDLCプレイブック | c2-11 | 14 | 14 | 14 | 0 | 0 | 0 |
| Claude Enterpriseを自信を持って導入する：ロールアウトを形作る5つの決定 | c2-12 | 14 | 14 | 14 | 0 | 0 | 0 |
| 効果的な人間とエージェントのチームを構築する（ベータ） | c3-15 | 5 | 5 | 5 | 0 | 0 | 0 |
| ビルダーのためのAI活用力 | c3-16 | 9 | 9 | 9 | 0 | 0 | 0 |
| クリエイティブワークのためのAI活用力 | c3-17 | 8 | 8 | 8 | 0 | 0 | 0 |
| 教育者のためのAI活用力 | c3-18 | 4 | 4 | 4 | 0 | 0 | 0 |
| pK–12教育者のためのAI活用力 | c3-19 | 10 | 10 | 9 | 1 | 0 | 0 |
| pK-12向けAI活用力トレーナー養成 | c3-20 | 4 | 4 | 3 | 1 | 0 | 0 |
| AI活用力を教える | c3-21 | 7 | 7 | 7 | 0 | 0 | 0 |
| 非営利団体向けAI活用力 | c3-22 | 9 | 9 | 9 | 0 | 0 | 0 |
| 中小企業のためのAI活用力 | c3-23 | 8 | 8 | 8 | 0 | 0 | 0 |
| 学生向けAI活用力 | c3-24 | 5 | 5 | 5 | 0 | 0 | 0 |
| Claude APIで構築する | c4-25 | 67 | 67 | 67 | 0 | 0 | 0 |
| Messages API を使ったツール使用 | c4-26 | 9 | 9 | 9 | 0 | 0 | 0 |
| 評価（Evals）入門 | c4-27 | 4 | 4 | 4 | 0 | 0 | 0 |
| Amazon BedrockでのClaude | c4-28 | 65 | 65 | 65 | 0 | 0 | 0 |
| Google Cloud上のClaude | c4-29 | 66 | 66 | 66 | 0 | 0 | 0 |

- 合計（取り込んだ分）：取得済 379、薄い 5、失敗 0

## 薄いレッスン（300 字未満）

- c2-08 sampling-walkthrough：240 字
- c2-08 notifications-walkthrough：230 字
- c2-08 roots-walkthrough：241 字
- c3-19 explore：228 字
- c3-20 deck-and-facilitator-guide：226 字

未取得（M2 では取らない。PLAN の判断待ち）：claude-101（step1 の原本あり）、introduction-to-claude-cowork・ai-fluency-framework-foundations・ai-capabilities-and-limitations（既存の台帳行と URL が重なる。扱いを確認中）

