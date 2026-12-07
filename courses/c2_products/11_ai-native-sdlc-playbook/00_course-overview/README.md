###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 資料：AIネイティブSDLCプレイブック（レッスン原本の連結）
- `title`: AIネイティブSDLCプレイブック（レッスン原本の連結）
- `url`: https://academy.claude.com/ja/courses/ai-native-sdlc-playbook
- `source_format`: html
- `retrieved_at`: 2026-12-02
- `profile`: article
- `content_type`: 技術・ハウツー

-----
[toTop](#totoppage)
## レッスン一覧
Claude Academy の該当レッスンです。

- 1 : [L01 何が変わり、どこから始めるか（introduction）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/introduction)
- 2 : [L02 intent.mdとして記録する（capture-intent）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/capture-intent)
- 3 : [L03 要件と設計（requirements-and-design）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/requirements-and-design)
- 4 : [L04 Claude Codeのプランモードをデフォルトの出発点にする（plan-mode）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/plan-mode)
- 5 : [L05 CLAUDE.mdについて（claude-md）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/claude-md)
- 6 : [L06 組織の知識としてのSkills（skills-as-institutional-knowledge）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/skills-as-institutional-knowledge)
- 7 : [L07 並列セッションとサブエージェント（parallel-sessions-and-subagents）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/parallel-sessions-and-subagents)
- 8 : [L08 Claudeにフィードバックループを与える（give-claude-a-feedback-loop）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop)
- 9 : [L09 CIにおける継続的評価（continuous-evals-in-ci）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/continuous-evals-in-ci)
- 10 : [L10 PRレビューループにおけるAI（ai-in-the-pr-review-loop）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/ai-in-the-pr-review-loop)
- 11 : [L11 承認ゲートとしてのフック（hooks-as-approval-gates）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/hooks-as-approval-gates)
- 12 : [L12 CI/CD統合とデプロイ（ci-cd-integration-and-deployment）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/ci-cd-integration-and-deployment)
- 13 : [L13 メトリクスのループを閉じる（closing-the-loop-on-metrics）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/closing-the-loop-on-metrics)
- 14 : [L14 結びの言葉とリソース（closing-thoughts-and-resources）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook/closing-thoughts-and-resources)

-----
[toTop](#totoppage)
## 概要
SDLCの計画・設計・構築・テスト・デプロイ・保守の6段階を、Claudeを前提にした「AIネイティブSDLC」へ移すプレイブック。各プレイは、何が変わるか・使い始め方・具体的な手順・ガバナンス上の考慮事項・効果を測定する方法を持ち、前提条件で結ばれる。保険会社の顧客ポータルにクレームのステータス表示を足す変更を例に、intent.md・spec.md・plan.md、CLAUDE.md・Skills・サブエージェント、フィードバックループとCIのeval、PRレビュー、承認ゲートとしてのフックと管理設定、MCPによるデプロイ、制御帯域の逸脱から新しいintent.mdを書く監視までを、コード例と指標つきで示す。

注意：変換は direct で、依存関係グラフは画像のリンクのまま（代替テキストだけ読める）。リンクに「新しいタブで開きます」の文言が残る。

-----
[toTop](#totoppage)
## 生成AIの総括
### 成果物でつなぎ、ゲートで止め、ループで戻す開発ライフサイクル
- 横断分析：
  - 成果物の連鎖：intent.md・spec.md・plan.mdがGitに残り、計画はspec.mdの要件番号を、PRレビューはplan.mdを引くので、後の段階が前の段階と照合できる。
  - 助言と強制の二層：CLAUDE.mdとSkillsはClaudeが従う可能性を高める層で、フック・PRの必須チェック・管理設定が違反を止める決定論的な層として背後に置かれる。
  - 人間の位置の移動：人間はコードを1行ずつ書き読む役から、意図の確定・計画の承認・本番リリースの承認・発見のトリアージといった判断の役へ移り、責任は人間に残る。
  - ループの閉じ方：決定的なスクリプトが逸脱を検出し、Claudeが新しいintent.mdを書き、修正の後にevalが残るので、インシデントが次の作業と回帰テストの入口になる。
- 一言まとめ：Claudeを速く動かすほど、成果物とゲートと評価で「どこまで任せ、どこで人間が判断するか」を設定として書いておく必要がある。

-----
[toTop](#totoppage)
## 本文
- [原本（Claude Academy）](https://academy.claude.com/ja/courses/ai-native-sdlc-playbook)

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
- [解説スライド](./docs/ai-native-sdlc-playbook-explained-slides.html)
- [スライド原稿](./docs/ai-native-sdlc-playbook-explained-slides.md)
<!-- slides:end -->

-----
[toTop](#totoppage)
