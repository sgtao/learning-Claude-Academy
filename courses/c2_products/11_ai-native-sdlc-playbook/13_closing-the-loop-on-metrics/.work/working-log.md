# 作業ログ：c2-11-13 メトリクスのループを閉じる（AIネイティブSDLCプレイブック のレッスン 13）

状態・検査の結果・確認していないこと・作業の経緯を書く。表紙（[../README.md](../README.md)）には要約だけを置く。

<!-- checks:start -->
## 検査の結果（`tools/page_readme.py` が更新する。最新）
- 確認日: 2026-12-03
- 解説メモ: `check_docs.py`（`--out-dir .work/intermediate`）で 12 PASS
- スライド: 8 枚／lint 0
- 数字の照合: 出典の無い数字 0 件
- リンク切れ: 0 件
- 印の件数: 解説メモの【補足】5・【推測】5、スライドの（要確認: 0
<!-- checks:end -->

## 確認していないこと
- 原本のリンク先の中身（Agent SDK の概要、Claude Tag の紹介ページ）、動画
- 手順を実際に自分の環境で操作した結果（検出スクリプト、bands.yaml、スケジュール済みジョブ、ロールバック、eval の実行）
- 時点で変わる情報：Claude Tag（パブリックベータ、現在 Slack で利用可能）は原本の記載のまま写した。検索での確認は行っていない
- 本文にない点：頻度の数字がベル曲線を前提にする点が 5xx 率に当てはまるか、2σの診断ツールの Bash（gh run view *）が参照だけか、Claude Tag が Microsoft Teams で使えるか（解説メモに【推測】で書いた）
- 読み合わせは作成者（AI）が行ったもの（第三者の確認ではない）。スライドは全 8 枚を撮影し（はみ出し 0）、4・5・6 枚目を目視した

## 作業の経緯
- 2026-12-03 作成（`tools/page_readme.py`）
- scaffold・assemble・check_docs はスクラッチパッドで実行し、最終ファイルを写した。out/ は .work/intermediate/ に置いた
- 原本（00_originals）の frontmatter の title は「Intent: status endpoint 5xx after release 4f2c9e1」（本文中の intent.md の例の題）だったため、スクラッチの複製の title だけを「メトリクスのループを閉じる（AIネイティブSDLCプレイブック レッスン 13）」にして scaffold した。00_originals は変更していない。01_source.md の本文は原本の本文と一致（check_docs の C-9 で確認）
- README の「## 本文」は、公開しない方針に合わせて原本の参照 URL への 1 行にした。スクラッチの check_docs は 12 PASS（その時点の README は 01_source.md へのリンクのまま）。写したあとの page_status も 12 PASS
- 本文に見出しが無いため、セクションは分割なし、グループは 1 つ
- 本文の食い違い：明確なものは見つからなかった。頻度の数字（約6回に1回、44回に1回、740回に1回、月720回での回数）の再計算は整合した（720÷6、720÷44、720÷740）。ただし、ベル曲線の前提、2σの「読み取り専用」とツールの関係、Claude Tag の対応先は本文にない点として【推測】で指摘した（直していない）
- C-8（引用の照合）が空振りしないことを、複製の引用を 1 字変えて確認した（11 PASS / 1 FAIL になった）
- 内容の種類は 学習・ビジネス（台帳と同じ）。【補足】は例え話と、ヘッドレス・トリアージ・eval・cron・Webhook・5xx の用語説明
- スライド 8 枚（mdss-convert v0.6.1、`--strict`、lint 0）。capture.mjs で撮影し、はみ出し 0
