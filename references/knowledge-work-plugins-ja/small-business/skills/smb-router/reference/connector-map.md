# コネクタマップ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/smb-router/reference/connector-map.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/smb-router/reference/connector-map.md`

# コネクタマップ

スキルごとに必要なコネクタとオプションのコネクター、各スキルのゼロコレクターフォールバック。ルータはこれを使用して、部分的に失敗する何かを推薦し、代わりにフォールバックパスを提供する。

**下のリストは、壁ではなくテストされたパスです。** 所有者がリストされていないツールを使用するスキルを望むとき, ルート `build-connector` まず第一に — それはコネクタディレクトリをチェックします。, その後、Zapierを介して接続します. 接続が存在すると, ツールは、他のオプションのコネクターのようなスキルに参加します, 同じ承認ゲートで.

あらゆるスキルは、ゼロコネクターで動作します。以下の「必須」は、*connected*パスのために必要な手段です。フォールバックカラムは常に利用できます。

**コール形状。** コネクターが必要とするパラメータ形状とツールの説明は明らかなものではない[`../../../shared/connector-call-shapes.md`](../../../shared/connector-call-shapes.md); スキルは、最初にそれを呼び出しる前にコネクタの行を読みます。

**ひとつの商品、おそらく2つのエントリ。** 所有者のコネクタとプラグインのマニフェスト登録( `small-business:&lt;name>`)は1つとしてカウントします。ゲートは、承認されている場合に開きます( `../../../shared/connector-neutrality.md`、 "ワンコネクター、2つの登録")。

