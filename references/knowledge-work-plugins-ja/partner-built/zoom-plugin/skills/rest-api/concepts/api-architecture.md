# APIアーキテクチャ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/concepts/api-architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/concepts/api-architecture.md`

# APIアーキテクチャ

ZoomREST API のコア設計パターン — ベース URL、地域ルーティング、識別子、時間フォーマット、およびリクエスト慣行。

## ベースURL

すべてのリクエストは、API バージョン `/v2` で HTTPS を使用します。

``````text
https://api.zoom.us/v2/
``````

**GraphQL** 別バージョンのエンドポイントを使用します。

``````text
https://api.zoom.us/v3/graphql
``````

## 地域ベース URL

OAuth トークン応答には、ユーザーのデータ領域を示す `api_url` フィールドが含まれます。この機能を使用して、データの残留性順守を行います。

``````text
{
  "access_token": "eyJ...",
  "api_url": "https://api-eu.zoom.us"
}
``````

地域ベースURLを添付して追加してください `/v2/` :

| 地域別 | API URL の URL | ベースURL |
|--------|---------|----------|
| グローバル (デフォルト) | `https://api.zoom.us` | `https://api.zoom.us/v2` |
| オーストラリア | `https://api-au.zoom.us` | `https://api-au.zoom.us/v2` |
| 日産新聞 | `https://api-ca.zoom.us` | `https://api-ca.zoom.us/v2` |
| 欧州連合 | `https://api-eu.zoom.us` | `https://api-eu.zoom.us/v2` |
| インド | `https://api-in.zoom.us` | `https://api-in.zoom.us/v2` |
| サウジアラビア | `https://api-sa.zoom.us` | `https://api-sa.zoom.us/v2` |
| シンガポール | `https://api-sg.zoom.us` | `https://api-sg.zoom.us/v2` |
| イギリス | `https://api-uk.zoom.us` | `https://api-uk.zoom.us/v2` |
| アメリカ合衆国 | `https://api-us.zoom.us` | `https://api-us.zoom.us/v2` |
| 虚栄心アカウント | `https://{vanity}.zoom.us` | `https://{vanity}.zoom.us/v2` |

**重要:** グローバルURL `https://api.zoom.us`は、常にユーザー領域に関係なく動作します。 地域URLは、コンプライアンスのためではなく、必要とされていません。

### Node.js — トークンから動的ベース URL

``````text
async function getZoomClient(accountId, clientId, clientSecret) {
  const credentials = Buffer.from(`${clientId}:${clientSecret}`).toString('base64');

  const tokenRes = await fetch('https://zoom.us/oauth/token', {
    method: 'POST',
    headers: {
      'Authorization': `Basic ${credentials}`,
      'Content-Type': 'application/x-www-form-urlencoded'
    },
    body: `grant_type=account_credentials&account_id=${accountId}`
  });

  const tokenData = await tokenRes.json();
  const baseUrl = tokenData.api_url
    ? `${tokenData.api_url}/v2`
    : 'https://api.zoom.us/v2';

  return {
    accessToken: tokenData.access_token,
    baseUrl,
    async request(method, path, body = null) {
      const res = await fetch(`${this.baseUrl}${path}`, {
        method,
        headers: {
          'Authorization': `Bearer ${this.accessToken}`,
          'Content-Type': 'application/json'
        },
        body: body ? JSON.stringify(body) : undefined
      });
      if (!res.ok) {
        const err = await res.json();
        throw new Error(`Zoom API ${res.status}: ${err.message}`);
      }
      return res.json();
    }
  };
}
``````

## `me` キーワード

`me` キーワードは、API パスの `userId` または `accountId` に置換されます。その動作はアプリの種類によって変わります。

| アプリの種類 | `me` 行動 | 使用する場面 |
|----------|---------------|-------------|
| **ユーザーレベルの OAuth** | 認証されたユーザーに解決する | **利用する** — 提供 `userId` 無効なトークンエラーを引き起こします |
| **サーバー・ツー・サーバー OAuth** | 未対応 | **使用しない** — 実際の `userId` またはメールを配信する |
| **口座レベルの OAuth** | アプリをインストールしたユーザーに解決する | いずれかのどちらかを使用することができます `me` または `userId` |

