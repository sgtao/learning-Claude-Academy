###### [toTopPage](./README.md)
# CHANGELOG

Claude Academy 学習メモ（このリポジトリ）の版の記録。簡易版。新しい版を上に書く。
版の形式は `MAJOR.MINOR.PATCH`。タグは `v0.0.1` のように `v` を付ける。

-----
## 未リリース（v0-0-2 追補：フォルダ再編と作業ログの廃止）
- R1：ステップのフォルダを `steps/s<N>_<名前>/` へ移した（`d032e6e`。rename のみ＋パス修正。ページ数は変わらない）
- R2（準備）：作業ログを作らない形に直した（`b3fb85e`）。削除の前の最後のコミット `b3fb85e` には、作業ログ（`.work/working-log.md`）が 138 本（ステップ 66・コース 72）入っている。内容は `git show b3fb85e:<パス>` で取り出せる
- R2（削除）：済み（`be1cdd1` で 138 本を `git rm`、`8d43cdf` で .gitignore と test_docs の例外を外した）
- R3：`steps/README.md` を build_index.py が台帳から作る（check_index.py が古さを見る）。ステップの README の戻り先を `../README.md` に戻した。地図・ツールの説明・学習の形の説明を、移した後の形にそろえた。検査は `test_steps_layout.py`（R-1〜R-3）を追加

## [0.0.1] - 2026-11-25
claude.ai/learning（実体は Claude Academy）の学習ステップ 0〜4 を、ページごとに学んだ解説メモと、それを管理・公開する仕組みの最初の版。

### 成果物
- 台帳 `ledger.csv` に 73 ページ：完了 66、薄いページ 5、重複 1、失敗 1
  - ステップ 0（入口）6、ステップ 1（基礎 = Claude 101）15、ステップ 2（道具を整える）3、ステップ 3（職種で習熟・11 役割）42、ステップ 4（発展）5、追加（`step9_added`）2
- ページごとに、原本（`00_originals/`）・解説メモ 5 本・解説スライド（`docs/` に MD と HTML）・作業ログ（`.work/working-log.md`）。完了したページは、解説メモの検査 12 PASS・スライドの lint 0
- 全体の索引 `00_index.md`（台帳から作る）と、サイトマップの一覧と差分の記録 `catalog/`

### ブラウザで読む仕組み
- VitePress のサイト（`.vitepress/`、`index.md`、`package.json`）と、GitHub Pages への自動公開の設定（`.github/workflows/pages.yml`）。公開先は <https://sgtao.github.io/learning-Claude-Academy/>（2026-12-02 に表示を確認）
- 表紙の「解説資料」は、スライド HTML を新しいタブで開く

### 道具（`tools/`）
- 台帳・索引：`ledger.py`、`build_index.py`、`check_index.py`
- 取り込み・一覧：`add_page.py`（URL 1 件を取得から台帳まで）、`catalog.py`（一覧の差分）、`fetch_ledger.py`
- 検査：`check_numbers.py`（スライドの数字の出典）、`check_links.py`、`page_status.py`、`test_docs.py`・`test_index.py`・`test_memo.py`・`test_site.py`・`test_structure.py`
- 参照・案内：`memo.py`（解説メモを引く）、`guide.py`（学習の案内）
- 構造：`page_readme.py`（表紙・冒頭リンクの更新）、`upgrade_explained.py`（旧版の解説メモの形を直す）

### 経緯の要点
- 2026-11-24：フォルダ構成を `ステップ／まとまり／ページ` の 3 段にし、台帳・索引・検査を整備。過去の 21 ページを写し、ステップ 2・3・4 の 50 ページを作成
- 2026-11-25：ページの構造を変更（解説メモを直下、スライドを `docs/`、作業ログを `.work/`）。解説メモの冒頭リンクを `toTopPage`＝1 つ上の README、`toREADME`＝同じフォルダの README にそろえた。表紙の「状態と関連資料」の節を削除。VitePress と GitHub Pages の設定を追加

### 既知の制限（この版の時点）
- 数字の照合（`check_numbers.py`）は、10 未満の数字の誤りをほとんど検出できない（仕込み検査で 130 件中 1 件）
- 1-14（コースクイズ）は薄いページ、1-15（修了バッジ）は取得できず、README だけ

-----
