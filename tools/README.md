# tools/ — 台帳・索引・検査のスクリプト

標準ライブラリだけで動く（Python 3.9 以上）。リポジトリのトップ（`03_outputs/`）から実行する。

| スクリプト | 用途 | いつ使うか |
|---|---|---|
| `ledger.py seed` | 台帳 `ledger.csv` を作る（71 ページ） | 初回だけ |
| `ledger.py refresh` | フォルダのあるページを検査し直し、台帳の検査結果と状態を更新（薄いページ・重複・失敗は手で決めた状態なので変えない） | ページを作った・直したあと |
| `ledger.py learned <ID> [日付]` | 学習済みの日を入れる | 学んだとき |
| `build_index.py` | 台帳から、`steps/README.md`（ステップの一覧）と、`00_index.md` の「## ステップ N：」の節の表と、索引のページ内の移動（先頭の toTopPage・冒頭の目次・各「## 」の前の toTop）と、各ステップ・まとまりの README の表だけを作り直す（それ以外の文章は触らない。手で直してよい。見出しを直したら目次が追いつく。`--check` で古さだけ確かめる）。索引が無いときだけ、ひな形から作る | 台帳を変えたあと |
| `check_index.py` | 台帳と索引の検査（状態の値・完了の条件・台帳に無いページ・索引と `steps/README.md` の古さ） | 毎回の最後 |
| `check_numbers.py <ページ>` | スライド（`docs/`）の数字が原本か解説メモにあるか | ページを作ったとき |
| `check_links.py [フォルダ]` | Markdown の相対リンク切れ | 毎回の最後 |
| `check_all.py` | 全 `test_*.py`、索引・リンク・コース・概要・プロンプトの検査、「完了」の全ページの `page_status`。1 つでも不合格なら終了コード 1（手元でだけ通る）。判定の検査は `test_check_all.py` | 一括の変更の後 |
| `check_prompts.py [フォルダ]` | LLM 用プロンプト：原本への依存、知識の字数と全体の上限、生成モデル、「範囲外の例」の語が原本に無いか、コードの行と括弧。検査の検査は `test_prompts.py` | プロンプトを作り直したあと |
| `page_status.py <ページ>` | 1 ページ分の検査結果（JSON） | 調べたいとき |
| `add_page.py <URL>` | 日本語版の URL 1 つを、取得・薄い判定・台帳への追加まで行う（止まる条件は 4 通り） | 台帳に無い新しいページを足すとき |
| `page_readme.py <ID>` / `--all` | 解説メモがあるページ：「## 本文」の行を原本へのリンクだけにし、01_source.md に toTop の区切りを置き、解説メモ 5 本の冒頭リンクをそろえ（`toTopPage`＝`../README.md`、`toREADME`＝`./README.md`）、表紙の最後に「解説資料」（スライド HTML・原稿 MD へのリンク）を足し（「状態と関連資料」は置かない）。コース表紙（courses の 00_course-overview）は、一覧の見出しを「## レッスン一覧」、紹介文を「Claude Academy の該当レッスンです。」にする、一覧の各行のリンク先は `courses/lessons.csv` の各レッスンの URL にする（検査は test_lesson_list.py）。検査の結果は画面に出す（ファイルには書かない。何度でも同じ結果）。解説メモが無いページ：README が無いときだけ作る（`--force` で作り直す） | ページを作ったあと |
| `source_nav.py` | 各ページの `01_source.md` の複製の本文に、toTop の区切り（`-----`／`[toTop](#totoppage)`）を置く。コードブロックの外の「## 」の見出しの直前と、ファイルの末尾だけ（「###」以下とコードの中には置かない。冒頭は変えない）。引数なしは過不足の確認、`--apply [--backup DIR]` で置く、`--strip` で取り除く。何度動かしても同じ。取り除くと元の本文に戻る | `page_readme.py` が呼ぶ。単独でも使える |
| `catalog.py [--due]` | 公開のサイトマップを取り、台帳の対象の消えた件数と、対象外の件数を報告（`catalog/` に記録）。`--due` は 30 日経過の判定 | 30 日ごと |
| `upgrade_explained.py <ページのフォルダ>` | 旧版のスキルで作った解説メモの形を、今の版にそろえる（本文は変えない） | 旧版のページを直すとき |
| `build_exam.py`（`--check`） | 模擬テストの画面 `exams/quiz.html` を作る（ひな形 `exam_template.html`、パーサ、`exams/sets.json`、`questions.md` の写しを 1 つにまとめる）。問題は、開くたびに `questions.md` から読む | 問題・ひな形・パーサを直したあと |
| `exam_parser.cjs check\|table\|json <questions.md>` | 模擬テストの正本を読むパーサ（画面と検査が同じものを使う）。`check` は書き方の誤りを行番号つきで出す。`table` は正解一覧の表を作る | 問題を直しているとき |
| `test_exam.py` | 模擬テストの書き方・正解の偏り・解説と参照のリンク（テーマ見出し）・下のボタン・`quiz.html` が最新か・画面の動作の検査。壊した入力で誤りが出ることも確かめる（Node が要る） | `build_exam.py` を動かしたあと |
| `test_exam_page.cjs` | 画面の動作の検査（読み込み・写しへの切り替え・リンク・進捗の引き継ぎ）。`test_exam.py` から呼ばれる | ひな形を直したとき |
| `build_topics.py`（`--check`） | 講義メモの索引 `topics.md` と、CCAO-F の試験ガイド軸の索引 `exams/ccao-f/guide_index.md`（対応は `guide_map.json`）を作る | 解説メモのテーマ見出し、問題の項目番号やリンクを直したあと |
| `test_topics.py` | 索引が全部の解説メモと 21 項目を載せ、最新で、見出しが実在するかの検査（印が公開用の HTML にあるかは `test_site.py`） | `build_topics.py` を動かしたあと |
| `test_structure.py` | 構造の移行スクリプト（記録として残す）と、表紙の更新の検査（見本の木と実物の木）。作業ログは作らない | 移行スクリプトや `page_readme.py` を直したとき |
| `test_source_nav.py` | `source_nav.py` の検査。区切りの位置、コードの中に置かないこと、取り除いて元に戻ること、何度でも同じこと、壊した入力で不合格になること。実物 138 本に区切りがそろっていること、check_docs（本文のハッシュ）が 12 PASS のままであること | 検査を直したあと |
| `test_regen.py` | 新しいページ（scaffold.py の出力の形）を `page_readme.py` が、このリポジトリの形（「## 本文」の行は原本へのリンクだけ、01_source.md に toTop の区切り）にすること。何度でも同じで、すでに直したページは変えないこと。表紙のセクション一覧の `./01_source.md#…` を参照 URL に直すこと。台帳を LF のまま書くこと | `page_readme.py` を直したあと |
| `compare_memo.py <現行> <新版>` | 現行と作り直した解説メモ・Q&A を機械で比べる（行数・字数・見出し・原本のコード名と数字の拾い方・原本に無い数字）。原本に無い数字があれば終了コード 1 | 解説メモを作り直したとき |
| `test_compare_memo.py` | `compare_memo.py` の検査（原本に無い数字・コード名の取りこぼし・ファイルの欠けを、わざと壊した入力で報告できること） | `compare_memo.py` を直したあと |
| `test_prompt_limit.py` | LLM 用プロンプト（12）の字数の上限の緩和（`common.SYSTEM_PROMPT_LIMIT`＝6000 字。`find_checker()` が返す check_docs の写しは、上限の行だけがスキルと違う。上限の内側は通り、上限を超えると不合格になること） | `find_checker()` や上限を直したあと |
| `memo.py groups [STEP]` | ステップごとの「まとまり」の名前だけの一覧 | 何があるか見たいとき |
| `memo.py pages [STEP] GROUP` / `pages -a [STEP]` | まとまりの中のページ（解説メモ）の一覧。`-a` は全ページ（STEP を付けるとそのステップだけ） | 読むページを探すとき |
| `memo.py info PAGE [--json]` | 表紙 `README.md` のフロントマター（題名・URL・取得日など。無いページは原本の frontmatter） | ページの素性を確かめるとき |
| `memo.py show PAGE [--only ...]` | 表紙 `README.md`・`.work/intermediate/09_input-memo.md`・`12_LLM_prompts_as_guide.md` を表示（09 か 12 が無いページは README と `01_source`、解説メモが無いページはページの README と原本） | 解説メモを読む・LLM に渡すとき |
| `test_docs.py` | README のコマンド例の検査（行末にコメントを付けない・行頭に空白を付けない・npm スクリプトはルート `.` を明示）。貼り付けて動くようにするため | README を直したとき |
| `test_index.py` | 索引の更新の検査（表の外の手書きは変わらない・台帳が変わった行だけ変わる・今の索引が毎回更新されない）。既存の 1 件が不合格（今の索引のひな形との差。直していない） | 索引の仕組みを変えたとき |
| `test_steps_layout.py` | ステップの配置（`steps/s<N>_<名前>/`）、ページ数（steps 73・courses 72）、`steps/README.md` の数と名前、作業ログが 0 本（R-1〜R-3） | ステップの配置や `steps/README.md` を直したとき |
| `test_site.py` | VitePress のサイトの検査（ビルドできる・リンク切れ 0・台帳の全ページが出る・スライドがコピーされる・`.work/` が出ない・base が効く。Node と `npm ci` が要る） | サイトの設定を直したとき、公開の前 |
| `test_memo.py` | `memo.py` の検査（見本の木と実物の木） | `memo.py` を直したとき |
| `check_overview.py` | `courses/README.md`（コース全体の概要）に、29 コースすべての行（ID・slug・所要時間・分野）と「学ぶ順」「所要時間」「既存」の列があるか | 概要ページを直したとき |
| `check_courses_memo.py` | 台帳で「完了」のコースの解説メモにモジュール名が漏れなくあるか（合格条件 4）と、差分の形の 11 コースの「共通／差分」の節と表があるか（条件 5） | コースの解説メモを直したとき |
| `test_checks.py` | 上の 2 つの検査の検査（壊した入力で不合格になることを確かめる） | 上の検査を直したとき |

