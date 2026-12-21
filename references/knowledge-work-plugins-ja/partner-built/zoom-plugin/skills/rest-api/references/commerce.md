# ZoomコマースAPI

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/commerce.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/commerce.md`

# ZoomコマースAPI

商取引のための定性エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/commerce/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 33 |
| パステンプレート | 31 |
| 投稿ナビゲーション | 8 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| アカウント管理 | 4 |
| 請求する | 3 |
| 取引登録 | 5 |
| 注文注文 | 4 |
| プラットフォーム | 3 |
| 製品カタログ | 3 |
| インフォメーション | 6 |
| 会員資格 | 5 |

## タグによるエンドポイント

### アカウント管理

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/commerce/account` | エンドカスタマーアカウントを作成する | `createAccount` |
| POST | `/commerce/account/{accountKey}/contacts` | 既存のエンド顧客または自分のアカウントに連絡先を追加します。 | `addAccountContact` |
| GET | `/commerce/accounts` | Zoomパートナー/サブリセラーに関連付けられているすべてのアカウントのリストを取得する, アカウントタイプによって | `getAllAccounts` |
| GET | `/commerce/accounts/{accountKey}` | Zoomのためのアカウントの詳細を取得する Partner/Subreseller/End 顧客サービス | `getAccountDetails` |

### 請求する

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/commerce/billing_documents` | 代理店または販売業者にすべての請求書類を入手 | `getAllBillingDocs` |
| GET | `/commerce/billing_documents/{documentNumber}/document` | 請求文書IDのPDFドキュメントを入手 | `downloadBillingDoc` |
| GET | `/commerce/invoices/{invoiceNumber}` | 代理店または販売店のための特定の請求書に関する詳細な情報を入手する | `getInvoiceDetail` |

### 取引登録

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/commerce/campaigns` | 契約登録が関連するすべての有効なZoomキャンペーンを取得します。 | `getCampaigns` |
| POST | `/commerce/deal_registration` | パートナーの新しい取引登録を | `createDealReg` |
| GET | `/commerce/deal_registrations` | パートナーの有効なディール登録をすべて取得 | `getAllDealRegs` |
| GET | `/commerce/deal_registrations/{dealRegKey}` | 登録番号で取引登録の詳細を取得する | `getDealRegDetails` |
| PATCH | `/commerce/deal_registrations/{dealRegKey}` | 既存の取引登録を更新 | `Updatesanexistingdealregistration` |

### 注文注文

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/commerce/order` | Zoomパートナーのサブスクリプション注文を作成する | `createOrder` |
| POST | `/commerce/order/preview` | プレビュー デルタの注文メトリックとサブスクリプション 順番で | `createOrderPreview` |
| GET | `/commerce/orders` | Zoomパートナーの注文をすべて取得します。 | `getAllOrders` |
| GET | `/commerce/orders/{orderReferenceId}` | 注文参照IDで注文の詳細を取得 | `getOrderDetails` |

### プラットフォーム

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/commerce/file` | 添付ファイル pdf ファイルを、取引登録や引用文のコンテキストにアップロードする | `uploadFile` |
| GET | `/commerce/files/{associatedReferenceId}/details` | 引用符または取引登録に関連するすべてのファイルの詳細情報を取得します。 | `allFileDetails` |
| GET | `/commerce/files/{documentReferenceId}` | 引用符または取引登録に関連するファイルをダウンロードします。 | `downloadFile.` |

### 製品カタログ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/commerce/catalog` | Zoomパートナー向けのZoom製品カタログを入手 | `getOffers` |
| GET | `/commerce/catalog/{offerId}` | Zoom製品やオファーの詳細を取得します。 | `getOfferDetail` |
| GET | `/commerce/pricebooks` | ダウンロード可能なファイルで価格表を入手する | `downloadPricebook` |

### インフォメーション

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/commerce/quote` | Zoomパートナーのサブスクリプション見積を作成する | `createQuote` |
| POST | `/commerce/quote/preview` | プレビュー デルタ引用メトリックと引用符でサブスクリプション | `createQuotePreview` |
| GET | `/commerce/quotes` | Zoomパートナーのすべての引用符を入手 | `getAllQuotes` |
| GET | `/commerce/quotes/{quoteReferenceId}` | 引用参照IDで引用の細部を得て下さい | `getQuoteDetails` |
| PATCH | `/commerce/quotes/{quoteReferenceId}` | Zoomパートナーのサブスクリプション見積を更新 | `updateQuote` |
| PATCH | `/commerce/quotes/{quoteReferenceId}/fulfillment` | 規定のためのサブスクリプション見積書を提出する | `provisionQuote` |

### 会員資格

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/commerce/subscriptions` | Zoomパートナーの有料サブスクリプションを入手します。 | `getAllSubscriptions` |
| GET | `/commerce/subscriptions/{subscriptionNumber}` | サブスクリプション番号の購読の詳細を取得する | `getSubscriptionDetails` |
| GET | `/commerce/subscriptions/{subscriptionNumber}/versions` | サブスクリプション番号のサブスクリプション変更/バージョンを取得します。 | `getSubscriptionVersions` |
| GET | `/commerce/trials` | Zoomパートナーのトライアルサブスクリプションを入手 | `getAllTrialSubscriptions` |
| GET | `/commerce/trials/{trialReferenceId}` | Zoomアカウント番号またはトライアルIDでエンドの顧客のための試用詳細を入手 | `getTrialDetails` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Commerce API