### 使用例

``````text
# ユーザー OAuth アプリ — 利用する必要は?
GET /v2/users/me
GET /v2/users/me/meetings

# S2S OAuth アプリ — 実際の userId またはメールを使用する必要があります。
GET /v2/users/abc123def
GET /v2/users/john@example.com
GET /v2/users/john@example.com/meetings
``````

### 一般的なエラー

`userId` を使用して、ユーザーレベルの OAuth トークンを使用します。

``````text
{
  "code": 4700,
  "message": "Invalid access token, does not contain scopes."
}
``````

**修正:** `userId` を`me` に置換します。

## ミーティングIDとUUID

- **会議ID** : 会議の数値識別子。再発会議に再利用可能な。使用後30日間を経過した。
- **UUID** : 特定の会議*インスタンス*の固有の識別子。期限が切れることはありません。再発会合の発生ごとに生成されます。

### どの用途に使うか

| ユースケース | 利用条件 |
|----------|-----|
| スケジュールされたミーティングをゲット | 会議ID |
| 過去のミーティングインスタンスを取得する | UUID |
| 特定のセッションの録画を取得する | UUID |
| 特定の発生に関するレポート | UUID |

### 二重エンコーディング UUID

はじめるUID `/` または含まれている `//` **二重 URL がエンコードされる必要があります。** :

``````text
function encodeUUID(uuid) {
  // 二重エンコーディングが必要かどうかをチェック
  if (uuid.startsWith('/') || uuid.includes('//')) {
    return encodeURIComponent(encodeURIComponent(uuid));
  }
  return encodeURIComponent(uuid);
}

// ユーザ名: /abcABC123====
// 単一エンコード:%2FabcABC123%3D%3D
// 二重エンコード:%252FabcABC123%253D%253D ← 必須

const meetingUUID = '/abcABC123==';
const url = `https://api.zoom.us/v2/past_meetings/${encodeUUID(meetingUUID)}`;
``````

### フィードバック

``````text
from urllib.parse import quote

def encode_uuid(uuid_str):
    if uuid_str.startswith('/') or '//' in uuid_str:
        return quote(quote(uuid_str, safe=''), safe='')
    return quote(uuid_str, safe='')

uuid = '/abcABC123=='
url = f'https://api.zoom.us/v2/past_meetings/{encode_uuid(uuid)}'
``````

## タイムフォーマット

Zoom API は ISO 8601 を 2 つの変形と使用します。

| 形式 | 意味する | 例 |
|--------|---------|---------|
| `yyyy-MM-ddTHH:mm:ssZ` | **UTC 時刻** (Zサフィックス) | `2025-03-15T10:00:00Z` |
| `yyyy-MM-ddTHH:mm:ss` | **現地時間** (Zなし、Z使用) `timezone` フィールド) | `2025-03-15T10:00:00` |

### 会議時間の設定

``````text
{
  "topic": "Team Meeting",
  "type": 2,
  "start_time": "2025-03-15T10:00:00",
  "timezone": "America/Los_Angeles",
  "duration": 60
}
``````

UTC を直接使用すること:

``````text
{
  "topic": "Team Meeting",
  "type": 2,
  "start_time": "2025-03-15T17:00:00Z",
  "duration": 60
}
``````

**注意:** 一部、レポート API は UTC 形式のみ受け付けます。 常にエンドポイントの参照を承諾したフォーマットでチェックします。

### 日のみパラメータ

エンドポイント(例、レコードリスト)は`YYYY-MM-DD`形式を使用します。

``````text
GET /v2/users/me/recordings?from=2025-01-01&to=2025-01-31
``````

## URL のダウンロード

録画 `download_url` API レスポンスと Webhook ペイロードの値は動的に生成されます。認証が必要です:

### 認証方法

1. **認証ヘッダーのベアラートークン**(推奨):
``````text
curl -L -H "Authorization: Bearer ACCESS_TOKEN" \
  "https://zoom.us/rec/archive/download/xyz"
``````

2. **`download_access_token`** webhookペイロード(webhook-triggeredダウンロード用)から:
``````text
curl -L -H "Authorization: Bearer DOWNLOAD_ACCESS_TOKEN" \
  "https://zoom.us/rec/archive/download/xyz"
