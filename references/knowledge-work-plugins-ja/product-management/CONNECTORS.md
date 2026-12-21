# 接続先と利用できる機能

[総合目次](../README.md) ｜ [プロダクト管理](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/CONNECTORS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`product-management/CONNECTORS.md`

# 接続先

## ツールの参照が機能する方法

プラグインファイルは、ユーザーがそのカテゴリに接続するツールのプレースホルダーとして `~~category`を使用します。例えば、 `~~project tracker`は、線形、アサナ、ジラ、またはMCPサーバーで他のトラッカーを意味します。

プラグインは **tool-agnostic** です。特定の製品ではなく、カテゴリ(プロジェクトトラッカー、設計、製品分析など)の面でワークフローを記述します。 `.mcp.json` 特定の MCP サーバーを事前構成しますが、そのカテゴリの MCP サーバーが機能します。

## このプラグインのコネクタ

| 分類 | プレースホルダー | サーバを含む | その他のオプション |
|----------|-------------|-----------------|---------------|
| カレンダー | `~~calendar` | Googleカレンダー | Microsoft 365 の |
| チャット | `~~chat` | Slack | Microsoft チーム |
| 競争の知能 | `~~competitive intelligence` | 類似web | クレヨン、クルー |
| 設計・製作 | `~~design` | フィクションマ | スケッチ、Adobe XD |
| 電子メール | `~~email` | 電子メール | Microsoft 365 の |
| 知識ベース | `~~knowledge base` | Notion | Confluence, Guru, Coda |
| 会議の転写 | `~~meeting transcription` | ファイアーフライ | Gong, Dovetail, Otter.ai |
| 製品の分析 | `~~product analytics` | 振幅、ペンド | Mixpanel, Heap, FullStory |
| プロジェクトトラッカー | `~~project tracker` | リニア、アサナ、monday.com、クリックアップ、アトラス(Jira/Confluence) | ショートカット, Basecamp |
| ユーザーフィードバック | `~~user feedback` | インターコム | Productboard, Canny, UserVoice |

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~project tracker` might mean Linear, Asana, Jira, or any other tracker with an MCP server.

Plugins are **tool-agnostic** — they describe workflows in terms of categories (project tracker, design, product analytics, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| Calendar | `~~calendar` | Google Calendar | Microsoft 365 |
| Chat | `~~chat` | Slack | Microsoft Teams |
| Competitive intelligence | `~~competitive intelligence` | Similarweb | Crayon, Klue |
| Design | `~~design` | Figma | Sketch, Adobe XD |
| Email | `~~email` | Gmail | Microsoft 365 |
| Knowledge base | `~~knowledge base` | Notion | Confluence, Guru, Coda |
| Meeting transcription | `~~meeting transcription` | Fireflies | Gong, Dovetail, Otter.ai |
| Product analytics | `~~product analytics` | Amplitude, Pendo | Mixpanel, Heap, FullStory |
| Project tracker | `~~project tracker` | Linear, Asana, monday.com, ClickUp, Atlassian (Jira/Confluence) | Shortcut, Basecamp |
| User feedback | `~~user feedback` | Intercom | Productboard, Canny, UserVoice |
````

</details>