**ゲートはベンダーではなく、カテゴリです。** 行が「レジャー」と述べているところ、 MYOB、NetSuite、QuickBooks、Xero、または Zoho Books はゲートを開きます。 「支払いコネクタ」は、PayPal、正方形、またはストライプのいずれかです。 「CRM」は、ハブスポット、月曜.com、Salesforce、または Zoho CRM(セールスフォースは、manifestではなく、カスタムコネクタとして追加されます)のいずれかです。 「店頭」はShopifyまたはスクエアのどちらかです (注文と在庫を保持するコネクタ) "メール"はGmailまたはMicrosoft 365のいずれかです。 「ファイルストア」は、GoogleドライブまたはMicrosoft 365(Microsoft 365は、それらのカテゴリの両方をカバーする1つのコネクタであり、manifestではなく、カスタムコネクタとして所有者追加されています。 別の上に誰がランク付けします( `../../../shared/connector-neutrality.md` )。 ベンダーリストはアルファベットです。 ゲートに関係する機能制限は、各テーブルの下にあるフットノートで、コネクタが保持しているものではなく、ランキングとして示されています。

---

## 業務の遂行

| スキル | 必須 | 任意 | ゼロコレクターフォールバック |
|---|---|---|---|
| `report-builder` | 任意の1つのデータソース | 報酬、HubSpot、MYOB、NetSuite、PayPal、QuickBooks、Ramp、Shopify、スクエア、ストライプ、Xero、Zohoの本 | CSV/XLSX アップロード — 全機能 |
| `business-pulse` | なし | カレンダー、DocuSign、Expensify、Gmail、M365、Gusto、HubSpot、MYOB、NetSuite、PayPal、QuickBook、Ramp、RingExチャット、Shopify、Slack、Stripe、TikTok広告、Xero、Zoho本、Zoohoデスク | どんなものからでも、あるいはデータが貼り付けられたりする |
| `cash-flow-snapshot` | レジャー(MYOB、NetSuite、QuickBooks、Xero、または Zoho Books)または支払いコネクタ(PayPal、Square、またはStripe) | Gusto, Ramp, Shopify | CSVアップロード |
| `month-end-prep` | レジャー(MYOB、NetSuite、QuickBooks、Xero、Zoho Books) | Expensify, Gusto, PayPal, Ramp, Shopify, Square, Stripe | ステートメント/CSV アップロード |
| `invoice-chase` | レジャー(MYOB、NetSuite、QuickBooks、Xero、Zoho Books) | Airwallex、Gmail、マイクロソフト 365、ペイパル、Shopify、スクエア、ストライプ | AR CSV の、起草されたリマインダー |
| `ap-processor` | レジャー(MYOB、NetSuite、QuickBooks、Xero、Zoho Books)+メール(GmailまたはM365) | 費用対効果が大きい、ランプ | PDF/photo 請求書のアップロード、エクスポートエントリ |
| `payroll-prep` | Gusto または QuickBooks 給与 | ジャーナルポストのための書き込みパス、とレジャー | timesheet アップロード → 検証済み実行シート |
| `inventory-planner` | ショップファイブまたはスクエア | Calendar, NetSuite, QuickBooks | セールス + 株式 CSV |
| `inbox-manager` | Gmail または M365 | Slack | 過去に/前に電子メールテキストをメール |
| `hiring-screener` | メール(GmailまたはM365)+カレンダー | DocuSign、ドライブ、またはM365、Ggsto、Trello | アップロードを再開し、マニュアルの送信のための草案 |
| `job-post-builder` | なし | DocuSign、ドライブまたはM365 | 十分にスタンドアロン |
| `contract-review` | なし(ファイルアップロード) | DocuSign、ドライブまたはM365、GmailまたはM365 | ファイルのアップロードはプライマリモードです |
| `tax-season-organizer` | レジャー(MYOB、NetSuite、QuickBooks、Xero、Zoho Books) | Expensify, Gusto, PayPal, Ramp, Square, Stripe | CSV/ドキュメントのアップロード、税金数学は米国のみです( `../../../shared/currency-and-locale.md` ) |
| `ticket-deflector` | 決済コネクタ(PayPal、Square、Stripe)、CRM、またはメール | アトラスシアン、リングエクスチャット、Shopify、ゾーホデスク | テキストを貼り付ける |

Ledger 機能ノート(各保持者、独自の参照ファイルごとに)
- **MYOB** — P&L、AR、AP の残高、売上合計、支払い条件。銀行や現金残高、ベンダーやペイリーの詳細、顧客のメールアドレスはありません。所有者に尋ねたり、別のソースを使用する必要があるスキルは、そう言います。
- **サインイン** — P&L、銀行取引、請求書、請求書、通帳、債権者、組織記録。 ビルと請求書の添付ファイルが表示されます。 参照してください `../../month-end-prep/reference/xero-reconcile.md` .
- **NetSuite** — レポートとSuptyQLによるフルレジャー。セグメントの大きい端で共通。
- **QuickBooks** — 完全なレジャー、レポートトラップ付き `../../../shared/quickbooks-report-traps.md` 。
- **蔵書・書籍** —請求書、見積り、販売注文、経費、購入注文、顧客支払い、銀行および現金口座残高、1099フラグ、組織レコードとの接触。 請求書オブジェクトなし、銀行取引フィードなし、ジャーナルなし、レポートエンドポイントなし(P&L、キャッシュフロー、エイジング)。 これらを必要とするスキルは、エクスポートを要求し、そう言う; 参照してください。 `../../month-end-prep/reference/zoho-books-reconcile.md` .
- 接続されている2つのレジャー:両方を読みます, 誰が合計のレコードのソースとして名前付けました, 決して要約しません.

ストアフロントとPOS機能ノート(各保有物、独自の参照ファイルごとに)。カテゴリは`../../../shared/connector-neutrality.md`で定義されます。
- **ショップ** — 注文、顧客、画像、在庫レベル、ShopifyQL分析による製品。ショップレコードは国や通貨を運ぶ。支払いなし:コネクターのスコープはShopifyペイメントを排除し、決済タイミングは所有者に尋ねられ、決して劣らない() `../../cash-flow-snapshot/reference/v2_sources.md` ). 1 `productId` 在庫ごとの読み込み ( `../../../shared/connector-call-shapes.md` ).
- **スクエア** — ラインアイテム、画像、在庫数、支払い、および支払いのカタログ、商取引記録による注文は国と通貨を運びます。 支払いは1つの場所を呼び出してリストします。そのため、スキルが反省する場所をリストします。 ペイアウトは、生産アカウントに構造的に欠落させることができます。
- ストアフロントだけで「CRM、支払いコネクタ、または店頭」として書かれた門を満足させる:注文履歴は、いつ何を買ったかです。
- ストアフロントとペイメントコネクタは、どちらも接続されています。注文とその決済は1つの販売です。 収益は、所有者名をレコードのソースとして由来するものです。 他の供給タイミング、手数料、または株式。