Authoritative endpoint inventory for Commerce. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/commerce/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 33 |
| Path templates | 31 |
| Tags | 8 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Account Management | 4 |
| Billing | 3 |
| Deal Registration | 5 |
| Order | 4 |
| Platform | 3 |
| Product Catalog | 3 |
| Quote | 6 |
| Subscription | 5 |

## Endpoints by Tag

### Account Management

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/commerce/account` | Create an end customer account | `createAccount` |
| POST | `/commerce/account/{accountKey}/contacts` | Add contacts to an existing end customer or your own account. | `addAccountContact` |
| GET | `/commerce/accounts` | Get the list of all accounts associated with a Zoom Partner/Sub-Reseller, by the account type | `getAllAccounts` |
| GET | `/commerce/accounts/{accountKey}` | Get the account details for a Zoom Partner/Subreseller/End Customer | `getAccountDetails` |

### Billing

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/commerce/billing_documents` | Gets all billing documents for a distributor or a reseller | `getAllBillingDocs` |
| GET | `/commerce/billing_documents/{documentNumber}/document` | Gets the PDF document for the billing document ID | `downloadBillingDoc` |
| GET | `/commerce/invoices/{invoiceNumber}` | Get detailed information about a specific invoice for a distributor or a reseller | `getInvoiceDetail` |

### Deal Registration

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/commerce/campaigns` | Retrieves all valid Zoom Campaigns which a deal registration can be associated with. | `getCampaigns` |
| POST | `/commerce/deal_registration` | Creates a new deal registration for a partner | `createDealReg` |
| GET | `/commerce/deal_registrations` | Gets all valid Deal Registrations for a partner | `getAllDealRegs` |
| GET | `/commerce/deal_registrations/{dealRegKey}` | Get details of a deal registration by registration number | `getDealRegDetails` |
| PATCH | `/commerce/deal_registrations/{dealRegKey}` | Updates an existing deal registration | `Updatesanexistingdealregistration` |

### Order

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/commerce/order` | Create a subscription order for a Zoom partner | `createOrder` |
| POST | `/commerce/order/preview` | Preview delta order metrics and subscriptions in an order | `createOrderPreview` |
| GET | `/commerce/orders` | Gets all orders for a Zoom partner. | `getAllOrders` |
| GET | `/commerce/orders/{orderReferenceId}` | Get order details by order reference ID | `getOrderDetails` |

### Platform

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/commerce/file` | Upload an attachment pdf file in context of a deal registration or quote | `uploadFile` |
| GET | `/commerce/files/{associatedReferenceId}/details` | Gets details of all files associated with a quote or deal registration | `allFileDetails` |
| GET | `/commerce/files/{documentReferenceId}` | Download a file associated with a quote or deal registration. | `downloadFile.` |

### Product Catalog

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/commerce/catalog` | Gets Zoom Product Catalog for a Zoom Partner | `getOffers` |
| GET | `/commerce/catalog/{offerId}` | Gets the details for a Zoom product or offer. | `getOfferDetail` |
| GET | `/commerce/pricebooks` | Gets the pricebook in a downloadable file | `downloadPricebook` |

### Quote

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/commerce/quote` | Create a subscription quote for a Zoom Partner | `createQuote` |
| POST | `/commerce/quote/preview` | Preview delta quote metrics and subscriptions in a quote | `createQuotePreview` |
| GET | `/commerce/quotes` | Gets all quotes for a Zoom partner | `getAllQuotes` |
| GET | `/commerce/quotes/{quoteReferenceId}` | Get quote details by quote reference ID | `getQuoteDetails` |
| PATCH | `/commerce/quotes/{quoteReferenceId}` | Update a subscription quote for a Zoom partner | `updateQuote` |
| PATCH | `/commerce/quotes/{quoteReferenceId}/fulfillment` | Submits a subscription quote for provisioning | `provisionQuote` |

### Subscription

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/commerce/subscriptions` | Gets paid subscriptions for a Zoom partner. | `getAllSubscriptions` |
| GET | `/commerce/subscriptions/{subscriptionNumber}` | Gets subscription details for a given subscription number | `getSubscriptionDetails` |
| GET | `/commerce/subscriptions/{subscriptionNumber}/versions` | Gets subscription changes/versions for a given subscription number. | `getSubscriptionVersions` |
| GET | `/commerce/trials` | Get trial subscriptions for a Zoom partner | `getAllTrialSubscriptions` |
| GET | `/commerce/trials/{trialReferenceId}` | Get trial details for an end customer by their Zoom account number or the trial ID | `getTrialDetails` |
````

</details>
