# 接続先と利用できる機能

[総合目次](../README.md) ｜ [経理・財務](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/CONNECTORS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`finance/CONNECTORS.md`

# 接続先

## ツールの参照が機能する方法

プラグインファイルは、ユーザーがそのカテゴリに接続するツールのプレースホルダーとして `~~category`を使用します。例えば、 `~~data warehouse`は、Snowflake、BigQuery、またはMCPサーバーで他の倉庫を意味します。

プラグインは **tool-agnostic** です。特定の製品ではなく、カテゴリ(データ倉庫、チャット、プロジェクトトラッカーなど)の面でワークフローを記述します。 `.mcp.json` 特定の MCP サーバーを事前構成しますが、そのカテゴリの MCP サーバーが機能します。

## このプラグインのコネクタ

| 分類 | プレースホルダー | サーバを含む | その他のオプション |
|----------|-------------|-----------------|---------------|
| データ倉庫 | `~~data warehouse` | Snowflake\*, Databricks\*, BigQuery のファイル | Redshift、PostgreSQL の |
| 電子メール | `~~email` | Microsoft 365 の | — |
| オフィススイート | `~~office suite` | Microsoft 365 の | — |
| チャット | `~~chat` | Slack | Microsoft チーム |
| ERP / 会計 | `~~erp` | — (未対応のMCPサーバはサポートしていません) | NetSuite, SAP, QuickBooks, Xero |
| アナリティクス/BI | `~~analytics` | — (未対応のMCPサーバはサポートしていません) | 表紙、ルッカー、パワーBI |

\* プレースホルダー — MCP URL はまだ設定されていません

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~data warehouse` might mean Snowflake, BigQuery, or any other warehouse with an MCP server.

Plugins are **tool-agnostic** — they describe workflows in terms of categories (data warehouse, chat, project tracker, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| Data warehouse | `~~data warehouse` | Snowflake\*, Databricks\*, BigQuery | Redshift, PostgreSQL |
| Email | `~~email` | Microsoft 365 | — |
| Office suite | `~~office suite` | Microsoft 365 | — |
| Chat | `~~chat` | Slack | Microsoft Teams |
| ERP / Accounting | `~~erp` | — (no supported MCP servers yet) | NetSuite, SAP, QuickBooks, Xero |
| Analytics / BI | `~~analytics` | — (no supported MCP servers yet) | Tableau, Looker, Power BI |

\* Placeholder — MCP URL not yet configured
````

</details>