解説メモの検査（`check_docs.py`）は、ced-skills の `ced-craft-explanation-docs` のものを使う（`page_status.py` が最新の版を探し、ページのフォルダを `--out-dir <ページ>/.work/intermediate` つきで検査する）。
check_docs は、冒頭を `./README.md` と決め打ちし、フォルダの外を指すリンクを不合格にする。このリポジトリは冒頭を `../README.md` にしているので、`page_status.py` は、ページのフォルダの複製の上で「冒頭リンクと表紙の『解説資料』の節」だけを check_docs の期待する形に戻して検査する（ほかの項目は本物のまま）。check_docs を手で直接かけると C-5 などで不合格になるので、`python3 tools/page_status.py <ページ>` を使う。
新しいページは、scaffold.py が作る表紙の「## 本文」の行（01_source.md へのリンクに「：入力 Markdown の複製…」が付いた形）と、toTop の区切りが無い 01_source.md から始まる。`page_readme.py <ID>` が、その行を原本へのリンクだけ（文言は「原本（Claude Academy）」か「原本（claude.ai）」、URL は台帳の url）にし、01_source.md の本文に toTop の区切りを置く（assemble.py は README.md と 01_source.md を書き換えない）。冒頭や節が元に戻ったときも `page_readme.py <ID>` で直す。

