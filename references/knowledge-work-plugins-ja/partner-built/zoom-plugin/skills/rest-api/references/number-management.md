# Zoomナンバー管理API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/number-management.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/number-management.md`

# Zoomナンバー管理API

数値管理のための定性エンドポイントの在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/number-management/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 28 |
| パステンプレート | 17 |
| 投稿ナビゲーション | 6 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| クラウドペリングプロバイダー交換 | 5 |
| 電話番号 | 6 |
| お電話プラン | 1 |
| 設定 | 4 |
| SMSキャンペーン | 4 |
| SMS の一貫した | 8 |

## タグによるエンドポイント

### クラウドペリングプロバイダー交換

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/number_management/carrier/peering_numbers` | プロバイダーのピアリング電話番号をリスト | `Listpeeringphonenumbersforprovider` |
| DELETE | `/number_management/peering_numbers` | ピアリングの電話番号を削除します。 | `deletePeeringPhoneNumbers` |
| GET | `/number_management/peering_numbers` | ピアリングの電話番号をリストする | `listPeeringPhoneNumbers` |
| PATCH | `/number_management/peering_numbers` | ピアリングの電話番号を更新する | `updatePeeringPhoneNumbers` |
| POST | `/number_management/peering_numbers` | ピアリングの電話番号を追加する | `addPeeringPhoneNumbers` |

### 電話番号

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| PATCH | `/number_management/allocation` | 電話番号の割り当て/非割り当て | `AllocateNumber` |
| POST | `/number_management/byoc_numbers` | BYOCの電話番号を追加 | `AddBYOCPhoneNumber` |
| DELETE | `/number_management/numbers` | 電話番号の削除 | `DeleteNumbers` |
| GET | `/number_management/numbers` | リストの電話番号 | `listPhoneNumbers` |
| GET | `/number_management/numbers/{phoneNumberId}` | 電話番号を取得する | `getPhoneNumber` |
| PATCH | `/number_management/numbers/{phoneNumberId}` | 電話番号の更新 | `updatePhoneNumberDetail` |

### お電話プラン

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/number_management/plan` | リスト電話番号 プラン情報 | `Listphonenumberplaninformation` |

### 設定

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/number_management/ported_numbers/orders` | ポート番号のリスト | `Listportednumbers` |
| GET | `/number_management/ported_numbers/orders/{orderId}` | ポート番号の詳細情報を入手 | `Getportednumbersdetails` |
| GET | `/number_management/sip_groups` | リストSIPグループ | `ListSIPgroups` |
| GET | `/number_management/sip_trunks` | BYOC SIPトランク | `ListBYOCSIPtrunks` |

### SMSキャンペーン

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/number_management/sms_campaigns` | SMSキャンペーンをリスト | `listAccountSMSCampaigns` |
| GET | `/number_management/sms_campaigns/{smsCampaignId}` | SMSキャンペーンを入手 | `GetSMSCampaign` |
| DELETE | `/number_management/sms_campaigns/{smsCampaignId}/phone_numbers` | SMSキャンペーンから電話番号を割り当てる | `unassignCampaignPhoneNumber` |
| POST | `/number_management/sms_campaigns/{smsCampaignId}/phone_numbers` | SMSキャンペーンに電話番号を割り当てる | `assignCampaignPhoneNumbers` |