## 成長する事業

| スキル | 必須 | 任意 | ゼロコレクターフォールバック |
|---|---|---|---|
| `lead-finder` | アポロまたはクレイ | HubSpot | Webリサーチ+顧客CSV |
| `outreach-composer` | Gmail または M365 | Apollo, Clay, HubSpot, Mailchimp | ドラフトのみ、どこでも貼り付ける |
| `speed-to-lead` | HubSpot + メール(GmailまたはM365) | カレンダー、 RingExチャット | 転送/お問い合わせ |
| `lead-triage` | HubSpot | Apollo、カレンダー、クレイ、GmailまたはM365 | 過去のリードリスト |
| `proposal-builder` | ドライブまたはM365 | アポロ、アトラスシアン、カンバ、DocuSign、Notion、Trello、Zoom; レジャーまたは価格履歴と預金請求書の支払いコネクタ | アップロード中、DOCX/PDF 出力 |
| `crm-autopilot` | CRM(HubSpot, Monday.com, Salesforce, または Zoho CRM) | カレンダー、ノクション、 RingExチャット、Trello、Zoom | 組み込みスプレッドシートCRM |
| `growth-pulse` | HubSpot + 1つの収益源 | 電子メールchimp、PayPal、Shopify、スクエア、ストライプ、TikTok広告 | CSVエクスポート |
| `content-strategy` | クイックブックまたはペイパル | Shopify, スクエア | セールスCSV |
| `social-content-engine` | キャンヴァ | HubSpot, Mailchimp, Notion, Shopify, Trello | カレンダー+コピー+マニュアル投稿の簡単な説明 |
| `canva-creator` | Canva、ハブスポット | Shopify、スクエア — オーナーが求めている前に、商品の写真や価格を読み取る | マニュアルデザインと投稿のために、カレンダー、コピー、アセットの簡略化 |
| `review-reputation` | CRM、決済コネクタ(PayPal、Square、Stripe)、またはストアフロント(Shopify、Square) | Gmail または M365、Zoho デスク | 過去の実績・評価 + ウェブ |
| `ad-manager` | TikTok広告(native);その他の広告プラットフォームは、`build-connector` Zapier接続を介して | キャンヴァ | CSV パフォーマンスのエクスポート — 今日の共通パス |
| `seo-ai-visibility` | なし(web-native) | Shopify, ウィックス | 公開サイトをクロールする |
| `grant-rfp-writer` | ドライブまたはM365 | DocuSign, Calendar, Trello | ドキュメントのアップロード + ウェブ検索 |

## ビルド&メタ

| スキル | 必須 | 任意 | フォールバック |
|---|---|---|---|
| `build-agent` | なし | どんなものか、 | ネイティブ |
| `build-connector` | なし | 緊急事態、Zapier | フォールバックをビルドする |
| `smb-onboard` | なし | 全て すべて | インタビューベースで、接続するべきことを推薦して下さい |
| `brand-style` | なし | WebFetch によるウェブサイト | plain-words ブランドの説明; スキップにデフォルトを格納する |

## コマンド(11フォルダー+ 1 in-skillチェーン)

下の11コマンドフォルダを一覧に表示します。 twelfthフローは、内部に住んでいるスケジュールされた問い合わせチェーンです。 `speed-to-lead` 自分のフォルダーではなく、その門がマッチする `speed-to-lead` (HubSpot + Gmail) のアドレス