``````

### フォローリダイレクト

URL をダウンロードすると、HTTP 301/302 リダイレクトが返されます。リダイレクトを常にフォローしてください。

``````text
// Node.js — fetch はデフォルトでリダイレクトをフォローします
const response = await fetch(downloadUrl, {
  headers: { 'Authorization': `Bearer ${accessToken}` },
  redirect: 'follow'
});

const fileBuffer = await response.arrayBuffer();
``````

``````text
# Python — リクエストはデフォルトでリダイレクトされます
import requests

response = requests.get(
    download_url,
    headers={'Authorization': f'Bearer {access_token}'},
    allow_redirects=True,
    stream=True
)

with open('recording.mp4', 'wb') as f:
    for chunk in response.iter_content(chunk_size=8192):
        f.write(chunk)
``````

## パーソナルミーティングID(PMI)

ユーザーは、PMI でミーティングを作成できます。API は、応答内のユニークなミーティング ID を返しますが、Webhook イベントは PMI を参照しています。ID を PMI ベースの会議の API エンドポイントに渡したときに PMI を使用します。

## 共有アクセス許可

スケジュール権限またはロールベースのアクセスを持つユーザーは、他のユーザーの代わりに行動することができます。アプリがアプリをインストールしたユーザー以外のユーザーのリソースにアクセスする場合、ユーザーが許可された共有アクセス権限を持っている必要があります。

**共有アクセスが付与されていない場合のエラー:**

``````text
{
  "code": 403,
  "message": "authenticated user has not permitted access to the targeted resource"
}
``````

