# 接続先と利用できる機能

[総合目次](../README.md) ｜ [業務運用](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/CONNECTORS.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`operations/CONNECTORS.md`

# コネクター

## ツールを表す記号の読み方

プラグイン内の `~~category` は、その分類で利用者が接続したツールを指す仮の表記です。例えば `~~ITSM` は、ServiceNow、Zendesk、その他のMCPサーバーを備えたサービス管理ツールを指します。

プラグインは**製品を問わず利用できる**設計です。手順ではITSM、プロジェクト管理、ナレッジベースといった分類名でツールを指定します。`.mcp.json` には特定のMCPサーバーがあらかじめ設定されていますが、同じ分類の他のMCPサーバーも利用できます。

## このプラグインのコネクター

| 分類 | 仮の表記 | 付属のサーバー | その他の候補 |
|---|---|---|---|
| カレンダー | `~~calendar` | Google カレンダー | Microsoft 365 |
| チャット | `~~chat` | Slack | Microsoft Teams |
| メール | `~~email` | Gmail、Microsoft 365 | — |
| ITサービス管理 | `~~ITSM` | ServiceNow | Zendesk、Freshservice、Jira Service Management |
| ナレッジベース | `~~knowledge base` | Notion、Atlassian（Confluence） | Guru、Coda |
| プロジェクト管理 | `~~project tracker` | Asana、Atlassian（Jira） | Linear、monday.com、ClickUp |
| 調達管理 | `~~procurement` | — | Coupa、SAP Ariba、Zip |
| オフィス製品群 | `~~office suite` | Microsoft 365 | Google Workspace |

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~ITSM` might mean ServiceNow, Zendesk, or any other service management tool with an MCP server.

Plugins are **tool-agnostic** — they describe workflows in terms of categories (ITSM, project tracker, knowledge base, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| Calendar | `~~calendar` | Google Calendar | Microsoft 365 |
| Chat | `~~chat` | Slack | Microsoft Teams |
| Email | `~~email` | Gmail, Microsoft 365 | — |
| ITSM | `~~ITSM` | ServiceNow | Zendesk, Freshservice, Jira Service Management |
| Knowledge base | `~~knowledge base` | Notion, Atlassian (Confluence) | Guru, Coda |
| Project tracker | `~~project tracker` | Asana, Atlassian (Jira) | Linear, monday.com, ClickUp |
| Procurement | `~~procurement` | — | Coupa, SAP Ariba, Zip |
| Office suite | `~~office suite` | Microsoft 365 | Google Workspace |
````

</details>
