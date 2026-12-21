# 接続先と利用できる機能

[総合目次](../README.md) ｜ [法務](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/legal/CONNECTORS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`legal/CONNECTORS.md`

# 接続先

## ツールの参照が機能する方法

プラグインファイルは、ユーザーがそのカテゴリに接続するツールのプレースホルダーとして `~~category`を使用します。例えば、 `~~cloud storage` は、ボックス、エグニーテ、またはMCPサーバーを持つ他のストレージプロバイダを意味します。

プラグインは **tool-agnostic** です。特定の製品ではなく、カテゴリ(クラウドストレージ、チャット、オフィススイートなど)の面でワークフローを記述します。 `.mcp.json` 特定の MCP サーバーを事前構成しますが、そのカテゴリ内の MCP サーバーは機能します。

## このプラグインのコネクタ

| 分類 | プレースホルダー | サーバを含む | その他のオプション |
|----------|-------------|-----------------|---------------|
| カレンダー | `~~calendar` | Googleカレンダー | Microsoft 365 の |
| チャット | `~~chat` | Slack | Microsoft チーム |
| クラウドストレージ | `~~cloud storage` | ボックス、エグニーテ | Dropbox、SharePoint、Google Drive の |
| CLM | `~~CLM` | — | アイアンクラッド、アジロフト |
| CRM | `~~CRM` | — | Salesforce、HubSpotのセールスフォース |
| 電子メール | `~~email` | 電子メール | Microsoft 365 の |
| E-signature(電子署名) | `~~e-signature` | DocuSign | アドビの印鑑 |
| オフィススイート | `~~office suite` | Microsoft 365 の | Googleワークスペース |
| プロジェクトトラッカー | `~~project tracker` | アトラスシアン(Jira/Confluence) | リニア、アサナ |

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~cloud storage` might mean Box, Egnyte, or any other storage provider with an MCP server.

Plugins are **tool-agnostic** — they describe workflows in terms of categories (cloud storage, chat, office suite, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| Calendar | `~~calendar` | Google Calendar | Microsoft 365 |
| Chat | `~~chat` | Slack | Microsoft Teams |
| Cloud storage | `~~cloud storage` | Box, Egnyte | Dropbox, SharePoint, Google Drive |
| CLM | `~~CLM` | — | Ironclad, Agiloft |
| CRM | `~~CRM` | — | Salesforce, HubSpot |
| Email | `~~email` | Gmail | Microsoft 365 |
| E-signature | `~~e-signature` | DocuSign | Adobe Sign |
| Office suite | `~~office suite` | Microsoft 365 | Google Workspace |
| Project tracker | `~~project tracker` | Atlassian (Jira/Confluence) | Linear, Asana |
````

</details>
