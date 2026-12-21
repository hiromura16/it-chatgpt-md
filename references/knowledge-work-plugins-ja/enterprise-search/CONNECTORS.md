# 接続先と利用できる機能

[総合目次](../README.md) ｜ [社内横断検索](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/enterprise-search/CONNECTORS.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`enterprise-search/CONNECTORS.md`

# コネクター

## ツールを表す記号の読み方

プラグイン内の `~~category` は、その分類で利用者が接続したツールを指す仮の表記です。例えば `~~chat` は、Slack、Microsoft Teams、その他のMCPサーバーを備えたチャットツールを指します。

プラグインは**製品を問わず利用できる**設計です。手順ではチャット、メール、クラウドストレージといった分類名でツールを指定します。`.mcp.json` には特定のMCPサーバーがあらかじめ設定されていますが、同じ分類の他のMCPサーバーも利用できます。

このプラグインでは、検索結果の情報源を示すために `~~category` 形式の表記を多用します（`~~chat:`、`~~email:` など）。意図的に使っている分類の目印で、その時点で接続されているツールに応じて参照先が決まります。

## このプラグインのコネクター

| 分類 | 仮の表記 | 付属のサーバー | その他の候補 |
|---|---|---|---|
| チャット | `~~chat` | Slack | Microsoft Teams、Discord |
| メール | `~~email` | Microsoft 365 | — |
| クラウドストレージ | `~~cloud storage` | Microsoft 365 | Dropbox |
| ナレッジベース | `~~knowledge base` | Notion、Guru | Confluence、Slite |
| プロジェクト管理 | `~~project tracker` | Atlassian（Jira/Confluence）、Asana | Linear、monday.com |
| 顧客関係管理（CRM） | `~~CRM` | *（事前設定なし）* | Salesforce、HubSpot |
| オフィス製品群 | `~~office suite` | Microsoft 365 | Google Workspace |

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~chat` might mean Slack, Microsoft Teams, or any other chat tool with an MCP server.

Plugins are **tool-agnostic** — they describe workflows in terms of categories (chat, email, cloud storage, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

This plugin uses `~~category` references extensively as source labels in search output (e.g. `~~chat:`, `~~email:`). These are intentional — they represent dynamic category markers that resolve to whatever tool is connected.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| Chat | `~~chat` | Slack | Microsoft Teams, Discord |
| Email | `~~email` | Microsoft 365 | — |
| Cloud storage | `~~cloud storage` | Microsoft 365 | Dropbox |
| Knowledge base | `~~knowledge base` | Notion, Guru | Confluence, Slite |
| Project tracker | `~~project tracker` | Atlassian (Jira/Confluence), Asana | Linear, monday.com |
| CRM | `~~CRM` | *(not pre-configured)* | Salesforce, HubSpot |
| Office suite | `~~office suite` | Microsoft 365 | Google Workspace |
````

</details>