### SMS の一貫した

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/number_management/sms_consent` | SMS の同意ポリシーを削除します。 | `DeleteSMSConsents` |
| GET | `/number_management/sms_consent` | リスト SMS の同意ポリシー | `ListSMSConsents` |
| POST | `/number_management/sms_consent` | SMS の同意ポリシーを作成する | `CreateSMSConsent` |
| GET | `/number_management/sms_consent/{consentId}` | SMS 同意ポリシーを取得する | `GetSMSConsent` |
| PATCH | `/number_management/sms_consent/{consentId}` | SMS の同意ポリシーを更新する | `UpdateSMSConsent` |
| DELETE | `/number_management/sms_consent/{consentId}/phone_numbers` | SMSの同意ポリシーから電話番号を割り当てる | `UnassignPhoneNumbersFromConsent` |
| GET | `/number_management/sms_consent/{consentId}/phone_numbers` | SMS の同意ポリシーに割り当てられた電話番号をリスト | `ListConsentPhoneNumbers` |
| POST | `/number_management/sms_consent/{consentId}/phone_numbers` | 電話での番号をSMSの同意ポリシーに割り当てる | `AssignPhoneNumbersToConsent` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Number Management API

Authoritative endpoint inventory for Number Management. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/number-management/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 28 |
| Path templates | 17 |
| Tags | 6 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Cloud Peering Provider Exchange | 5 |
| Phone Numbers | 6 |
| Phone Plan | 1 |
| Setting | 4 |
| SMS Campaigns | 4 |
| SMS Consent | 8 |

## Endpoints by Tag

### Cloud Peering Provider Exchange

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/number_management/carrier/peering_numbers` | List peering phone numbers for provider | `Listpeeringphonenumbersforprovider` |
| DELETE | `/number_management/peering_numbers` | Remove peering phone numbers | `deletePeeringPhoneNumbers` |
| GET | `/number_management/peering_numbers` | List peering phone numbers | `listPeeringPhoneNumbers` |
| PATCH | `/number_management/peering_numbers` | Update peering phone numbers | `updatePeeringPhoneNumbers` |
| POST | `/number_management/peering_numbers` | Add peering phone numbers | `addPeeringPhoneNumbers` |

### Phone Numbers

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| PATCH | `/number_management/allocation` | Allocate/Unallocate phone numbers | `AllocateNumber` |
| POST | `/number_management/byoc_numbers` | Add BYOC phone numbers | `AddBYOCPhoneNumber` |
| DELETE | `/number_management/numbers` | Delete phone numbers | `DeleteNumbers` |
| GET | `/number_management/numbers` | List phone numbers | `listPhoneNumbers` |
| GET | `/number_management/numbers/{phoneNumberId}` | Get a phone number | `getPhoneNumber` |
| PATCH | `/number_management/numbers/{phoneNumberId}` | Update a phone number | `updatePhoneNumberDetail` |

### Phone Plan

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/number_management/plan` | List phone number plan information | `Listphonenumberplaninformation` |

### Setting

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/number_management/ported_numbers/orders` | List ported numbers | `Listportednumbers` |
| GET | `/number_management/ported_numbers/orders/{orderId}` | Get ported numbers details | `Getportednumbersdetails` |
| GET | `/number_management/sip_groups` | List SIP groups | `ListSIPgroups` |
| GET | `/number_management/sip_trunks` | List BYOC SIP trunks | `ListBYOCSIPtrunks` |

### SMS Campaigns

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/number_management/sms_campaigns` | List SMS campaigns | `listAccountSMSCampaigns` |
| GET | `/number_management/sms_campaigns/{smsCampaignId}` | Get an SMS campaign | `GetSMSCampaign` |
| DELETE | `/number_management/sms_campaigns/{smsCampaignId}/phone_numbers` | Unassign phone number from SMS campaign | `unassignCampaignPhoneNumber` |
| POST | `/number_management/sms_campaigns/{smsCampaignId}/phone_numbers` | Assign a phone number to SMS campaign | `assignCampaignPhoneNumbers` |

### SMS Consent

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/number_management/sms_consent` | Delete SMS consent policies | `DeleteSMSConsents` |
| GET | `/number_management/sms_consent` | List SMS consent policies | `ListSMSConsents` |
| POST | `/number_management/sms_consent` | Create an SMS consent policy | `CreateSMSConsent` |
| GET | `/number_management/sms_consent/{consentId}` | Get an SMS consent policy | `GetSMSConsent` |
| PATCH | `/number_management/sms_consent/{consentId}` | Update an SMS consent policy | `UpdateSMSConsent` |
| DELETE | `/number_management/sms_consent/{consentId}/phone_numbers` | Unassign phone numbers from SMS consent policy | `UnassignPhoneNumbersFromConsent` |
| GET | `/number_management/sms_consent/{consentId}/phone_numbers` | List phone numbers assigned to SMS consent policy | `ListConsentPhoneNumbers` |
| POST | `/number_management/sms_consent/{consentId}/phone_numbers` | Assign phone numbers to SMS consent policy | `AssignPhoneNumbersToConsent` |
````

</details>
