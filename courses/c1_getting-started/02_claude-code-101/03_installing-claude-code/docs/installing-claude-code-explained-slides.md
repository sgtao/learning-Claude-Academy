---
title: Claude Codeのインストール（解説スライド）
palette: ocean
purpose: self-study
---
<!-- slide: title -->
# Claude Codeのインストール
subtitle: Claude Code 101 のレッスン 3。自分に合う入口を選んで、使い始める（取得日 2026-12-02）
badges: [レッスン, 製品を学ぶ]
---
<!-- slide: points -->
## 使うための前提
- **プラン**：Pro、Max、Ultra、Team、Enterprise のいずれか
- **別の手段**：Claude Console アカウント、または Amazon Bedrock などのクラウドプロバイダー経由のアクセス
- **無料プラン**：Claude Code は含まれていない
> ターミナル、Web、IDE のいずれでも、簡単にインストールできる
---
<!-- slide: points -->
## ターミナルでのインストール
- **macOS、Linux、WSL**：`curl -fsSL https://claude.ai/install.sh | bash`
- **Windows（PowerShell）**：`irm https://claude.ai/install.ps1 | iex`
- **Homebrew**：`brew install --cask claude-code`
- **winget**：`winget install Anthropic.ClaudeCode`
> Homebrew と winget は、デフォルトでは自動更新されない。Windows の CMD は別のコマンド（本文に記載）
---
<!-- slide: points -->
## インストールの後に
- **確認**：`claude` コマンドを実行できるはず。できなければ、新しいターミナルウィンドウを開く
- **起動**：プロジェクトディレクトリに移動して `claude` を実行する
- **初期設定**：カラーテーマ、サインイン、または API キーの使用
- **範囲**：実行したディレクトリと、すべてのサブフォルダにアクセスできる
> 組織が Claude Enterprise アカウントを持っているなら、必ずそのオプションを選ぶ
---
<!-- slide: points -->
## IDE・デスクトップ・Web
- **VS Code**：拡張機能を検索し、Anthropic による青い認証チェックマーク付きのものをインストール。再起動が必要な場合がある
- **JetBrains**：先にターミナルでインストールし、マーケットプレイスのプラグインを入れて IDE を再起動する
- **デスクトップ**：Claude Code が含まれ、ターミナルのインストールは不要。Code タブには有料プランが必要
- **Web**：`claude.ai/code`。デスクトップと同様に動作するが、GitHub リポジトリに限定される
---
<!-- slide: table -->
## どの入口を選ぶか
| 入口 | 向く場面 |
|---|---|
| ターミナル | 最先端を追う。新機能はまずここに投入される |
| IDE 統合 | エディタと一体で使う。ほぼ同等の体験 |
| デスクトップ | 他の作業中に、バックグラウンドで実行する |
| Web | GitHub リポジトリを通じて、リモートで作業する |
> どのように使うかは、自分次第
---
<!-- slide: summary -->
## まとめ
1. まず、有料プランなどのアクセス手段を確かめる
2. ターミナルで入れて、プロジェクトのディレクトリで claude を実行する
3. IDE・デスクトップ・Web は、作業のスタイルで選ぶ
---
<!-- slide: sources -->
## 出典と解説メモ
- [レッスンのページ（取得元）](https://academy.claude.com/ja/courses/claude-code-101/installing-claude-code) — 取得日 2026-12-02
- [解説メモ（README）](../README.md) — 要点と注意
- [解説メモ（体系的解説）](../02_explanation_memo.md) — 根拠の引用
