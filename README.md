# Claude Academy 学習メモ（learning-Claude-Academy）

Claude の公式学習ページ（claude.ai/learning、実体は Claude Academy）を、ページごとに学び、まとめたリポジトリ。
ページごとに「解説メモ 5 本 → 解説スライド」があり、全体は台帳と索引で管理する。学び方の切り口は 2 つあり、同じ学習を別の側から整理している。
- **ステップ**（`steps/`）：学ぶ順（0 入口 → 4 発展）に、ページ 1 件ずつ
- **コース**（`courses/`）：Academy のコース 29 件ごと（コース単位の解説メモ 1 式。優先のコースはレッスンごとの 1 式も持つ）

**公開ページ（ブラウザで読む）：<https://sgtao.github.io/learning-Claude-Academy/>**

## まず見る場所
| 知りたいこと | 開くもの |
|---|---|
| 全ページの一覧と、作成の状態 | [00_index.md](./00_index.md)（台帳から作る索引） |
| 学ぶ順番（5 つのステップ） | [steps/README.md](./steps/README.md)（ステップの一覧）と、下の「フォルダの見方」 |
| 模擬テスト（認定試験の非公式の予想問題） | [exams/README.md](./exams/README.md) |
| コース（Academy の 29 コース、分野 c1〜c4） | [courses/README.md](./courses/README.md) |
| あるページの解説 | `steps/s*/<まとまり>/<ページ>/README.md`（そこから解説メモ・スライドへ） |
| ページの状態を直す・学習済みにする | [ledger.csv](./ledger.csv)（正本）と [tools/README.md](./tools/README.md) |

## フォルダの見方
```
learning-Claude-Academy/
├── README.md              この地図
├── index.md               公開サイトのトップページ（VitePress）
├── 00_index.md            索引（表は ledger.csv から自動で作る。表の外の文章は手で直してよい）
├── CHANGELOG.md           版の記録（0.0.1〜）
├── ledger.csv             台帳。145 行（ステップ 73 ページ・コース 72 ページ）の ID・場所・状態・検査結果・学習済みの日（正本）
├── steps/                 ステップ（学ぶ順。ステップごとに s<N>_<名前>/）
│   ├── README.md          ステップの一覧（台帳から作る。ページ数と完了数）
│   ├── s0_intro/          ステップ 0：入口
│   ├── s1_basics/         ステップ 1：基礎（Claude 101 の 15 ページ）
│   ├── s2_tools/          ステップ 2：道具を整える
│   ├── s3_roles/          ステップ 3：職種で習熟（11 役割・42 ページ）
│   ├── s4_advanced/       ステップ 4：発展
│   └── s9_added/          ステップ 9：追加（台帳の対象外で、URL を渡して作ったもの）
├── courses/               コース（Academy の 29 コース。分野ごとに c<N>_<名前>/ の下に、コース単位のページ）
│   ├── README.md          29 コースの概要（学ぶ順・所要時間・既存ステップとの対応）
│   ├── lessons.csv        レッスン 411 件の一覧（Claude 101・Cowork 入門の 27 件を除く）
│   ├── c1_getting-started/  旅を始める
│   ├── c2_products/         製品を学ぶ
│   ├── c3_ai-fluency/       AI に精通する
│   └── c4_api/              API で構築する
├── catalog/               Academy の一覧（サイトマップ）の取得結果と、前回との差分の記録
├── tools/                 台帳・索引・検査・参照のスクリプト（tools/README.md）
├── .vitepress/            ブラウザで読むための VitePress の設定（config.mjs）。index.md・package.json・.github/workflows/pages.yml とあわせて使う
├── .github/workflows/     GitHub Pages への自動公開（pages.yml）
└── .work/                 一度きりの移行スクリプトの記録
```

ステップの中は、いつも同じ 3 段になっている。

```
steps/s1_basics/                          ← ステップ
└── 01_academy-courses-claude-101/     ← まとまり（関連するページ。README に一覧）
    └── 07_working-with-skills/        ← ページ（1 ページ分）
        ├── README.md                  表紙（タイトル、概要、AI の総括、各資料へのリンク、末尾の「解説資料」＝スライド HTML・原稿 MD へのリンク）
        ├── 00_originals/              原本（取得したままの本文。frontmatter 付き）
        ├── 01_source.md               解説メモ一式（本文の複製）
        ├── 02_explanation_memo.md     解説メモ
        ├── 11_question_and_answer.md  FAQ
        ├── 12_LLM_prompts_as_guide.md LLM 用プロンプト
        ├── docs/
        │   ├── working-with-skills-explained-slides.html   解説スライド
        │   └── working-with-skills-explained-slides.md     スライドの原稿（これを直して HTML を作り直す）
        └── .work/                     中間ファイル（スキルの作業用。git では追跡しない）
```

