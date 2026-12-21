# REST API - レート制限

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/rate-limits.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/rate-limits.md`

# REST API - レート制限

ZoomAPI率の制限を理解し、取り扱います。

## 概要

Zoom API は、公正な使用状況を確保するために、レート制限を実施します。エンドポイントカテゴリ、アカウントタイプによって制限が異なります。また、すべてのアプリ間でアカウントに共有されます。

## レート制限カテゴリー

### REST API のメイン

| 分類 | 無料で無料 | プロフィール | 営業・事業 |
|----------|------|-----|-----------|
| **照明** | 4/sec, 6,000/日 | 30/sec | 80/sec |
| **メディス** | 2/sec, 2,000/日 | 20/sec | 60/sec |
| **ヘビーデューティー** | 1/sec, 1,000/日 | 10/sec* | 40/sec* |
| **リソース集中** | 10/分、30,000/日 | 10/min* | 20/min* |

**\* 日割り(共有):**
- **プロフィール** : 30,000/日(ヘビー+リソース集中結合)
- **営業・事業** : 60,000/日(ヘビー+資源集中型)

### Zoom電話API

| 分類 | プロフィール | 営業・事業 |
|----------|-----|-----------|
| **照明** | 20/sec | 40/sec |
| **メディス** | 10/sec | 20/sec |
| **ヘビーデューティー** | 5/sec, 15,000/日* | 10/sec, 30,000/日* |
| **リソース集中** | 5/分 15,000/日* | 10/分、30,000/日* |

### ZoomコンタクトセンターAPI

| 分類 | プロフィール | 営業・事業 |
|----------|-----|-----------|
| **照明** | 20/sec | 40/sec |
| **メディス** | 10/sec | 20/sec |
| **ヘビーデューティー** | 5/sec, 15,000/日* | 10/sec, 30,000/日* |

**\* リソース集中APIで共有される毎日の制限**

## エンドポイントカテゴリ例

| 照明 | メディス | ヘビーデューティー |
|-------|--------|-------|
| 会議登録者を追加 | 会議の作成 | 毎日の利用状況レポートを入手 |
| 会議をゲット | 過去のミーティング参加者をゲット | リストデバイス |
| ミーティング録画を取得する | レコードの記録をすべてリストする | |
| 会議の更新 | リストミーティング | |
| 会議の記録を削除 | リストウェビナー | |

## 特別ユーザー限定

### 会議・セミナー・セミナー

| 運営会社 | 制限なし | リセット |
|-----------|-------|-------|
| 会議/ウェビナー 作成/更新 | **1 ユーザにつき 100/day** | 00:00 UTCの |
| 参加登録者登録 | **定休日:無休** | 00:00 UTCの |
| 定款更新 | **定休日:無休** | 00:00 UTCの |

**注意:** 特定のユーザーによってホストされているすべてのミーティング/ウェビナー ID に 100/日制限が適用されます。

### ロックキーの限界(同時操作)

Zoomは、ユーザーのリソース操作のためのロックキーの制限を強制します。

| シナリオ | ビーキャビター |
|----------|----------|
| 同じ userId で複数の DELETE | 同時同時1回のみの同時通訳が認められます。 |
| ポストする `/v2/users` | ブロック GET/PATCH/PUT/DELETE 完了まで |

**エラー応答:**
``````text
{
  "code": 429,
  "message": "Too many concurrent requests. A request to disassociate this user has already been made."
}
``````

## 応答ヘッダー

あらゆる API レスポンスには、レート制限ヘッダーが含まれます。

| ヘッダー | 説明 |
|--------|-------------|
| `X-RateLimit-Category` | 軽い、中型、重く、または資源集中的 |
| `X-RateLimit-Type` | `QPS`(毎秒)または `Daily-limit` |
| `X-RateLimit-Limit` | 現在のウィンドウの最大リクエスト |
| `X-RateLimit-Remaining` | 現在のウィンドウに残っているリクエスト |

### パー・コントオン/分限度ヒット

| ヘッダー | 説明 |
|--------|-------------|
| `X-RateLimit-Reset` | 制限がリセットされるとUnixのタイムスタンプ |

### 日替わりリミットヒット

| ヘッダー | 説明 |
|--------|-------------|
| `Retry-After` | 再試すことができますISO8601の日付時刻 |

### ヘッダー例

**正常な応答:**
``````text
X-RateLimit-Category: 媒体
X-RateLimitタイプ:QPS
X-RateLimit-Limit:60 の
X-RateLimit-Remaining: 55 の
``````

**レート制限(秒単位):**
``````text
HTTP/1.1 429 多すぎるリクエスト
X-RateLimit-Category:ライト
X-RateLimitタイプ:QPS
X-RateLimit-Limit:80 の
X-RateLimit-Remaining: 0 の
X-RateLimit-Reset:1705312800(税抜き)
``````

**レート制限(日):**
``````text
HTTP/1.1 429 多すぎるリクエスト
X-RateLimit-Category: ヘビー
X-RateLimit-Type: 日単位制限
X-RateLimit-Limit: 60000 の
X-RateLimit-Remaining: 0 の
再試行後:2025-01-20T00:00:00Z
``````

## エラー応答

### 秒単位の限界

``````text
{
  "code": 429,
  "message": "You have reached the maximum per-second rate limit for this API. Try again later."
}
``````

### 日替わり制限

``````text
{
  "code": 429,
  "message": "You have reached the maximum daily rate limit for this API. Refer to the response header for details on when you can make another request."
}
``````

## 取扱料金の制限

### バックオフによる基本リトライ

``````text
async function callZoomAPI(url, options, maxRetries = 5) {
  for (let attempt = 0; attempt < maxRetries; attempt++) {
    const response = await fetch(url, options);
    
    if (response.status === 429) {
      // 再試行後(日割り)のチェック
      const retryAfter = response.headers.get('Retry-After');
      if (retryAfter) {
        const retryDate = new Date(retryAfter);
        const waitMs = retryDate - Date.now();
        console.log(`Daily limit hit. Retry after: ${retryAfter}`);
        await sleep(waitMs);
        continue;
      }
      
      // 秒単位の制限 - 指数関数のバックオフを使用する
      const delay = Math.pow(2, attempt) * 1000;
      const jitter = delay * 0.2 * Math.random();  // 20% ジッタ
      console.log(`Rate limited. Retrying in ${delay + jitter}ms`);
      await sleep(delay + jitter);
      continue;
    }
    
    return response;
  }
  
  throw new Error('Max retries exceeded');
}
``````

### モニターレート制限ヘッダー

``````text
async function callAPIWithMonitoring(url, options) {
  const response = await fetch(url, options);
  
  const remaining = parseInt(response.headers.get('X-RateLimit-Remaining'));
  const limit = parseInt(response.headers.get('X-RateLimit-Limit'));
  const category = response.headers.get('X-RateLimit-Category');
  const type = response.headers.get('X-RateLimit-Type');
  
  console.log(`[${category}/${type}] ${remaining}/${limit} remaining`);
  
  // 積極的な回転
  if (remaining < limit * 0.1) {  // 残り10%未満
    console.warn('Approaching rate limit - throttling requests');
    await sleep(1000);  // スローダウン
  }
  
  return response;
}
``````

### キューパターンのリクエスト

大量の適用のため:

``````text
class RateLimitedQueue {
  constructor(maxConcurrent = 10, minDelayMs = 100) {
    this.queue = [];
    this.running = 0;
    this.maxConcurrent = maxConcurrent;
    this.minDelayMs = minDelayMs;
  }
  
  async add(requestFn) {
    return new Promise((resolve, reject) => {
      this.queue.push({ requestFn, resolve, reject });
      this.process();
    });
  }
  
  async process() {
    if (this.running >= this.maxConcurrent || this.queue.length === 0) {
      return;
    }
    
    const { requestFn, resolve, reject } = this.queue.shift();
    this.running++;
    
    try {
      const result = await requestFn();
      resolve(result);
    } catch (error) {
      reject(error);
    } finally {
      this.running--;
      await sleep(this.minDelayMs);
      this.process();
    }
  }
}

// 使い方
const queue = new RateLimitedQueue(10, 100);  // 10同時、100msの最低の遅れ

const results = await Promise.all([
  queue.add(() => fetch('/api/users/1')),
  queue.add(() => fetch('/api/users/2')),
  queue.add(() => fetch('/api/users/3')),
  // より多くの要求
]);
``````

## 推奨事項

### 1. キャッシュGET応答

``````text
const cache = new Map();
const CACHE_TTL = 60000;  // 1分

async function cachedGet(url, options) {
  const cached = cache.get(url);
  if (cached && Date.now() - cached.timestamp < CACHE_TTL) {
    return cached.data;
  }
  
  const response = await fetch(url, options);
  const data = await response.json();
  
  cache.set(url, { data, timestamp: Date.now() });
  return data;
}
``````

### 2. ポーリングではなくWebhooksを使用する

変更のポーリングの代わりに:
``````text
// ドント:毎分ポル
setInterval(async () => {
  const meetings = await getMeetings();  // API の quota を使用する
}, 60000);
``````

webhooks を使う:
``````text
// DO: Webhookイベントを受け取る
app.post('/webhook', (req, res) => {
  const event = req.body;
  if (event.event === 'meeting.started') {
    handleMeetingStarted(event.payload);
  }
  res.status(200).send();
});
``````

### 3. バッチ操作

リストエンドポイントを個々のフェッチではなく、パジネーションで使用します。
``````text
// DON'T: 1 つずつユーザーをフェッチする
for (const userId of userIds) {
  const user = await getUser(userId);  // N API 呼び出し
}

// DO: バッチでユーザをフェッチする
const users = await listUsers({ page_size: 300 });  // 1 API 呼び出し
``````

### 4. QSS を使用して品質データ

サービスデータのクオリティは、ポーリングの代わりにQSS(push-based)を使用します。
- QSSはwebhooks/WebSocketを介してテレメトリーをストリーム
- データを1分4-6回押します
- レポート API ポーリングの必要性を減らす

### 5. 時間の上の要求を割り当てて下さい

``````text
// DON'T: リクエストを一括一括で一括管理
await Promise.all(users.map(u => updateUser(u)));  // レート制限を打つかもしれない

// DO: 時間の上の配布
for (const user of users) {
  await updateUser(user);
  await sleep(100);  // リクエスト間の100ms
}
``````

## 口座の種類 ノート

### レート制限はアカウントごとに

- 制限は、アカウント上のすべてのユーザーとALLアプリによって共有されます
- 全員のアカウントのアップグレードが制限されます
- アプリが1つない - 重いアプリは他の人に影響を与える可能性があります

### 業務内容+ 内容

- 営業品目
- 教育・教育
- エンタープライズ
- パートナー

### ビデオSDKアカウント

| プラン | 制限の使用 |
|------|-------------|
| お支払いは、お客様ご自身が行くように(事前通知) | プロフィール |
| 年払いの月間使用 | プロフィール |
| その他のプラン | 営業・事業 |

## イベントのサブスクリプション制限

- **最大10イベントのサブスクリプション** 用途別
- **制限なし** サブスクリプションごとのイベント
- イベントサブスクリプション API は **ヘビーデューティー** レート制限
- WebSocket:一度に1つのサブスクリプション接続のみ(以前の新しい接続が閉じられます)

## 普通のゴッチャ

| 問題 | 解決方法 |
|-------|----------|
| 429 当日の初リクエスト | アカウントで別のアプリは、クォータを使用しました |
| 文書化よりも異なる制限 | 口座タイプをチェックする( Free/Pro/Business +) |
| 100/日で会議が失敗する | ユーザの制限 - 異なるホストを使用する |
| 同時 DELETE エラー | 同じユーザでDELETE操作をシリアライズ |
| 日割りが予想外に当たる | 重力+資源集中シェアクォータ |

## 参考資料

- **レート制限 ドキュメント**: https://developers.zoom.us/docs/api/rest/rate-limits/
- **QSS ドキュメント**: https://developers.zoom.us/docs/api/rest/qss-api/
- **Webhooks ドキュメント**: https://developers.zoom.us/docs/api/rest/webhook-reference/

---

<details>
<summary>原文を開く</summary>

````text
# REST API - Rate Limits

Understanding and handling Zoom API rate limits for reliable integrations.

## Overview

Zoom APIs enforce rate limits to ensure fair usage. Limits vary by endpoint category, account type, and are shared across all apps on an account.

## Rate Limit Categories

### Main REST API

| Category | Free | Pro | Business+ |
|----------|------|-----|-----------|
| **Light** | 4/sec, 6,000/day | 30/sec | 80/sec |
| **Medium** | 2/sec, 2,000/day | 20/sec | 60/sec |
| **Heavy** | 1/sec, 1,000/day | 10/sec* | 40/sec* |
| **Resource-Intensive** | 10/min, 30,000/day | 10/min* | 20/min* |

**\* Daily limits (shared):**
- **Pro**: 30,000/day (Heavy + Resource-Intensive combined)
- **Business+**: 60,000/day (Heavy + Resource-Intensive combined)

### Zoom Phone API

| Category | Pro | Business+ |
|----------|-----|-----------|
| **Light** | 20/sec | 40/sec |
| **Medium** | 10/sec | 20/sec |
| **Heavy** | 5/sec, 15,000/day* | 10/sec, 30,000/day* |
| **Resource-Intensive** | 5/min, 15,000/day* | 10/min, 30,000/day* |

### Zoom Contact Center API

| Category | Pro | Business+ |
|----------|-----|-----------|
| **Light** | 20/sec | 40/sec |
| **Medium** | 10/sec | 20/sec |
| **Heavy** | 5/sec, 15,000/day* | 10/sec, 30,000/day* |

**\* Daily limit shared with Resource-Intensive APIs**

## Endpoint Category Examples

| Light | Medium | Heavy |
|-------|--------|-------|
| Add Meeting Registrant | Create Meeting | Get Daily Usage Report |
| Get A Meeting | Get Past Meeting Participants | List Devices |
| Get Meeting Recordings | List All Recordings | |
| Update A Meeting | List Meetings | |
| Delete Meeting Recordings | List Webinars | |

## Special Per-User Limits

### Meeting/Webinar Operations

| Operation | Limit | Reset |
|-----------|-------|-------|
| Meeting/Webinar Create/Update | **100/day per user** | 00:00 UTC |
| Registrant Addition | **3/day per registrant** | 00:00 UTC |
| Registrant Status Updates | **10/day per registrant** | 00:00 UTC |

**Note:** The 100/day limit applies to all Meeting/Webinar IDs hosted by a specific user.

### Lock-Key Limits (Concurrent Operations)

Zoom enforces lock-key limits for user resource operations:

| Scenario | Behavior |
|----------|----------|
| Multiple DELETE on same userId | Only 1 concurrent DELETE allowed |
| POST to `/v2/users` | Blocks GET/PATCH/PUT/DELETE until complete |

**Error Response:**
```json
{
  "code": 429,
  "message": "Too many concurrent requests. A request to disassociate this user has already been made."
}
```

## Response Headers

Every API response includes rate limit headers:

| Header | Description |
|--------|-------------|
| `X-RateLimit-Category` | Light, Medium, Heavy, or Resource-intensive |
| `X-RateLimit-Type` | `QPS` (per-second) or `Daily-limit` |
| `X-RateLimit-Limit` | Maximum requests in current window |
| `X-RateLimit-Remaining` | Requests remaining in current window |

### On Per-Second/Minute Limit Hit

| Header | Description |
|--------|-------------|
| `X-RateLimit-Reset` | Unix timestamp when limit resets |

### On Daily Limit Hit

| Header | Description |
|--------|-------------|
| `Retry-After` | ISO8601 datetime when you can retry |

### Example Headers

**Normal response:**
```
X-RateLimit-Category: Medium
X-RateLimit-Type: QPS
X-RateLimit-Limit: 60
X-RateLimit-Remaining: 55
```

**Rate limited (per-second):**
```
HTTP/1.1 429 Too Many Requests
X-RateLimit-Category: Light
X-RateLimit-Type: QPS
X-RateLimit-Limit: 80
X-RateLimit-Remaining: 0
X-RateLimit-Reset: 1705312800
```

**Rate limited (daily):**
```
HTTP/1.1 429 Too Many Requests
X-RateLimit-Category: Heavy
X-RateLimit-Type: Daily-limit
X-RateLimit-Limit: 60000
X-RateLimit-Remaining: 0
Retry-After: 2025-01-20T00:00:00Z
```

## Error Responses

### Per-Second Limit

```json
{
  "code": 429,
  "message": "You have reached the maximum per-second rate limit for this API. Try again later."
}
```

### Daily Limit

```json
{
  "code": 429,
  "message": "You have reached the maximum daily rate limit for this API. Refer to the response header for details on when you can make another request."
}
```

## Handling Rate Limits

### Basic Retry with Backoff

```javascript
async function callZoomAPI(url, options, maxRetries = 5) {
  for (let attempt = 0; attempt < maxRetries; attempt++) {
    const response = await fetch(url, options);
    
    if (response.status === 429) {
      // Check for Retry-After (daily limit)
      const retryAfter = response.headers.get('Retry-After');
      if (retryAfter) {
        const retryDate = new Date(retryAfter);
        const waitMs = retryDate - Date.now();
        console.log(`Daily limit hit. Retry after: ${retryAfter}`);
        await sleep(waitMs);
        continue;
      }
      
      // Per-second limit - use exponential backoff
      const delay = Math.pow(2, attempt) * 1000;
      const jitter = delay * 0.2 * Math.random();  // 20% jitter
      console.log(`Rate limited. Retrying in ${delay + jitter}ms`);
      await sleep(delay + jitter);
      continue;
    }
    
    return response;
  }
  
  throw new Error('Max retries exceeded');
}
```

### Monitor Rate Limit Headers

```javascript
async function callAPIWithMonitoring(url, options) {
  const response = await fetch(url, options);
  
  const remaining = parseInt(response.headers.get('X-RateLimit-Remaining'));
  const limit = parseInt(response.headers.get('X-RateLimit-Limit'));
  const category = response.headers.get('X-RateLimit-Category');
  const type = response.headers.get('X-RateLimit-Type');
  
  console.log(`[${category}/${type}] ${remaining}/${limit} remaining`);
  
  // Proactive throttling
  if (remaining < limit * 0.1) {  // Less than 10% remaining
    console.warn('Approaching rate limit - throttling requests');
    await sleep(1000);  // Slow down
  }
  
  return response;
}
```

### Request Queue Pattern

For high-volume applications:

```javascript
class RateLimitedQueue {
  constructor(maxConcurrent = 10, minDelayMs = 100) {
    this.queue = [];
    this.running = 0;
    this.maxConcurrent = maxConcurrent;
    this.minDelayMs = minDelayMs;
  }
  
