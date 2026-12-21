# Apolloによる営業支援の案内

[総合目次](../../README.md) ｜ [Apolloによる営業支援](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/apollo/README.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/apollo/README.md`

# クラウドコードとコワークのApolloプラグイン

見込み客を調べ、リードを充実させ、アウトリーチシーケンスを[Apollo.io](https://www.apollo.io/)でロードします。 Apollo MCP Server は **ワンクリック統合** で供給しています。

---

## ワンクリックMCPサーバーの統合

このプラグイン **Apollo MCP Server を自動的に構成します。** インストール時に. 手動サーバーのセットアップはありません, 編集するコンフィグファイルはありません - プラグインをインストールし、Apolloアカウントで認証します.

---

## ✅ 強力なスキル

このプラグインは、複数のApollo APIを完全なワークフローにチェーンする高値のスキルで出荷します。

| スキル | 何ができるのか |
|---|---|
| `/apollo:enrich-lead` | 氏名、LinkedIn URL、または電子メールをドロップすると、メール、電話、社内のインテル、次の操作でフルコンタクトカードが届きます。 |
| `/apollo:prospect` | プレーン・イングリッシュであなたのICPを記述 — 豊富な意思決定者リードのランクされた表を得る |
| `/apollo:sequence-load` | リードを見つけ、それらを豊かにし、アウトリーチシーケンスにバルClaude - バックアップと登録を処理します |

### `/apollo:enrich-lead`

氏名、会社名、LinkedIn URL、またはEメールをドロップすると、メール、電話、タイトル、場所、会社情報、および次の操作を提案した連絡先カードが返されます。 偽物検索(例:FimaのCEO)を扱い、正確な一致が失敗したときに検索に戻ると落ちます。

### `/apollo:prospect`

プレーン・イングリッシュであなたの ICP を記述します。パイプラインは、マッチング企業、バルクエンリッチスの固形データを検索し、意思決定者を見つけ、一括の豊かさによる連絡先情報を公開し、IPC フィットスコアでランク付けされたリードテーブルを返します。

### `/apollo:sequence-load`

ターゲット条件に合った連絡先を見つけて、それらを充実させ、重複排除と連絡として作成し、既存のApolloシーケンスに一括追加します。 入学前に候補をプレビューし、その後の完全な要約を表示します。

---

## 📦 Installation

### Cowork

下のリンクをクリックして、インストールします。

[共同作業にインストール](https://claude.ai/desktop/customize/plugins/new?marketplace=apolloio/apollo-mcp-plugin&plugin=apollo)

それから、Coworkを再起動してMCPサーバーが正しく起動するようにします。

### Claude Code

#### 1. このプラグインのマーケットプレイスを追加します。

クラウデコードで、実行します。

``````text
/plugin マーケットプレイスは、apolloio/apollo-mcp-plugin を追加
``````

#### 2. プラグインをインストール

``````text
/plugin apollo@apollo-plugin-marketplaceをインストール
``````

#### 3. クラウデコードを再起動する

MCP サーバーが正しく起動するようにします。

---

## 認証

Apollo MCP Server は、Apollo MCP Server がサポートする **OAuth** :

1. インストール後、クラウドコードまたはコワークで `/mcp`を実行します
2. **アポロ**サーバーを選択し、**認証**をクリックします。
3. ブラウザでApollo.ioのログインを完了
4. Done — すべてのコマンドが使用可能になりました

---

## ✨Apollo Credits(アポロクレジット)

一部の操作は[アポロクレジット](https://docs.apollo.io/)を消費します:

- **人びきの豊かさ**(全ての3つのスキルで使用)1人あたり1クレジット
- **バルクエンリッチメント** ( `/apollo:prospect` , `/apollo:sequence-load` ) は 1 人のクレジットを一括で消費します。
- プラグインは、常にクレジットを消費する前に警告します

---

## クレジット

- **MCP サーバー** によって [Apollo.io](https://docs.apollo.io/)
- **プラグインの仕様** によって [アストロピー](https://docs.anthropic.com/)

---

## ライセンス

MIT — 詳細は [LICENSE](LICENSE.md) を参照してください。

---

<details>
<summary>原文を開く</summary>

````text
# Apollo Plugin for Claude Code and Cowork

Prospect, enrich leads, and load outreach sequences with [Apollo.io](https://www.apollo.io/) — powered by the Apollo MCP Server with **one-click integration**.

---

## 🔌 One-Click MCP Server Integration

This plugin **automatically configures the Apollo MCP Server** when installed. No manual server setup, no config files to edit - just install the plugin and authenticate with your Apollo Account.

---

## ✅ Powerful Skills

This plugin ships with high-value skills that chain multiple Apollo APIs into complete workflows:

| Skill | What it does |
|---|---|
| `/apollo:enrich-lead` | Drop a name, LinkedIn URL, or email — get a full contact card with email, phone, company intel, and next actions |
| `/apollo:prospect` | Describe your ICP in plain English — get a ranked table of enriched decision-maker leads |
| `/apollo:sequence-load` | Find leads, enrich them, and bulk-load into an outreach sequence — handles dedup and enrollment |

### `/apollo:enrich-lead`

Drop in a name, company, LinkedIn URL, or email — get back a complete contact card with email, phone, title, location, company details, and suggested next actions. Handles fuzzy lookups (e.g. "CEO of Figma") and falls back to search when exact match fails.

### `/apollo:prospect`

Describe your ICP in plain English. The pipeline searches for matching companies, bulk-enriches firmographic data, finds decision makers, reveals contact info via bulk enrichment, and returns a ranked lead table with ICP fit scores.

### `/apollo:sequence-load`

Find contacts matching your targeting criteria, enrich them, create them as contacts with deduplication, and bulk-add them to an existing Apollo sequence. Previews candidates before enrollment and shows a full summary after.

---

## 📦 Installation

### Cowork

Click the link below to install in one step:

[Install in Cowork](https://claude.ai/desktop/customize/plugins/new?marketplace=apolloio/apollo-mcp-plugin&plugin=apollo)

Then restart Cowork to ensure the MCP server starts correctly.

### Claude Code

#### 1. Add this plugin's marketplace

In Claude Code, run:

```
/plugin marketplace add apolloio/apollo-mcp-plugin
```

#### 2. Install the plugin

```
/plugin install apollo@apollo-plugin-marketplace
```

#### 3. Restart Claude Code

This ensures the MCP server starts correctly.

---

## 🔑 Authentication

The Apollo MCP Server supports **OAuth**:

1. After installation, run `/mcp` in Claude Code or Cowork
2. Select the **Apollo** server and click **Authenticate**
3. Complete the Apollo.io login in your browser
4. Done — all commands are now ready to use

---

## ⚠️ Apollo Credits

Some operations consume [Apollo credits](https://docs.apollo.io/):

- **People enrichment** (used by all three skills) costs 1 credit per person
- **Bulk enrichment** (`/apollo:prospect`, `/apollo:sequence-load`) consumes 1 credit per person in the batch
- The plugin will always warn you before consuming credits

---

## 🙌 Credits

- **MCP Server** by [Apollo.io](https://docs.apollo.io/)
- **Plugin Specification** by [Anthropic](https://docs.anthropic.com/)

---

## License

MIT — see [LICENSE](LICENSE) for details.
````

</details>
