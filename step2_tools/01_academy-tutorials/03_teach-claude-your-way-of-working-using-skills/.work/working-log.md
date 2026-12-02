###### [toTopPage](../../README.md)
###### [toREADME](../README.md)
# 2-3 Skillsを使ってClaudeにあなたの仕事の進め方を教える

- 状態：完了（2026-11-24。M1 の実例）
- 種類：技術・ハウツー（手を動かして再現するチュートリアル）
- 所要：本文に書かれていない（学習メモの目安は 11 分。出典：01_sources/11_ref-effective-Claude-Learning/02_learning-memo.md）
- 原本の URL：https://academy.claude.com/ja/tutorials/teach-claude-your-way-of-working-using-skills（日本語版。2026-11-24 取得）

<!-- checks:start -->
## 検査の結果（`tools/page_readme.py` が更新する。最新）
- 確認日: 2026-11-25
- 解説メモ: `check_docs.py`（`--out-dir .work/intermediate`）で 12 PASS
- スライド: 9 枚／lint 0
- 数字の照合: 出典の無い数字 0 件
- リンク切れ: 0 件
- 印の件数: 解説メモの【補足】6・【推測】1、スライドの（要確認: 0
<!-- checks:end -->

## 入口
| 見るもの | リンク |
|---|---|
| 解説メモ一式の入口 | [README](../README.md) |
| 解説メモ | [02_explanation_memo.md](../02_explanation_memo.md) |
| FAQ（8 件） | [11_question_and_answer.md](../11_question_and_answer.md) |
| ガイド役のプロンプト | [12_LLM_prompts_as_guide.md](../12_LLM_prompts_as_guide.md) |
| 解説スライド（9 枚） | [HTML](../docs/teach-claude-your-way-of-working-using-skills-explained-slides.html)・[MD](../docs/teach-claude-your-way-of-working-using-skills-explained-slides.md) |
| 原本 | [原本（公開していない）](https://academy.claude.com/ja/tutorials/teach-claude-your-way-of-working-using-skills) |

## 検査の結果（2026-11-24。実際に出力を確認したもの）
- 解説メモ：check_docs C-1〜C-12 の 12 PASS
- スライド：mdss-convert の lint は error 0・warn 0。撮影 9 枚を全部目視（はみ出し 0）
- 数字の照合：スライドの数字 7 件がすべて原本か解説メモにある（出典の無い数字 0）
- リンク：このページ以下の Markdown の相対リンク切れ 0
- 印の件数：解説メモの【補足】6・【推測】1、スライドの（要確認: 0 件

## 確認していないこと
- 原本のリンク先（support.claude.com など）の中身。画像・動画（本文に無い）
- 手順を実際に自分のアカウントで操作した結果（Skill を作って動かす）
- 読み合わせは作成者（AI）が行ったもの（第三者の確認ではない）

## 作業の経緯（移行）
- 2026-11-25: 構造を移した（`.work/migrate-page-structure.sh`）。この README は旧構造のページ README の内容。リンクは .work/ から辿れる形に直した。検査の記述は移行前のもの（最新は「検査の結果」）