コースの中は、コース単位の 1 式（`00_course-overview/`）と、優先のコースだけレッスン単位の 1 式を持つ。

```
courses/c2_products/                      ← コースの区分
└── 06_claude-code-in-action/             ← コース（1 コース分）
    ├── README.md                         コースの表紙
    ├── 00_course-overview/               コース単位の 1 式（README・解説メモ 5 本・docs/ のスライド）
    └── 01_<レッスン>/                    レッスン単位の 1 式（優先のコースだけ。ページと同じ形）
```

解説メモ 5 本の冒頭リンクは統一：`toTopPage` は 1 つ上（まとまり）の `../README.md`、`toREADME` は同じフォルダの `./README.md`（README 自身も自分を指す）。
解説メモがないページ（薄いページ・取得失敗・重複）は、`README.md`（ページの説明）と `00_originals/` だけを置く。

番号（`01_`、`02_`…）は並び順で、学ぶ順と台帳の順にそろえてある。ステップの番号は台帳の `step` 列と同じ（フォルダ名は `s<番号>_<名前>`。`step` 列の値は 0・1・2・3・4・9）。

## ブラウザで読む（VitePress と GitHub Pages）
この Markdown を、そのまま VitePress のサイトにして読める（Markdown は写さない。サイドバーは台帳 `ledger.csv` から作る）。

```bash
# 初回だけ（Node.js 20 以上）
npm ci
# 手元で開く（http://localhost:5173/）。保存すると自動で更新される
npm run docs:dev
# 公開用に作る（.vitepress/dist/）。リンク切れがあると失敗する
npm run docs:build
# ビルドと中身の検査（一時フォルダに出す）
python3 tools/test_site.py
```

- コマンドは 1 行ずつ貼り付ける（行末の `# …` を付けて実行しない。zsh は `#` 以降を引数にして、`npm run docs:dev # …` だと表示されないことがある）。
- 出るもの：ステップ・まとまり・ページの README と解説メモ・FAQ・LLM 用プロンプト・原本、スライド（HTML）、`tools/README.md`。出ないもの：`.work/` の中間ファイル、スライドの原稿 MD、`catalog/`。
- 表紙の「解説スライド」は新しいタブでスライド（HTML）を開く。「スライド原稿」（`docs/*-slides.md`）は、サイトには出さないので、GitHub 上のファイルを開く（VitePress は `.html` へのリンクを自分のページとして処理し、同名の原稿 MD を出してしまうため、リンクの描画で振り分けている）。
- ページを足したら、台帳を更新（`tools/ledger.py refresh`）すれば、サイドバーに出る。設定は `.vitepress/config.mjs`。

**GitHub Pages**：`main` に push すると `.github/workflows/pages.yml` がビルドして公開する。公開先は <https://sgtao.github.io/learning-Claude-Academy/>（`https://<ユーザー名>.github.io/<リポジトリ名>/`）。
最初の 1 回だけ、リポジトリの Settings → Pages → Build and deployment → Source を「GitHub Actions」にする（コマンドなら下）。

```bash
gh api -X POST repos/<ユーザー名>/<リポジトリ名>/pages -f build_type=workflow
```

## 状態の意味
`未着手`／`取得済`／`作成中`／`完了`（解説メモ 12 PASS・スライド lint 0・数字とリンクの検査が通った）／`薄いページ`（本文が 300 字未満で作らない）／`重複`（同じページが別の場所にある）／`失敗`（取得できない）／`要確認`（検査が通らない）

## 著作権・位置づけ
原文（Claude Academy の各ページ）の著作権は Anthropic PBC にある（各ページのフッターに「© 2026 Anthropic PBC」と表示）。このリポジトリは、学習のために個人が要約・解説した非公式のメモで、Anthropic 社の公式資料ではない。原本の本文は載せず、台帳の URL から原文を参照する。

## 読むときの注意
内容は 2026-11-15〜12-02 に取得した時点のもの。所要時間・プラン条件は、使う前に公式ページで確かめる。
