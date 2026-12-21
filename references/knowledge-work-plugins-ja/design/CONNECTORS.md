# 接続先と利用できる機能

[総合目次](../README.md) ｜ [デザイン](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/CONNECTORS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`design/CONNECTORS.md`

# 接続先

## ツールの参照が機能する方法

プラグインファイルは、ユーザーがそのカテゴリに接続するツールのプレースホルダーとして `~~category`を使用します。例えば、 `~~design tool` は、Figma、Sketch、またはMCPサーバーと他の設計ツールを意味します。

プラグインは **tool-agnostic** です。特定の製品ではなく、カテゴリ(設計ツール、プロジェクトトラッカー、ユーザーフィードバックなど)の面でワークフローを記述します。 `.mcp.json` 特定の MCP サーバーを事前構成しますが、そのカテゴリの MCP サーバーが機能します。

## このプラグインのコネクタ

| 分類 | プレースホルダー | サーバを含む | その他のオプション |
|----------|-------------|-----------------|---------------|
| チャット | `~~chat` | Slack | Microsoft チーム |
| 設計ツール | `~~design tool` | フィクションマ | スケッチ、Adobe XDのFramer |
| 知識ベース | `~~knowledge base` | Notion | Confluence, Guru, Coda |
| プロジェクトトラッカー | `~~project tracker` | リニア、アサナ、アトラスシアン(ジラ/コンフルエンス) | ショートカット、クリックアップ |
| ユーザーフィードバック | `~~user feedback` | インターコム | Productboard, Canny, UserVoice, Dovetail |
| 製品の分析 | `~~product analytics` | — | Amplitude, Mixpanel, Heap, FullStory |

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~design tool` might mean Figma, Sketch, or any other design tool with an MCP server.

Plugins are **tool-agnostic** — they describe workflows in terms of categories (design tool, project tracker, user feedback, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| Chat | `~~chat` | Slack | Microsoft Teams |
| Design tool | `~~design tool` | Figma | Sketch, Adobe XD, Framer |
| Knowledge base | `~~knowledge base` | Notion | Confluence, Guru, Coda |
| Project tracker | `~~project tracker` | Linear, Asana, Atlassian (Jira/Confluence) | Shortcut, ClickUp |
| User feedback | `~~user feedback` | Intercom | Productboard, Canny, UserVoice, Dovetail |
| Product analytics | `~~product analytics` | — | Amplitude, Mixpanel, Heap, FullStory |
````

</details>
