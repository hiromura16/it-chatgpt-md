# 接続先と利用できる機能

[総合目次](../README.md) ｜ [データ分析](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/CONNECTORS.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/CONNECTORS.md`

# コネクター

## ツールを表す記号の読み方

プラグイン内の `~~category` は、その分類で利用者が接続したツールを指す仮の表記です。例えば `~~data warehouse` は、Snowflake、BigQuery、その他のMCPサーバーを備えたデータウェアハウスを指します。

プラグインは**製品を問わず利用できる**設計です。手順ではデータウェアハウス、ノートブック、製品利用状況の分析といった分類名でツールを指定します。`.mcp.json` には特定のMCPサーバーがあらかじめ設定されていますが、同じ分類の他のMCPサーバーも利用できます。

## このプラグインのコネクター

| 分類 | 仮の表記 | 付属のサーバー | その他の候補 |
|---|---|---|---|
| データウェアハウス | `~~data warehouse` | Snowflake\*、Databricks\*、BigQuery、Definite\* | Redshift、PostgreSQL、MySQL |
| ノートブック | `~~notebook` | Hex | Jupyter、Deepnote、Observable |
| 製品利用状況の分析 | `~~product analytics` | Amplitude | Mixpanel、Heap |
| プロジェクト管理 | `~~project tracker` | Atlassian（Jira/Confluence） | Linear、Asana |

\* 仮の設定です。MCPのURLはまだ設定されていません。

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~data warehouse` might mean Snowflake, BigQuery, or any other warehouse with an MCP server.

Plugins are **tool-agnostic** — they describe workflows in terms of categories (data warehouse, notebook, product analytics, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| Data warehouse | `~~data warehouse` | Snowflake\*, Databricks\*, BigQuery, Definite\* | Redshift, PostgreSQL, MySQL |
| Notebook | `~~notebook` | Hex | Jupyter, Deepnote, Observable |
| Product analytics | `~~product analytics` | Amplitude | Mixpanel, Heap |
| Project tracker | `~~project tracker` | Atlassian (Jira/Confluence) | Linear, Asana |

\* Placeholder — MCP URL not yet configured
````

</details>
