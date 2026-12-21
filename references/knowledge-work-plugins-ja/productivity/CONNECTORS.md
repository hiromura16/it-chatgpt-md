# 接続先と利用できる機能

[総合目次](../README.md) ｜ [日々の仕事の整理](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/productivity/CONNECTORS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`productivity/CONNECTORS.md`

# 接続先

## ツールの参照が機能する方法

プラグインファイルは、ユーザーがそのカテゴリに接続するツールのプレースホルダーとして `~~category`を使用します。例えば、 `~~project tracker`は、Asana、リニア、Jira、またはMCPサーバーで他のプロジェクトトラッカーを意味します。

プラグインは **tool-agnostic** です。特定の製品ではなく、カテゴリ(チャット、プロジェクトトラッカー、ナレッジベースなど)の面でワークフローを記述します。 `.mcp.json` 特定の MCP サーバーを事前構成しますが、そのカテゴリの MCP サーバーが機能します。

## このプラグインのコネクタ

| 分類 | プレースホルダー | サーバを含む | その他のオプション |
|----------|-------------|-----------------|---------------|
| チャット | `~~chat` | Slack | マイクロソフトのチーム、Discord |
| 電子メール | `~~email` | Microsoft 365 の | — |
| カレンダー | `~~calendar` | Microsoft 365 の | — |
| 知識ベース | `~~knowledge base` | Notion | Confluence, Guru, Coda |
| プロジェクトトラッカー | `~~project tracker` | アラナ、リニア、アトラスシア(Jira/Confluence)、monday.com、ClickUp | Shortcut, Basecamp, Wrike |
| オフィススイート | `~~office suite` | Microsoft 365 の | — |

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~project tracker` might mean Asana, Linear, Jira, or any other project tracker with an MCP server.

Plugins are **tool-agnostic** — they describe workflows in terms of categories (chat, project tracker, knowledge base, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| Chat | `~~chat` | Slack | Microsoft Teams, Discord |
| Email | `~~email` | Microsoft 365 | — |
| Calendar | `~~calendar` | Microsoft 365 | — |
| Knowledge base | `~~knowledge base` | Notion | Confluence, Guru, Coda |
| Project tracker | `~~project tracker` | Asana, Linear, Atlassian (Jira/Confluence), monday.com, ClickUp | Shortcut, Basecamp, Wrike |
| Office suite | `~~office suite` | Microsoft 365 | — |
````

</details>
