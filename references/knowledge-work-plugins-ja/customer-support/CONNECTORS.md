# 接続先と利用できる機能

[総合目次](../README.md) ｜ [顧客サポート](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/CONNECTORS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`customer-support/CONNECTORS.md`

# 接続先

## ツールの参照が機能する方法

プラグインファイルは、ユーザーがそのカテゴリに接続するツールのプレースホルダーとして `~~category` を使用します。例えば、`~~support platform` は、Intercom、Zendesk、または MCP サーバーで他のサポートツールを意味します。

プラグインは **tool-agnostic** です。特定の製品ではなく、カテゴリ(サポートプラットフォーム、CRM、チャットなど)の面でワークフローを記述します。 `.mcp.json` 特定の MCP サーバーを事前構成しますが、そのカテゴリ内の MCP サーバーが機能します。

## このプラグインのコネクタ

| 分類 | プレースホルダー | サーバを含む | その他のオプション |
|----------|-------------|-----------------|---------------|
| チャット | `~~chat` | Slack | Microsoft チーム |
| 電子メール | `~~email` | Microsoft 365 の | — |
| クラウドストレージ | `~~cloud storage` | Microsoft 365 の | — |
| サポートプラットフォーム | `~~support platform` | インターコム | Zendesk、Freshdesk、HubSpotサービスハブ |
| CRM | `~~CRM` | HubSpot | セールスフォース、パイプドライブ |
| 知識ベース | `~~knowledge base` | グル, ノクション | 自信、助けのスカウト |
| プロジェクトトラッカー | `~~project tracker` | アトラスシアン(Jira/Confluence) | リニア、アサナ |

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~support platform` might mean Intercom, Zendesk, or any other support tool with an MCP server.

Plugins are **tool-agnostic** — they describe workflows in terms of categories (support platform, CRM, chat, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| Chat | `~~chat` | Slack | Microsoft Teams |
| Email | `~~email` | Microsoft 365 | — |
| Cloud storage | `~~cloud storage` | Microsoft 365 | — |
| Support platform | `~~support platform` | Intercom | Zendesk, Freshdesk, HubSpot Service Hub |
| CRM | `~~CRM` | HubSpot | Salesforce, Pipedrive |
| Knowledge base | `~~knowledge base` | Guru, Notion | Confluence, Help Scout |
| Project tracker | `~~project tracker` | Atlassian (Jira/Confluence) | Linear, Asana |
````

</details>