コマンドは、チェーンのスキルの要件を継承します。リードスキルの要件は、コマンドが開始できるかどうかを決定します。オプションの脚はスキルごとに劣化します。

| コマンド | スタートゲート |
|---|---|
| `/report-pack` | 任意の1つのデータコネクタ、またはCSV |
| `/pay-the-bills` | レジャー(MYOB、NetSuite、QuickBooks、Xero、Zoho Books)+メール(GmailまたはM365) |
| `/restock` | ショップファイブ、スクエア、CSV |
| `/grow-pipeline` | Apollo または Clay, + HubSpot |
| `/marketing-monday` | PayPal / Shopify / HubSpotのいずれか。 TikTok Adsは、有料のレイヤーを追加します |
| `/reactivate` | CRM、決済コネクタ(PayPal、Square、またはStripe)、またはストアフロント(ShopifyまたはSquare)。 レジャーおよびサポートデスクは、請求書とサービス履歴を追加します |
| `/plan-payroll` | レジャー(MYOB、NetSuite、QuickBooks、Xero、または Zoho Books)。 タイムシートの脚のためのグストまたはクイックブックスペイロール |
| `/close-month` | レジャー(MYOB、NetSuite、QuickBooks、Xero、Zoho Books) |
| `/tax-prep` | レジャー(MYOB、NetSuite、QuickBooks、Xero、またはZoho Books)。 税数学は米国ビジネスのみで実行されます |
| `/monday-brief` | どれも – 優雅に劣化 |
| `/call-list` | HubSpot;メール(GmailまたはM365)は、電子メールコンテキストを追加し、Googleカレンダーはブロック、ApolloまたはClayが会社適合(メーターで計られた、一度尋ねられた)を追加します。 |

---

<details>
<summary>原文を開く</summary>

````text
# Connector Map

Required and optional connectors per skill, plus each skill's zero-connector fallback. The router uses this to avoid recommending something that will partially fail, and to offer the fallback path instead.

**The lists below are the tested paths, not a wall.** When the owner wants a skill to use a tool that is not listed for it, route to `build-connector` first — it checks the connector directory, then connects through Zapier. Once the connection exists, the tool joins that skill like any other optional connector, with the same approval gates.

Every skill works with zero connectors. "Required" below means required for the *connected* path — the fallback column is always available.

**Call shapes.** Parameter shapes that connectors require and tool descriptions do not make obvious are collected in [`../../../shared/connector-call-shapes.md`](../../../shared/connector-call-shapes.md); a skill reads the row for a connector before its first call to it.

**One product, possibly two entries.** The owner's own connector and the plugin's manifest registration of it (`small-business:<name>`) count as one; a gate opens if either is authorized (`../../../shared/connector-neutrality.md`, "One connector, two registrations").

**Gates are categories, not vendors.** Where a row says "a ledger," any of MYOB, NetSuite, QuickBooks, Xero, or Zoho Books opens the gate; "a payments connector" is any of PayPal, Square, or Stripe; "a CRM" is any of HubSpot, Monday.com, Salesforce, or Zoho CRM (Salesforce is owner-added as a custom connector, not in the manifest); "a storefront" is either of Shopify or Square (the connectors that hold orders and stock); "Mail" is either of Gmail or Microsoft 365; "a file store" is either of Google Drive or Microsoft 365 (Microsoft 365 is one connector covering both of those categories, and is owner-added as a custom connector, not in the manifest); and none ranks above another (`../../../shared/connector-neutrality.md`). Vendor lists are alphabetical. Capability limits that matter to a gate are in the footnotes under each table, stated as what the connector holds, not as a ranking.

---

## Run the business

