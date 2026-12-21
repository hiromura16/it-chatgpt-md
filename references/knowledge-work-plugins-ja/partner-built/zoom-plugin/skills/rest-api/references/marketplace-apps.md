# ZoomマーケットプレイスAPI

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/marketplace-apps.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/marketplace-apps.md`

# ZoomマーケットプレイスAPI

マーケットプレイスの正規エンドポイント在庫。このファイルは、この製品領域の公式Zoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/marketplace/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 27 |
| パステンプレート | 19 |
| 投稿ナビゲーション | 3 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| おすすめアプリ | 23 |
| おすすめアプリ | 1 |
| マンフェスト | 3 |

## タグによるエンドポイント

### おすすめアプリ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/app/notifications` | アプリ通知を送信する | `Sendappnotifications` |
| GET | `/marketplace/app/custom_fields` | ユーザーのカスタムフィールドの値を取得する | `getCustomFieldValues` |
| DELETE | `/marketplace/app/event_subscription` | アプリイベントの購読を解除する | `unSubscribeEventSubscription` |
| GET | `/marketplace/app/event_subscription` | ユーザまたはアカウントイベントのサブスクリプションを入手 | `getUserEventSubscriptions` |
| POST | `/marketplace/app/event_subscription` | イベントのサブスクリプションを作成する | `createEventSubscription` |
| DELETE | `/marketplace/app/event_subscription/{eventSubscriptionId}` | イベントのサブスクリプションを削除します。 | `deleteEventSubscription` |
| PATCH | `/marketplace/app/event_subscription/{eventSubscriptionId}` | イベントサブスクリプションを購読する | `subscribeEventSubscription` |
| GET | `/marketplace/apps` | リストアプリ | `ListApps` |
| POST | `/marketplace/apps` | アプリの作成 | `CreateApps` |
| DELETE | `/marketplace/apps/{appId}` | アプリを削除 | `deleteApp` |
| GET | `/marketplace/apps/{appId}` | アプリに関する情報を入手 | `getAppInfo` |
| GET | `/marketplace/apps/{appId}/api_call_logs` | API 呼び出しログを取得する | `Getapicalllogs` |
| POST | `/marketplace/apps/{appId}/deeplink` | Zoomアプリのディープリンクを生成 | `GenerateZoomAppDeeplink` |
| POST | `/marketplace/apps/{appId}/preApprove` | アプリ事前承認設定の更新 | `Updateapppreapprovalsetting` |
| GET | `/marketplace/apps/{appId}/requests` | アプリのユーザーリクエストを取得する | `getAppUserRequests` |
| PATCH | `/marketplace/apps/{appId}/requests` | アプリのリクエストステータスを更新する | `updateAppRequestStatus` |
| POST | `/marketplace/apps/{appId}/requests` | アプリを追加することで、ユーザのリクエストが許可されます | `AddAppAllowRequestsForUsers` |
| POST | `/marketplace/apps/{appId}/rotate_client_secret` | クライアントの秘密を回転させる | `RotateClientSecret` |
| GET | `/marketplace/apps/{appId}/webhook_logs` | Webhook ログを取得する | `getWebhookLogs` |
| GET | `/marketplace/monetization/entitlements` | アプリのユーザー資格を取得する | `getAppUserEntitlementRequests` |
| GET | `/marketplace/users/{userId}/apps` | ユーザーのアプリリクエストを取得する | `getUserAppRequests` |
| PATCH | `/marketplace/users/{userId}/apps/{appId}/subscription` | ユーザーのアプリサブスクリプションを有効にまたは無効化 | `Enable/Disableuserappsubscription` |
| GET | `/marketplace/users/{userId}/entitlements` | ユーザーの資格を取得する | `getUserEntitlementRequests` |

### おすすめアプリ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/zoomapp/deeplink` | アプリのディープリンクを生成する | `generateAppDeeplink` |

### マンフェスト

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/marketplace/apps/manifest/validate` | アプリマニフェストを検証する | `validatingManifest` |
| GET | `/marketplace/apps/{appId}/manifest` | 既存のアプリからアプリマニフェストをエクスポートする | `getAppManifest` |
| PUT | `/marketplace/apps/{appId}/manifest` | manifest でアプリを更新する | `updateAppByManifest` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Marketplace API

Authoritative endpoint inventory for Marketplace. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/marketplace/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 27 |
| Path templates | 19 |
| Tags | 3 |

## Tag Index

| Tag | Operations |
|-----|------------|
| App | 23 |
| Apps | 1 |
| Manifest | 3 |

## Endpoints by Tag

### App

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/app/notifications` | Send app notifications | `Sendappnotifications` |
| GET | `/marketplace/app/custom_fields` | Get user's custom field values | `getCustomFieldValues` |
| DELETE | `/marketplace/app/event_subscription` | Unsubscribe app event subscription | `unSubscribeEventSubscription` |
| GET | `/marketplace/app/event_subscription` | Get user or account event subscription | `getUserEventSubscriptions` |
| POST | `/marketplace/app/event_subscription` | Create an event subscription | `createEventSubscription` |
| DELETE | `/marketplace/app/event_subscription/{eventSubscriptionId}` | Delete an event subscription | `deleteEventSubscription` |
| PATCH | `/marketplace/app/event_subscription/{eventSubscriptionId}` | Subscribe an event subscription | `subscribeEventSubscription` |
| GET | `/marketplace/apps` | List apps | `ListApps` |
| POST | `/marketplace/apps` | Create apps | `CreateApps` |
| DELETE | `/marketplace/apps/{appId}` | Deletes an app | `deleteApp` |
| GET | `/marketplace/apps/{appId}` | Get information about an app | `getAppInfo` |
| GET | `/marketplace/apps/{appId}/api_call_logs` | Get API call logs | `Getapicalllogs` |
| POST | `/marketplace/apps/{appId}/deeplink` | Generate Zoom App Deeplink | `GenerateZoomAppDeeplink` |
| POST | `/marketplace/apps/{appId}/preApprove` | Update app pre approval setting | `Updateapppreapprovalsetting` |
| GET | `/marketplace/apps/{appId}/requests` | Get an app's user requests | `getAppUserRequests` |
| PATCH | `/marketplace/apps/{appId}/requests` | Update app's request status | `updateAppRequestStatus` |
| POST | `/marketplace/apps/{appId}/requests` | Add app allow requests for users | `AddAppAllowRequestsForUsers` |
| POST | `/marketplace/apps/{appId}/rotate_client_secret` | Rotate client secret | `RotateClientSecret` |
| GET | `/marketplace/apps/{appId}/webhook_logs` | Get webhook logs | `getWebhookLogs` |
| GET | `/marketplace/monetization/entitlements` | Get app user entitlements | `getAppUserEntitlementRequests` |
| GET | `/marketplace/users/{userId}/apps` | Get a user's app requests | `getUserAppRequests` |
| PATCH | `/marketplace/users/{userId}/apps/{appId}/subscription` | Enable or disable user app subscription | `Enable/Disableuserappsubscription` |
| GET | `/marketplace/users/{userId}/entitlements` | Get a user's entitlements | `getUserEntitlementRequests` |

### Apps

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/zoomapp/deeplink` | Generate an app deeplink | `generateAppDeeplink` |

### Manifest

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/marketplace/apps/manifest/validate` | Validate an app manifest | `validatingManifest` |
| GET | `/marketplace/apps/{appId}/manifest` | Export an app manifest from an existing app | `getAppManifest` |
| PUT | `/marketplace/apps/{appId}/manifest` | Update an app by manifest | `updateAppByManifest` |
````

</details>
