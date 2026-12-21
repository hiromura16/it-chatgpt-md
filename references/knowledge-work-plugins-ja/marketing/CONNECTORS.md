# 接続先と利用できる機能

[総合目次](../README.md) ｜ [マーケティング](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/CONNECTORS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`marketing/CONNECTORS.md`

# 接続先

## ツールの参照が機能する方法

プラグインファイルは、ユーザーがそのカテゴリに接続するツールのプレースホルダーとして `~~category`を使用します。例えば、 `~~marketing automation` は、MCP サーバーで HubSpot、Marketo、その他のマーケティングプラットフォームを意味します。

プラグインは **tool-agnostic** です。特定の製品ではなく、カテゴリ(設計、SEO、メールマーケティングなど)の面でワークフローを記述します。 `.mcp.json` 特定の MCP サーバーを事前構成しますが、そのカテゴリ内の MCP サーバーは機能します。

## このプラグインのコネクタ

| 分類 | プレースホルダー | サーバを含む | その他のオプション |
|----------|-------------|-----------------|---------------|
| チャット | `~~chat` | Slack | Microsoft チーム |
| 設計・製作 | `~~design` | キャンバ、フィグマ | Adobe Creative Cloud のクラウド |
| マーケティングオートメーション | `~~marketing automation` | HubSpot | Marketo, Pardot, Mailchimp |
| 製品の分析 | `~~product analytics` | 振幅 | ミックスパネル、Googleアナリティクス |
| 知識ベース | `~~knowledge base` | Notion | 防火・グル |
| SEO | `~~SEO` | Ahrefs, 同様のweb | シュミッシュ, モズ |
| 電子メールマーケティング | `~~email marketing` | クラビヨ | Mailchimp, Brevo, Customer.io |
| マーケティング分析 | `~~marketing analytics` | スーパーメトリック | Google Analytics、Mailchimp、Semrush |

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~marketing automation` might mean HubSpot, Marketo, or any other marketing platform with an MCP server.

Plugins are **tool-agnostic** — they describe workflows in terms of categories (design, SEO, email marketing, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| Chat | `~~chat` | Slack | Microsoft Teams |
| Design | `~~design` | Canva, Figma | Adobe Creative Cloud |
| Marketing automation | `~~marketing automation` | HubSpot | Marketo, Pardot, Mailchimp |
| Product analytics | `~~product analytics` | Amplitude | Mixpanel, Google Analytics |
| Knowledge base | `~~knowledge base` | Notion | Confluence, Guru |
| SEO | `~~SEO` | Ahrefs, Similarweb | Semrush, Moz |
| Email marketing | `~~email marketing` | Klaviyo | Mailchimp, Brevo, Customer.io |
| Marketing analytics | `~~marketing analytics` | Supermetrics | Google Analytics, Mailchimp, Semrush |
````

</details>