| Skill | Required | Optional | Zero-connector fallback |
|---|---|---|---|
| `report-builder` | any one data source | Expensify, HubSpot, MYOB, NetSuite, PayPal, QuickBooks, Ramp, Shopify, Square, Stripe, Xero, Zoho Books | CSV/XLSX upload — fully functional |
| `business-pulse` | none | Calendar, DocuSign, Expensify, Gmail or M365, Gusto, HubSpot, MYOB, NetSuite, PayPal, QuickBooks, Ramp, RingEx Chat, Shopify, Slack, Stripe, TikTok Ads, Xero, Zoho Books, Zoho Desk | builds from whatever exists, or pasted data |
| `cash-flow-snapshot` | a ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) or a payments connector (PayPal, Square, or Stripe) | Gusto, Ramp, Shopify | CSV upload |
| `month-end-prep` | a ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) | Expensify, Gusto, PayPal, Ramp, Shopify, Square, Stripe | statement/CSV uploads |
| `invoice-chase` | a ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) | Airwallex, Gmail, Microsoft 365, PayPal, Shopify, Square, Stripe | AR CSV in, drafted reminders out |
| `ap-processor` | a ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) + Mail (Gmail or M365) | Expensify, Ramp | PDF/photo bill upload, entries exported |
| `payroll-prep` | Gusto or QuickBooks Payroll | a ledger with a write path, for the journal post | timesheet upload → validated run sheet |
| `inventory-planner` | Shopify or Square | Calendar, NetSuite, QuickBooks | sales + stock CSV |
| `inbox-manager` | Gmail or M365 | Slack | pasted/forwarded email text |
| `hiring-screener` | Mail (Gmail or M365) + Calendar | DocuSign, Drive or M365, Gusto, Trello | resume uploads, drafts for manual send |
| `job-post-builder` | none | DocuSign, Drive or M365 | fully standalone |
| `contract-review` | none (file upload) | DocuSign, Drive or M365, Gmail or M365 | file upload is the primary mode |
| `tax-season-organizer` | a ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) | Expensify, Gusto, PayPal, Ramp, Square, Stripe | CSV/document upload; the tax math is US-only (`../../../shared/currency-and-locale.md`) |
| `ticket-deflector` | a payments connector (PayPal, Square, or Stripe), a CRM, or Mail | Atlassian, RingEx Chat, Shopify, Zoho Desk | pasted text |

Ledger capability notes (what each holds, per its own reference files):
- **MYOB** — P&L, AR and AP balances, sales totals, payment terms. No bank or cash balances, no vendor or payee detail, no customer email addresses. A skill that needs those asks the owner or uses another source, and says so.
- **Xero** — P&L, bank transactions, bills, invoices, aged receivables, organisation record. Bill and invoice attachments are visible. See `../../month-end-prep/reference/xero-reconcile.md`.
- **NetSuite** — full ledger via reports and SuiteQL. Common at the larger end of the segment.
- **QuickBooks** — full ledger, with the report traps in `../../../shared/quickbooks-report-traps.md`.
- **Zoho Books** — invoices, estimates, sales orders, expenses, purchase orders, customer payments, bank and cash account balances, contacts with a 1099 flag, organisation record. No bill object, no bank-transaction feed, no journals, no report endpoints (P&L, cash flow, aging). A skill that needs those asks for the export and says so; see `../../month-end-prep/reference/zoho-books-reconcile.md`.
- Two ledgers connected: read both, one named as the source of record for totals, never summed.

Storefront and point-of-sale capability notes (what each holds, per its own reference files; the category is defined in `../../../shared/connector-neutrality.md`):
- **Shopify** — orders, customers, products with images, stock levels, and ShopifyQL analytics; shop record carries country and currency. No payouts: the connector's scopes exclude Shopify Payments, so settlement timing is asked of the owner, never inferred (`../../cash-flow-snapshot/reference/v2_sources.md`). One `productId` per inventory read (`../../../shared/connector-call-shapes.md`).
- **Square** — orders with line items, catalog with images, inventory counts, payments, and payouts; merchant record carries country and currency. Payments list one location per call, so skills iterate locations. Payouts can be structurally absent on a production account.
- A storefront alone satisfies any gate written as "a CRM, a payments connector, or a storefront": order history is who bought what and when.
- Storefront and payments connectors both connected: an order and its settlement are one sale. Revenue comes from the one the owner names as source of record; the other supplies timing, fees, or stock.