  async add(requestFn) {
    return new Promise((resolve, reject) => {
      this.queue.push({ requestFn, resolve, reject });
      this.process();
    });
  }
  
  async process() {
    if (this.running >= this.maxConcurrent || this.queue.length === 0) {
      return;
    }
    
    const { requestFn, resolve, reject } = this.queue.shift();
    this.running++;
    
    try {
      const result = await requestFn();
      resolve(result);
    } catch (error) {
      reject(error);
    } finally {
      this.running--;
      await sleep(this.minDelayMs);
      this.process();
    }
  }
}

// Usage
const queue = new RateLimitedQueue(10, 100);  // 10 concurrent, 100ms min delay

const results = await Promise.all([
  queue.add(() => fetch('/api/users/1')),
  queue.add(() => fetch('/api/users/2')),
  queue.add(() => fetch('/api/users/3')),
  // ... more requests
]);
```

## Best Practices

### 1. Cache GET Responses

```javascript
const cache = new Map();
const CACHE_TTL = 60000;  // 1 minute

async function cachedGet(url, options) {
  const cached = cache.get(url);
  if (cached && Date.now() - cached.timestamp < CACHE_TTL) {
    return cached.data;
  }
  
  const response = await fetch(url, options);
  const data = await response.json();
  
  cache.set(url, { data, timestamp: Date.now() });
  return data;
}
```

### 2. Use Webhooks Instead of Polling

Instead of polling for changes:
```javascript
// DON'T: Poll every minute
setInterval(async () => {
  const meetings = await getMeetings();  // Uses API quota
}, 60000);
```

Use webhooks:
```javascript
// DO: Receive webhook events
app.post('/webhook', (req, res) => {
  const event = req.body;
  if (event.event === 'meeting.started') {
    handleMeetingStarted(event.payload);
  }
  res.status(200).send();
});
```

### 3. Batch Operations

Use list endpoints with pagination instead of individual fetches:
```javascript
// DON'T: Fetch users one by one
for (const userId of userIds) {
  const user = await getUser(userId);  // N API calls
}

