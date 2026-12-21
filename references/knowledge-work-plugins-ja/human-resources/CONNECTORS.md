# 接続先と利用できる機能

[総合目次](../README.md) ｜ [人事・採用](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/human-resources/CONNECTORS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`human-resources/CONNECTORS.md`

# 接続先

## ツールの参照が機能する方法

プラグインファイルは、ユーザーがそのカテゴリに接続するツールのプレースホルダーとして `~~category` を使用します。例えば、 `~~HRIS` は、ワークデイ、BambodHR、または MCP サーバーで他の HRIS を意味します。

プラグインは **tool-agnostic** です。特定の製品ではなく、カテゴリ(HRIS、ATS、Eメールなど)の面でワークフローを記述します。 `.mcp.json` 特定の MCP サーバーを事前設定しますが、そのカテゴリ内の MCP サーバーは機能します。

## このプラグインのコネクタ

| 分類 | プレースホルダー | サーバを含む | その他のオプション |
|----------|-------------|-----------------|---------------|
| ATS | `~~ATS` | — | Greenhouse, Lever, Ashby, Workable |
| カレンダー | `~~calendar` | Googleカレンダー | Microsoft 365 の |
| チャット | `~~chat` | Slack | Microsoft チーム |
| 電子メール | `~~email` | Gmail、Microsoft 365の特長 | — |
| HRIS | `~~HRIS` | — | Workday, BambooHR, Rippling, Gusto |
| 知識ベース | `~~knowledge base` | ノクション、アトラスシャ(Confluence) | 古田 徹 |
| 報酬データ | `~~compensation data` | — | Pave, Radford, Levels.fyi |

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~HRIS` might mean Workday, BambooHR, or any other HRIS with an MCP server.

Plugins are **tool-agnostic** — they describe workflows in terms of categories (HRIS, ATS, email, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| ATS | `~~ATS` | — | Greenhouse, Lever, Ashby, Workable |
| Calendar | `~~calendar` | Google Calendar | Microsoft 365 |
| Chat | `~~chat` | Slack | Microsoft Teams |
| Email | `~~email` | Gmail, Microsoft 365 | — |
| HRIS | `~~HRIS` | — | Workday, BambooHR, Rippling, Gusto |
| Knowledge base | `~~knowledge base` | Notion, Atlassian (Confluence) | Guru, Coda |
| Compensation data | `~~compensation data` | — | Pave, Radford, Levels.fyi |
````

</details>
