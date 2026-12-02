# 作業ログ：c2-11-12 CI/CD統合とデプロイ（AIネイティブSDLCプレイブック のレッスン 12）

状態・検査の結果・確認していないこと・作業の経緯を書く。表紙（[../README.md](../README.md)）には要約だけを置く。

<!-- checks:start -->
## 検査の結果（`tools/page_readme.py` が更新する。最新）
- 確認日: 2026-12-03
- 解説メモ: `check_docs.py`（`--out-dir .work/intermediate`）で 12 PASS
- スライド: 8 枚／lint 0
- 数字の照合: 出典の無い数字 0 件
- リンク切れ: 0 件
- 印の件数: 解説メモの【補足】6・【推測】4、スライドの（要確認: 0
<!-- checks:end -->

## 確認していないこと
- 原本のリンク先の中身、動画。本文に出る設定名（allowManagedHooksOnly、allowManagedMcpServersOnly、allowManagedPermissionRulesOnly、dontAsk、PreToolUse、claude-code-action）は、原本の記載のまま写した。実際の製品の現在の仕様との照合は行っていない
- 手順を実際に自分の環境で操作した結果（claude -p のステップ、.mcp.json、フック、ロールバックの実行）
- 時点で変わる情報（設定名・対応クラウド・バージョン）は、原本の記載のまま写し、確認していない
- 本文にない点：ステージングで「フックが確認を求める」結果になったとき dontAsk モードでどう扱われるか、「制御帯」と別レッスンの「コントロールバンド」が同じ概念か（解説メモに【推測】で書いた）
- 読み合わせは作成者（AI）が行ったもの（第三者の確認ではない）。スライドは全 8 枚を撮影して一部を目視した（はみ出し 0。目視は 4・5 枚目）

## 作業の経緯
- 2026-12-03 作成（`tools/page_readme.py`）
- scaffold・assemble・check_docs はスクラッチパッドで実行し、最終ファイルを写した。out/ は .work/intermediate/ に置いた
- 原本（00_originals）の frontmatter の title は「(無題)」だったため、スクラッチの複製の title だけを「CI/CD統合とデプロイ（AIネイティブSDLCプレイブック レッスン 12）」にして scaffold した。00_originals は変更していない。01_source.md の本文は原本の本文と一致（check_docs の C-9 で確認）
- README の「## 本文」は、公開しない方針に合わせて原本の参照 URL への 1 行にした。スクラッチの check_docs は 12 PASS（その時点の README は 01_source.md へのリンクのまま）。写したあとの page_status も 12 PASS
- 本文に見出しが無いため、セクションは分割なし、グループは 1 つ
- 本文の食い違い：明確なものは見つからなかった。ステージングの「フックが確認を求めるか、main 上のパイプラインからは許可する」の扱いと、制御帯の呼び名は、本文にない点として【推測】で指摘した（直していない）
- 本文のコードに `${{ secrets… }}` があるが、C-4（プレースホルダ）は 12 PASS（コードブロックの中は見ない決まり）
- 内容の種類は 学習・ビジネス（台帳と同じ）。【補足】は例え話と、CI/CD・パイプライン・ランブック・MCP・フック・ブランチ保護・DORA・各クラウドの説明
- スライド 8 枚（mdss-convert v0.6.1、`--strict`、lint 0）。capture.mjs で撮影し、はみ出し 0