## URL を 1 つ追加する流れ
```bash
python3 tools/add_page.py <URL> --step 9 --group 01_added --kind 技術・ハウツー
# ここで解説メモとスライドを作る（learning-page スキル。解説メモは直下、スライドは docs/、中間ファイルは .work/intermediate/）
python3 tools/page_readme.py <ID>
python3 tools/ledger.py refresh && python3 tools/build_index.py && python3 tools/check_index.py && python3 tools/check_links.py
```

## 1 ページを作ったあとの流れ
```bash
# そのページの検査と状態を台帳に反映
python3 tools/ledger.py refresh
# 索引と README の表を作り直す
python3 tools/build_index.py
python3 tools/check_index.py && python3 tools/check_links.py
```

## 解説メモを引く（`memo.py`）
読むだけで、何も書き換えない。ツール自身の文言（見出し・ラベル・注記・エラー）は半角英数字記号で出す。
ファイルの内容、題名、台帳の値（状態など）は、そのまま（日本語のまま）出る。題名は「<ステップ名>_<まとまり名>_<解説メモの題名>」で表示する。
STEP は `1`・`s1_basics`・`basics`、GROUP は `01`・`01_academy-courses-claude-101`・`claude-101`、
PAGE は台帳の ID（`1-7`）・フォルダ名・slug・パス・名前の一部のどれでもよい（複数に当たると候補を出して止まる）。

```bash
# 全ステップの「まとまり」（名前だけ）
python3 tools/memo.py groups
# ステップ 3 だけ
python3 tools/memo.py groups 3
# ステップ 1 のまとまり 01 のページ
python3 tools/memo.py pages 1 01
# 全ページ（`pages -a 3` ならステップ 3 だけ）
python3 tools/memo.py pages -a
# フロントマター（--json で JSON）
python3 tools/memo.py info 1-7
# README ＋ out/09_input-memo.md ＋ 12_LLM_prompts_as_guide.md
python3 tools/memo.py show 1-7
# 一部だけ（readme input prompt source）
python3 tools/memo.py show 1-7 --only prompt
# 検査
python3 tools/test_memo.py
```

## ページのフォルダの形と、構造の移行
```
<ページ>/README.md（表紙）・00_originals/・01_source.md・02_explanation_memo.md・11_question_and_answer.md・12_LLM_prompts_as_guide.md
        docs/（スライドの MD と HTML）・.work/intermediate/（追跡しない。作業ログは R2 で廃止）
```
旧構造（`<slug>_explained/` の中に解説メモと `out/`、スライドがページ直下、ページ README に状態）からは、
`.work/migrate-page-structure.sh` で一度だけ移した（2026-11-25）。試しは `bash .work/migrate-page-structure.sh`、実行は `--apply`。
旧ページ README は（その時は `.work/working-log.md` に移り、R2 で削除した）、解説メモの README は表紙に、`out/` は `.work/intermediate/` に、スライドは `docs/` に移る（何も削除しない）。