## Grow the business

| Skill | Required | Optional | Zero-connector fallback |
|---|---|---|---|
| `lead-finder` | Apollo or Clay | HubSpot | web research + customer CSV |
| `outreach-composer` | Gmail or M365 | Apollo, Clay, HubSpot, Mailchimp | draft-only, paste anywhere |
| `speed-to-lead` | HubSpot + Mail (Gmail or M365) | Calendar, RingEx Chat | forwarded/pasted inquiries |
| `lead-triage` | HubSpot | Apollo, Calendar, Clay, Gmail or M365 | pasted/uploaded lead list |
| `proposal-builder` | Drive or M365 | Apollo, Atlassian, Canva, DocuSign, Notion, Trello, Zoom; a ledger or a payments connector for pricing history and the deposit invoice | uploads in, DOCX/PDF out |
| `crm-autopilot` | a CRM (HubSpot, Monday.com, Salesforce, or Zoho CRM) | Calendar, Notion, RingEx Chat, Trello, Zoom | built-in spreadsheet CRM |
| `growth-pulse` | HubSpot + one revenue source | Mailchimp, PayPal, Shopify, Square, Stripe, TikTok Ads | CSV exports |
| `content-strategy` | QuickBooks or PayPal | Shopify, Square | sales CSV |
| `social-content-engine` | Canva | HubSpot, Mailchimp, Notion, Shopify, Trello | calendar + copy + briefs for manual posting |
| `canva-creator` | Canva, HubSpot | Shopify, Square — product photos and prices read from the store before the owner is asked for them | brief in; calendar, copy, and asset briefs out for manual design and posting |
| `review-reputation` | a CRM, a payments connector (PayPal, Square, or Stripe), or a storefront (Shopify or Square) | Gmail or M365, Zoho Desk | pasted/exported reviews + web |
| `ad-manager` | TikTok Ads (native); other ad platforms via a `build-connector` Zapier connection | Canva | CSV performance exports — the common path today |
| `seo-ai-visibility` | none (web-native) | Shopify, Wix | crawls any public site |
| `grant-rfp-writer` | Drive or M365 | DocuSign, Calendar, Trello | document upload + web search |

## Build & meta

| Skill | Required | Optional | Fallback |
|---|---|---|---|
| `build-agent` | none | whatever it builds against | native |
| `build-connector` | none | Emergent, Zapier | it builds the fallback |
| `smb-onboard` | none | all | interview-based, recommends what to connect |
| `brand-style` | none | website via WebFetch | plain-words brand description; house default on skip |

## Commands (11 folders + 1 in-skill chain)

The eleven command folders are listed below. The twelfth flow is the scheduled inquiry chain that lives inside the `speed-to-lead` skill rather than in its own folder, and its gate matches `speed-to-lead` (HubSpot + Gmail).

Commands inherit the requirements of the skills they chain. The lead skill's requirement decides whether the command can start; optional legs degrade per skill.

| Command | Gate to start |
|---|---|
| `/report-pack` | any one data connector, or CSV |
| `/pay-the-bills` | a ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) + Mail (Gmail or M365) |
| `/restock` | Shopify, Square, or CSV |
| `/grow-pipeline` | Apollo or Clay, + HubSpot |
| `/marketing-monday` | any one of PayPal / Shopify / HubSpot; TikTok Ads adds the paid-spend layer |
| `/reactivate` | a CRM, a payments connector (PayPal, Square, or Stripe), or a storefront (Shopify or Square); a ledger and a support desk add invoice and service history |
| `/plan-payroll` | a ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books); Gusto or QuickBooks Payroll for the timesheet leg |
| `/close-month` | a ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) |
| `/tax-prep` | a ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books); the tax math runs only for a US business |
| `/monday-brief` | none — degrades gracefully |
| `/call-list` | HubSpot; Mail (Gmail or M365) adds email context, Google Calendar adds the blocks, Apollo or Clay adds company fit (metered, asked once) |
````

</details>