**決断:** ユーザーが共有アクセス権限をZoom設定で有効化できるように指示します。ユーザー向けガイドは[Zoomヘルプセンター](https://support.zoom.us/hc/en-us/articles/4413265586189)を参照してください。

## 電子メールアドレス表示ルール

外部参加者のメールは、次の場合にのみ表示されます。
- 参加者は登録時にEメールアドレスを入力する
- ホストは、カレンダーの統合、認証例外、またはブレイクアウトルーム割り当てを介して電子メールを提供しました
- CSV はウェビナーペパネリスト/アテンディのために輸入されました

## 高い API の失敗率

アプリケーションが一貫した高エラーから要求比を繰り返すと、Zoomは無効にすることができます。 堅牢なエラー処理と優雅な再試行ロジックを構築します。

## リクエスト認証

すべての API リクエストは、Authorization ヘッダでベアラートークンを必要とします。

``````text
著者:ベアラー { access_token
``````

> **完全なauthの実装:** [認証フロー](authentication-flows.md) または [zoom-oauth](../../oauth/SKILL.ja.md) のスキルを参照してください。

## 参考資料

- **Zoom API の使用**: https://developers.zoom.us/docs/api/using-zoom-apis/
- **API リファレンス**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/

---

<details>
<summary>原文を開く</summary>

````text
# API Architecture

Core design patterns for the Zoom REST API — base URLs, regional routing, identifiers, time formats, and request conventions.

## Base URL

All requests use HTTPS with API version `/v2` in the path:

```
https://api.zoom.us/v2/
```

**GraphQL** uses a separate versioned endpoint:

```
https://api.zoom.us/v3/graphql
```

## Regional Base URLs

The OAuth token response includes an `api_url` field indicating the user's data region. Use this for data residency compliance:

```json
{
  "access_token": "eyJ...",
  "api_url": "https://api-eu.zoom.us"
}
```

Construct your regional base URL by appending `/v2/`:

| Region | API URL | Base URL |
|--------|---------|----------|
| Global (default) | `https://api.zoom.us` | `https://api.zoom.us/v2` |
| Australia | `https://api-au.zoom.us` | `https://api-au.zoom.us/v2` |
| Canada | `https://api-ca.zoom.us` | `https://api-ca.zoom.us/v2` |
| European Union | `https://api-eu.zoom.us` | `https://api-eu.zoom.us/v2` |
| India | `https://api-in.zoom.us` | `https://api-in.zoom.us/v2` |
| Saudi Arabia | `https://api-sa.zoom.us` | `https://api-sa.zoom.us/v2` |
| Singapore | `https://api-sg.zoom.us` | `https://api-sg.zoom.us/v2` |
| United Kingdom | `https://api-uk.zoom.us` | `https://api-uk.zoom.us/v2` |
| United States | `https://api-us.zoom.us` | `https://api-us.zoom.us/v2` |
| Vanity account | `https://{vanity}.zoom.us` | `https://{vanity}.zoom.us/v2` |

**Important:** The global URL `https://api.zoom.us` always works regardless of user region. Regional URLs are for compliance, not required.

### Node.js — Dynamic Base URL from Token

```javascript
async function getZoomClient(accountId, clientId, clientSecret) {
  const credentials = Buffer.from(`${clientId}:${clientSecret}`).toString('base64');

  const tokenRes = await fetch('https://zoom.us/oauth/token', {
    method: 'POST',
    headers: {
      'Authorization': `Basic ${credentials}`,
      'Content-Type': 'application/x-www-form-urlencoded'
    },
    body: `grant_type=account_credentials&account_id=${accountId}`
  });

  const tokenData = await tokenRes.json();
  const baseUrl = tokenData.api_url
    ? `${tokenData.api_url}/v2`
    : 'https://api.zoom.us/v2';

  return {
    accessToken: tokenData.access_token,
    baseUrl,
    async request(method, path, body = null) {
      const res = await fetch(`${this.baseUrl}${path}`, {
        method,
        headers: {
          'Authorization': `Bearer ${this.accessToken}`,
          'Content-Type': 'application/json'
        },
        body: body ? JSON.stringify(body) : undefined
      });
      if (!res.ok) {
        const err = await res.json();
        throw new Error(`Zoom API ${res.status}: ${err.message}`);
      }
      return res.json();
    }
  };
}
```

## The `me` Keyword

The `me` keyword substitutes for `userId` or `accountId` in API paths. Its behavior varies by app type:

| App Type | `me` Behavior | When to Use |
|----------|---------------|-------------|
| **User-level OAuth** | Resolves to the authenticated user | **MUST use** — providing `userId` causes invalid token error |
| **Server-to-Server OAuth** | Not supported | **MUST NOT use** — provide actual `userId` or email |
| **Account-level OAuth** | Resolves to the user who installed the app | Can use either `me` or `userId` |

### Examples

```bash
# User OAuth app — MUST use me
GET /v2/users/me
GET /v2/users/me/meetings

# S2S OAuth app — MUST use actual userId or email
GET /v2/users/abc123def
GET /v2/users/john@example.com
GET /v2/users/john@example.com/meetings
```

### Common Error

Using `userId` with a User-level OAuth token:

```json
{
  "code": 4700,
  "message": "Invalid access token, does not contain scopes."
}
```

**Fix:** Replace the `userId` with `me`.

## Meeting ID vs UUID

- **Meeting ID**: Numeric identifier for the meeting. Reusable for recurring meetings. Expires 30 days after last use.
- **UUID**: Unique identifier for a specific meeting *instance*. Never expires. Generated per occurrence of recurring meetings.

### When to Use Which

| Use Case | Use |
|----------|-----|
| Get a scheduled meeting | Meeting ID |
| Get a past meeting instance | UUID |
| Get recordings for a specific session | UUID |
| Report on a specific occurrence | UUID |

### Double-Encoding UUIDs

UUIDs that begin with `/` or contain `//` **must be double URL-encoded**:

```javascript
function encodeUUID(uuid) {
  // Check if double-encoding is needed
  if (uuid.startsWith('/') || uuid.includes('//')) {
    return encodeURIComponent(encodeURIComponent(uuid));
  }
  return encodeURIComponent(uuid);
}

// UUID: /abcABC123==
// Single encode: %2FabcABC123%3D%3D
// Double encode: %252FabcABC123%253D%253D  ← Required

const meetingUUID = '/abcABC123==';
const url = `https://api.zoom.us/v2/past_meetings/${encodeUUID(meetingUUID)}`;
```

### Python

```python
from urllib.parse import quote

def encode_uuid(uuid_str):
    if uuid_str.startswith('/') or '//' in uuid_str:
        return quote(quote(uuid_str, safe=''), safe='')
    return quote(uuid_str, safe='')

uuid = '/abcABC123=='
url = f'https://api.zoom.us/v2/past_meetings/{encode_uuid(uuid)}'
```

## Time Formats

Zoom API uses ISO 8601 with two variants:

| Format | Meaning | Example |
|--------|---------|---------|
| `yyyy-MM-ddTHH:mm:ssZ` | **UTC time** (Z suffix) | `2025-03-15T10:00:00Z` |
| `yyyy-MM-ddTHH:mm:ss` | **Local time** (no Z, uses `timezone` field) | `2025-03-15T10:00:00` |

### Setting Meeting Time

```json
{
  "topic": "Team Meeting",
  "type": 2,
  "start_time": "2025-03-15T10:00:00",
  "timezone": "America/Los_Angeles",
  "duration": 60
}
```

Or using UTC directly:

```json
{
  "topic": "Team Meeting",
  "type": 2,
  "start_time": "2025-03-15T17:00:00Z",
  "duration": 60
}
```

**Note:** Some Report APIs only accept UTC format. Always check the endpoint reference for the accepted format.

### Date-Only Parameters

Some endpoints (e.g., recordings list) use `YYYY-MM-DD` format:

```bash
GET /v2/users/me/recordings?from=2025-01-01&to=2025-01-31
```

## Download URLs

Recording `download_url` values in API responses and webhook payloads are dynamically generated. They require authentication:

### Authentication Methods

1. **Bearer token in Authorization header** (recommended):
```bash
curl -L -H "Authorization: Bearer ACCESS_TOKEN" \
  "https://zoom.us/rec/archive/download/xyz"
```

2. **`download_access_token`** from webhook payload (for webhook-triggered downloads):
```bash
curl -L -H "Authorization: Bearer DOWNLOAD_ACCESS_TOKEN" \
  "https://zoom.us/rec/archive/download/xyz"
```

### Follow Redirects

Download URLs may return HTTP 301/302 redirects. Always follow redirects:

```javascript
// Node.js — fetch follows redirects by default
const response = await fetch(downloadUrl, {
  headers: { 'Authorization': `Bearer ${accessToken}` },
  redirect: 'follow'
});

const fileBuffer = await response.arrayBuffer();
```

```python
# Python — requests follows redirects by default
import requests

response = requests.get(
    download_url,
    headers={'Authorization': f'Bearer {access_token}'},
    allow_redirects=True,
    stream=True
)

with open('recording.mp4', 'wb') as f:
    for chunk in response.iter_content(chunk_size=8192):
        f.write(chunk)
```

## Personal Meeting ID (PMI)

Users can create meetings with their PMI. The API returns a unique meeting ID in the response, but webhook events still reference the PMI. Use the PMI when passing IDs to API endpoints for PMI-based meetings.

## Shared Access Permissions

Users with Schedule Privilege or role-based access can act on behalf of other users. If your app accesses resources of a user other than the one who installed the app, that user must have authorized shared access permissions.

**Error when shared access is not granted:**

```json
{
  "code": 403,
  "message": "authenticated user has not permitted access to the targeted resource"
}
```

**Resolution:** Direct the user to enable shared access permissions in their Zoom settings. See [Zoom Help Center](https://support.zoom.us/hc/en-us/articles/4413265586189) for the user-facing instructions.

## Email Address Display Rules

External participant emails are only shown if:
- The participant entered their email during registration
- The host provided the email via calendar integration, authentication exception, or breakout room assignment
- A CSV was imported for webinar panelists/attendees

## High API Failure Rates

If your app has a consistently high error-to-request ratio, Zoom may disable it. Build robust error handling and graceful retry logic.

## Request Authentication

All API requests require a Bearer token in the Authorization header:

```
Authorization: Bearer {access_token}
```

> **Full auth implementation:** See [Authentication Flows](authentication-flows.md) or the **[zoom-oauth](../../oauth/SKILL.md)** skill.

## Resources

- **Using Zoom APIs**: https://developers.zoom.us/docs/api/using-zoom-apis/
- **API Reference**: https://developers.zoom.us/docs/api/rest/reference/zoom-api/methods/
````

</details>
