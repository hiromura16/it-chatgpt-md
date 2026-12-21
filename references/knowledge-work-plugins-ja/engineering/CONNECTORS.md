# 接続先と利用できる機能

[総合目次](../README.md) ｜ [ソフトウェア開発](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/CONNECTORS.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`engineering/CONNECTORS.md`

# コネクター

## ツールを表す記号の読み方

プラグイン内の `~~category` は、その分類で利用者が接続したツールを指す仮の表記です。例えば `~~source control` は、GitHub、GitLab、その他のMCPサーバーを備えたバージョン管理システム（VCS）を指します。

プラグインは**製品を問わず利用できる**設計です。手順ではソース管理、CI/CD、監視といった分類名でツールを指定します。`.mcp.json` には特定のMCPサーバーがあらかじめ設定されていますが、同じ分類の他のMCPサーバーも利用できます。

## このプラグインのコネクター

| 分類 | 仮の表記 | 付属のサーバー | その他の候補 |
|---|---|---|---|
| チャット | `~~chat` | Slack | Microsoft Teams |
| ソース管理 | `~~source control` | GitHub | GitLab、Bitbucket |
| プロジェクト管理 | `~~project tracker` | Linear、Asana、Atlassian（Jira/Confluence） | Shortcut、ClickUp |
| ナレッジベース | `~~knowledge base` | Notion | Confluence、Guru、Coda |
| 監視 | `~~monitoring` | Datadog | New Relic、Grafana、Splunk |
| インシデント管理 | `~~incident management` | PagerDuty | Opsgenie、Incident.io、FireHydrant |
| CI/CD | `~~CI/CD` | — | CircleCI、GitHub Actions、Jenkins、BuildKite |

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~source control` might mean GitHub, GitLab, or any other VCS with an MCP server.

Plugins are **tool-agnostic** — they describe workflows in terms of categories (source control, CI/CD, monitoring, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| Chat | `~~chat` | Slack | Microsoft Teams |
| Source control | `~~source control` | GitHub | GitLab, Bitbucket |
| Project tracker | `~~project tracker` | Linear, Asana, Atlassian (Jira/Confluence) | Shortcut, ClickUp |
| Knowledge base | `~~knowledge base` | Notion | Confluence, Guru, Coda |
| Monitoring | `~~monitoring` | Datadog | New Relic, Grafana, Splunk |
| Incident management | `~~incident management` | PagerDuty | Opsgenie, Incident.io, FireHydrant |
| CI/CD | `~~CI/CD` | — | CircleCI, GitHub Actions, Jenkins, BuildKite |
````

</details>
