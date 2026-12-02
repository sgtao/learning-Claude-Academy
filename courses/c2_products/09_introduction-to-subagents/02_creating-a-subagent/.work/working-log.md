# 作業ログ：c2-09-02 サブエージェントを作成する（サブエージェント入門 レッスン 2）

状態・検査の結果・確認していないこと・作業の経緯を書く。表紙（[../README.md](../README.md)）には要約だけを置く。

<!-- checks:start -->
## 検査の結果（`tools/page_readme.py` が更新する。最新）
- 確認日: 2026-12-03
- 解説メモ: `check_docs.py`（`--out-dir .work/intermediate`）で 12 PASS
- スライド: 7 枚／lint 0
- 数字の照合: 出典の無い数字 0 件
- リンク切れ: 0 件
- 印の件数: 解説メモの【補足】5・【推測】2、スライドの（要確認: 0
<!-- checks:end -->

## 確認していないこと
- 原本の中の画像と動画の中身（/agents ウィザードの画面、色の選択の画面）
- 手順を実際に自分の環境で操作した結果（コマンドの出力、画面の表示）
- スライドの画面でのはみ出し（Browser pane は file: を開けないため、mdss-convert の lint 0 だけを確認）
- 読み合わせは作成者（AI）が行ったもの（第三者の確認ではない）

## 作業の経緯
- 2026-12-03 作成（`tools/page_readme.py`）
- scaffold・assemble・check_docs はスクラッチパッドで実行し、最終ファイルを写した。out/ は .work/intermediate/ に置いた
- 原本（00_originals）の frontmatter の title は「(無題)」だったため、スクラッチの複製の title だけを「サブエージェントを作成する（サブエージェント入門 レッスン 2）」にして scaffold した。00_originals は変更していない。01_source.md の本文は原本の本文と一致（check_docs の C-9 で確認）
- README の「## 本文」は、公開しない方針に合わせて原本の参照 URL への 1 行にした
- 本文の食い違い：はっきりした矛盾は見つからなかった。例の color（purple）と画像の説明（シアン）、画像の説明の code-reviewer と例の name、ウィザードの 4 つのモデルと model の説明の fable は、【推測】で指摘した（直していない）
- 1 回目の check_docs で 12 PASS
- 内容の種類は 学習・ビジネス（台帳と同じ）
- スライドは mdss-convert v0.6.1（`--strict`）で変換
