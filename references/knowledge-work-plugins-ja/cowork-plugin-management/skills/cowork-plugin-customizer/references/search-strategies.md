# 知識 MCP 検索戦略

[総合目次](../../../../README.md) ｜ [Coworkプラグインの管理](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/cowork-plugin-management/skills/cowork-plugin-customizer/references/search-strategies.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`cowork-plugin-management/skills/cowork-plugin-customizer/references/search-strategies.md`

# 知識 MCP 検索戦略

プラグインのカスタマイズ時に組織的なコンテキストを収集するためのクエリパターン。

## ツール名を見つける

**源制御:**
- 検索: "GitHub" または "GitLab" または "Bitbucket"
- 検索:「プルリクエスト」または「マージリクエスト」
- 参照:リポジトリリンク、CI/CDの言及

**プロジェクト管理:**
- で検索:「アサナ」または「ジラ」または「リニア」または「月曜日」
- 検索:「スプリント」と「チケット」
- 参照:タスクリンク、プロジェクトボードの言及

**チャット:**
- 検索:「Slack」または「Teams」または「Discord」
- 参照:チャンネルの言及、統合ディスカッション

**アナリティクス:**
- で検索:「データドッグ」または「グラファナ」または「ミクシュパンエル」
- 検索:「監視」または「観察性」
- 参照:ダッシュボードリンク、アラート構成

**デザイン:**
- 検索:「Figma」または「Sketch」または「Adobe XD」
- 参照: ファイルリンクの設計、手渡の議論

**マーケティング:**
- 検索:「Salesforce」または「HubSpot」
- 参照: 取引の言及、顧客の記録リンク

## 組織の価値の特定

**ワークスペース/プロジェクトID:**
- 既存の統合またはブックマークされたリンクを検索
- 管理者/セットアップのドキュメントを見る

**チーム会議:**
- 検索:「ストーリーポイント」または「推定」
- 検索:「ワークフロー」または「チケットステータス」
- エンジニアリングプロセスのドキュメントを探します

**チャネル/チーム名:**
- 検索:「スタンドアップ」または「エンジニアリング」または「リリース」
- チャネルのネーミングパターンを探します

## 知識MCPが利用できなくなった場合

知識がなければ、MCP が構成され、自動検出をスキップし、すべてのカテゴリの AskUserQuestion に直接進みます。注記: AskUserQuestion には、常にスキップボタンとカスタム回答用の無料のテキスト入力ボックスが含まれているため、オプションとして `None` または `Other` は含まれません。

---

<details>
<summary>原文を開く</summary>

````text
# Knowledge MCP Search Strategies

Query patterns for gathering organizational context during plugin customization.

## Finding Tool Names

**Source control:**
- Search: "GitHub" OR "GitLab" OR "Bitbucket"
- Search: "pull request" OR "merge request"
- Look for: repository links, CI/CD mentions

**Project management:**
- Search: "Asana" OR "Jira" OR "Linear" OR "Monday"
- Search: "sprint" AND "tickets"
- Look for: task links, project board mentions

**Chat:**
- Search: "Slack" OR "Teams" OR "Discord"
- Look for: channel mentions, integration discussions

**Analytics:**
- Search: "Datadog" OR "Grafana" OR "Mixpanel"
- Search: "monitoring" OR "observability"
- Look for: dashboard links, alert configurations

**Design:**
- Search: "Figma" OR "Sketch" OR "Adobe XD"
- Look for: design file links, handoff discussions

**CRM:**
- Search: "Salesforce" OR "HubSpot"
- Look for: deal mentions, customer record links

## Finding Organization Values

**Workspace/project IDs:**
- Search for existing integrations or bookmarked links
- Look for admin/setup documentation

**Team conventions:**
- Search: "story points" OR "estimation"
- Search: "workflow" OR "ticket status"
- Look for engineering process docs

**Channel/team names:**
- Search: "standup" OR "engineering" OR "releases"
- Look for channel naming patterns

## When Knowledge MCPs Are Unavailable

If no knowledge MCPs are configured, skip automatic discovery and proceed directly to AskUserQuestion for all categories. Note: AskUserQuestion always includes a Skip button and a free-text input box for custom answers, so do not include `None` or `Other` as options.
````

</details>