// DO: Fetch users in batches
const users = await listUsers({ page_size: 300 });  // 1 API call
```

### 4. Use QSS for Quality Data

For Quality of Service data, use QSS (push-based) instead of polling:
- QSS streams telemetry via webhooks/WebSocket
- Pushes data 4-6 times per minute
- Reduces need for Reports API polling

### 5. Distribute Requests Over Time

```javascript
// DON'T: Burst all requests at once
await Promise.all(users.map(u => updateUser(u)));  // May hit rate limit

// DO: Distribute over time
for (const user of users) {
  await updateUser(user);
  await sleep(100);  // 100ms between requests
}
```

## Account Type Notes

### Rate Limits Are Per-Account

- Limits are shared by ALL users and ALL apps on the account
- Upgrading account increases limits for everyone
- Not per-app - one heavy app can impact others

### Business+ Includes

- Business
- Education
- Enterprise
- Partners

### Video SDK Accounts

| Plan | Uses Limits |
|------|-------------|
| Pay As You Go (Deprecated) | Pro |
| Annual Prepay Monthly Usage | Pro |
| All other plans | Business+ |

## Event Subscription Limits

- **Maximum 10 event subscriptions** per application
- **No limit** on events per subscription
- Event subscription API has **Heavy** rate limit
- WebSocket: Only 1 subscription connection at a time (new connection closes previous)

## Common Gotchas

| Issue | Solution |
|-------|----------|
| 429 on first request of the day | Another app on account used quota |
| Different limits than documented | Check account type (Free/Pro/Business+) |
| Meeting create fails at 100/day | Per-user limit - use different host |
| Concurrent DELETE errors | Serialize DELETE operations on same user |
| Daily limit hit unexpectedly | Heavy + Resource-Intensive share quota |

## Resources

- **Rate limits docs**: https://developers.zoom.us/docs/api/rest/rate-limits/
- **QSS docs**: https://developers.zoom.us/docs/api/rest/qss-api/
- **Webhooks docs**: https://developers.zoom.us/docs/api/rest/webhook-reference/
````

</details>
