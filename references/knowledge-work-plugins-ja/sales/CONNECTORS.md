# 接続先と利用できる機能

[総合目次](../README.md) ｜ [営業活動](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/sales/CONNECTORS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`sales/CONNECTORS.md`

# 接続先

## ツールの参照が機能する方法

プラグインは **tool-agnostic** です。特定の製品ではなく、カテゴリ(CRM、チャット、メールなど)の面でワークフローを記述します。 `.mcp.json` 特定のMCPサーバーの設定は、そのカテゴリ内のMCPサーバーが機能します。

多くのプラグインは、そのファイルで`~~category`プレースホルダーを使用します。このプラグインのスキルは、代わりに(CRM、電子メール、カレンダー、 "コールトランスクリプト")という明白な言葉のカテゴリを名前付けます。どちらの方法でも、スキルはカテゴリを参照するので、そのカテゴリ内の任意のコネクタが機能します。 下のプレースホルダー列は、各カテゴリをプラグイン全体で使用される共有ネーミングにマップします。

あらゆるスキルは、エクスポートやペーストノートをアップロードしたり、そのスキルが機能するのも関係ありません。

## このプラグインのコネクタ

| 分類 | プレースホルダー | サーバを含む | その他のオプション |
|----------|-------------|-----------------|---------------|
| CRM | `~~CRM` | HubSpot, Salesforce\*, 閉じる, 月曜日 | パイプドライブ、アトティオ、ゾーホCRM、銅 |
| 電子メール | `~~email` | Gmail、Microsoft 365(Outlook)* の |  |
| カレンダー | `~~calendar` | Googleカレンダー、賢く、Microsoft 365(Outlook)\* |  |
| チャット | `~~chat` | Slack、Microsoft 365(チーム)* |  |
| ドキュメントと知識ベース | `~~knowledge base` | Google Drive, Notion, Atlassian (Confluence), Microsoft 365 (SharePoint)\* のライセンスを発行 | Box, Dropbox, Guru |
| 会話インテリジェンス | `~~conversation intelligence` | Gong, Fireflies, Zoom, Otter.ai | Granola, Fathom, Chorus |
| データ強化 | `~~data enrichment` | Clay, ZoomInfo, Apollo, Lusha, Crunchbase | クリアビット |
| セールスエンゲージメント | `~~sales engagement` | アウトリーチ、アポロ | セールスロフト |
| 競争の知能 | `~~competitive intelligence` | 類似web | クレヨン、クルー |
| プロジェクトトラッカー | `~~project tracker` | アトラスツィアーン(Jira) | リニア、アサナ |

## セールスフォースとMicrosoft 365

**セールスフォースとMicrosoft 365(上記\*)が含まれており、両方とも組織レベルでセットアップが必要です。管理者は、ユーザーがサインインできるようにClaudeのコネクターを有効にします。 Salesforceの場合、orgのSalesforceアプリの設定が含まれています。**

接続すると、そのスキルはカテゴリの他のツールと同じ方法で使用します。

Googleカレンダー、Gmail、Google Drive は URL なしで `.mcp.json` にリストされています。Claude のコネクター設定で接続します。

## 許可の制限

コネクター自体にコネクタを設定できるコネクタは、それぞれツールの許可、依頼、ブロックです。これらの設定を超えて行くスキルは決してありません。スケジュールされた実行のための推奨設定については、READMEを参照してください。

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugins are **tool-agnostic**. They describe workflows in terms of categories (CRM, chat, email, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

Many plugins use `~~category` placeholders in their files. The skills in this plugin name the category in plain words instead ("the CRM", "email", "the calendar", "call transcripts"). Either way, a skill refers to the category, so any connector in that category works. The placeholder column below maps each category to the shared naming used across plugins.

Every skill also works with nothing connected: upload an export or paste notes, and the skill works from that.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| CRM | `~~CRM` | HubSpot, Salesforce\*, Close, Monday | Pipedrive, Attio, Zoho CRM, Copper |
| Email | `~~email` | Gmail, Microsoft 365 (Outlook)\* |  |
| Calendar | `~~calendar` | Google Calendar, Calendly, Microsoft 365 (Outlook)\* |  |
| Chat | `~~chat` | Slack, Microsoft 365 (Teams)\* |  |
| Docs and knowledge base | `~~knowledge base` | Google Drive, Notion, Atlassian (Confluence), Microsoft 365 (SharePoint)\* | Box, Dropbox, Guru |
| Conversation intelligence | `~~conversation intelligence` | Gong, Fireflies, Zoom, Otter.ai | Granola, Fathom, Chorus |
| Data enrichment | `~~data enrichment` | Clay, ZoomInfo, Apollo, Lusha, Crunchbase | Clearbit |
| Sales engagement | `~~sales engagement` | Outreach, Apollo | Salesloft |
| Competitive intelligence | `~~competitive intelligence` | Similarweb | Crayon, Klue |
| Project tracker | `~~project tracker` | Atlassian (Jira) | Linear, Asana |

## Salesforce and Microsoft 365

**Salesforce and Microsoft 365 (marked \* above) are included, and both need setup at the organization level: an admin enables the connector in Claude before people can sign in. For Salesforce, that includes setting up your org's Salesforce app.**

Once connected, the skills use them the same way as any other tool in their category.

Google Calendar, Gmail and Google Drive are listed in `.mcp.json` without a URL. Connect them in Claude's connector settings.

## Permissions

What a connector is allowed to do is set on the connector itself: allow, ask or block for each tool. The skills never go beyond those settings. See the README for recommended settings for scheduled runs.
````

</details>
